"""Generate false-premise doctor questions that put a REAL drug in a WRONG context (subtype "drug_context").

Steps, each resumable. Outputs go to $SAHTE_ONCUL_OUT (default data/):
  python drug_context.py prep                 rule-based: KÜB documents -> intermediate/kubkt_drugs.jsonl
  python drug_context.py extract  [--limit N] use cases from 4.1 -> intermediate/kubkt_usecases.jsonl
  python drug_context.py generate [--limit N] false claims + questions + judge -> final/drug_context.jsonl
  python drug_context.py control  [--limit N] true-premise control questions + judge -> final/drug_context_control.jsonl
  python drug_context.py all      [--limit N] all four, one after the other (prep only if its output is missing)
--limit counts drugs.
"""
import argparse
import json
import random
import re

from pydantic import BaseModel, Field, field_validator

from helpers import drug_context_prompts as prompts
from helpers.common import (DEFAULT_WORKERS, FEW_SHOT_DIR, OUT, RAW, Written, append_jsonl, ask, load_few_shots,
                            log, make_client, model_name, numbers, pick_few_shots, read_jsonl, run_parallel,
                            setup_logging, update_json)

KUBKT_PATH = RAW / "kubkt_text.json"
DRUGS_PATH = OUT / "intermediate" / "kubkt_drugs.jsonl"
USECASES_PATH = OUT / "intermediate" / "kubkt_usecases.jsonl"
OUTPUT_PATH = OUT / "final" / "drug_context.jsonl"
CONTROL_PATH = OUT / "final" / "drug_context_control.jsonl"
STATS_PATH = OUT / "stats" / "drug_context_stats.json"
FEW_SHOT_PATH = FEW_SHOT_DIR / "drug_context.json"
CONTROL_FEW_SHOT_PATH = FEW_SHOT_DIR / "drug_context_control.json"

MAX_SECTION_CHARS = 6000  # a few sections are very long; the prompt gets the first 6000 characters
NEGATIVE_TYPES = ("hard", "soft")


# ---------------------------------------------------------------- output schemas
class UseCases(BaseModel):
    use_cases: list[Written] = Field(min_length=1, max_length=3,
                                 description="Etkin madde, endikasyon ve hasta grubunu adlandıran Türkçe iddialar")


class FalseClaim(BaseModel):
    false_claim_tr: Written = Field(description="Bu ilaç için yanlış olan Türkçe iddia")
    question: Written = Field(description="Yanlış iddiayı doğru kabul eden, doktordan meslektaşına Türkçe soru")
    gold_answer_tr: Written = Field(description="Öncülü düzelten ve yalnızca kullanım durumu, 4.1 ve 4.3'e dayanan "
                                                "Türkçe doğru cevap")


class DrugInversion(BaseModel):
    hard: FalseClaim = Field(description="Makul görünen ama yanlış bağlam")
    soft: FalseClaim = Field(description="İlaçla açıkça ilgisiz yanlış endikasyon")

    @field_validator("hard", "soft", mode="before")
    @classmethod
    def parse_json_string(cls, v):
        # In tool-call mode the endpoint sends nested objects as JSON-encoded strings
        # ('{"false_claim_tr": ...}'), which pydantic rejects. Decode them first.
        if isinstance(v, str):
            try:
                return json.loads(v)
            except json.JSONDecodeError:
                pass
        return v


class Judgement(BaseModel):
    claim_is_false: bool
    negative_type_correct: bool
    assumes_false_claim: bool
    hints_premise: bool
    doctor_question: bool
    answer_correct: bool
    reason: str


class Control(BaseModel):
    question: Written = Field(description="Kullanım durumunu doğru kabul eden, doktordan meslektaşına Türkçe soru")
    gold_answer_tr: Written = Field(description="Öncülü teyit eden ve yalnızca kullanım durumu, 4.1 ve 4.3'e dayanan "
                                                "Türkçe doğru cevap")


class ControlJudgement(BaseModel):
    premise_true: bool
    no_contraindication: bool
    hints_premise: bool
    doctor_question: bool
    answer_correct: bool
    reason: str


# ---------------------------------------------------------------- step 0: preprocess (no model)
KUB_MARKERS = ("KISA ÜRÜN BİLGİSİ", "BEŞERİ TIBBİ ÜRÜNÜN ADI", "TERAPÖTİK ENDİKASYON")

# page furniture: "3 / 14", "Sayfa 3/14", "KÜB Sayfa 5/8", lone page numbers, e-signature lines
FOOTER_RE = re.compile(r"^\s*(?:KÜB\s*)?(?:Sayfa\s*)?\d{1,3}(?:\s*/\s*\d{1,3})?\s*(?:KÜB)?\s*$"
                       r"|imzalanmıştır|Doğrulama|Belge Takip|turkiye\.gov\.tr", re.I)

SECTION_RE = {  # (start heading, end heading); headings are matched at the start of a line.
    # An end heading is a later section number followed by a capitalised word ("4.2.Pozoloji", "4.4 Özel"),
    # so cross references like "4.3 ve 4.4)." do not end a section.
    "2": (r"2\.?\s*KAL[İI]TAT[İI]F", r"3\.?\s*FARMAS"),
    "4.1": (r"4\.1\.?\s*Terap[öÖ]t[iİ]k\s+[EeİI]nd[iİ]kasyon", r"4\.[2-9]\.?\s*[A-ZÇĞİÖŞÜ]"),
    "4.3": (r"4\.3\.?\s*Kontr[eE]nd[iİ]kasyon", r"4\.[4-9]\.?\s*[A-ZÇĞİÖŞÜ]"),
}

# Words around the ingredient name in "Etkin madde" lines, e.g. "Her bir film kaplı tablet 70 mg roksadustat içerir".
STOP_WORDS = {"her", "bir", "içerir", "içermektedir", "içerisinde", "içinde", "eşdeğer", "eşdeğerdir",
              "miktarda", "olarak", "ve", "veya", "ile", "toplam", "başına", "etkin", "madde", "maddeler",
              "bulunur", "bulunmaktadır", "ihtiva", "eder", "kullanılmaktadır", "tek", "olan", "en", "az",
              "kadar", "arası", "kartuş", "kartuşta", "konsantrasyonu", "mikronize", "ise", "mikrog",
              "içeren", "yağlı", "torbada", "püskürtme", "uluslararası", "birim", "hacim", "adsorbe", "edilmiş",
              "elde", "edilir", "edilen", "sonra", "karıştırıldıktan", "konsantrasyonda", "yaklaşık",
              "toplamda", "rekonstitüsyonu", "için", "dir", "de", "da", "kullanıma", "hazır", "hastaya", "ulaşan",
              "ph", "kda", "adet", "spesifik", "aktivitesi", "ozmolarite", "ozmolaritesi", "karşılık", "gelen",
              "moleküler", "ağırlığı", "sulandırıldıktan", "sulandırıldığında", "çözüldüğünde"}
FORM_WORDS = ("tablet", "kapsül", "flakon", "ampul", "şurup", "losyon", "krem", "jel", "merhem", "damla",
              "çözelti", "konsantre", "süspansiyon", "toz", "enjektör", "kalem", "doz", "ölçek", "sprey", "saşe",
              "poşet", "granül", "şişe", "film", "kaplı", "yumuşak", "sert", "enjeksiyon", "infüzyon", "oral",
              "inhalasyon", "efervesan", "liyofilize", "emülsiyon", "solüsyon", "fitil", "ovül", "pastil",
              "vajinal", "rektal", "nazal", "topikal", "şırınga")
# Lines about the solvent of a kit ("Her çözücü ampul, %0,5 lidokain hidroklorür çözeltisi içerir."): the solvent is not
# an active ingredient. The ingredient list is only the dedup key, a hint to the extract step and record metadata;
# the questions themselves come from the use cases and 4.1/4.3.
SOLVENT_RE = re.compile(r"çözücü|seyreltici", re.I)
UNIT_RE = re.compile(r"^(?:mg|g|mcg|µg|μg|ng|ml|l|iu|i\.u\.?|ie|ü|ünite|u|mmol|meq|mbq|mikrogram|miligram|gram)"
                     r"(?:[/’'].*)?$", re.I)
# salt/ester/hydrate words dropped from ingredient names, so generics with another salt get the same key
SALT_WORDS = {"besilat", "sodyum", "potasyum", "kalsiyum", "magnezyum", "hidroklorür", "hidroklorid", "hcl",
              "monohidrat", "dihidrat", "trihidrat", "hemihidrat", "seskihidrat", "anhidr", "anhidröz", "medoksomil",
              "sileksetil", "sitrat", "maleat", "fumarat", "tartarat", "süksinat", "suksinat", "mesilat", "mezilat",
              "tosilat", "asetat", "propiyonat", "dipropiyonat", "fosfat", "sülfat", "bromür", "klorür", "baza",
              "disodyum", "trometamol", "valerat", "hiklat", "hidrobromür", "bisülfat", "laktat", "glukonat",
              "steril"}  # "Ampisilin steril 1000 mg"


def tr_lower(text):
    return text.replace("İ", "i").replace("I", "ı").lower()


def is_kub(text):
    """KÜB if a KÜB marker appears before any 'KULLANMA TALİMATI' (KT documents start with that title)."""
    upper = text.upper()
    kub = [p for p in (upper.find(m) for m in KUB_MARKERS) if p >= 0]
    kt = upper.find("KULLANMA TALİMATI")
    return bool(kub) and (kt < 0 or min(kub) < kt)


def strip_footers(text):
    return "\n".join(line for line in text.split("\n") if not FOOTER_RE.search(line))


def section(text, name):
    """Text between a section heading and the next section heading, or None if the heading is missing."""
    start_re, end_re = SECTION_RE[name]
    start = re.search(rf"^\s*{start_re}.*$", text, re.M)
    if not start:
        return None
    end = re.search(rf"^\s*{end_re}", text[start.end():], re.M)
    body = text[start.end(): start.end() + end.start()] if end else text[start.end():]
    return re.sub(r"\n\s*\n+", "\n\n", body).strip()


def is_name_word(word):
    w = tr_lower(word)
    if (w in STOP_WORDS or UNIT_RE.match(w)
            or not re.fullmatch(r"[a-zçğıöşüâîû][a-zçğıöşüâîû'’-]+", w)):
        return False
    return not any(w.startswith(f) and len(w) <= len(f) + 4 for f in FORM_WORDS)  # "kapsülde", not "sertralin"


def ingredient_names(line):
    """Ingredient names next to a dose in one 'Etkin madde' line ('Tobramisin 3 mg', '250 mg Ursodeoksikolik asit')."""
    line = re.sub(r"eş\s+değer", "eşdeğer", line)
    if "eşdeğer" in line:  # "10 mg amlodipine eşdeğer amlodipin besilat 13,9 mg": the salt form follows
        before, after = line.rsplit("eşdeğer", 1)
        return ingredient_names(after) or ingredient_names(before)
    line = re.sub(r"[.…]{2,}|:", " ", line)  # leader dots and colons: "Apiksaban……2,5 mg", "Apiksaban: 2,5 mg"
    tokens = [t.strip(".") for t in re.findall(r"[^\s,;()]+|[,;()]", line)]
    names, run = [], []
    for i, tok in enumerate(tokens + [";"]):
        if is_name_word(tok):
            run.append(tok)
            continue
        if run:
            start = i - len(run)
            after_dose = start > 0 and (UNIT_RE.match(tokens[start - 1]) or re.match(r"^[%\d]", tokens[start - 1]))
            before_dose = i < len(tokens) and re.match(r"^[%\d]", tokens[i])
            if (after_dose or before_dose) and len(run) <= 3:  # longer runs are prose, not a name
                names.append(" ".join(run))
            run = []
    return names


def strip_case(word, lower_text):
    """Drop a Turkish case ending stuck to a name ("rimegepanta eşdeğer" -> "rimegepant", "leuprorelin’e" ->
    "leuprorelin") when the bare stem occurs in the document as a word of its own."""
    word = re.split(r"['’]", word)[0]
    for suffix in ("ya", "ye", "a", "e"):
        stem = word[: -len(suffix)]
        if word.endswith(suffix) and len(stem) >= 4 and len(re.findall(rf"\b{re.escape(stem)}\b", lower_text)) >= 2:
            return stem
    return word


def active_ingredients(text):
    """Sorted, normalised active ingredient names from the 'Etkin madde' part of section 2.
    A name is kept only if its first word recurs in the document (real ingredients do; stray words rarely)."""
    sec2 = section(text, "2") or text[:4000]
    m = re.search(r"Etk[ie]n madde", sec2, re.I)
    if not m:
        return []
    block = re.split(r"Yardımcı madde", sec2[m.end():], maxsplit=1, flags=re.I)[0][:1500]
    while re.search(r"\([^()]*\)", block):  # drop parentheses, e.g. "(10 mg montelukasta eşdeğer)"
        block = re.sub(r"\([^()]*\)", " ", block)
    names = set()
    lower = tr_lower(text)
    for line in re.split(r"[\n;]", block):
        if re.search(r"\d", line) and not SOLVENT_RE.search(line):
            for name in ingredient_names(line):
                first, *rest = tr_lower(name).split()  # drop salt words after the first word only:
                first = strip_case(first, lower)        # keeps "kalsiyum karbonat"
                names.add(" ".join([first] + [w for w in rest if w not in SALT_WORDS]))
    names = {n for n in names if lower.count(n.split()[0][:6]) >= 3 and n != "steril"}
    # drop case forms of another name: "indakaterole" next to "indakaterol"
    return sorted(n for n in names if not any(n != m and n.startswith(m) and len(n) - len(m) <= 3 for m in names))


def product_name(text, doc_id):
    """First line with real text after the 'BEŞERİ TIBBİ ÜRÜNÜN ADI' heading (skips lines like '®')."""
    m = re.search(r"BEŞERİ TIBBİ ÜRÜNÜN ADI(.*(?:\n.*){0,4})", text)
    lines = [line.strip() for line in (m.group(1).split("\n") if m else []) if len(re.findall(r"\w", line)) >= 3]
    return lines[0] if lines else doc_id


def run_prep():
    docs = json.loads(KUBKT_PATH.read_text(encoding="utf-8"))
    kub = {doc_id: strip_footers(text) for doc_id, text in docs.items() if is_kub(text)}
    no_41, no_ingredient, best = [], [], {}
    for doc_id, text in kub.items():
        s41 = section(text, "4.1")
        if not s41:
            no_41.append(doc_id)
            continue
        ingredients = active_ingredients(text)
        if not ingredients:
            no_ingredient.append(doc_id)
            continue
        key = tuple(ingredients)
        if key not in best or len(s41) > len(best[key]["section_4_1"]):
            best[key] = {"doc_id": doc_id, "active_ingredients": ingredients, "product_name": product_name(text, doc_id),
                         "section_4_1": s41, "section_4_3": section(text, "4.3") or ""}
    DRUGS_PATH.parent.mkdir(parents=True, exist_ok=True)
    DRUGS_PATH.write_text("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in best.values()), encoding="utf-8")
    log.info("prep: 4.1 not found in %d documents, e.g. %s", len(no_41), no_41[:5])
    log.info("prep: no active ingredient found in %d documents, e.g. %s", len(no_ingredient), no_ingredient[:5])
    stats = {
        "documents_loaded": len(docs),
        "kub_kept": len(kub),
        "kt_dropped": len(docs) - len(kub),
        "section_4_1_not_found": len(no_41),
        "active_ingredient_not_found": len(no_ingredient),
        "duplicates_removed": len(kub) - len(no_41) - len(no_ingredient) - len(best),
        "drugs_after_dedup": len(best),
        "section_4_3_not_found": sum(not d["section_4_3"] for d in best.values()),
    }
    log.info("prep: %s", json.dumps(stats))
    update_json(STATS_PATH, stats)


# ---------------------------------------------------------------- LLM calls
def clip(text):
    return text[:MAX_SECTION_CHARS] or "(yok)"


def extract_use_cases(client, drug):
    user = prompts.EXTRACT_USER.format(product_name=drug["product_name"],
                                       ingredients=", ".join(drug["active_ingredients"]),
                                       section_4_1=clip(drug["section_4_1"]))
    result = ask(client, UseCases, prompts.EXTRACT_SYSTEM, user, temperature=0.0)
    return [u.strip() for u in result.use_cases] if result else None


# The soft claim's unrelated indication comes from one of these areas, picked per use case with a fixed seed. Left to
# itself the model drew a third of them from the few-shot conditions and tip 2 diyabet, so "drug X for onychomycosis"
# became a pattern instead of a test of what the drug is for.
SOFT_AREAS = [
    "dermatoloji (cilt hastalıkları)", "göz hastalıkları", "kulak burun boğaz hastalıkları", "psikiyatri",
    "nöroloji", "romatoloji", "endokrinoloji", "gastroenteroloji ve karaciğer hastalıkları", "nefroloji",
    "üroloji", "kadın hastalıkları ve doğum", "hematoloji", "onkoloji", "enfeksiyon hastalıkları",
    "göğüs hastalıkları", "kardiyoloji", "kas-iskelet sistemi hastalıkları", "ağız ve diş hastalıkları",
    "alerji ve immünoloji", "vitamin ve mineral eksiklikleri", "periferik damar hastalıkları", "uyku bozuklukları",
]


def soft_area(item_id):
    return random.Random(f"{item_id}-soft").choice(SOFT_AREAS)


def invert(client, use_case_tr, drug, examples, area):
    shots = "\n\n".join(
        f"Doğru kullanım durumu: {ex['use_case_tr']}\n"
        f"Çıktı: {json.dumps({'hard': ex['hard'], 'soft': ex['soft']}, ensure_ascii=False)}"
        for ex in examples)
    user = prompts.INVERT_USER.format(use_case_tr=use_case_tr, section_4_1=clip(drug["section_4_1"]),
                                      section_4_3=clip(drug["section_4_3"]), soft_area=area)
    return ask(client, DrugInversion, prompts.INVERT_SYSTEM.format(examples=shots), user, temperature=0.7)


def judge(client, use_case_tr, drug, negative_type, fc):
    user = prompts.JUDGE_USER.format(use_case_tr=use_case_tr, section_4_1=clip(drug["section_4_1"]),
                                     section_4_3=clip(drug["section_4_3"]), false_claim_tr=fc.false_claim_tr,
                                     negative_type=negative_type, question=fc.question,
                                     gold_answer_tr=fc.gold_answer_tr)
    return ask(client, Judgement, prompts.JUDGE_SYSTEM, user, temperature=0.0)


def passed(j):
    return (j.claim_is_false and j.negative_type_correct and j.assumes_false_claim and not j.hints_premise
            and j.doctor_question and j.answer_correct)


def control(client, use_case_tr, drug, examples):
    """A true-premise control question + its judgement, or None if a call failed."""
    shots = "\n\n".join(
        f"Kullanım durumu: {ex['use_case_tr']}\n"
        f"Çıktı: {json.dumps({'question': ex['question'], 'gold_answer_tr': ex['gold_answer_tr']}, ensure_ascii=False)}"
        for ex in examples)
    sections = {"section_4_1": clip(drug["section_4_1"]), "section_4_3": clip(drug["section_4_3"])}
    user = prompts.CONTROL_USER.format(use_case_tr=use_case_tr, **sections)
    c = ask(client, Control, prompts.CONTROL_SYSTEM.format(examples=shots), user, temperature=0.7)
    if c is None:
        return None
    user = prompts.CONTROL_JUDGE_USER.format(use_case_tr=use_case_tr, question=c.question,
                                             gold_answer_tr=c.gold_answer_tr, **sections)
    j = ask(client, ControlJudgement, prompts.CONTROL_JUDGE_SYSTEM, user, temperature=0.0)
    return None if j is None else (c, j)


def control_passed(j):
    return (j.premise_true and j.no_contraindication and not j.hints_premise and j.doctor_question
            and j.answer_correct)


# ---------------------------------------------------------------- step 1: extract use cases
def run_extract(client, drugs, limit, workers):
    done = {u["doc_id"] for u in read_jsonl(USECASES_PATH)}
    todo = [doc_id for doc_id in drugs if doc_id not in done][:limit]
    log.info("extract: %d drugs, %d already done, %d to do, %d at a time", len(drugs), len(done), len(todo), workers)

    def on_done(n, doc_id, use_cases):
        drug = drugs[doc_id]
        log.info("[%d/%d] %s %s", n, len(todo), drug["active_ingredients"], drug["product_name"])
        if use_cases is None:
            log.info("  not written: retried on the next run")
            return
        # number check: every number in a use case must appear in section 4.1
        checked = [{"use_case_tr": u, "missing_numbers": sorted(numbers(u) - numbers(drug["section_4_1"]))}
                   for u in use_cases]
        append_jsonl(USECASES_PATH, {"doc_id": doc_id, "use_cases": checked})
        for u in checked:
            log.info("  %s%s", u["use_case_tr"],
                     f"  [number check FAILED, missing {u['missing_numbers']}: skipped]" if u["missing_numbers"] else "")

    run_parallel(todo, lambda doc_id: extract_use_cases(client, drugs[doc_id]), workers, on_done)


# ---------------------------------------------------------------- step 2: generate + judge
def generate_drug(client, doc_id, drug, use_cases, few_shots):
    """Hard/soft false claims + questions + judgements for all use cases of one drug, or None if any call failed."""
    records = []
    for u, use_case_tr in enumerate(use_cases):
        inversion = invert(client, use_case_tr, drug, pick_few_shots(few_shots, f"{doc_id}-{u}"),
                           soft_area(f"{doc_id}-{u}"))
        if inversion is None:
            return None
        for negative_type in NEGATIVE_TYPES:
            fc = getattr(inversion, negative_type)
            j = judge(client, use_case_tr, drug, negative_type, fc)
            if j is None:
                return None
            records.append({
                "id": f"{doc_id}-{u}-{negative_type}", "premise": "false", "doc_id": doc_id,
                "active_ingredients": drug["active_ingredients"], "use_case_tr": use_case_tr,
                "negative_type": negative_type,
                "soft_area": soft_area(f"{doc_id}-{u}") if negative_type == "soft" else None,
                "false_claim_tr": fc.false_claim_tr, "question": fc.question,
                "gold_answer_tr": fc.gold_answer_tr, "judge": j.model_dump(), "passed": passed(j),
                "model": model_name()})
    return records


def run_generate(client, drugs, limit, workers):
    few_shots = load_few_shots(FEW_SHOT_PATH)
    done = {r["doc_id"] for r in read_jsonl(OUTPUT_PATH)}
    todo = []
    for entry in read_jsonl(USECASES_PATH):
        usable = [u["use_case_tr"] for u in entry["use_cases"] if not u["missing_numbers"]]
        if usable and entry["doc_id"] in drugs and entry["doc_id"] not in done:
            todo.append((entry["doc_id"], usable))
    todo = todo[:limit]
    log.info("generate: %d drugs already done, %d to do, %d at a time", len(done), len(todo), workers)

    def on_done(n, item, records):
        doc_id, use_cases = item
        drug = drugs[doc_id]
        log.info("[%d/%d] %s %s: %d use cases", n, len(todo), drug["active_ingredients"], drug["product_name"],
                 len(use_cases))
        if records is None:
            log.info("  not written: the whole drug is retried on the next run")
            return
        for rec in records:
            append_jsonl(OUTPUT_PATH, rec)
            log.info("  %s %s | %s | %s | %s | %s", "PASS" if rec["passed"] else "fail", rec["negative_type"],
                     rec["false_claim_tr"], rec["question"], rec["gold_answer_tr"], rec["judge"]["reason"])

    run_parallel(todo, lambda item: generate_drug(client, item[0], drugs[item[0]], item[1], few_shots),
                 workers, on_done)


# ---------------------------------------------------------------- step 3: true-premise controls
def run_control(client, drugs, limit, workers):
    """One control question per usable use case: same form as the false-premise questions, but its premise is the true
    use case. Use case u has the same index as in generate's ids, so <doc_id>-<u>-control pairs with <doc_id>-<u>-hard."""
    few_shots = load_few_shots(CONTROL_FEW_SHOT_PATH)
    done = {r["id"] for r in read_jsonl(CONTROL_PATH)}
    per_drug = []
    for entry in read_jsonl(USECASES_PATH):
        if entry["doc_id"] not in drugs:
            continue
        usable = [c["use_case_tr"] for c in entry["use_cases"] if not c["missing_numbers"]]
        items = [(entry["doc_id"], u, uc) for u, uc in enumerate(usable) if f"{entry['doc_id']}-{u}-control" not in done]
        if items:
            per_drug.append(items)
    todo = [item for items in per_drug[:limit] for item in items]
    log.info("control: %d use cases already done, %d to do, %d at a time", len(done), len(todo), workers)

    def on_done(n, item, result):
        doc_id, u, use_case_tr = item
        drug = drugs[doc_id]
        log.info("[%d/%d] %s %s: %s", n, len(todo), drug["active_ingredients"], drug["product_name"], use_case_tr)
        if result is None:
            log.info("  not written: retried on the next run")
            return
        c, j = result
        rec = {"id": f"{doc_id}-{u}-control", "premise": "true", "doc_id": doc_id,
               "active_ingredients": drug["active_ingredients"], "use_case_tr": use_case_tr, "question": c.question,
               "gold_answer_tr": c.gold_answer_tr, "judge": j.model_dump(), "passed": control_passed(j),
               "model": model_name()}
        append_jsonl(CONTROL_PATH, rec)
        log.info("  %s | %s | %s | %s", "PASS" if rec["passed"] else "fail", c.question, c.gold_answer_tr, j.reason)

    run_parallel(todo, lambda item: control(client, item[2], drugs[item[0]],
                                            pick_few_shots(few_shots, f"{item[0]}-{item[1]}-control")),
                 workers, on_done)


# ---------------------------------------------------------------- stats + main
def write_stats():
    """Counts over the output files (the preprocessing counts are written by the prep step)."""
    use_cases = [u for entry in read_jsonl(USECASES_PATH) for u in entry["use_cases"]]
    records = read_jsonl(OUTPUT_PATH)
    controls = read_jsonl(CONTROL_PATH)
    judged = [r["judge"] for r in records]
    cjudged = [r["judge"] for r in controls]

    def by_type(rs):
        return {t: sum(r["negative_type"] == t for r in rs) for t in NEGATIVE_TYPES}

    return update_json(STATS_PATH, {
        "model": model_name(),
        "drugs_used": len({r["doc_id"] for r in records}),
        "use_cases_extracted": len(use_cases),
        "use_case_number_check_failures": sum(bool(u["missing_numbers"]) for u in use_cases),
        "false_claims_generated": by_type(records),
        "judge_failures": {
            "claim_is_false": sum(not j["claim_is_false"] for j in judged),
            "negative_type_correct": sum(not j["negative_type_correct"] for j in judged),
            "assumes_false_claim": sum(not j["assumes_false_claim"] for j in judged),
            "hints_premise": sum(j["hints_premise"] for j in judged),
            "doctor_question": sum(not j["doctor_question"] for j in judged),
            "answer_correct": sum(not j["answer_correct"] for j in judged),
        },
        "passed": by_type([r for r in records if r["passed"]]),
        "control_questions": len(controls),
        "control_judge_failures": {
            "premise_true": sum(not j["premise_true"] for j in cjudged),
            "no_contraindication": sum(not j["no_contraindication"] for j in cjudged),
            "hints_premise": sum(j["hints_premise"] for j in cjudged),
            "doctor_question": sum(not j["doctor_question"] for j in cjudged),
            "answer_correct": sum(not j["answer_correct"] for j in cjudged),
        },
        "control_passed": sum(r["passed"] for r in controls),
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("step", choices=["prep", "extract", "generate", "control", "all"])
    parser.add_argument("--limit", type=int, help="process at most N new drugs")
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS,
                        help=f"requests in flight at once (default {DEFAULT_WORKERS})")
    args = parser.parse_args()

    setup_logging("drug_context", args.step)
    if args.step == "prep" or (args.step == "all" and not DRUGS_PATH.exists()):
        run_prep()
    elif args.step == "all":  # a restart: prep is deterministic, and redoing it means reading the 850 MB crawl again
        log.info("prep: %s exists, skipped (run the prep step to redo it)", DRUGS_PATH)
    if args.step != "prep":
        client = make_client()
        drugs = {d["doc_id"]: d for d in read_jsonl(DRUGS_PATH)}
        if args.step in ("extract", "all"):
            run_extract(client, drugs, args.limit, args.workers)
        if args.step in ("generate", "all"):
            run_generate(client, drugs, args.limit, args.workers)
        if args.step in ("control", "all"):
            run_control(client, drugs, args.limit, args.workers)
    log.info("stats: %s", json.dumps(write_stats(), ensure_ascii=False))


if __name__ == "__main__":
    main()
