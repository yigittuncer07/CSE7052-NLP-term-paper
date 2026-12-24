# sahte_oncul progress reports

Appended by `report.py --watch` at start and every 30 minutes, oldest first.

## 2026-12-03 09:59

```
sahte_oncul progress   2026-12-03 09:59:37

wrong_rec.py  (RUNNING, current step: translate)
  translate [##############################]  2748/2750   99.9%  ~33s left           17s/item  4 failed number check
  generate  [############..................]  1091/2746   39.7%  ~5d 20h left       306s/item  total projected
  output    3114 questions, 2991 passed the judge (96%)
  overall   ~5d 20h left, around Wed 09 Dec 06:40

drug_context.py  (RUNNING, current step: extract)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-11-27 23:17)
  extract   [###################...........]  1669/2647   63.1%  ~1d 23h left       175s/item  3653 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 10:29

```
sahte_oncul progress   2026-12-03 10:29:43

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [6/1655 of this run] 9567fea7e940 I: Ameliyat sonrası organ disfonksiyonu riskini azaltmak   (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############..................]  1096/2746   39.9%  ~5d 19h left       303s/item
  output    3129 questions, 3004 passed the judge (96%)
  overall   ~5d 19h left, around Wed 09 Dec 05:35

drug_context.py  (RUNNING, current step: extract)
  now on    extract [7/978 of this run] ['dekstroz anhidrat', 'osmolarite'] TURKFLEKS %10 DEKSTROZ IV infüzyon  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1675/2647   63.3%  ~1d 16h left       149s/item  3670 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 10:59

```
sahte_oncul progress   2026-12-03 10:59:48

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [8/1655 of this run] 3c4c9e1f3ad9 I: LHD'si olan ve şüpheli PH'si, ağır prekapiller kompone  (started 19m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############..................]  1098/2746   40.0%  ~6d 0h left        316s/item
  output    3134 questions, 3009 passed the judge (96%)
  overall   ~6d 0h left, around Wed 09 Dec 11:35

drug_context.py  (RUNNING, current step: extract)
  now on    extract [12/978 of this run] ['benzidamin', 'klorheksidin'] SEPTONAT Oral Sprey  (started 11m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1679/2647   63.4%  ~1d 21h left       168s/item  3682 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      1 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 11:29

```
sahte_oncul progress   2026-12-03 11:29:54

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [14/1655 of this run] 00a9cdcfc28e I: Başarılı reperfüzyon tedavisi ve komplikasyonsuz klini  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############..................]  1104/2746   40.2%  ~6d 8h left        334s/item
  output    3151 questions, 3025 passed the judge (96%)
  overall   ~6d 8h left, around Wed 09 Dec 19:54

drug_context.py  (RUNNING, current step: extract)
  now on    extract [18/978 of this run] ['rivaroksaban'] VORELBAN 15 mg film kaplı tablet  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1684/2647   63.6%  ~2d 6h left        204s/item  3695 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 11:59

```
sahte_oncul progress   2026-12-03 11:59:59

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [24/1655 of this run] 890e291bc4a3 I: Non-IRA'nın PCI'si anjiyografik ciddiyete dayalı olara  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############..................]  1114/2746   40.6%  ~5d 22h left       315s/item
  output    3181 questions, 3055 passed the judge (96%)
  overall   ~5d 22h left, around Wed 09 Dec 10:56

drug_context.py  (RUNNING, current step: extract)
  now on    extract [22/978 of this run] ['rifampin'] RAFAMİN 600 mg I.V. enjeksiyonluk liyofilize toz içeren f  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1688/2647   63.8%  ~2d 9h left        217s/item  3707 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 12:30

```
sahte_oncul progress   2026-12-03 12:30:05

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [31/1655 of this run] cd798e1a1cdf I: ACS ve hemodinamik instabilitesi olan hastalarda, farm  (started 32s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############..................]  1121/2746   40.8%  ~5d 18h left       306s/item
  output    3202 questions, 3076 passed the judge (96%)
  overall   ~5d 18h left, around Wed 09 Dec 06:31

drug_context.py  (RUNNING, current step: extract)
  now on    extract [26/978 of this run] ['karbosistein'] MUCOSİS 50 mg/mL şurup  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1691/2647   63.9%  ~2d 17h left       248s/item  3715 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 13:00

```
sahte_oncul progress   2026-12-03 13:00:10

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [32/1655 of this run] 03856c872cce I: Son dönemde ortaya çıkmış AF'si olan instabil hastalar  (started 16m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############..................]  1122/2746   40.9%  ~5d 23h left       319s/item
  output    3205 questions, 3079 passed the judge (96%)
  overall   ~5d 23h left, around Wed 09 Dec 12:59

drug_context.py  (RUNNING, current step: extract)
  now on    extract [29/978 of this run] ['alüminyum hidrokside', 'virüsü'] HAVRIX PEDİYATRİK 720 EU/0,5 ml IM   (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1693/2647   64.0%  ~3d 2h left        280s/item  3719 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 13:30

```
sahte_oncul progress   2026-12-03 13:30:16

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [38/1655 of this run] 6b220c03f1b7 I: Atropin'e yanıt alınamayan durumlarda geçici kalp pili  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############..................]  1128/2746   41.1%  ~6d 2h left        326s/item
  output    3221 questions, 3095 passed the judge (96%)
  overall   ~6d 2h left, around Wed 09 Dec 15:49

drug_context.py  (RUNNING, current step: extract)
  now on    extract [32/978 of this run] ['linagliptin', 'metformin'] LİNAZEP PLUS 2,5 mg/1000 mg film kaplı ta  (started 15s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1695/2647   64.0%  ~3d 11h left       315s/item  3725 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      5 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 14:00

```
sahte_oncul progress   2026-12-03 14:00:21

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [45/1655 of this run] f7553c167900 I: Uzun süreli glikoz düşürücü tedavinin seçiminin, kalp   (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############..................]  1135/2746   41.3%  ~5d 22h left       319s/item
  output    3240 questions, 3113 passed the judge (96%)
  overall   ~5d 22h left, around Wed 09 Dec 12:52

drug_context.py  (RUNNING, current step: extract)
  now on    extract [41/978 of this run] ['estradiol', 'siproteron'] CLIMEN® 2mg+2mg/1mg kaplı tablet  (started 42s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1704/2647   64.4%  ~3d 12h left       324s/item  3748 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      5 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 14:30

```
sahte_oncul progress   2026-12-03 14:30:27

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [51/1655 of this run] e44320035157 I: Kanser hastalarında, yüksek riskli ACS ile başvuran ve  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############..................]  1141/2746   41.6%  ~5d 22h left       320s/item
  output    3258 questions, 3131 passed the judge (96%)
  overall   ~5d 22h left, around Wed 09 Dec 12:57

drug_context.py  (RUNNING, current step: extract)
  now on    extract [44/978 of this run] ['iopromid'] ULTRAVIST® 370 mg/mL enjeksiyon/infüzyon için çözelti  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1706/2647   64.5%  ~3d 20h left       354s/item  3753 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      6 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 15:00

```
sahte_oncul progress   2026-12-03 15:00:33

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [58/1655 of this run] 2e0be901d65c I: Tütün sigarası içiminin tamamen bırakılması önerilir.  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1148/2746   41.8%  ~5d 17h left       310s/item
  output    3277 questions, 3149 passed the judge (96%)
  overall   ~5d 17h left, around Wed 09 Dec 08:39

drug_context.py  (RUNNING, current step: extract)
  now on    extract [47/978 of this run] ['parasetamol', 'psödoefedrin'] PARASİNUS 500 mg/30 mg tablet  (started 14m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1709/2647   64.6%  ~4d 1h left        374s/item  3761 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      6 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 15:30

```
sahte_oncul progress   2026-12-03 15:30:38

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [65/1655 of this run] 35e217f45b3f I: 4–6 hafta sonra maksimal tolere edilebilir statin teda  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1155/2746   42.1%  ~5d 5h left        284s/item
  output    3298 questions, 3170 passed the judge (96%)
  overall   ~5d 5h left, around Tue 08 Dec 21:07

drug_context.py  (RUNNING, current step: extract)
  now on    extract [49/978 of this run] ['kalsiyum folinat pentahidrat'] KOMFER FOL 40 mg/185 mcg oral çözelti  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1709/2647   64.6%  ~4d 5h left        390s/item  3761 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      8 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 16:00

```
sahte_oncul progress   2026-12-03 16:00:44

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [86/1655 of this run] ce920541a8c6 III: ACS şüphesi olan hastalarda rutin, erken koroner bil  (started 9s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1157/2746   42.1%  ~3d 15h left       198s/item
  output    3304 questions, 3175 passed the judge (96%)
  overall   ~3d 15h left, around Mon 07 Dec 07:21
  note      19 calls failed for good in the latest run (wrong_rec_20261203_095934_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [69/978 of this run] ['gadoksetat'] PRIMOVIST® 0.25 mmol/mL enjeksiyon için çözelti içeren   (started 9s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1709/2647   64.6%  ~3d 11h left       320s/item  3761 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      28 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-03 16:30

```
sahte_oncul progress   2026-12-03 16:30:49

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [115/1655 of this run] 993657b00207 I: Fibrin-spesifik bir ajan (yani tenekteplaz, alteplaz v  (started 15s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1157/2746   42.1%  ~1d 9h left         76s/item
  output    3304 questions, 3175 passed the judge (96%)
  overall   ~1d 9h left, around Sat 05 Dec 02:02
  note      48 calls failed for good in the latest run (wrong_rec_20261203_095934_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [98/978 of this run] ['amlodipin', 'rosuvastatin'] ROSUCOR PLUS 5/10 mg film kaplı tablet  (started 15s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1709/2647   64.6%  ~1d 2h left        102s/item  3761 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      57 calls failed for good in the latest run (drug_context_20261203_095934_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-06 20:32

```
sahte_oncul progress   2026-12-06 20:32:10

wrong_rec.py  (RUNNING, current step: generate)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1157/2746   42.1%  ~1d 3h left         62s/item
  output    3304 questions, 3175 passed the judge (96%)
  overall   ~1d 3h left, around Mon 07 Dec 23:54

drug_context.py  (RUNNING, current step: extract)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-03 10:00)
  extract   [###################...........]  1709/2647   64.6%  ~16h 09m left       62s/item  3761 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-06 21:02

```
sahte_oncul progress   2026-12-06 21:02:30

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [8/1589 of this run] a0b2dc9d7d5d I: ACS hastalarının, durumları izin verdiği ölçüde, karar  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1164/2746   42.4%  ~1d 13h left        85s/item
  output    3325 questions, 3196 passed the judge (96%)
  overall   ~1d 13h left, around Tue 08 Dec 10:28

drug_context.py  (RUNNING, current step: extract)
  now on    extract [2/938 of this run] ['benzidamin', 'klorheksidin'] SEPTONAT Oral Sprey  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 20:33)
  extract   [###################...........]  1709/2647   64.6%  ~21h 47m left       84s/item  3761 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      1 calls failed for good in the latest run (drug_context_20261206_203208_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-06 21:32

```
sahte_oncul progress   2026-12-06 21:32:36

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [14/1589 of this run] 37893b81b6fc I: İnferior STEMI vakalarında veya tam damar oklüzyonu şü  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1170/2746   42.6%  ~2d 2h left        115s/item
  output    3343 questions, 3214 passed the judge (96%)
  overall   ~2d 2h left, around Tue 08 Dec 23:41

drug_context.py  (RUNNING, current step: extract)
  now on    extract [4/938 of this run] ['karbosistein'] MUCOSİS 50 mg/mL şurup  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 20:33)
  extract   [###################...........]  1710/2647   64.6%  ~1d 6h left        117s/item  3764 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_203208_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-06 22:02

```
sahte_oncul progress   2026-12-06 22:02:41

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [18/1589 of this run] d8bf7baa75c0 I: 0 h/1 h algoritmasının ilk iki hs-cTn ölçümü belirsizs  (started 12m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1174/2746   42.8%  ~2d 10h left       135s/item
  output    3355 questions, 3226 passed the judge (96%)
  overall   ~2d 10h left, around Wed 09 Dec 08:52

drug_context.py  (RUNNING, current step: extract)
  now on    extract [6/938 of this run] ['formoterol'] TUDOR-COMBİ 12 mcg-200 mcg inhalasyon için toz içeren k  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 20:33)
  extract   [###################...........]  1711/2647   64.6%  ~1d 16h left       155s/item  3767 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_203208_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-06 22:32

```
sahte_oncul progress   2026-12-06 22:32:47

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [26/1589 of this run] 04bd5251d18e I: Ambulans ekiplerinin, akut koroner oklüzyonu düşündüre  (started 39s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1182/2746   43.0%  ~3d 3h left        175s/item
  output    3378 questions, 3247 passed the judge (96%)
  overall   ~3d 3h left, around Thu 10 Dec 02:26

drug_context.py  (RUNNING, current step: extract)
  now on    extract [7/938 of this run] ['parasetamol', 'psödoefedrin'] PARASİNUS 500 mg/30 mg tablet  (started 17m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 20:33)
  extract   [###################...........]  1711/2647   64.6%  ~1d 22h left       177s/item  3767 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_203208_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-06 23:02

```
sahte_oncul progress   2026-12-06 23:02:53

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [30/1589 of this run] a3ba397d50e4 I: Tanıdan PCI'ye beklenen süre <120 min ise, fibrinolize  (started 10m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1186/2746   43.2%  ~3d 11h left       194s/item
  output    3390 questions, 3259 passed the judge (96%)
  overall   ~3d 11h left, around Thu 10 Dec 10:58

drug_context.py  (RUNNING, current step: extract)
  now on    extract [9/938 of this run] ['kalsiyum folinat pentahidrat'] KOMFER FOL 40 mg/185 mcg oral çözelti  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 20:33)
  extract   [###################...........]  1712/2647   64.7%  ~2d 9h left        220s/item  3770 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      5 calls failed for good in the latest run (drug_context_20261206_203208_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-06 23:27

```
sahte_oncul progress   2026-12-06 23:27:12

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1/1558 of this run] a3ba397d50e4 I: Tanıdan PCI'ye beklenen süre <120 min ise, fibrinolize  (started 6s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1188/2746   43.3%  ~4d 4h left        232s/item
  output    3396 questions, 3265 passed the judge (96%)
  overall   ~4d 4h left, around Fri 11 Dec 03:40

drug_context.py  (RUNNING, current step: extract)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 20:33)
  extract   [###################...........]  1712/2647   64.7%  ~2d 14h left       242s/item  3770 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-06 23:27

```
sahte_oncul progress   2026-12-06 23:27:36

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1/1558 of this run] a3ba397d50e4 I: Tanıdan PCI'ye beklenen süre <120 min ise, fibrinolize  (started 2s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1188/2746   43.3%  ~4d 4h left        232s/item
  output    3396 questions, 3265 passed the judge (96%)
  overall   ~4d 4h left, around Fri 11 Dec 03:40

drug_context.py  (RUNNING, current step: extract)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 20:33)
  extract   [###################...........]  1712/2647   64.7%  ~2d 14h left       242s/item  3770 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-06 23:57

```
sahte_oncul progress   2026-12-06 23:57:44

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [7/1558 of this run] 85c800b7d38b III: Koroner anatomisi bilinmeyen ve erken invaziv yöneti  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1194/2746   43.5%  ~4d 15h left       259s/item
  output    3414 questions, 3282 passed the judge (96%)
  overall   ~4d 15h left, around Fri 11 Dec 15:28

drug_context.py  (RUNNING, current step: extract)
  now on    extract [6/935 of this run] ['kalsiyum folinat pentahidrat'] KOMFER FOL 40 mg/185 mcg oral çözelti  (started 15s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [###################...........]  1717/2647   64.9%  ~2d 21h left       270s/item  3785 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 00:27

```
sahte_oncul progress   2026-12-07 00:27:49

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [13/1558 of this run] 222d4a1ee753 I: PCI sırasında, hasta NOAC kullanıyorsa veya VKA ile te  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1200/2746   43.7%  ~5d 2h left        285s/item
  output    3430 questions, 3297 passed the judge (96%)
  overall   ~5d 2h left, around Sat 12 Dec 02:53

drug_context.py  (RUNNING, current step: extract)
  now on    extract [12/935 of this run] ['linkomisin'] LİNKOMİSİN® MENARİNİ 600 mg/2 mL enjeksiyonluk çözelti  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1723/2647   65.1%  ~3d 4h left        298s/item  3802 use cases, 43 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 00:57

```
sahte_oncul progress   2026-12-07 00:57:55

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [21/1558 of this run] 94f99cfc2e35 I: Enoksaparin i.v. ardından subkutan yolla, tercih edile  (started 6s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1208/2746   44.0%  ~5d 11h left       309s/item
  output    3454 questions, 3321 passed the judge (96%)
  overall   ~5d 11h left, around Sat 12 Dec 12:54

drug_context.py  (RUNNING, current step: extract)
  now on    extract [19/935 of this run] ['esomeprazol'] NEXİUM 20 mg enterik kaplı pellet tablet  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1730/2647   65.4%  ~3d 10h left       323s/item  3822 use cases, 43 failed number check
  generate  [..............................]     4/2623    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 01:28

```
sahte_oncul progress   2026-12-07 01:28:01

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [26/1558 of this run] 31ca84fcf2d2 I: Resüsite edilmiş kardiyak arrest sonrası ACS şüphesi o  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1213/2746   44.2%  ~5d 15h left       318s/item
  output    3469 questions, 3332 passed the judge (96%)
  overall   ~5d 15h left, around Sat 12 Dec 17:03

drug_context.py  (RUNNING, current step: extract)
  now on    extract [25/935 of this run] ['fenilefrin'] MYDRAPHEL %2.5 göz damlası, çözelti  (started 40s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1736/2647   65.6%  ~3d 17h left       355s/item  3840 use cases, 43 failed number check
  generate  [..............................]     4/2623    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 01:58

```
sahte_oncul progress   2026-12-07 01:58:07

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [32/1558 of this run] 29ca6cc623c6 I: Yüksek riskli hastaların bakımına katılan tüm hastanel  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1219/2746   44.4%  ~5d 13h left       315s/item
  output    3486 questions, 3347 passed the judge (96%)
  overall   ~5d 13h left, around Sat 12 Dec 15:45

drug_context.py  (RUNNING, current step: extract)
  now on    extract [31/935 of this run] ['iyobenguan'] MIBG-131I-MOLTEK 370-740 MBq I.V. enjeksiyonluk çözelti  (started 36s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1742/2647   65.8%  ~4d 0h left        384s/item  3857 use cases, 43 failed number check
  generate  [..............................]     4/2623    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 02:28

```
sahte_oncul progress   2026-12-07 02:28:13

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [40/1558 of this run] adaedcdc5245 I: Miyokardiyal revaskülarizasyon yönetimi ilkelerine gör  (started 28s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1227/2746   44.7%  ~5d 5h left        297s/item
  output    3510 questions, 3371 passed the judge (96%)
  overall   ~5d 5h left, around Sat 12 Dec 07:57

drug_context.py  (RUNNING, current step: extract)
  now on    extract [36/935 of this run] ['doksazosin'] CARDURA® XL 4 mg kontrollü salım tablet  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1747/2647   66.0%  ~4d 6h left        410s/item  3872 use cases, 43 failed number check
  generate  [..............................]     4/2623    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 02:58

```
sahte_oncul progress   2026-12-07 02:58:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [46/1558 of this run] 90ddbe84c0a0 I: MINOCA için başlangıç çalışma tanısı konulan tüm hasta  (started 32s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############.................]  1233/2746   44.9%  ~5d 7h left        303s/item
  output    3528 questions, 3389 passed the judge (96%)
  overall   ~5d 7h left, around Sat 12 Dec 10:29

drug_context.py  (RUNNING, current step: extract)
  now on    extract [42/935 of this run] ['ofloksasin'] MENEFLOKS® 200 mg/100 ml IV infüzyonluk çözelti  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1753/2647   66.2%  ~4d 13h left       441s/item  3890 use cases, 45 failed number check
  generate  [..............................]     4/2623    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 03:28

```
sahte_oncul progress   2026-12-07 03:28:24

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [51/1558 of this run] a33fcba4bcce I: Implantable kardiyoverter defibrilatör kullanımı, semp  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1238/2746   45.1%  ~4d 22h left       284s/item
  output    3543 questions, 3403 passed the judge (96%)
  overall   ~4d 22h left, around Sat 12 Dec 02:18

drug_context.py  (RUNNING, current step: extract)
  now on    extract [50/935 of this run] ['kloramfenikol levojir'] GEMYSETİN 0,250g Kapsül  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1761/2647   66.5%  ~3d 3h left        309s/item  3913 use cases, 47 failed number check
  generate  [..............................]     4/2623    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 03:58

```
sahte_oncul progress   2026-12-07 03:58:30

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [59/1558 of this run] 2d17d2cf4a10 I: Normal böbrek fonksiyonuna sahip hastalarda olduğu gib  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1246/2746   45.4%  ~4d 20h left       279s/item
  output    3566 questions, 3426 passed the judge (96%)
  overall   ~4d 20h left, around Sat 12 Dec 00:20

drug_context.py  (RUNNING, current step: extract)
  now on    extract [55/935 of this run] ['amlodipin', 'rosuvastatin'] ROSUCOR PLUS 5/10 mg film kaplı tablet  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1766/2647   66.7%  ~3d 0h left        295s/item  3927 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 04:28

```
sahte_oncul progress   2026-12-07 04:28:36

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [65/1558 of this run] 890da6aced1f I: Anjiyotensin dönüştürücü enzim inhibitörleri, HF sempt  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1252/2746   45.6%  ~4d 16h left       272s/item
  output    3584 questions, 3444 passed the judge (96%)
  overall   ~4d 16h left, around Fri 11 Dec 21:26

drug_context.py  (RUNNING, current step: extract)
  now on    extract [59/935 of this run] ['accusol', 'arasındadır', 'bikarbonat', 'glukoz', 'glukoz anhidroz',   (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1770/2647   66.9%  ~3d 0h left        296s/item  3937 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 04:58

```
sahte_oncul progress   2026-12-07 04:58:42

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [73/1558 of this run] 2b221d4ca83b I: Kardiyomiyopatisi olan tüm adolesanlarda, pediatrik se  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1260/2746   45.9%  ~4d 18h left       278s/item
  output    3608 questions, 3467 passed the judge (96%)
  overall   ~4d 18h left, around Fri 11 Dec 23:55

drug_context.py  (RUNNING, current step: extract)
  now on    extract [64/935 of this run] ['daha azdır', 'ıga içeriği', 'ıgg'] FLEBOGAMMA % 5 DIF 10 g/200 mL IV  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1775/2647   67.1%  ~3d 2h left        308s/item  3951 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 05:28

```
sahte_oncul progress   2026-12-07 05:28:48

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [80/1558 of this run] 401281b04539 I: Uygun şekilde eğitim almış bir sağlık profesyoneli tar  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1267/2746   46.1%  ~4d 12h left       265s/item
  output    3628 questions, 3487 passed the judge (96%)
  overall   ~4d 12h left, around Fri 11 Dec 18:23

drug_context.py  (RUNNING, current step: extract)
  now on    extract [71/935 of this run] ['torasemid'] TORVENTA 200 mg tablet  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1782/2647   67.3%  ~3d 2h left        311s/item  3971 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 05:58

```
sahte_oncul progress   2026-12-07 05:58:54

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [86/1558 of this run] aa85a2934718 I: Ailede kardiyomiyopati olan bir bireyde güvenilir bir   (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1273/2746   46.4%  ~4d 12h left       266s/item
  output    3644 questions, 3503 passed the judge (96%)
  overall   ~4d 12h left, around Fri 11 Dec 18:50

drug_context.py  (RUNNING, current step: extract)
  now on    extract [78/935 of this run] ['difenhidramin hcı'] ALLENİK 20 mg / 2 ml enjeksiyonluk çözelti  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1789/2647   67.6%  ~3d 0h left        306s/item  3990 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 06:29

```
sahte_oncul progress   2026-12-07 06:29:00

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [92/1558 of this run] 1e3e67cb7960 I: Atriyal fibrilasyon kateter ablasyonu, taşikardiye bağ  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1278/2746   46.5%  ~4d 16h left       276s/item
  output    3658 questions, 3516 passed the judge (96%)
  overall   ~4d 16h left, around Fri 11 Dec 23:06
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [85/935 of this run] ['genistein', 'kalsiyum karbonat'] CALCİDAY® G 1000 mg/880 IU/50 mg ef  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1796/2647   67.9%  ~2d 21h left       294s/item  4011 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 06:59

```
sahte_oncul progress   2026-12-07 06:59:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [99/1558 of this run] 44d2713f56af I: NDLVC ve RCM'de, VT veya VF nedeniyle kardiyak arresti  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1285/2746   46.8%  ~4d 14h left       272s/item
  output    3679 questions, 3537 passed the judge (96%)
  overall   ~4d 14h left, around Fri 11 Dec 21:13
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [91/935 of this run] ['exenate', 'metilprednisolon aseponat'] EXENATE %0,1 krem  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1802/2647   68.1%  ~2d 20h left       293s/item  4029 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 07:29

```
sahte_oncul progress   2026-12-07 07:29:12

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [104/1558 of this run] ffd4c40a2fed I: Kardiyomiyopati hastalarında belirtilerde anlamlı veya  (started 41s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1290/2746   47.0%  ~4d 14h left       274s/item
  output    3694 questions, 3552 passed the judge (96%)
  overall   ~4d 14h left, around Fri 11 Dec 22:27
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [95/935 of this run] ['immünoglobulin', 'tremelimumab'] IMJUDO 25 mg/1.25 ml infüzyonluk çö  (started 11m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [####################..........]  1806/2647   68.2%  ~2d 21h left       299s/item  4041 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 07:59

```
sahte_oncul progress   2026-12-07 07:59:18

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [110/1558 of this run] 03abac8306e3 I: HCM olan tüm hastalarda, ilk değerlendirmede, LVOTO'yu  (started 25s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1296/2746   47.2%  ~4d 19h left       286s/item
  output    3712 questions, 3570 passed the judge (96%)
  overall   ~4d 19h left, around Sat 12 Dec 03:09
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [100/935 of this run] ['abatasept'] ORENCIA® 250 mg konsantre perfüzyonluk çözelti için toz   (started 29s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#####################.........]  1810/2647   68.4%  ~3d 3h left        327s/item  4053 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      1 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 08:29

```
sahte_oncul progress   2026-12-07 08:29:24

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [117/1558 of this run] 25b9a2b97d51 I: SRT endikasyonu olan çocuklarda ve SRT endikasyonu ile  (started 45s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1303/2746   47.5%  ~4d 17h left       283s/item
  output    3733 questions, 3590 passed the judge (96%)
  overall   ~4d 17h left, around Sat 12 Dec 01:44
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [119/935 of this run] ['ramelteon'] ROZEREST 8 mg film kaplı tablet  (started 18s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#####################.........]  1829/2647   69.1%  ~2d 4h left        230s/item  4090 use cases, 50 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      1 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 08:59

```
sahte_oncul progress   2026-12-07 08:59:30

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [122/1558 of this run] 85802ae0288c I: DCM hastalarında, kardiyak arresti atlatmış veya hemod  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1308/2746   47.6%  ~4d 19h left       289s/item
  output    3748 questions, 3605 passed the judge (96%)
  overall   ~4d 19h left, around Sat 12 Dec 04:24
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [137/935 of this run] ['dietilamin salisilat', 'essin'] PREPAGEL® %1 + %5 jel  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#####################.........]  1847/2647   69.8%  ~1d 14h left       172s/item  4129 use cases, 53 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      1 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 09:29

```
sahte_oncul progress   2026-12-07 09:29:36

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [130/1558 of this run] 1efe59c2c068 I: RCM olan tüm çocuklarda, pulmoner arter basınçları ve   (started 38s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1316/2746   47.9%  ~4d 18h left       289s/item
  output    3770 questions, 3625 passed the judge (96%)
  overall   ~4d 18h left, around Sat 12 Dec 04:27
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [150/935 of this run] ['asetat', 'kalsiyum', 'klorür', 'magnezyum', 'magnezyum hekzahidrat',  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#####################.........]  1860/2647   70.3%  ~23h 02m left      105s/item  4163 use cases, 53 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      1 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 09:59

```
sahte_oncul progress   2026-12-07 09:59:42

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [136/1558 of this run] 9c64bdf86888 I: Kardiyomiyopatisi olan kadınların çoğunda, sezaryen iç  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############................]  1322/2746   48.1%  ~4d 19h left       293s/item
  output    3788 questions, 3642 passed the judge (96%)
  overall   ~4d 19h left, around Sat 12 Dec 05:52
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [156/935 of this run] ['kafur', 'mentol', 'okaliptüs yağı', 'vıcks vaporub'] VICKS VAPORUB b  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#####################.........]  1865/2647   70.5%  ~1d 3h left        126s/item  4169 use cases, 53 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 10:29

```
sahte_oncul progress   2026-12-07 10:29:48

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [143/1558 of this run] ca2943987d35 I: Kardiyomiyopati hastalarının yönetiminde, risk faktörl  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1329/2746   48.4%  ~4d 14h left       280s/item
  output    3809 questions, 3663 passed the judge (96%)
  overall   ~4d 14h left, around Sat 12 Dec 00:41
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [172/935 of this run] ['upadasitinib'] RINVOQ 15 mg uzatılmış salımlı tablet  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#####################.........]  1881/2647   71.1%  ~1d 5h left        138s/item  4206 use cases, 53 failed number check
  generate  [..............................]     4/2622    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 10:59

```
sahte_oncul progress   2026-12-07 10:59:54

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [149/1558 of this run] 5073c067286c I: DPD/PYP/HMDP kemik izleyici sintigrafisi, şüpheli ATTR  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1335/2746   48.6%  ~4d 15h left       285s/item
  output    3826 questions, 3679 passed the judge (96%)
  overall   ~4d 15h left, around Sat 12 Dec 02:41
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [187/935 of this run] ['fusidik asid'] Stafine %1 Viskoz Göz Damlası, Çözelti  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#####################.........]  1896/2647   71.6%  ~1d 5h left        143s/item  4238 use cases, 56 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 11:30

```
sahte_oncul progress   2026-12-07 11:30:00

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [155/1558 of this run] a38a8f265b96 I: Ortotopik kardiyak transplantasyon, ileri evre kalp ye  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1341/2746   48.8%  ~4d 14h left       283s/item
  output    3844 questions, 3695 passed the judge (96%)
  overall   ~4d 14h left, around Sat 12 Dec 01:56
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [207/935 of this run] ['eprosartan', 'hidroklorotiyazid'] TEVETEN PLUS® 600/12,5 mg film kap  (started 24s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [######################........]  1916/2647   72.4%  ~21h 34m left      106s/item  4283 use cases, 56 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 12:00

```
sahte_oncul progress   2026-12-07 12:00:07

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [162/1558 of this run] a84da03da9d0 I: ICD implantasyonunun, kanıta dayalı, kişinin bireysel   (started 46s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1348/2746   49.1%  ~4d 10h left       274s/item
  output    3865 questions, 3715 passed the judge (96%)
  overall   ~4d 10h left, around Fri 11 Dec 22:23
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [217/935 of this run] ['fusidik asit', 'hidrokortizon'] STAFİNE H %2 + %1 krem  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [######################........]  1926/2647   72.8%  ~23h 24m left      117s/item  4303 use cases, 56 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 12:30

```
sahte_oncul progress   2026-12-07 12:30:13

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [166/1558 of this run] 91b8833696df I: NDLVC ve RCM'de, VT veya VF nedeniyle kardiyak arresti  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1352/2746   49.2%  ~4d 15h left       289s/item
  output    3876 questions, 3726 passed the judge (96%)
  overall   ~4d 15h left, around Sat 12 Dec 04:23
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [228/935 of this run] ['gadodiamid'] GADODİEM 287 mg /ml IV enjeksiyon için çözelti içeren f  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [######################........]  1937/2647   73.2%  ~1d 1h left        128s/item  4327 use cases, 56 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 13:00

```
sahte_oncul progress   2026-12-07 13:00:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [172/1558 of this run] fa620ab9afaf I: Probandda P/LP varyantı tanımlanmadığında veya genetik  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1358/2746   49.5%  ~4d 15h left       290s/item
  output    3893 questions, 3743 passed the judge (96%)
  overall   ~4d 15h left, around Sat 12 Dec 04:40
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [245/935 of this run] ['insülin aspart'] NovoMix 30 Penfill 100 U/mL enjeksiyonluk süspans  (started 19s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [######################........]  1954/2647   73.8%  ~1d 1h left        132s/item  4361 use cases, 56 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 13:30

```
sahte_oncul progress   2026-12-07 13:30:25

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [178/1558 of this run] d939a82b6880 I: Verapamil veya diltiazem, maksimum tolere edilen doza   (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1364/2746   49.7%  ~4d 16h left       294s/item
  output    3911 questions, 3760 passed the judge (96%)
  overall   ~4d 16h left, around Sat 12 Dec 06:30
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [258/935 of this run] ['d-antijen', 'tip'] BOOSTRIX POLIO 0,5 ml IM enjeksiyon için süspansi  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [######################........]  1967/2647   74.3%  ~1d 2h left        142s/item  4385 use cases, 59 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 14:00

```
sahte_oncul progress   2026-12-07 14:00:31

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [186/1558 of this run] 90890ab5614d I: Kardiyomiyopatisi olup şüpheli veya bilinen HF'si olan  (started 59s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1372/2746   50.0%  ~4d 15h left       291s/item
  output    3935 questions, 3784 passed the judge (96%)
  overall   ~4d 15h left, around Sat 12 Dec 05:07
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [271/935 of this run] ['flurbiprofen', 'klorheksidin'] FLUREND® PLUS % 0,25 + % 0,12 sprey,   (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [######################........]  1980/2647   74.8%  ~23h 43m left      128s/item  4415 use cases, 59 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 14:30

```
sahte_oncul progress   2026-12-07 14:30:37

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [191/1558 of this run] fa784fda4f68 I: Gebelik öncesinde ilaçların güvenliği açısından dikkat  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1377/2746   50.1%  ~4d 16h left       296s/item
  output    3950 questions, 3799 passed the judge (96%)
  overall   ~4d 16h left, around Sat 12 Dec 07:11
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [286/935 of this run] ['metronidazol benzoat'] NİDAZOL® 200 mg/5 ml oral süspansiyon  (started 9s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#######################.......]  1995/2647   75.4%  ~23h 04m left      127s/item  4450 use cases, 59 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 15:00

```
sahte_oncul progress   2026-12-07 15:00:43

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [199/1558 of this run] 0a702f2ff0a3 I: Kardiyovasküler riski azaltmak için yüksek doymamış ya  (started 32s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1385/2746   50.4%  ~4d 15h left       294s/item
  output    3972 questions, 3821 passed the judge (96%)
  overall   ~4d 15h left, around Sat 12 Dec 06:09
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [298/935 of this run] ['oksimetazolin hcı', 'rhinfant'] RHİNFANT %0.05 Burun Spreyi, Çözelti  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#######################.......]  2007/2647   75.8%  ~22h 35m left      127s/item  4477 use cases, 59 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      2 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 15:30

```
sahte_oncul progress   2026-12-07 15:30:49

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [205/1558 of this run] 14180deda788 I: Mikrovasküler komplikasyonları azaltmak için sıkı glik  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1391/2746   50.7%  ~4d 12h left       289s/item
  output    3990 questions, 3839 passed the judge (96%)
  overall   ~4d 12h left, around Sat 12 Dec 04:10
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [307/935 of this run] ['asetat', 'proteine'] PF TRAUMATİCAMİNE %6,9 amino asit I.V. infüzyon  (started 54s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#######################.......]  2015/2647   76.1%  ~1d 1h left        146s/item  4490 use cases, 59 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 16:00

```
sahte_oncul progress   2026-12-07 16:00:55

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [212/1558 of this run] 2dd5203769f5 I: Diyabetli kişilerde ofis tansiyonu ≥140/90 mmHg olduğu  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1398/2746   50.9%  ~4d 11h left       288s/item
  output    4011 questions, 3860 passed the judge (96%)
  overall   ~4d 11h left, around Sat 12 Dec 03:58
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [318/935 of this run] ['glukoz', 'magnezyum', 'orta zincirli trigliseridler', 'potasyum', 's  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#######################.......]  2026/2647   76.5%  ~1d 3h left        158s/item  4513 use cases, 59 failed number check
  generate  [..............................]     4/2621    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 16:31

```
sahte_oncul progress   2026-12-07 16:31:01

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [218/1558 of this run] 8058e93bf16c I: Diyabeti ve önceki MI veya revaskülarizasyonu (CABG ve  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1404/2746   51.1%  ~4d 5h left        271s/item
  output    4029 questions, 3878 passed the judge (96%)
  overall   ~4d 5h left, around Fri 11 Dec 21:34
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [328/935 of this run] ['gr', 'kalsiyum', 'kalsiyum vardır', 'vitamin'] FOSFOKALSİYUM Granüle  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#######################.......]  2036/2647   76.9%  ~1d 3h left        160s/item  4534 use cases, 60 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 17:01

```
sahte_oncul progress   2026-12-07 17:01:07

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [225/1558 of this run] e0f5abbd5c42 I: Antitrombotik ilaçlar kombinasyon halinde kullanıldığı  (started 12s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1411/2746   51.4%  ~4d 6h left        278s/item
  output    4050 questions, 3898 passed the judge (96%)
  overall   ~4d 6h left, around Sat 12 Dec 00:00
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [339/935 of this run] ['arasındadır', 'dekstroz anhidrat', 'kalsiyum', 'klorür', 'laktat', "  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#######################.......]  2047/2647   77.3%  ~1d 5h left        176s/item  4559 use cases, 60 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 17:31

```
sahte_oncul progress   2026-12-07 17:31:13

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [231/1558 of this run] c835b5478baa I: CCS'de miyokardiyal revaskülarizasyon, anti-anjinal il  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###############...............]  1417/2746   51.6%  ~4d 5h left        274s/item
  output    4068 questions, 3916 passed the judge (96%)
  overall   ~4d 5h left, around Fri 11 Dec 22:47
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [354/935 of this run] ['difenhidramin', 'guaifenesin', 'karbetapentan', 'potasyum sülfogayak  (started 33s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#######################.......]  2062/2647   77.9%  ~23h 50m left      147s/item  4595 use cases, 63 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 18:01

```
sahte_oncul progress   2026-12-07 18:01:20

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [238/1558 of this run] ab085c41f602 I: 12 derivasyonlu ECG önerilir.  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1424/2746   51.9%  ~4d 3h left        272s/item
  output    4087 questions, 3933 passed the judge (96%)
  overall   ~4d 3h left, around Fri 11 Dec 21:59
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [368/935 of this run] ['dimetikon', 'fıp', 'lipaz'] FERMENTO® enterik kaplı pellet içeren ka  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [########################......]  2076/2647   78.4%  ~22h 46m left      144s/item  4624 use cases, 63 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 18:31

```
sahte_oncul progress   2026-12-07 18:31:26

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [246/1558 of this run] d805681f13b2 I: HF hastaneye yatışını takiben ilk 6 hafta içinde sık t  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1432/2746   52.1%  ~3d 23h left       262s/item
  output    4109 questions, 3954 passed the judge (96%)
  overall   ~3d 23h left, around Fri 11 Dec 18:03
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [382/935 of this run] ['dota', 'gadolinyum oksit', 'gadoterik asit'] DOTAREM 0,5 mmol/mL enj  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [########################......]  2090/2647   79.0%  ~20h 34m left      133s/item  4653 use cases, 63 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 19:01

```
sahte_oncul progress   2026-12-07 19:01:32

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [249/1558 of this run] 908d5cb91f2d I: Diyüretikler, HFrEF ve diyabeti olup sıvı konjesyonu b  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1435/2746   52.3%  ~4d 6h left        282s/item
  output    4118 questions, 3962 passed the judge (96%)
  overall   ~4d 6h left, around Sat 12 Dec 01:43
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [397/935 of this run] ['uygulama'] Enelaks 19/7 g Rektal Çözelti  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [########################......]  2105/2647   79.5%  ~19h 26m left      129s/item  4691 use cases, 63 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 19:31

```
sahte_oncul progress   2026-12-07 19:31:38

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [257/1558 of this run] d41fd9bcfee4 I: Glukoz düşürücü tedavinin, kanıtlanmış CV faydası veya  (started 35s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1443/2746   52.5%  ~4d 5h left        280s/item
  output    4141 questions, 3984 passed the judge (96%)
  overall   ~4d 5h left, around Sat 12 Dec 00:46
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [406/935 of this run] ['klorfenoksamin'] SİSTRAL® 10 mg/ml enjeksiyonluk çözelti  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [########################......]  2114/2647   79.9%  ~20h 40m left      140s/item  4715 use cases, 66 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 20:01

```
sahte_oncul progress   2026-12-07 20:01:45

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [262/1558 of this run] 9686c9e24614 I: Statinler veya statin/ezetimibe kombinasyonu ile yoğun  (started 33s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1448/2746   52.7%  ~4d 8h left        290s/item
  output    4156 questions, 3997 passed the judge (96%)
  overall   ~4d 8h left, around Sat 12 Dec 04:33
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [420/935 of this run] ['valasiklovir'] VAXVİRE 1000 mg film kaplı tablet  (started 56s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [########################......]  2128/2647   80.4%  ~20h 26m left      142s/item  4748 use cases, 66 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 20:31

```
sahte_oncul progress   2026-12-07 20:31:51

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [268/1558 of this run] 76c4f48817f4 I: eGFR >15 mL/min/1.73 m2 olan hastalarda, yeterli glike  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1454/2746   52.9%  ~4d 9h left        294s/item
  output    4174 questions, 4015 passed the judge (96%)
  overall   ~4d 9h left, around Sat 12 Dec 06:07
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [438/935 of this run] ['adefovir dipivoksil'] VİROFO 10 mg tablet  (started 24s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [########################......]  2146/2647   81.1%  ~18h 31m left      133s/item  4782 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 21:01

```
sahte_oncul progress   2026-12-07 21:01:57

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [274/1558 of this run] 8e611364f395 I: Diyabet ve CLTI olan hastalarda ampütasyon riskinin de  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1460/2746   53.2%  ~4d 6h left        287s/item
  output    4191 questions, 4032 passed the judge (96%)
  overall   ~4d 6h left, around Sat 12 Dec 03:35
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [453/935 of this run] ['sennozit'] LAXENO DİET 1.5 mg/mL Oral Çözelti  (started 27s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [########################......]  2161/2647   81.6%  ~15h 58m left      118s/item  4811 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 21:32

```
sahte_oncul progress   2026-12-07 21:32:03

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [276/1558 of this run] e3a027abcb36 I: LEAD taraması, klinik değerlendirme ve/veya ABI ölçümü  (started 11m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1462/2746   53.2%  ~4d 12h left       304s/item
  output    4197 questions, 4038 passed the judge (96%)
  overall   ~4d 12h left, around Sat 12 Dec 09:53
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [461/935 of this run] ['ferrimannitol ovalbumin'] GRANÜLOFER 40 mg saşe  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2169/2647   81.9%  ~17h 33m left      132s/item  4830 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 22:02

```
sahte_oncul progress   2026-12-07 22:02:10

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [278/1558 of this run] 43f37973bd6b I: ABI ≤0.90, semptomlardan bağımsız olarak LEAD için tan  (started 13m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1464/2746   53.3%  ~4d 20h left       327s/item
  output    4203 questions, 4044 passed the judge (96%)
  overall   ~4d 20h left, around Sat 12 Dec 18:37
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [465/935 of this run] ['gliklazid', 'metformin'] GLİFOR PLUS 30 mg/1000 mg değiştirilmiş sal  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2173/2647   82.1%  ~19h 06m left      145s/item  4839 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 22:32

```
sahte_oncul progress   2026-12-07 22:32:16

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [281/1558 of this run] f5256e11acd6 I: CLTI durumunda, uzuv kurtarma için mümkün olduğunda re  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1467/2746   53.4%  ~5d 8h left        361s/item
  output    4212 questions, 4053 passed the judge (96%)
  overall   ~5d 8h left, around Sun 13 Dec 06:50
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [470/935 of this run] ['deksrabeprazol', 'domperidon pellet'] DEXRİDON MR 30/10 mg kapsül  (started 15s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2178/2647   82.3%  ~23h 38m left      181s/item  4853 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 23:02

```
sahte_oncul progress   2026-12-07 23:02:22

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [283/1558 of this run] 5175c462ad8b I: Diyabet ve aort anevrizması olan hastalarda, diyabeti   (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1469/2746   53.5%  ~5d 13h left       376s/item
  output    4218 questions, 4059 passed the judge (96%)
  overall   ~5d 13h left, around Sun 13 Dec 12:19
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [474/935 of this run] ['ginkgo biloba kuru'] BİLOKAN Supra® 80 mg film tablet  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2182/2647   82.4%  ~1d 2h left        206s/item  4864 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-07 23:32

```
sahte_oncul progress   2026-12-07 23:32:28

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [285/1558 of this run] 9154994205d3 I: Hipoglisemik epizotlardan kaçınmak, özellikle yerleşik  (started 11m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1471/2746   53.6%  ~5d 21h left       398s/item
  output    4224 questions, 4065 passed the judge (96%)
  overall   ~5d 21h left, around Sun 13 Dec 20:33
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [478/935 of this run] ['siproteron'] ANDROCUR® 50 mg tablet  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2186/2647   82.6%  ~1d 6h left        238s/item  4876 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 00:02

```
sahte_oncul progress   2026-12-08 00:02:35

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [288/1558 of this run] f6bf1ecba1d0 I: Diyabet taraması, açlık glukozu ve/veya HbA1c kullanıl  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1474/2746   53.7%  ~6d 7h left        430s/item
  output    4232 questions, 4073 passed the judge (96%)
  overall   ~6d 7h left, around Mon 14 Dec 07:49
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [486/935 of this run] ['steril ampisilin', 'steril sulbaktam', 'su'] DUOBAK 1 g/0.5 g I.M./I  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2194/2647   82.9%  ~1d 7h left        250s/item  4892 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 00:32

```
sahte_oncul progress   2026-12-08 00:32:41

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [290/1558 of this run] 416bece7a86a I: Diyabetli hastalarda ciddi TOD varlığı açısından taram  (started 10m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1476/2746   53.8%  ~6d 15h left       452s/item
  output    4238 questions, 4079 passed the judge (96%)
  overall   ~6d 15h left, around Mon 14 Dec 15:49
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [489/935 of this run] ['nebivolol', 's-amlodipin'] NORDİP 10/5 mg film kaplı tablet  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2197/2647   83.0%  ~1d 11h left       286s/item  4900 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 01:02

```
sahte_oncul progress   2026-12-08 01:02:47

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [292/1558 of this run] c1fcc583a02b I: Semptomatik ASCVD veya ciddi TOD olmayan T2DM hastalar  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1478/2746   53.8%  ~7d 2h left        484s/item
  output    4244 questions, 4085 passed the judge (96%)
  overall   ~7d 2h left, around Tue 15 Dec 03:38
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [495/935 of this run] ['de', 'tiamfenikol'] URFAMYCİN® süspansiyon hazırlamak için kuru toz  (started 3s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2203/2647   83.2%  ~1d 14h left       313s/item  4915 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 01:32

```
sahte_oncul progress   2026-12-08 01:32:54

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [295/1558 of this run] 21dbdbbdbe5a I: T2DM'si olan ve CVD olan veya olmayan tüm hastalarda h  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1481/2746   53.9%  ~7d 10h left       509s/item
  output    4253 questions, 4094 passed the judge (96%)
  overall   ~7d 10h left, around Tue 15 Dec 12:31
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [500/935 of this run] ['betametazon', 'salisilik asit'] BETASALİC % 0.05 + % 2 losyon  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2208/2647   83.4%  ~1d 17h left       340s/item  4926 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 02:03

```
sahte_oncul progress   2026-12-08 02:03:00

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [297/1558 of this run] b5279181e156 I: T2DM ve yerleşik CVD olan hastalarda, örn. CAD, HfpeF,  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1483/2746   54.0%  ~7d 14h left       520s/item
  output    4259 questions, 4100 passed the judge (96%)
  overall   ~7d 14h left, around Tue 15 Dec 16:36
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [502/935 of this run] ['göz', 'n-asetilsistein'] BRUNAC % 5 Göz Damlası, Çözelti.  (started 22m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2210/2647   83.5%  ~1d 16h left       337s/item  4930 use cases, 66 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 02:33

```
sahte_oncul progress   2026-12-08 02:33:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [300/1558 of this run] 2d9c0a5a3da2 I: Mikrovasküler komplikasyonları azaltmak için sıkı glik  (started 9s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1486/2746   54.1%  ~7d 21h left       541s/item
  output    4267 questions, 4108 passed the judge (96%)
  overall   ~7d 21h left, around Tue 15 Dec 23:53
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [507/935 of this run] ['hiyosin-n-butil bromid', 'medazepam'] TRANKO-BUSKAS draje  (started 1s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2215/2647   83.7%  ~1d 22h left       389s/item  4943 use cases, 66 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 03:03

```
sahte_oncul progress   2026-12-08 03:03:12

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [301/1558 of this run] 482cb314e058 I: Hipogliseminin, özellikle CVD hastalarında, önlenmesi   (started 15m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1487/2746   54.2%  ~8d 1h left        555s/item
  output    4270 questions, 4111 passed the judge (96%)
  overall   ~8d 1h left, around Wed 16 Dec 05:01
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [512/935 of this run] ['tamoksifene'] NOLVADEX 20 mg Film Tablet  (started 48s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2220/2647   83.9%  ~1d 22h left       391s/item  4957 use cases, 66 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 03:33

```
sahte_oncul progress   2026-12-08 03:33:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [303/1558 of this run] a859b7c27990 I: Kanıtlanmış CV faydası olan glikoz düşürücü ajanların   (started 13m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1489/2746   54.2%  ~8d 11h left       582s/item
  output    4276 questions, 4117 passed the judge (96%)
  overall   ~8d 11h left, around Wed 16 Dec 14:53
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [515/935 of this run] ['oksimetolon'] ANAPOLON 50 mg tablet  (started 8m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2223/2647   84.0%  ~1d 23h left       400s/item  4963 use cases, 66 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 04:03

```
sahte_oncul progress   2026-12-08 04:03:25

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [305/1558 of this run] 8851e0b9ac9b I: Kanıtlanmış CV faydası olan GLP-1 RAs, T2DM ve ASCVD o  (started 8m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1491/2746   54.3%  ~8d 22h left       614s/item
  output    4282 questions, 4123 passed the judge (96%)
  overall   ~8d 22h left, around Thu 17 Dec 02:07
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [520/935 of this run] ['genistein', 'kalsiyum karbonat', 'kolekalsiferol'] CALCİDAY® G 1200   (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2228/2647   84.2%  ~1d 21h left       395s/item  4974 use cases, 66 failed number check
  generate  [..............................]     4/2620    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 04:33

```
sahte_oncul progress   2026-12-08 04:33:31

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [308/1558 of this run] 62a3a5a381d7 I: Diyabetli hastalarda hipertansiyonun bireyselleştirilm  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1494/2746   54.4%  ~9d 4h left        635s/item
  output    4291 questions, 4132 passed the judge (96%)
  overall   ~9d 4h left, around Thu 17 Dec 09:18
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [526/935 of this run] ['enfüzyon', 'levofloksasin'] FLOXİLEVO 500 mg/100 ml I.V. enfüzyon çö  (started 27s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2234/2647   84.4%  ~1d 19h left       377s/item  4988 use cases, 69 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 05:03

```
sahte_oncul progress   2026-12-08 05:03:38

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [311/1558 of this run] 5ae192805a74 I: Orta CV riskli T2DM hastalarında <2.6 mmol/L (<100 mg/  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1497/2746   54.5%  ~9d 8h left        647s/item
  output    4300 questions, 4141 passed the judge (96%)
  overall   ~9d 8h left, around Thu 17 Dec 13:34
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [533/935 of this run] ['basitrasin', 'ler', 'neomisin'] THİOCİLLİNE göz pomadı  (started 34s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2241/2647   84.7%  ~1d 18h left       378s/item  5001 use cases, 69 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 05:33

```
sahte_oncul progress   2026-12-08 05:33:44

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [313/1558 of this run] 8203c0661499 I: Çok yüksek CV riskli T2DM hastalarında, <1.4 mmol/L (<  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1499/2746   54.6%  ~9d 17h left       673s/item
  output    4306 questions, 4147 passed the judge (96%)
  overall   ~9d 17h left, around Thu 17 Dec 22:36
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [540/935 of this run] ['trifluoperazin'] STİLİZAN 1 mg/ml ampul  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#########################.....]  2248/2647   84.9%  ~1d 15h left       354s/item  5016 use cases, 69 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 06:03

```
sahte_oncul progress   2026-12-08 06:03:50

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [315/1558 of this run] 28646f694dee I: Diyabeti ve hedefin üzerindeki LDL-C düzeylerine sahip  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1501/2746   54.7%  ~10d 1h left       698s/item
  output    4312 questions, 4152 passed the judge (96%)
  overall   ~10d 1h left, around Fri 18 Dec 07:20
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [543/935 of this run] ['hidroksiprogesteron kaproat', 'ler'] PROLUTON® DEPOT ampul 500 mg/2   (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2251/2647   85.0%  ~1d 16h left       367s/item  5025 use cases, 69 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 06:33

```
sahte_oncul progress   2026-12-08 06:33:57

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [317/1558 of this run] c3768f9d869e I: Çok yüksek CV riskli hastalarda, maksimum tolere edile  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1503/2746   54.7%  ~10d 12h left      730s/item
  output    4318 questions, 4157 passed the judge (96%)
  overall   ~10d 12h left, around Fri 18 Dec 18:44
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [548/935 of this run] ['hidrokortizona'] STERON 100mg Ġ.M./Ġ.V Enjeksiyon/Ġ.V. Ġnfüzyon Ġçin  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2256/2647   85.2%  ~1d 16h left       373s/item  5039 use cases, 69 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 07:04

```
sahte_oncul progress   2026-12-08 07:04:03

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [320/1558 of this run] 0806607640cc I: ACS ve diyabeti olup PCI uygulanan hastalarda, ASA (75  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1506/2746   54.8%  ~10d 17h left      746s/item
  output    4326 questions, 4165 passed the judge (96%)
  overall   ~10d 17h left, around Sat 19 Dec 00:11
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [554/935 of this run] ['draje', 'senna glikozitlerine'] PURSENNİD Draje  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2262/2647   85.5%  ~1d 13h left       355s/item  5055 use cases, 69 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 07:34

```
sahte_oncul progress   2026-12-08 07:34:09

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [322/1558 of this run] e2e4ffb428e6 I: ASA intoleransı durumunda alternatif olarak klopidogre  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1508/2746   54.9%  ~11d 2h left       774s/item
  output    4332 questions, 4171 passed the judge (96%)
  overall   ~11d 2h left, around Sat 19 Dec 09:46
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [558/935 of this run] ['kodein', 'naproksen'] APRANAX PLUS 550 mg/30 mg film kaplı tablet  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2266/2647   85.6%  ~1d 12h left       349s/item  5063 use cases, 69 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 08:04

```
sahte_oncul progress   2026-12-08 08:04:16

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [324/1558 of this run] 93f858ce7c38 I: AF'si olan, antiplatelet tedavi alan, antikoagülasyona  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [################..............]  1510/2746   55.0%  ~11d 8h left       795s/item
  output    4337 questions, 4176 passed the judge (96%)
  overall   ~11d 8h left, around Sat 19 Dec 16:56
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [565/935 of this run] ['fenilpropanolamin', 'gliseril gayakolat'] GLİFENTOL şurup  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2273/2647   85.9%  ~1d 10h left       330s/item  5077 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 08:34

```
sahte_oncul progress   2026-12-08 08:34:22

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [326/1558 of this run] dc3673230b9e I: Antitrombotik ilaçlar kombinasyon halinde kullanıldığı  (started 15m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1512/2746   55.1%  ~11d 7h left       791s/item
  output    4343 questions, 4182 passed the judge (96%)
  overall   ~11d 7h left, around Sat 19 Dec 15:43
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [572/935 of this run] ['arsenik trioksit', 'leusenox’un'] LEUSENOX 2 mg/ml IV İnfüzyonluk Çö  (started 49s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2280/2647   86.1%  ~1d 7h left        304s/item  5090 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 09:04

```
sahte_oncul progress   2026-12-08 09:04:28

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [328/1558 of this run] 01bd0a0ee377 I: Risk faktörlerinin ve komorbiditelerin erken tanımlanm  (started 18m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1514/2746   55.1%  ~11d 5h left       789s/item
  output    4349 questions, 4188 passed the judge (96%)
  overall   ~11d 5h left, around Sat 19 Dec 15:01
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [578/935 of this run] ['guaifenasin', 'terbütalin'] BECONYL 1,5 mg + 66,5 mg / 5 ml Şurup  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2286/2647   86.4%  ~1d 6h left        307s/item  5102 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 09:34

```
sahte_oncul progress   2026-12-08 09:34:35

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [331/1558 of this run] 98a3489e8f02 I: Diyabet ve karotid arter hastalığı olan hastalarda, di  (started 9m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1517/2746   55.2%  ~11d 4h left       787s/item
  output    4358 questions, 4197 passed the judge (96%)
  overall   ~11d 4h left, around Sat 19 Dec 14:06
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [582/935 of this run] ['ioheksol', 'omnipol'] OMNİPOL 300 mg I/mL IA, IV, intratekal enjeksi  (started 12m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2290/2647   86.5%  ~1d 6h left        313s/item  5110 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 10:04

```
sahte_oncul progress   2026-12-08 10:04:41

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [334/1558 of this run] 858e0df8c221 I: Hipoglisemik epizotlardan kaçınmak, özellikle yerleşik  (started 27s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1520/2746   55.4%  ~11d 4h left       790s/item
  output    4367 questions, 4206 passed the judge (96%)
  overall   ~11d 4h left, around Sat 19 Dec 14:58
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [587/935 of this run] ['alburex', 'insan albümini', 'insan plazma proteininden'] ALBUREX % 2  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2295/2647   86.7%  ~1d 8h left        337s/item  5123 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 10:34

```
sahte_oncul progress   2026-12-08 10:34:47

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [336/1558 of this run] 3ca7ab56ffab I: Kişi odaklı bakım, kişi öncelikleri ve hedefleri bağla  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1522/2746   55.4%  ~11d 1h left       780s/item
  output    4373 questions, 4212 passed the judge (96%)
  overall   ~11d 1h left, around Sat 19 Dec 11:39
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [594/935 of this run] ['alt güven sınırı', 'boğmaca toksoidi', 'tip'] TETRAXIM 0,5 mL IM enj  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2302/2647   87.0%  ~1d 6h left        318s/item  5137 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 11:04

```
sahte_oncul progress   2026-12-08 11:04:53

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [338/1558 of this run] 2d9ae47f6b7b I: Daha önce IE öyküsü olan hastalarda antibiyotik profil  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1524/2746   55.5%  ~11d 7h left       799s/item
  output    4379 questions, 4218 passed the judge (96%)
  overall   ~11d 7h left, around Sat 19 Dec 18:21
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [598/935 of this run] ['difenhidramin', 'lidokain', 'tüp', 'çinko oksit'] KALADRYL 16g/120g+  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2306/2647   87.1%  ~1d 6h left        324s/item  5148 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 11:35

```
sahte_oncul progress   2026-12-08 11:35:00

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [340/1558 of this run] f44714b45b22 I: Antibiyotik profilaksisi, transkateter yerleştirilmiş   (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1526/2746   55.6%  ~11d 6h left       798s/item
  output    4383 questions, 4222 passed the judge (96%)
  overall   ~11d 6h left, around Sat 19 Dec 18:01
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [603/935 of this run] ['diflukortolon', 'fungoid', 'izokonazol nitrat'] FUNGOİD %0.1 + %1 kr  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2311/2647   87.3%  ~1d 6h left        328s/item  5159 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 12:05

```
sahte_oncul progress   2026-12-08 12:05:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [341/1558 of this run] 90f39ed35c3c I: Tedavi edilmemiş siyanotik CHD'li hastalarda ve cerrah  (started 14m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1527/2746   55.6%  ~11d 6h left       800s/item
  output    4386 questions, 4225 passed the judge (96%)
  overall   ~11d 6h left, around Sat 19 Dec 18:52
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [607/935 of this run] ['seftazidim'] İESETUM® 2 g IV enjeksiyonluk çözelti hazırlamak için t  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2315/2647   87.5%  ~1d 5h left        322s/item  5169 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 12:35

```
sahte_oncul progress   2026-12-08 12:35:12

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [344/1558 of this run] edcef60df2c7 I: Antibiyotik profilaksisi, diş çekimleri, ağız cerrahis  (started 8m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1530/2746   55.7%  ~11d 6h left       800s/item
  output    4394 questions, 4233 passed the judge (96%)
  overall   ~11d 6h left, around Sat 19 Dec 18:43
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [612/935 of this run] ['tauroursodeoksikolik asit'] TAUROLİTE® 250 mg kapsül  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2320/2647   87.6%  ~1d 6h left        337s/item  5183 use cases, 70 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 13:05

```
sahte_oncul progress   2026-12-08 13:05:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [346/1558 of this run] a2001d4ceaba I: CIED yerleştirilmesinden önce perioperatif antibiyotik  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1532/2746   55.8%  ~11d 10h left      813s/item
  output    4400 questions, 4239 passed the judge (96%)
  overall   ~11d 10h left, around Sat 19 Dec 23:12
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [615/935 of this run] ['aessin', 'dietilamin salisilat'] PREPA-S sprey  (started 14m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2323/2647   87.8%  ~1d 7h left        350s/item  5190 use cases, 70 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 13:35

```
sahte_oncul progress   2026-12-08 13:35:25

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [349/1558 of this run] 1f280b65c120 I: Kateterizasyon laboratuvarı ortamında kateterlerin yer  (started 12s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1535/2746   55.9%  ~11d 5h left       801s/item
  output    4409 questions, 4248 passed the judge (96%)
  overall   ~11d 5h left, around Sat 19 Dec 18:57
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [620/935 of this run] ['sodyum', 'sodyum bikarbonat', 'tartarik asit'] ENHOŞ MEYVE TUZU  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2328/2647   87.9%  ~1d 8h left        364s/item  5200 use cases, 70 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 14:05

```
sahte_oncul progress   2026-12-08 14:05:31

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [351/1558 of this run] 7acf927ba38d I: Komplike IE hastalarının tanı ve yönetimi, sonuçları i  (started 12m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1537/2746   56.0%  ~11d 4h left       798s/item
  output    4415 questions, 4254 passed the judge (96%)
  overall   ~11d 4h left, around Sat 19 Dec 18:11
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [625/935 of this run] ['mikofenolat mofetile'] CELLCEPT 500 mg IV infüzyonluk çözelti için t  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##########################....]  2333/2647   88.1%  ~1d 9h left        382s/item  5213 use cases, 70 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 14:35

```
sahte_oncul progress   2026-12-08 14:35:38

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [354/1558 of this run] e1b6c568cbc0 I: Klinik olarak IE şüphesi olan ve TTE'si negatif veya t  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1540/2746   56.1%  ~10d 19h left      775s/item
  output    4424 questions, 4263 passed the judge (96%)
  overall   ~10d 19h left, around Sat 19 Dec 10:17
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [634/935 of this run] ['hidrokortizon', 'köpük', 'pramoksin'] HİPOKORT ARTI %2,5 + %1 deri k  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [###########################...]  2342/2647   88.5%  ~1d 5h left        343s/item  5234 use cases, 70 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 15:05

```
sahte_oncul progress   2026-12-08 15:05:45

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [357/1558 of this run] 02d60f73038f I: Şüpheli IE olan hastalarda, iyi kalite TTE incelemesi   (started 10m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1543/2746   56.2%  ~10d 14h left      763s/item
  output    4433 questions, 4271 passed the judge (96%)
  overall   ~10d 14h left, around Sat 19 Dec 05:55
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [640/935 of this run] ['sodyum oksidronat'] TECHNESCAN HDP 3 mg radyofarmasötik hazırlama ki  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [###########################...]  2348/2647   88.7%  ~1d 4h left        342s/item  5248 use cases, 70 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 15:35

```
sahte_oncul progress   2026-12-08 15:35:51

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [361/1558 of this run] 869bc974c3e2 I: Kalp kapak cerrahisi geçirmemiş IE hastalarında, antib  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1547/2746   56.3%  ~10d 13h left      762s/item
  output    4444 questions, 4282 passed the judge (96%)
  overall   ~10d 13h left, around Sat 19 Dec 05:17
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [645/935 of this run] ['potasyum', 'potasyum hidrojen karbonat', 'sitrat iyonları'] KALİNOR®  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [###########################...]  2353/2647   88.9%  ~1d 4h left        348s/item  5255 use cases, 70 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 16:05

```
sahte_oncul progress   2026-12-08 16:05:57

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [368/1558 of this run] 46ca7e6dc5a1 I: Amoksisilin 12 g/gün i.v. 4–6 dozda önerilir.  (started 17s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1554/2746   56.6%  ~9d 7h left        676s/item
  output    4465 questions, 4303 passed the judge (96%)
  overall   ~9d 7h left, around Fri 18 Dec 00:01
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [662/935 of this run] ['idebenon'] İDEBEX 45 mg film kaplı tablet  (started 38s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [###########################...]  2370/2647   89.5%  ~19h 44m left      257s/item  5289 use cases, 70 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 16:36

```
sahte_oncul progress   2026-12-08 16:36:04

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [375/1558 of this run] 6b2b80afd0b9 I: Beta-laktamlara alerjisi olan ve oral streptokoklar il  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1561/2746   56.8%  ~8d 8h left        608s/item
  output    4486 questions, 4324 passed the judge (96%)
  overall   ~8d 8h left, around Thu 17 Dec 00:49
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [685/935 of this run] ['d-antijen', 'hücrelerinde çoğaltılmış', 'pertussis toksoidi', 'tetan  (started 14s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [###########################...]  2393/2647   90.4%  ~10h 10m left      144s/item  5328 use cases, 70 failed number check
  generate  [..............................]     4/2619    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 17:06

```
sahte_oncul progress   2026-12-08 17:06:10

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [383/1558 of this run] 4f0ab920f532 I: Rifampin 900 mg/gün i.v. veya oral olarak 3 eşit doza   (started 46s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1569/2746   57.1%  ~7d 3h left        523s/item
  output    4510 questions, 4345 passed the judge (96%)
  overall   ~7d 3h left, around Tue 15 Dec 20:07
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [698/935 of this run] ['sodyum aljinat'] GAVISCON INFANT 225 mg/87,5 mg oral çözelti için to  (started 11s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [###########################...]  2406/2647   90.9%  ~6h 45m left       101s/item  5353 use cases, 71 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 17:36

```
sahte_oncul progress   2026-12-08 17:36:17

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [389/1558 of this run] 172f93424391 I: Penisiline alerjisi olan, metisiline duyarlı stafiloko  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1575/2746   57.4%  ~6d 3h left        453s/item
  output    4528 questions, 4362 passed the judge (96%)
  overall   ~6d 3h left, around Mon 14 Dec 20:49
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [716/935 of this run] ['penisilin', 'potasyum', 'prokain'] İECİLLİNE® 400.000 I.U. IM enjeks  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [###########################...]  2424/2647   91.6%  ~6h 11m left       100s/item  5390 use cases, 72 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 18:06

```
sahte_oncul progress   2026-12-08 18:06:24

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [391/1558 of this run] a3296a295577 I: Metisiline dirençli stafilokoklara bağlı PVE olan hast  (started 10m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1577/2746   57.4%  ~5d 22h left       438s/item
  output    4534 questions, 4368 passed the judge (96%)
  overall   ~5d 22h left, around Mon 14 Dec 16:27
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [723/935 of this run] ['izoniyazid'] INH 300 mg tablet  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2431/2647   91.8%  ~7h 28m left       125s/item  5399 use cases, 72 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 18:36

```
sahte_oncul progress   2026-12-08 18:36:30

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [393/1558 of this run] ba18354106d4 I: NVE'de non-HLAR Enterococcus spp. kaynaklı hastalarda,  (started 12m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1579/2746   57.5%  ~5d 22h left       441s/item
  output    4540 questions, 4374 passed the judge (96%)
  overall   ~5d 22h left, around Mon 14 Dec 17:32
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [728/935 of this run] ['diklofenak', 'kodein'] CODEFEN 50/50 mg efervesan tablet  (started 52s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2436/2647   92.0%  ~9h 26m left       161s/item  5411 use cases, 72 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 19:06

```
sahte_oncul progress   2026-12-08 19:06:37

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [395/1558 of this run] 48d7080d1b30 I: PVE hastalarında ve non-HLAR Enterococcus spp. kaynakl  (started 10m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1581/2746   57.6%  ~5d 23h left       442s/item
  output    4546 questions, 4379 passed the judge (96%)
  overall   ~5d 23h left, around Mon 14 Dec 18:16
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [731/935 of this run] ['arsenik trioksit'] LEUSENOX 10 mg/10 mL IV infüzyon için konsantre ç  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2439/2647   92.1%  ~10h 44m left      186s/item  5416 use cases, 72 failed number check
  generate  [..............................]     4/2618    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 19:36

```
sahte_oncul progress   2026-12-08 19:36:43

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [398/1558 of this run] 94f1ab56fee2 I: Amoksisilin 12 g/gün i.v. 4–6 dozda önerilir.  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1584/2746   57.7%  ~5d 22h left       440s/item
  output    4555 questions, 4388 passed the judge (96%)
  overall   ~5d 22h left, around Mon 14 Dec 17:43
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [736/935 of this run] ['arsenik trioksit', 'trısenox’ın'] TRISENOX 1 mg/mL IV İnfüzyonluk Ko  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2444/2647   92.3%  ~11h 28m left      203s/item  5426 use cases, 73 failed number check
  generate  [..............................]     4/2617    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 20:06

```
sahte_oncul progress   2026-12-08 20:06:50

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [401/1558 of this run] d6a69a6d5456 I: Amoksisilin 200–300 mg/kg/gün i.v. 4–6 dozda, günde en  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1587/2746   57.8%  ~5d 23h left       446s/item
  output    4564 questions, 4397 passed the judge (96%)
  overall   ~5d 23h left, around Mon 14 Dec 19:44
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [741/935 of this run] ['nifedipin'] NİDİCARD 10 mg yumuşak kapsül  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2449/2647   92.5%  ~12h 48m left      233s/item  5439 use cases, 73 failed number check
  generate  [..............................]     4/2617    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 20:36

```
sahte_oncul progress   2026-12-08 20:36:56

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [403/1558 of this run] b67f0e62b301 I: Beta-laktam dirençli Enterococcus spp. (E. faecium) ka  (started 9m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1589/2746   57.9%  ~5d 21h left       441s/item
  output    4570 questions, 4403 passed the judge (96%)
  overall   ~5d 21h left, around Mon 14 Dec 18:21
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [743/935 of this run] ['mitomisin'] MİSİNTU 20 mg Enjeksiyonluk/İnfüzyonluk Çözelti Hazırlam  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2451/2647   92.6%  ~14h 17m left      263s/item  5445 use cases, 73 failed number check
  generate  [..............................]     4/2617    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 21:07

```
sahte_oncul progress   2026-12-08 21:07:03

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [407/1558 of this run] 1ce15dd3a548 I: Gentamicin 3 mg/kg/day i.v. veya i.m. 1 dozda önerilir  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1593/2746   58.0%  ~5d 20h left       440s/item
  output    4582 questions, 4415 passed the judge (96%)
  overall   ~5d 20h left, around Mon 14 Dec 18:00
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [750/935 of this run] ['geciktirilmiş salımlı ilaprazol'] NOLTEC 10 mg gastro-rezistan table  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2458/2647   92.9%  ~14h 49m left      282s/item  5460 use cases, 76 failed number check
  generate  [..............................]     4/2616    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 21:37

```
sahte_oncul progress   2026-12-08 21:37:09

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [409/1558 of this run] 502568282861 I: Daptomisin 10–12 mg/kg/gün i.v. 1 dozda önerilir.  (started 12m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1595/2746   58.1%  ~5d 21h left       443s/item
  output    4588 questions, 4421 passed the judge (96%)
  overall   ~5d 21h left, around Mon 14 Dec 19:10
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [755/935 of this run] ['glukoz', 'lizin', 'rafine', 'yağ asitlerinin'] OLIMEL N9-840 infüzyo  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2463/2647   93.0%  ~15h 56m left      312s/item  5474 use cases, 76 failed number check
  generate  [..............................]     4/2616    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 22:07

```
sahte_oncul progress   2026-12-08 22:07:15

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [412/1558 of this run] cf8f296bd064 I: Seftazidim 1800 mg/gün i.v. 3 dozda uygulanır.  (started 10m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1598/2746   58.2%  ~6d 0h left        453s/item
  output    4597 questions, 4430 passed the judge (96%)
  overall   ~6d 0h left, around Mon 14 Dec 22:42
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [761/935 of this run] ['etodolak dc'] ETOL 200 mg film tablet  (started 12s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2469/2647   93.3%  ~16h 53m left      341s/item  5483 use cases, 76 failed number check
  generate  [..............................]     4/2616    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 22:37

```
sahte_oncul progress   2026-12-08 22:37:22

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [415/1558 of this run] b3979169c188 I: Ampisilin 200–300 mg/kg/gün i.v. 4–6 dozda, günde en f  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#################.............]  1601/2746   58.3%  ~6d 10h left       485s/item
  output    4606 questions, 4439 passed the judge (96%)
  overall   ~6d 10h left, around Tue 15 Dec 09:01
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [765/935 of this run] ['demir ıı'] OROFERON depo 80 mg kaplı tablet  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2473/2647   93.4%  ~17h 48m left      368s/item  5492 use cases, 76 failed number check
  generate  [..............................]     4/2616    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 23:07

```
sahte_oncul progress   2026-12-08 23:07:28

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [417/1558 of this run] cfd436bd5eac I: Ceftazidim günde 3 dozda 24–36 mg/kg/gün olarak öneril  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1603/2746   58.4%  ~6d 16h left       507s/item
  output    4612 questions, 4445 passed the judge (96%)
  overall   ~6d 16h left, around Tue 15 Dec 16:00
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [769/935 of this run] ['pivmesilinam'] PİVMESİD 400 mg film kaplı tablet  (started 21s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2477/2647   93.6%  ~17h 42m left      375s/item  5503 use cases, 76 failed number check
  generate  [..............................]     4/2616    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-08 23:37

```
sahte_oncul progress   2026-12-08 23:37:35

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [420/1558 of this run] a6fb81aa8962 I: Aort veya mitral NVE veya PVE'de, refrakter pulmoner ö  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1606/2746   58.5%  ~7d 0h left        532s/item
  output    4620 questions, 4453 passed the judge (96%)
  overall   ~7d 0h left, around Wed 16 Dec 00:11
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [773/935 of this run] ['rosuvastatin', 's-amlodipin'] RETİLCOMB 2,5 mg/20 mg film kaplı tabl  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2481/2647   93.7%  ~18h 20m left      398s/item  5507 use cases, 77 failed number check
  generate  [..............................]     4/2615    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 00:07

```
sahte_oncul progress   2026-12-09 00:07:41

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [422/1558 of this run] 5873132ccc63 I: Acil cerrahi, lokal olarak kontrol altına alınamayan e  (started 7s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1608/2746   58.6%  ~7d 9h left        560s/item
  output    4626 questions, 4459 passed the judge (96%)
  overall   ~7d 9h left, around Wed 16 Dec 09:10
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [778/935 of this run] ['klomifen'] KLOMEN 50 mg tablet  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2486/2647   93.9%  ~17h 43m left      396s/item  5514 use cases, 77 failed number check
  generate  [..............................]     4/2615    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 00:37

```
sahte_oncul progress   2026-12-09 00:37:48

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [424/1558 of this run] ce279d6bb2e3 I: Aort veya mitral NVE veya PVE'de, uygun antibiyotik te  (started 8m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1610/2746   58.6%  ~7d 13h left       575s/item
  output    4632 questions, 4465 passed the judge (96%)
  overall   ~7d 13h left, around Wed 16 Dec 13:59
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [783/935 of this run] ['amino asitler', 'kalsiyum', 'magnezyum hekzahidrat', 'oc sıcaklıktak  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2491/2647   94.1%  ~16h 43m left      386s/item  5523 use cases, 77 failed number check
  generate  [..............................]     4/2615    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 01:07

```
sahte_oncul progress   2026-12-09 01:07:54

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [427/1558 of this run] e4bf18357c93 I: Büyük anevrizmalarda, optimal antibiyotik tedavisine r  (started 15m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1613/2746   58.7%  ~7d 17h left       588s/item
  output    4640 questions, 4473 passed the judge (96%)
  overall   ~7d 17h left, around Wed 16 Dec 18:16
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [791/935 of this run] ['busulfan'] MYLERAN™ 2 mg film tablet  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2499/2647   94.4%  ~14h 46m left      359s/item  5539 use cases, 77 failed number check
  generate  [..............................]     4/2615    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 01:38

```
sahte_oncul progress   2026-12-09 01:38:01

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [430/1558 of this run] edfda752407f I: Tipik IE mikroorganizmaları için pozitif kan kültürler  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1616/2746   58.8%  ~8d 3h left        621s/item
  output    4648 questions, 4481 passed the judge (96%)
  overall   ~8d 3h left, around Thu 17 Dec 04:40
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [797/935 of this run] ['etodolak', 'famotidin'] ETOFAM® 400 mg/20 mg film kaplı tablet  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [############################..]  2505/2647   94.6%  ~13h 27m left      341s/item  5553 use cases, 77 failed number check
  generate  [..............................]     4/2615    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 02:08

```
sahte_oncul progress   2026-12-09 02:08:07

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [432/1558 of this run] aad043a78558 I: İnvaziv koroner anjiyografi, aort kapak vegetasyonları  (started 10m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1618/2746   58.9%  ~8d 9h left        643s/item
  output    4653 questions, 4486 passed the judge (96%)
  overall   ~8d 9h left, around Thu 17 Dec 11:28
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [808/935 of this run] ['kalsiyum', 'kalsiyum karbonat', 'risedronat', 'vitamin'] RİSEFİX COM  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2516/2647   95.1%  ~11h 15m left      309s/item  5573 use cases, 77 failed number check
  generate  [..............................]     4/2615    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 02:38

```
sahte_oncul progress   2026-12-09 02:38:14

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [435/1558 of this run] 10025e0ac27e I: Takip sırasında, bireysel risk profiline dayalı olarak  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1621/2746   59.0%  ~8d 18h left       673s/item
  output    4662 questions, 4494 passed the judge (96%)
  overall   ~8d 18h left, around Thu 17 Dec 21:01
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [813/935 of this run] ['diflukortolon'] TEMETEX® forte %0,3 merhem  (started 59s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2521/2647   95.2%  ~10h 43m left      307s/item  5587 use cases, 80 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 03:08

```
sahte_oncul progress   2026-12-09 03:08:20

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [437/1558 of this run] e5abe1cccb9d I: Yeni kapak replasmanı ve tam debridman ile erken PVE (  (started 9m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1623/2746   59.1%  ~9d 0h left        695s/item
  output    4668 questions, 4500 passed the judge (96%)
  overall   ~9d 0h left, around Fri 18 Dec 03:50
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [817/935 of this run] ['berrak', 'parenteral uygulama için'] Selovita-K1 2 mg/0,2 mL Pediatr  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2525/2647   95.4%  ~10h 11m left      301s/item  5597 use cases, 83 failed number check
  generate  [..............................]     4/2613    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 03:38

```
sahte_oncul progress   2026-12-09 03:38:27

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [440/1558 of this run] df3bfbffcb47 I: Kesin CIED ilişkili IE olan ve başlangıç ampirik antib  (started 12m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1626/2746   59.2%  ~8d 23h left       693s/item
  output    4677 questions, 4509 passed the judge (96%)
  overall   ~8d 23h left, around Fri 18 Dec 03:09
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [823/935 of this run] ['klavulanik asit'] AMOKLAVİN-BID 200 mg + 28,5 mg/5 ml oral süspansiy  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2531/2647   95.6%  ~9h 14m left       287s/item  5608 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 04:08

```
sahte_oncul progress   2026-12-09 04:08:33

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [442/1558 of this run] 60ef72578b80 I: CIED ile ilişkili IE nedeniyle ekstraksiyon sonrası CI  (started 13m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1628/2746   59.3%  ~9d 1h left        702s/item
  output    4683 questions, 4515 passed the judge (96%)
  overall   ~9d 1h left, around Fri 18 Dec 06:02
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [827/935 of this run] ['hidroksietil nişasta', 'kolloid ozmotik basınç', 'ph'] BİOHES %10 I.  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2535/2647   95.8%  ~8h 52m left       285s/item  5616 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 04:38

```
sahte_oncul progress   2026-12-09 04:38:40

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [444/1558 of this run] 9a056667b3c5 I: Uygun antibiyotik tedavisi alan sağ taraflı IE'li hast  (started 12m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1630/2746   59.4%  ~9d 0h left        700s/item
  output    4688 questions, 4520 passed the judge (96%)
  overall   ~9d 0h left, around Fri 18 Dec 05:33
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [833/935 of this run] ['flurbiprofen', 'gargara', 'klorheksidin diglukonat'] KLORHEX PLUS 2,  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2541/2647   96.0%  ~8h 22m left       285s/item  5632 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 05:08

```
sahte_oncul progress   2026-12-09 05:08:46

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [445/1558 of this run] 50d765561bc1 I: Diyüretiklere yanıt vermeyen akut ciddi triküspit yetm  (started 20m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1631/2746   59.4%  ~9d 4h left        711s/item
  output    4691 questions, 4522 passed the judge (96%)
  overall   ~9d 4h left, around Fri 18 Dec 09:25
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [837/935 of this run] ['mertiatide'] NEPHROMAG 0.2 mg radyofarmasötik hazırlama kiti  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2545/2647   96.1%  ~8h 38m left       305s/item  5642 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 05:38

```
sahte_oncul progress   2026-12-09 05:38:53

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [447/1558 of this run] 21d7222a58ec I: Tekrarlayan septik pulmoner emboli sonrası büyük rezid  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1633/2746   59.5%  ~9d 13h left       743s/item
  output    4697 questions, 4528 passed the judge (96%)
  overall   ~9d 13h left, around Fri 18 Dec 19:13
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [843/935 of this run] ['metronidazol', 'üre'] ROZA %1 + %2 krem  (started 12s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2551/2647   96.4%  ~8h 27m left       317s/item  5658 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 06:09

```
sahte_oncul progress   2026-12-09 06:08:59

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [449/1558 of this run] fa6efe496d4f I: Majör kanama (intrakraniyal hemoraji dahil) varlığında  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1635/2746   59.5%  ~9d 14h left       748s/item
  output    4703 questions, 4533 passed the judge (96%)
  overall   ~9d 14h left, around Fri 18 Dec 20:55
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [849/935 of this run] ['amoksisilin', 'lansoprazol', 'levofloksasin', 'mikropellet'] TRİLEVO  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2557/2647   96.6%  ~7h 58m left       319s/item  5672 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 06:39

```
sahte_oncul progress   2026-12-09 06:39:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [451/1558 of this run] b8b83771cd64 I: Daha önce IE öyküsü olan hastalarda antibiyotik profil  (started 10m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1637/2746   59.6%  ~9d 14h left       748s/item
  output    4707 questions, 4537 passed the judge (96%)
  overall   ~9d 14h left, around Fri 18 Dec 21:07
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [857/935 of this run] ['alüminyum hidroksiklorit'] TERKUR %19 krem  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2565/2647   96.9%  ~7h 29m left       329s/item  5684 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 07:09

```
sahte_oncul progress   2026-12-09 07:09:13

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [454/1558 of this run] 7b3775a6fe0e I: Antibiyotik profilaksisi, transkateter yerleştirilmiş   (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1640/2746   59.7%  ~9d 16h left       757s/item
  output    4716 questions, 4546 passed the judge (96%)
  overall   ~9d 16h left, around Fri 18 Dec 23:43
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [863/935 of this run] ['dir', 'insan anti-d immünoglobulini'] winrho1500kub_c0b64466-c1bc-4b  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2571/2647   97.1%  ~6h 42m left       318s/item  5696 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 07:39

```
sahte_oncul progress   2026-12-09 07:39:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [455/1558 of this run] 99067192d1c1 I: Tedavi edilmemiş siyanotik CHD'li hastalarda ve cerrah  (started 9m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1641/2746   59.8%  ~9d 21h left       775s/item
  output    4718 questions, 4548 passed the judge (96%)
  overall   ~9d 21h left, around Sat 19 Dec 05:28
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [867/935 of this run] ['bivalirudin', 'seyreltmeden sonra', 'sulandırmadan sonra'] OBİVADİN   (started 8m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2575/2647   97.3%  ~6h 23m left       320s/item  5707 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 08:09

```
sahte_oncul progress   2026-12-09 08:09:26

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [458/1558 of this run] 1426d20e5943 I: Antibiyotik profilaksisi, diş çekimleri, ağız cerrahis  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1644/2746   59.9%  ~10d 1h left       788s/item
  output    4727 questions, 4557 passed the judge (96%)
  overall   ~10d 1h left, around Sat 19 Dec 09:22
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [871/935 of this run] ['udenafil'] ZYDENA® 100 mg film tablet  (started 16m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2579/2647   97.4%  ~6h 12m left       329s/item  5714 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 08:39

```
sahte_oncul progress   2026-12-09 08:39:33

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [461/1558 of this run] 914002ea2362 I: CIED enfeksiyonlarını önlemek için implantasyon bölges  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1647/2746   60.0%  ~9d 21h left       779s/item
  output    4735 questions, 4565 passed the judge (96%)
  overall   ~9d 21h left, around Sat 19 Dec 06:24
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [874/935 of this run] ['benzokain', 'trimetobenzamid'] EMEDUR 100 mg/20 mg supozituvar  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2581/2647   97.5%  ~6h 35m left       359s/item  5720 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 09:09

```
sahte_oncul progress   2026-12-09 09:09:39

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [462/1558 of this run] a1af81769d23 I: Periprocedürel antibiyotik profilaksisi, protez kapak,  (started 15m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1648/2746   60.0%  ~10d 0h left       788s/item
  output    4738 questions, 4568 passed the judge (96%)
  overall   ~10d 0h left, around Sat 19 Dec 09:32
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [876/935 of this run] ['psodoefedrin hidrokloriir'] OROFEN COLD & FLU 200 mg /30 mg Film Kap  (started 19m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2583/2647   97.6%  ~6h 19m left       356s/item  5723 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 09:39

```
sahte_oncul progress   2026-12-09 09:39:46

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [464/1558 of this run] 796f146464d9 I: Oral streptokoklar ve S. gallolyticus kaynaklı NVE'li   (started 13m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1650/2746   60.1%  ~10d 4h left       803s/item
  output    4744 questions, 4574 passed the judge (96%)
  overall   ~10d 4h left, around Sat 19 Dec 14:14
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [879/935 of this run] ['linestrenol'] ORGAMETRİL 5 mg tablet.  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2586/2647   97.7%  ~6h 25m left       379s/item  5731 use cases, 83 failed number check
  generate  [..............................]     4/2614    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 10:09

```
sahte_oncul progress   2026-12-09 10:09:53

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [466/1558 of this run] 19969eeb1e09 I: Ağız streptokokları ve S. gallolyticus kaynaklı NVE'si  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1652/2746   60.2%  ~10d 5h left       806s/item
  output    4750 questions, 4580 passed the judge (96%)
  overall   ~10d 5h left, around Sat 19 Dec 15:11
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [884/935 of this run] ['pimekrolimus'] ELİDEL %1 krem  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2591/2647   97.9%  ~5h 58m left       384s/item  5741 use cases, 86 failed number check
  generate  [..............................]     4/2613    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 10:40

```
sahte_oncul progress   2026-12-09 10:39:59

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [469/1558 of this run] 588dc57030af I: (Flu) kloksasilin 12 g/gün i.v. 4-6 dozda önerilir.  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1655/2746   60.3%  ~10d 3h left       804s/item
  output    4759 questions, 4589 passed the judge (96%)
  overall   ~10d 3h left, around Sat 19 Dec 14:12
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [892/935 of this run] ['flumetazon pivalat', 'kliokinol'] LOCACORTENE VİOFORME 0,2mg/g + 30m  (started 35s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [#############################.]  2599/2647   98.2%  ~4h 57m left       371s/item  5756 use cases, 86 failed number check
  generate  [..............................]     4/2613    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 11:10

```
sahte_oncul progress   2026-12-09 11:10:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [472/1558 of this run] 669e6d1da1e1 I: Gentamicin 3 mg/kg/gün i.v. veya i.m. 1 (tercihen) vey  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1658/2746   60.4%  ~9d 23h left       794s/item
  output    4768 questions, 4598 passed the judge (96%)
  overall   ~9d 23h left, around Sat 19 Dec 11:02
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [897/935 of this run] ['fluokortolon kaproat', 'fluokortolon pivalat', 'sinkokain'] ULTRAPRO  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2604/2647   98.4%  ~4h 33m left       381s/item  5767 use cases, 86 failed number check
  generate  [..............................]     4/2613    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 11:40

```
sahte_oncul progress   2026-12-09 11:40:13

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [474/1558 of this run] 976f1d173f2c I: Sefazolin 100 mg/kg/gün i.v. 3-4 dozda, maksimum 6 g/g  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1660/2746   60.5%  ~10d 0h left       798s/item
  output    4774 questions, 4604 passed the judge (96%)
  overall   ~10d 0h left, around Sat 19 Dec 12:20
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [904/935 of this run] ['ondansetron dihidrata'] LAUFRAN 8 mg/4 mL IV/IM enjeksiyonluk çözelt  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2611/2647   98.6%  ~3h 42m left       372s/item  5782 use cases, 89 failed number check
  generate  [..............................]     4/2613    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 12:10

```
sahte_oncul progress   2026-12-09 12:10:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [477/1558 of this run] 23a9e68305ce I: Vancomisin 30-60 mg/kg/day i.v. 2-3 dozda önerilir.  (started 11s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1663/2746   60.6%  ~10d 4h left       813s/item
  output    4783 questions, 4613 passed the judge (96%)
  overall   ~10d 4h left, around Sat 19 Dec 16:42
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [909/935 of this run] ['klorür cl-'] PHOXILIUM 1,2 mmol/L fosfatlı hemodiyaliz/hemofiltrasyo  (started 8m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2616/2647   98.8%  ~3h 13m left       374s/item  5791 use cases, 89 failed number check
  generate  [..............................]     4/2613    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 12:40

```
sahte_oncul progress   2026-12-09 12:40:26

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [479/1558 of this run] 8a918f70cbf7 I: Rifampin 900-1200 mg/gün i.v. veya oral olarak 2 veya   (started 9m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1665/2746   60.6%  ~10d 1h left       806s/item
  output    4789 questions, 4619 passed the judge (96%)
  overall   ~10d 1h left, around Sat 19 Dec 14:39
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [915/935 of this run] ['klortalidon', 'ler atenolol'] TENORETİC 100 mg/25 mg film kaplı tabl  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2622/2647   99.1%  ~2h 37m left       378s/item  5804 use cases, 92 failed number check
  generate  [..............................]     4/2612    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 13:10

```
sahte_oncul progress   2026-12-09 13:10:33

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [482/1558 of this run] dc4e0ebe3784 I: Ampicillin 200–300 mg/kg/day i.v. 4–6 dozda, maksimum   (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1668/2746   60.7%  ~10d 0h left       802s/item
  output    4797 questions, 4626 passed the judge (96%)
  overall   ~10d 0h left, around Sat 19 Dec 13:16
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [921/935 of this run] ['amlodipin', 'nebivolol'] AMLONEB 10/2,5 mg tablet  (started 12s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2628/2647   99.3%  ~2h 00m left       381s/item  5814 use cases, 92 failed number check
  generate  [..............................]     4/2612    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 13:40

```
sahte_oncul progress   2026-12-09 13:40:39

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [484/1558 of this run] 5355c4c7cd06 I: Gentamicin 3 mg/kg/day i.v. veya i.m. olarak 3 eşit do  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1670/2746   60.8%  ~10d 0h left       804s/item
  output    4803 questions, 4632 passed the judge (96%)
  overall   ~10d 0h left, around Sat 19 Dec 13:51
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    extract [928/935 of this run] ['dekstroz anhidrit', 'sodyum'] 1/2 İZOTONİK SODYUM KLORÜR İZOTONİK DE  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2635/2647   99.5%  ~1h 02m left       310s/item  5824 use cases, 92 failed number check
  generate  [..............................]     4/2612    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 14:10

```
sahte_oncul progress   2026-12-09 14:10:46

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [488/1558 of this run] 9d3a242f8c60 I: Gentamisin 3 mg/kg/gün i.v. veya i.m. olarak 1 dozda ö  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1674/2746   61.0%  ~9d 18h left       788s/item
  output    4815 questions, 4644 passed the judge (96%)
  overall   ~9d 18h left, around Sat 19 Dec 08:46
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [1/2603 of this run] ['losartan'] LOSARTİL® 100 mg film kaplı tablet: 3 use cases  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ETA ?
  note      4 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 14:40

```
sahte_oncul progress   2026-12-09 14:40:53

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [490/1558 of this run] f6e08b928d35 I: Seftriakson 100 mg/kg i.v. 2 dozda önerilir.  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1676/2746   61.0%  ~9d 23h left       805s/item
  output    4821 questions, 4650 passed the judge (96%)
  overall   ~9d 23h left, around Sat 19 Dec 14:00
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [6/2603 of this run] ['empagliflozin', 'metformin'] EMPACROS MET 5mg/1000 mg film kaplı tab  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~12d 11h left      413s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~12d 11h left, around Tue 22 Dec 02:21
  note      9 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 15:11

```
sahte_oncul progress   2026-12-09 15:10:59

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [492/1558 of this run] e099439b3a47 I: Amoksisilin 12 g/gün i.v. 4–6 dozda önerilir.  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1678/2746   61.1%  ~9d 23h left       807s/item
  output    4827 questions, 4656 passed the judge (96%)
  overall   ~9d 23h left, around Sat 19 Dec 14:33
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [8/2603 of this run] ['lenalidomid'] KOMPLİA 10 mg sert kapsül: 3 use cases  (started 11m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~14d 5h left       471s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14d 5h left, around Wed 23 Dec 20:34
  note      11 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 15:41

```
sahte_oncul progress   2026-12-09 15:41:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [494/1558 of this run] 110ca34d0b0b I: Seftriakson 4 g/gün i.v. veya i.m. 2 dozda önerilir.  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1680/2746   61.2%  ~9d 21h left       802s/item
  output    4833 questions, 4662 passed the judge (96%)
  overall   ~9d 21h left, around Sat 19 Dec 13:14
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [12/2603 of this run] ['pantoprazol'] PROTECH 20 mg Enterik Kaplı Tablet: 3 use cases  (started 58s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 17h left      521s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 17h left, around Fri 25 Dec 09:01
  note      15 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 16:11

```
sahte_oncul progress   2026-12-09 16:11:13

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [496/1558 of this run] e24adbb415bd I: Gentamisin 3 mg/kg/gün i.v. veya i.m. olarak 1 dozda ö  (started 16m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1682/2746   61.3%  ~9d 10h left       767s/item
  output    4839 questions, 4668 passed the judge (96%)
  overall   ~9d 10h left, around Sat 19 Dec 02:50
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [15/2603 of this run] ['brekspiprazol'] REBEXİP 1 mg film kaplı tablet: 3 use cases  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 9h left       510s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 9h left, around Fri 25 Dec 01:52
  note      18 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 16:41

```
sahte_oncul progress   2026-12-09 16:41:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [498/1558 of this run] 9a9cf1c2b2db I: Fosfomisin 12 g/gün i.v. 4 dozda önerilir.  (started 11m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1684/2746   61.3%  ~9d 7h left        758s/item
  output    4845 questions, 4674 passed the judge (96%)
  overall   ~9d 7h left, around Sat 19 Dec 00:10
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [19/2603 of this run] ['metilfenidat'] MEDİKİNET® 10 mg değiştirilmiş salımlı kapsül: 2 use   (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 10h left      512s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 10h left, around Fri 25 Dec 03:29
  note      22 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 17:11

```
sahte_oncul progress   2026-12-09 17:11:26

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [502/1558 of this run] 383c052f987d I: Ampisilin 200–300 mg/kg/gün i.v. 4–6 dozda, günde en f  (started 49s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1688/2746   61.5%  ~9d 6h left        756s/item
  output    4857 questions, 4686 passed the judge (96%)
  overall   ~9d 6h left, around Fri 18 Dec 23:14
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [23/2603 of this run] ['apremilast'] LEDEZLA 30 mg film kaplı tablet: 2 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 5h left       504s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 5h left, around Thu 24 Dec 22:38
  note      26 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 17:41

```
sahte_oncul progress   2026-12-09 17:41:33

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [504/1558 of this run] f45ba77b649a I: Ceftaroline 24–36 mg/kg/gün, 3 doza bölünerek önerilir  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1690/2746   61.5%  ~9d 4h left        753s/item
  output    4863 questions, 4692 passed the judge (96%)
  overall   ~9d 4h left, around Fri 18 Dec 22:26
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [27/2603 of this run] ['kapesitabin'] KAPEDA 150 mg film kaplı tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 0h left       497s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 0h left, around Thu 24 Dec 18:09
  note      30 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 18:11

```
sahte_oncul progress   2026-12-09 18:11:40

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [506/1558 of this run] b7a6909922c8 I: Vancomisin 30 mg/kg/gün i.v. olarak 2–3 eşit doza bölü  (started 8m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##################............]  1692/2746   61.6%  ~9d 1h left        742s/item
  output    4869 questions, 4698 passed the judge (96%)
  overall   ~9d 1h left, around Fri 18 Dec 19:32
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [30/2603 of this run] ['azasitidin'] AZADİN 100 mg SC enjeksiyonluk süspansiyon için toz içe  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~14d 22h left      495s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14d 22h left, around Thu 24 Dec 16:50
  note      33 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 18:41

```
sahte_oncul progress   2026-12-09 18:41:46

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [509/1558 of this run] 1fc80bd8ca94 I: AF ile ilişkili semptomların etkisinin, ortak karar ve  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1695/2746   61.7%  ~9d 1h left        744s/item
  output    4878 questions, 4707 passed the judge (96%)
  overall   ~9d 1h left, around Fri 18 Dec 19:57
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [33/2603 of this run] ['remifentanil'] OPIVA 2 mg IV enjeksiyonluk çözelti hazırlamak için l  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 7h left       508s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 8h left, around Fri 25 Dec 02:56
  note      36 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 19:11

```
sahte_oncul progress   2026-12-09 19:11:53

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [512/1558 of this run] 9385d8415ea3 I: AF-CARE ilkelerine göre hasta odaklı yönetime erişim,   (started 56s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1698/2746   61.8%  ~8d 23h left       741s/item
  output    4887 questions, 4715 passed the judge (96%)
  overall   ~8d 23h left, around Fri 18 Dec 18:49
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [38/2603 of this run] ['fonksiyonel', 'steril', 'yaklaşık'] LUNGZYME 500 mg IV infüzyonluk ç  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~14d 21h left      493s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14d 21h left, around Thu 24 Dec 16:52
  note      41 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 19:42

```
sahte_oncul progress   2026-12-09 19:42:00

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [513/1558 of this run] 522cb897ab57 I: Risk faktörlerinin ve komorbiditelerin tanımlanması ve  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1699/2746   61.9%  ~9d 0h left        745s/item
  output    4890 questions, 4718 passed the judge (96%)
  overall   ~9d 0h left, around Fri 18 Dec 20:29
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [42/2603 of this run] ['adapalen'] PODALEN % 0.1 / % 2.5 jel: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~14d 19h left      491s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14d 20h left, around Thu 24 Dec 15:54
  note      45 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 20:12

```
sahte_oncul progress   2026-12-09 20:12:07

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [516/1558 of this run] f80b5f31bb39 I: HF ve bozulmuş LVEF'ye sahip AF hastalarında, semptoml  (started 8m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1702/2746   62.0%  ~8d 16h left       720s/item
  output    4898 questions, 4725 passed the judge (96%)
  overall   ~8d 16h left, around Fri 18 Dec 13:08
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [45/2603 of this run] ['amoksisilin', 'klavulanik asit'] CROXİLEX®-BID 400/57 mg fort oral s  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 1h left       499s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 1h left, around Thu 24 Dec 22:02
  note      48 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 20:42

```
sahte_oncul progress   2026-12-09 20:42:13

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [519/1558 of this run] e15383aed9c6 I: AF'li fazla kilolu ve obez bireylerde semptomları ve A  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1705/2746   62.1%  ~8d 17h left       723s/item
  output    4907 questions, 4734 passed the judge (96%)
  overall   ~8d 17h left, around Fri 18 Dec 13:46
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [47/2603 of this run] ['pregabalin'] LYRICA® 20 mg/ml oral çözelti: 3 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 10h left      512s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 11h left, around Fri 25 Dec 07:48
  note      50 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 21:12

```
sahte_oncul progress   2026-12-09 21:12:20

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [521/1558 of this run] 665597a8e05e I: Alkol tüketiminin haftada ≤3 standart içki (≤30 gram a  (started 11m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1707/2746   62.2%  ~8d 17h left       724s/item
  output    4913 questions, 4740 passed the judge (96%)
  overall   ~8d 17h left, around Fri 18 Dec 14:15
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [51/2603 of this run] ['aşağıdakileri'] AREXVY-GSK 0,5 ml IM enjeksiyonluk süspansiyon hazır  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 6h left       507s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 7h left, around Fri 25 Dec 04:22
  note      54 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 21:42

```
sahte_oncul progress   2026-12-09 21:42:27

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [524/1558 of this run] 57e76fb29a7a I: CHA₂DS₂-VAScore 2 veya daha yüksek, oral antikoagülasy  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1710/2746   62.3%  ~8d 16h left       725s/item
  output    4922 questions, 4749 passed the judge (96%)
  overall   ~8d 16h left, around Fri 18 Dec 14:23
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [54/2603 of this run] ['fondaparinuks'] ARİXTRA® 2,5 mg/0,5 ml Enjeksiyonluk Çözelti: 3 use   (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 14h left      517s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 14h left, around Fri 25 Dec 12:06
  note      57 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 22:12

```
sahte_oncul progress   2026-12-09 22:12:34

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [526/1558 of this run] 6f846725e787 I: AF'li hastalarda, uygun hastalarda antikoagülasyonun b  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1712/2746   62.3%  ~8d 17h left       730s/item
  output    4928 questions, 4755 passed the judge (96%)
  overall   ~8d 17h left, around Fri 18 Dec 15:50
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [57/2603 of this run] ['flukonazol'] CANDİNAZOL 150 mg sert kapsül: 3 use cases  (started 8m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 17h left      521s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 17h left, around Fri 25 Dec 15:56
  note      60 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 22:42

```
sahte_oncul progress   2026-12-09 22:42:40

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [529/1558 of this run] 66d2fe755110 I: İskemik inme ve tromboemboliyi önlemek amacıyla, mekan  (started 8m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1715/2746   62.5%  ~8d 15h left       725s/item
  output    4936 questions, 4763 passed the judge (96%)
  overall   ~8d 15h left, around Fri 18 Dec 14:20
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [61/2603 of this run] ['l-alanil-l-glutamin', 'ph değeri'] ALANİVEN® %20 IV infüzyonluk çöze  (started 49s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 11h left      514s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 12h left, around Fri 25 Dec 10:57
  note      64 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 23:12

```
sahte_oncul progress   2026-12-09 23:12:47

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [533/1558 of this run] 9d7d357e3fde III: AF hastalarında iskemik inme veya tromboemboliyi önl  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1719/2746   62.6%  ~8d 8h left        702s/item
  output    4948 questions, 4775 passed the judge (97%)
  overall   ~8d 8h left, around Fri 18 Dec 07:34
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [65/2603 of this run] ['kalsiyum karbonat'] EFERCAL 1000 mg efervesan tablet: 3 use cases  (started 54s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15d 12h left      514s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~15d 12h left, around Fri 25 Dec 11:37
  note      68 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-09 23:42

```
sahte_oncul progress   2026-12-09 23:42:54

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [538/1558 of this run] b4001a258daa III: AF'li hastalarda antikoagülasyonun az kullanılmasını  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1724/2746   62.8%  ~8d 3h left        689s/item
  output    4962 questions, 4787 passed the judge (96%)
  overall   ~8d 3h left, around Fri 18 Dec 03:23
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [73/2603 of this run] ['erdafitinib'] BALVERSA 3 mg film kaplı tablet: 1 use cases  (started 57s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~14d 4h left       471s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14d 5h left, around Thu 24 Dec 05:01
  note      76 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 00:13

```
sahte_oncul progress   2026-12-10 00:13:01

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [545/1558 of this run] 2ecf45f7a2d8 I: AF ve atrial flutter için planlanan kardiyoversiyondan  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1731/2746   63.0%  ~7d 3h left        609s/item
  output    4983 questions, 4808 passed the judge (96%)
  overall   ~7d 3h left, around Thu 17 Dec 03:50
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [83/2603 of this run] ['biotin'] BİOSHİNE 5000 mcg sert kapsül: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~12d 3h left       403s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~12d 4h left, around Tue 22 Dec 04:29
  note      86 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 00:43

```
sahte_oncul progress   2026-12-10 00:43:08

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [551/1558 of this run] 7b52e44eee6d I: Ağır sol ventrikül hipertrofisi, HFrEF veya koroner ar  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1737/2746   63.3%  ~6d 10h left       552s/item
  output    5000 questions, 4825 passed the judge (96%)
  overall   ~6d 10h left, around Wed 16 Dec 11:32
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [92/2603 of this run] ['bosutinib'] BOSULİF® 400 mg film kaplı tablet: 2 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~10d 21h left      362s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~10d 22h left, around Sun 20 Dec 22:53
  note      95 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 01:13

```
sahte_oncul progress   2026-12-10 01:13:15

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [555/1558 of this run] 5d402a8bdd19 I: Uzun süreli ritim kontrolü gerektiren AF hastalarında   (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1741/2746   63.4%  ~6d 4h left        532s/item
  output    5010 questions, 4834 passed the judge (96%)
  overall   ~6d 4h left, around Wed 16 Dec 05:52
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [100/2603 of this run] ['dakikada', 'imigluseraz'] CEREZYME 400 U/10 mL infüzyonluk konsantre  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~8d 23h left       297s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~8d 23h left, around Sat 19 Dec 00:46
  note      103 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 01:43

```
sahte_oncul progress   2026-12-10 01:43:22

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [561/1558 of this run] 630e62b1d30a I: Yüksek tromboembolik riskli AF hastalarında, peri-pros  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1747/2746   63.6%  ~5d 11h left       472s/item
  output    5027 questions, 4849 passed the judge (96%)
  overall   ~5d 11h left, around Tue 15 Dec 12:47
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [108/2603 of this run] ['kolşisin'] COLCHICUM DISPERT® 0,5 mg Film Kaplı Tablet: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~7d 12h left       249s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~7d 12h left, around Thu 17 Dec 14:25
  note      111 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 02:13

```
sahte_oncul progress   2026-12-10 02:13:29

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [567/1558 of this run] da86c384c7c6 I: Cerrahi ablasyon uygulanan hastalarda sol atriyal trom  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1753/2746   63.8%  ~4d 20h left       423s/item
  output    5045 questions, 4866 passed the judge (96%)
  overall   ~4d 20h left, around Mon 14 Dec 23:00
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [117/2603 of this run] ['deksketoprofen', 'tiyokolşikosid'] FLEXMUS 25 mg/8 mg efervesan tabl  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 4h left        205s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 5h left, around Wed 16 Dec 07:19
  note      120 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 02:43

```
sahte_oncul progress   2026-12-10 02:43:36

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [572/1558 of this run] 8090c57bc572 I: Kardiyak cerrahi sonrası postoperatif AF'yi önlemek iç  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1758/2746   64.0%  ~4d 12h left       394s/item
  output    5060 questions, 4881 passed the judge (96%)
  overall   ~4d 12h left, around Mon 14 Dec 14:46
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [126/2603 of this run] ['didrogesteron'] DUPHASTON® 10 mg film kaplı tablet: 3 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 1h left        201s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 2h left, around Wed 16 Dec 04:44
  note      129 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 03:13

```
sahte_oncul progress   2026-12-10 03:13:43

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [579/1558 of this run] 758209d40c4b I: Atrial flutter'de tromboembolik riski yüksek hastalard  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1765/2746   64.3%  ~3d 17h left       330s/item
  output    5080 questions, 4901 passed the judge (96%)
  overall   ~3d 17h left, around Sun 13 Dec 21:05
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [136/2603 of this run] ['etanersept'] ENBREL® 25 mg/0,5 ml SC enjeksiyonluk çözelti için kull  (started 55s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 6h left        208s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 6h left, around Wed 16 Dec 10:01
  note      139 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 03:43

```
sahte_oncul progress   2026-12-10 03:43:50

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [585/1558 of this run] 49e0e5ad2bca I: AF'yi önlemek için, haftada 150–300 min orta yoğunlukt  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1771/2746   64.5%  ~3d 12h left       313s/item
  output    5098 questions, 4918 passed the judge (96%)
  overall   ~3d 12h left, around Sun 13 Dec 16:35
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [145/2603 of this run] ['seftriakson'] CEPHAXON 1 g IM enjeksiyonluk çözelti hazırlamak için   (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 2h left        202s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 2h left, around Wed 16 Dec 06:05
  note      148 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 04:13

```
sahte_oncul progress   2026-12-10 04:13:57

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [592/1558 of this run] 66e68bacdf5a I: Risk faktörlerinin ve komorbiditelerin tanımlanması ve  (started 19s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1778/2746   64.7%  ~3d 10h left       307s/item
  output    5119 questions, 4938 passed the judge (96%)
  overall   ~3d 10h left, around Sun 13 Dec 14:50
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [155/2603 of this run] ['melfalan'] MELFAROM 50 mg enjeksiyonluk/infüzyonluk çözelti hazırlam  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 20h left       195s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Wed 16 Dec 01:28
  note      158 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 04:44

```
sahte_oncul progress   2026-12-10 04:44:04

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [596/1558 of this run] c27f8148a2e9 I: Sodyum-glukoz kotransporter-2 inhibitörleri, HF ve AF   (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###################...........]  1782/2746   64.9%  ~3d 14h left       322s/item
  output    5130 questions, 4947 passed the judge (96%)
  overall   ~3d 14h left, around Sun 13 Dec 19:02
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [163/2603 of this run] ['amlodipin', 'hidroklorotiyazid', 'olmesartan'] EXCALİBA® PLUS 40 mg/  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 23h left       199s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 0h left, around Wed 16 Dec 05:02
  note      166 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 05:14

```
sahte_oncul progress   2026-12-10 05:14:11

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [604/1558 of this run] b98d5c1a68f1 I: Oral antikoagülasyon, AF ve hipertrofik kardiyomiyopat  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1790/2746   65.2%  ~3d 7h left        298s/item
  output    5153 questions, 4969 passed the judge (96%)
  overall   ~3d 7h left, around Sun 13 Dec 12:14
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [171/2603 of this run] ['alfa lipoik asit'] ALFALİPAL 600 Film Kaplı Tablet: 1 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       196s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Wed 16 Dec 03:38
  note      174 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 05:44

```
sahte_oncul progress   2026-12-10 05:44:18

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [611/1558 of this run] f0550542ccf3 III: DOAC tedavisinde azaltılmış doz, hastalar DOAC'a özg  (started 41s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1797/2746   65.4%  ~3d 5h left        294s/item
  output    5173 questions, 4989 passed the judge (96%)
  overall   ~3d 5h left, around Sun 13 Dec 11:14
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [183/2603 of this run] ['dekspantenol', 'lidokain', 'mepiramin'] SOLERAT %1,5+%1,5+%5 jel: 3   (started 34s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 18h left       191s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 18h left, around Wed 16 Dec 00:10
  note      186 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 06:14

```
sahte_oncul progress   2026-12-10 06:14:25

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [617/1558 of this run] 3ffa61c85104 III: AF'li hastalarda, antikoagülasyonun az kullanılmasın  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1803/2746   65.7%  ~3d 4h left        292s/item
  output    5190 questions, 5005 passed the judge (96%)
  overall   ~3d 4h left, around Sun 13 Dec 10:50
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [192/2603 of this run] ['flurbiprofen'] FLURİDİN® jel: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 20h left       194s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Wed 16 Dec 03:23
  note      195 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 06:44

```
sahte_oncul progress   2026-12-10 06:44:32

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [624/1558 of this run] 4180fe9d83c2 I: AF ve atrial flutter için planlanan kardiyoversiyondan  (started 22s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1810/2746   65.9%  ~3d 1h left        282s/item
  output    5210 questions, 5024 passed the judge (96%)
  overall   ~3d 1h left, around Sun 13 Dec 08:00
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [203/2603 of this run] ['feniramidol'] SELAMİDOL 800 mg/3 mL IM enjeksiyonluk çözelti: 1 use   (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 15h left       187s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 15h left, around Tue 15 Dec 22:30
  note      206 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 07:14

```
sahte_oncul progress   2026-12-10 07:14:39

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [631/1558 of this run] e05618968a5a III: Sinüs nodu disfonksiyonu, atrioventriküler iletim bo  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1817/2746   66.2%  ~2d 23h left       278s/item
  output    5231 questions, 5045 passed the judge (96%)
  overall   ~2d 23h left, around Sun 13 Dec 07:01
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [213/2603 of this run] ['tiotropium'] TİOUMİT 18 mcg inhalasyon için toz içeren kapsül: 1 use  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 11h left       181s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 11h left, around Tue 15 Dec 18:35
  note      216 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 07:44

```
sahte_oncul progress   2026-12-10 07:44:46

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [637/1558 of this run] 49672e8f2c15 I: Paroksismal veya persistan AF'de antiaritmik ilaç teda  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1823/2746   66.4%  ~3d 0h left        281s/item
  output    5247 questions, 5060 passed the judge (96%)
  overall   ~3d 0h left, around Sun 13 Dec 07:48
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [223/2603 of this run] ['kladribin'] EkOnaylananKBmetni_c4d8d54a-c8cd-4774-b75d-dbeaf6f3f1d1.  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 6h left        175s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 7h left, around Tue 15 Dec 15:02
  note      226 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 08:14

```
sahte_oncul progress   2026-12-10 08:14:53

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [642/1558 of this run] 593894eb38ea I: AF ablasyonu sonrası tüm hastalarda, ritim sonucu veya  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1828/2746   66.6%  ~3d 0h left        286s/item
  output    5262 questions, 5075 passed the judge (96%)
  overall   ~3d 0h left, around Sun 13 Dec 09:14
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [231/2603 of this run] ['estradiol', 'norgestrel'] CYCLO-PROGYNOVA® 2 mg+2 mg/0,5 mg kaplı ta  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       185s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Tue 15 Dec 22:15
  note      234 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 08:45

```
sahte_oncul progress   2026-12-10 08:45:00

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [649/1558 of this run] d9d6d9c24b13 I: Komplikasyonsuz PCI uygulanan AF'li ACS hastalarında,   (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1835/2746   66.8%  ~2d 21h left       275s/item
  output    5282 questions, 5095 passed the judge (96%)
  overall   ~2d 21h left, around Sun 13 Dec 06:20
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [238/2603 of this run] ['siprofloksasin'] ROFLAZİN 500 mg Film Kaplı Tablet: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 20h left       193s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 20h left, around Wed 16 Dec 05:05
  note      241 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 09:15

```
sahte_oncul progress   2026-12-10 09:15:07

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [654/1558 of this run] e56606f97f0d I: AF için uzamış monitorizasyon, ESUS hastalarında AF te  (started 50s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1840/2746   67.0%  ~3d 0h left        290s/item
  output    5297 questions, 5110 passed the judge (96%)
  overall   ~3d 0h left, around Sun 13 Dec 10:09
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [245/2603 of this run] ['nikotin', 'nikotin iletir'] NICORETTE QUICKMIST 1 mg/sprey meyveli o  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 8h left        210s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 8h left, around Wed 16 Dec 17:58
  note      248 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 09:45

```
sahte_oncul progress   2026-12-10 09:45:14

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [660/1558 of this run] 633766acf7ba I: AF tanısının kesin olarak konulması ve uygun yönetimin  (started 37s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1846/2746   67.2%  ~3d 1h left        294s/item
  output    5314 questions, 5126 passed the judge (96%)
  overall   ~3d 1h left, around Sun 13 Dec 11:10
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [254/2603 of this run] ['insülin'] TOUJEO 300 U/mL SoloStar SC enjeksiyonluk çözelti içeren k  (started 12s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 12h left       216s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 12h left, around Wed 16 Dec 22:25
  note      257 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 10:15

```
sahte_oncul progress   2026-12-10 10:15:21

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [667/1558 of this run] adabfb537665 I: Şüpheli miyokardiyal iskemik kökenli semptomları bildi  (started 24s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1853/2746   67.5%  ~3d 0h left        293s/item
  output    5335 questions, 5145 passed the judge (96%)
  overall   ~3d 0h left, around Sun 13 Dec 10:53
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [264/2603 of this run] ['linezolid'] MULTİFLEX LİNEZOSEL 2 mg/ml i.v. infüzyon çözeltisi: 3 u  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 10h left       213s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 10h left, around Wed 16 Dec 21:03
  note      267 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 10:45

```
sahte_oncul progress   2026-12-10 10:45:28

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [673/1558 of this run] cd535f227003 I: Tam kan sayımı (hemoglobin dahil) önerilir.  (started 22s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1859/2746   67.7%  ~3d 0h left        293s/item
  output    5352 questions, 5162 passed the judge (96%)
  overall   ~3d 0h left, around Sun 13 Dec 11:00
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [277/2603 of this run] ['apomorfin hidroklorüre'] EPAMOR 100mg/20 mL SC infüzyonluk çözelti:   (started 12s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 1h left        200s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 1h left, around Wed 16 Dec 12:09
  note      280 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 11:15

```
sahte_oncul progress   2026-12-10 11:15:35

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [679/1558 of this run] bd2ff77adf16 I: Dinlenme transtorasik ekokardiyografisi, LVEF, volümle  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1865/2746   67.9%  ~3d 0h left        296s/item
  output    5370 questions, 5179 passed the judge (96%)
  overall   ~3d 0h left, around Sun 13 Dec 11:40
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [285/2603 of this run] ['fenfluramin'] FİNTEPLA 2,2 mg/mL oral çözelti: 2 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 23h left       199s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 0h left, around Wed 16 Dec 11:31
  note      288 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 11:45

```
sahte_oncul progress   2026-12-10 11:45:42

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [684/1558 of this run] 9858cee511fd I: Şüpheli CCS ve obstrüktif CAD için düşük veya orta (>5  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [####################..........]  1870/2746   68.1%  ~3d 1h left        302s/item
  output    5383 questions, 5191 passed the judge (96%)
  overall   ~3d 1h left, around Sun 13 Dec 13:10
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [295/2603 of this run] ['kafein', 'parasetamol'] GRİPAL 500 mg/30 mg tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 10h left       180s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 10h left, around Tue 15 Dec 22:26
  note      298 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 12:15

```
sahte_oncul progress   2026-12-10 12:15:49

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [691/1558 of this run] 89b98de8fb7a I: PET veya SPECT miyokardiyal perfüzyon görüntülemesi iç  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1877/2746   68.4%  ~2d 22h left       292s/item
  output    5403 questions, 5210 passed the judge (96%)
  overall   ~2d 22h left, around Sun 13 Dec 10:39
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [303/2603 of this run] ['progesteron'] PROLUTEX® 25 mg Enjeksiyonluk Çözelti: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 11h left       182s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 12h left, around Wed 16 Dec 00:26
  note      306 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 12:45

```
sahte_oncul progress   2026-12-10 12:45:56

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [696/1558 of this run] 6c8f207ce773 I: Kardiyolog tarafından klinik değerlendirme sonrasında,  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1882/2746   68.5%  ~3d 0h left        302s/item
  output    5418 questions, 5225 passed the judge (96%)
  overall   ~3d 0h left, around Sun 13 Dec 13:16
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [312/2603 of this run] ['tolvaptan'] SAMSCA 30 mg tablet: 2 use cases  (started 50s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 15h left       187s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 15h left, around Wed 16 Dec 04:19
  note      315 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 13:16

```
sahte_oncul progress   2026-12-10 13:16:04

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [702/1558 of this run] e2b7b5db6e54 I: Düşük veya orta (>5%–50%) ön test olasılığı olan birey  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1888/2746   68.8%  ~2d 22h left       296s/item
  output    5435 questions, 5241 passed the judge (96%)
  overall   ~2d 22h left, around Sun 13 Dec 11:54
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [321/2603 of this run] ['klorfeniramin', 'oksolamin', 'parasetamol', 'psödoefedrin'] KATARİN   (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 21h left       196s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Wed 16 Dec 11:13
  note      324 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 13:46

```
sahte_oncul progress   2026-12-10 13:46:11

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [707/1558 of this run] 1636c4fad264 I: Yüksek advers olay riskine sahip bireyleri belirlemek   (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1893/2746   68.9%  ~3d 1h left        309s/item
  output    5450 questions, 5255 passed the judge (96%)
  overall   ~3d 1h left, around Sun 13 Dec 14:57
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [333/2603 of this run] ['deksketoprofen’e'] ZİRVEN 50 mg/2 mL Enjeksiyonluk Çözelti İçeren Am  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       189s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Wed 16 Dec 06:40
  note      336 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 14:16

```
sahte_oncul progress   2026-12-10 14:16:18

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [714/1558 of this run] 7ae861eb8c1c I: Bireysel hasta ihtiyaçlarına göre uyarlanmış CVD riski  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1900/2746   69.2%  ~2d 22h left       299s/item
  output    5469 questions, 5274 passed the judge (96%)
  overall   ~2d 22h left, around Sun 13 Dec 12:33
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [344/2603 of this run] ['brimonidin', 'timolol'] BRİMO-TİM 2 mg+5 mg/mL steril göz damlası, ç  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       185s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Wed 16 Dec 04:20
  note      347 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 14:46

```
sahte_oncul progress   2026-12-10 14:46:25

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [720/1558 of this run] 9802e2de9a4e I: CCS olan çoğu hastada kalp hızını ve semptomları kontr  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1906/2746   69.4%  ~2d 23h left       307s/item
  output    5486 questions, 5291 passed the judge (96%)
  overall   ~2d 23h left, around Sun 13 Dec 14:23
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [353/2603 of this run] ['dopamin'] PREDOPAM 50 mg/ 5 ml İ.V. İnfüzyon İçin Konsantre Çözelti   (started 56s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 10h left       181s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 11h left, around Wed 16 Dec 02:04
  note      356 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 15:16

```
sahte_oncul progress   2026-12-10 15:16:32

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [726/1558 of this run] 872c1133b59a I: Hastanın hedefi, statinin maksimum tolere edilen dozuy  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1912/2746   69.6%  ~2d 21h left       299s/item
  output    5503 questions, 5308 passed the judge (96%)
  overall   ~2d 21h left, around Sun 13 Dec 12:29
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [364/2603 of this run] ['laktüloz'] LAXAMOT 667 mg/ml şurup: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 5h left        173s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 5h left, around Tue 15 Dec 20:50
  note      367 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 15:46

```
sahte_oncul progress   2026-12-10 15:46:39

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [731/1558 of this run] c732b7f2ea06 I: CCS hastalarında, hipertansiyon, diyabet veya kalp yet  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1917/2746   69.8%  ~2d 22h left       307s/item
  output    5518 questions, 5322 passed the judge (96%)
  overall   ~2d 22h left, around Sun 13 Dec 14:34
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [373/2603 of this run] ['simvastatin'] ZOVATİN ® 10 mg film tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 6h left        175s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 6h left, around Tue 15 Dec 22:27
  note      376 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 16:16

```
sahte_oncul progress   2026-12-10 16:16:47

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [735/1558 of this run] 606b7dcd91dc I: Düşük cerrahi riskli ve uygun anatomili CCS hastaların  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1921/2746   70.0%  ~3d 1h left        320s/item
  output    5530 questions, 5332 passed the judge (96%)
  overall   ~3d 1h left, around Sun 13 Dec 17:30
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [382/2603 of this run] ['aripiprazol'] ABİZOL EASYTAB 15 mg ağızda dağılan tablet: 3 use case  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       184s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 13h left, around Wed 16 Dec 05:39
  note      385 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 16:46

```
sahte_oncul progress   2026-12-10 16:46:54

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [740/1558 of this run] 5423942fad7e I: CCS hastalarında, proksimal LAD'yi içeren, PCI'ye daha  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1926/2746   70.1%  ~3d 3h left        332s/item
  output    5544 questions, 5344 passed the judge (96%)
  overall   ~3d 3h left, around Sun 13 Dec 20:30
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [392/2603 of this run] ['metoklopramid'] PRİMPERAN İ.M.lİ.V. 10 mg/2 ml ampul: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       185s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Wed 16 Dec 07:10
  note      395 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 17:17

```
sahte_oncul progress   2026-12-10 17:17:01

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [746/1558 of this run] 5c400068e220 I: 75 yaş ve üzeri yaşlı erişkinlerde, ilaç yan etkilerin  (started 14s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1932/2746   70.4%  ~3d 2h left        329s/item
  output    5562 questions, 5361 passed the judge (96%)
  overall   ~3d 2h left, around Sun 13 Dec 19:42
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [403/2603 of this run] ['desmopressine', 'octostım'] OCTOSTIM 15 mcg/ml IV/SC enjeksiyon için  (started 8s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 11h left       182s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 11h left, around Wed 16 Dec 05:09
  note      406 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 17:47

```
sahte_oncul progress   2026-12-10 17:47:08

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [753/1558 of this run] 31d5960265ec I: Sağlıklı bireylerde kardiyovasküler risk faktörlerinin  (started 31s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1939/2746   70.6%  ~2d 23h left       320s/item
  output    5583 questions, 5382 passed the judge (96%)
  overall   ~2d 23h left, around Sun 13 Dec 17:35
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [412/2603 of this run] ['lisinopril'] SİNOPRYL 5 mg tablet: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       185s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Wed 16 Dec 07:50
  note      415 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 18:17

```
sahte_oncul progress   2026-12-10 18:17:16

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [759/1558 of this run] 7fb7e21ffd65 I: Geri dönüşümlü bir nedene (ör. uzun süreli taşikardi v  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1945/2746   70.8%  ~2d 22h left       316s/item
  output    5600 questions, 5399 passed the judge (96%)
  overall   ~2d 22h left, around Sun 13 Dec 16:35
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [422/2603 of this run] ['deksametazon', 'tobramisin'] OFTAMYCİN-DX %0,3 + %0,1 göz damlası, ç  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       185s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Wed 16 Dec 08:46
  note      425 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 18:47

```
sahte_oncul progress   2026-12-10 18:47:23

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [765/1558 of this run] 5d592ae67be4 I: BP ölçümü için doğrulanmış ve kalibre edilmiş bir ciha  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1951/2746   71.0%  ~2d 22h left       319s/item
  output    5618 questions, 5417 passed the judge (96%)
  overall   ~2d 22h left, around Sun 13 Dec 17:15
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [431/2603 of this run] ['sefiksim'] CEPHİX 100 mg/ 5ml Pediatrik Süspansiyon Hazırlamak İçin   (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 12h left       182s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 12h left, around Wed 16 Dec 07:11
  note      434 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 19:17

```
sahte_oncul progress   2026-12-10 19:17:30

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [770/1558 of this run] af381ae9da88 I: Sürekli yönetim için ofis dışı BP ölçümü, tedavi etkil  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1956/2746   71.2%  ~2d 23h left       326s/item
  output    5632 questions, 5431 passed the judge (96%)
  overall   ~2d 23h left, around Sun 13 Dec 18:55
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [440/2603 of this run] ['pemetrekset'] RELİTREXED 100 mg I.V. infüzyonluk çözelti hazırlamada  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 17h left       190s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Wed 16 Dec 13:00
  note      443 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 19:47

```
sahte_oncul progress   2026-12-10 19:47:37

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [777/1558 of this run] 63c34efecc24 I: Artmış CVD riski olan ve tarama ofis BP'si 120–139/70–  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#####################.........]  1963/2746   71.5%  ~2d 20h left       316s/item
  output    5653 questions, 5452 passed the judge (96%)
  overall   ~2d 20h left, around Sun 13 Dec 16:28
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [448/2603 of this run] ['pramipeksol'] PARKYN 0.125 mg tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 20h left       194s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 20h left, around Wed 16 Dec 16:29
  note      451 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 20:17

```
sahte_oncul progress   2026-12-10 20:17:45

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [783/1558 of this run] edeb60a0036a I: Hipertansiyonlu tüm hastalarda 12 derivasyonlu EKG öne  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  1969/2746   71.7%  ~2d 19h left       313s/item
  output    5670 questions, 5469 passed the judge (96%)
  overall   ~2d 19h left, around Sun 13 Dec 15:45
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [456/2603 of this run] ['prednisolon'] PREDNİSOLON Ampul: 3 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 1h left        200s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 1h left, around Wed 16 Dec 21:39
  note      459 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 20:47

```
sahte_oncul progress   2026-12-10 20:47:52

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [790/1558 of this run] 2746f1b6bbb0 I: BP ve CVD riskini azaltmak için stabil ve sağlıklı bir  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  1976/2746   72.0%  ~2d 13h left       288s/item
  output    5689 questions, 5487 passed the judge (96%)
  overall   ~2d 13h left, around Sun 13 Dec 10:19
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [467/2603 of this run] ['delafloksasin meglumin'] QUOFENİX 450 mg tablet: 2 use cases  (started 4s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 1h left        201s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 1h left, around Wed 16 Dec 22:24
  note      470 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 21:18

```
sahte_oncul progress   2026-12-10 21:17:59

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [797/1558 of this run] 960f2e6a206c I: Hastalar için günün en uygun saatinde ilaçların alınma  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  1983/2746   72.2%  ~2d 12h left       284s/item
  output    5710 questions, 5508 passed the judge (96%)
  overall   ~2d 12h left, around Sun 13 Dec 09:25
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [476/2603 of this run] ['isatuximab'] SARCLISA 500 mg/25 ml IV infüzyonluk çözelti hazırlamak  (started 40s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 5h left        206s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 5h left, around Thu 17 Dec 02:57
  note      479 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 21:48

```
sahte_oncul progress   2026-12-10 21:48:07

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [803/1558 of this run] da819cdbbd5c I: Artmış BP ve yeterince yüksek CVD riski olan yetişkinl  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  1989/2746   72.4%  ~2d 12h left       287s/item
  output    5728 questions, 5526 passed the judge (96%)
  overall   ~2d 12h left, around Sun 13 Dec 10:03
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [485/2603 of this run] ['lenakapavir'] SUNLENCA300KBonay_9147a4d4-7f1e-4ae5-8824-999a59bb48c0  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 2h left        202s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 2h left, around Thu 17 Dec 00:27
  note      488 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 22:18

```
sahte_oncul progress   2026-12-10 22:18:14

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [810/1558 of this run] 049fdb2fd369 I: 40 yaşından önce hipertansiyon tanısı konmuş erişkinle  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  1996/2746   72.7%  ~2d 11h left       286s/item
  output    5748 questions, 5546 passed the judge (96%)
  overall   ~2d 11h left, around Sun 13 Dec 09:51
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [494/2603 of this run] ['tiyotepa'] TEPAKIT100kb24.11.2025_01_12_2025.pdf: 2 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 21h left       195s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Wed 16 Dec 19:56
  note      497 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 22:48

```
sahte_oncul progress   2026-12-10 22:48:21

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [816/1558 of this run] 2ea5ace9f36d III: RAS blokerleri gebelik sırasında önerilmez.  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2002/2746   72.9%  ~2d 10h left       284s/item
  output    5766 questions, 5564 passed the judge (96%)
  overall   ~2d 10h left, around Sun 13 Dec 09:32
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [502/2603 of this run] ['roflumilast'] DUSPAS 500 mcg film kaplı tablet: 1 use cases  (started 23s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 1h left        201s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 2h left, around Thu 17 Dec 00:50
  note      505 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 23:18

```
sahte_oncul progress   2026-12-10 23:18:29

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [822/1558 of this run] 09a8f64d92eb I: Prediyabet veya obezitesi olan kişilerde, doğrulanmış   (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2008/2746   73.1%  ~2d 7h left        273s/item
  output    5784 questions, 5581 passed the judge (96%)
  overall   ~2d 7h left, around Sun 13 Dec 07:11
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [511/2603 of this run] ['tiyokolşikosid'] MUSFİXA® 4 mg/2 ml I.M. enjeksiyonluk çözelti: 1 us  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 2h left        203s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 3h left, around Thu 17 Dec 02:25
  note      514 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-10 23:48

```
sahte_oncul progress   2026-12-10 23:48:36

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [829/1558 of this run] 357716ea626f III: Renal arter anjiyoplastisi, hemodinamik olarak anlam  (started 46s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2015/2746   73.4%  ~2d 8h left        277s/item
  output    5805 questions, 5600 passed the judge (96%)
  overall   ~2d 8h left, around Sun 13 Dec 07:59
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [522/2603 of this run] ['bikarbonat', 'glukoz', 'kalsiyum', 'karışım sonrası oluşan', 'karışı  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       197s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 23h left, around Wed 16 Dec 22:57
  note      525 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 00:18

```
sahte_oncul progress   2026-12-11 00:18:44

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [835/1558 of this run] 0a0fe50e9e7b I: Hipertansiyon yönetiminin bir parçası olarak, hastanın  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2021/2746   73.6%  ~2d 7h left        275s/item
  output    5822 questions, 5617 passed the judge (96%)
  overall   ~2d 7h left, around Sun 13 Dec 07:37
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [532/2603 of this run] ['benzil nikotinat', 'etofenamat'] THERMO-DOLİNE %10+%1 krem: 3 use ca  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 17h left       190s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Wed 16 Dec 18:03
  note      535 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 00:48

```
sahte_oncul progress   2026-12-11 00:48:51

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [841/1558 of this run] 64947e210952 I: Tanısal amaçlarla klinik dışı BP ölçümü, özellikle hem  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2027/2746   73.8%  ~2d 7h left        280s/item
  output    5839 questions, 5633 passed the judge (96%)
  overall   ~2d 7h left, around Sun 13 Dec 08:44
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [542/2603 of this run] ['kafein', 'parasetamol', 'propifenazon'] PANALGİNE 300 mg/150 mg/30 m  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 17h left       190s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Wed 16 Dec 18:36
  note      545 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 01:18

```
sahte_oncul progress   2026-12-11 01:18:58

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [848/1558 of this run] 570bc235f215 I: SCORE2, orta veya ağır CKD, yerleşik CVD, HMOD, diabet  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2034/2746   74.1%  ~2d 7h left        283s/item
  output    5860 questions, 5654 passed the judge (96%)
  overall   ~2d 7h left, around Sun 13 Dec 09:11
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [552/2603 of this run] ['atezolizumab'] TECENTRIQ 840 mg/14 mL infüzyonluk çözelti hazırlamak  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 10h left       180s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 10h left, around Wed 16 Dec 11:45
  note      555 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 01:49

```
sahte_oncul progress   2026-12-11 01:49:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [853/1558 of this run] bc53514b00d2 I: Tarama BP ≥160/100 mmHg olduğunda  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2039/2746   74.3%  ~2d 9h left        290s/item
  output    5875 questions, 5668 passed the judge (96%)
  overall   ~2d 9h left, around Sun 13 Dec 10:49
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [562/2603 of this run] ['inhibitörü'] PROLASTIN-C 1000 mg IV infüzyon için liyofilize toz içe  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 7h left        176s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 7h left, around Wed 16 Dec 09:33
  note      565 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 02:19

```
sahte_oncul progress   2026-12-11 02:19:13

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [859/1558 of this run] 4b9a405db6f1 I: Hipertansiyonu olan ve ECG anormallikleri bulunan veya  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2045/2746   74.5%  ~2d 8h left        288s/item
  output    5892 questions, 5685 passed the judge (96%)
  overall   ~2d 8h left, around Sun 13 Dec 10:26
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [569/2603 of this run] ['epoprostenol'] VELETRİ 1,5 mg infüzyonluk çözelti hazırlamak için to  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 15h left       187s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Wed 16 Dec 18:23
  note      572 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 02:49

```
sahte_oncul progress   2026-12-11 02:49:21

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [865/1558 of this run] 6b615278f563 I: BP ve CVD riskini azaltmak için stabil ve sağlıklı BMI  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2051/2746   74.7%  ~2d 9h left        296s/item
  output    5910 questions, 5703 passed the judge (96%)
  overall   ~2d 9h left, around Sun 13 Dec 11:52
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [581/2603 of this run] ['hbs antikor içeriği', 'insan immünoglobulini', 'insan proteini'] ZUT  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       185s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Wed 16 Dec 17:12
  note      584 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 03:19

```
sahte_oncul progress   2026-12-11 03:19:28

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [871/1558 of this run] 879c845e2241 I: Beta-blokerlerin, kullanımları için başka güçlü endika  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [######################........]  2057/2746   74.9%  ~2d 9h left        302s/item
  output    5928 questions, 5721 passed the judge (97%)
  overall   ~2d 9h left, around Sun 13 Dec 13:04
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [591/2603 of this run] ["centella asiatica'nın titre"] Madegcenta %1 Merhem: 3 use cases  (started 38s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       189s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Wed 16 Dec 20:23
  note      594 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 03:49

```
sahte_oncul progress   2026-12-11 03:49:35

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [877/1558 of this run] 3dbfe7410830 I: Yetişkinlerde yüksek BP ve düşük/orta CVD riski (10 yı  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2063/2746   75.1%  ~2d 8h left        298s/item
  output    5946 questions, 5739 passed the judge (97%)
  overall   ~2d 8h left, around Sun 13 Dec 12:20
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [602/2603 of this run] ['kalsitriol'] QALYVİZ 0,25 mcg yumuşak kapsül: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 9h left        179s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 9h left, around Wed 16 Dec 13:32
  note      605 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 04:19

```
sahte_oncul progress   2026-12-11 04:19:43

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [884/1558 of this run] 02ee1ef19b0b III: Böbrek denervasyonu, orta-ağır derecede bozulmuş böb  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2070/2746   75.4%  ~2d 7h left        294s/item
  output    5966 questions, 5759 passed the judge (97%)
  overall   ~2d 7h left, around Sun 13 Dec 11:28
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [611/2603 of this run] ['proteindir'] AIMAFIX 500 IU/ 10 ml IV infüzyonluk çözelti hazırlamak  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       185s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Wed 16 Dec 18:55
  note      614 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 04:49

```
sahte_oncul progress   2026-12-11 04:49:50

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [891/1558 of this run] ebb6449d56b7 III: RAS blokerleri gebelik sırasında önerilmez.  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2077/2746   75.6%  ~2d 6h left        292s/item
  output    5987 questions, 5780 passed the judge (97%)
  overall   ~2d 6h left, around Sun 13 Dec 11:09
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [622/2603 of this run] ['proteinin'] HYPERHEP B® 5 mL (minimum 220 IU/mL Hepatit B etkinliği)  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 2h left        170s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 3h left, around Wed 16 Dec 07:58
  note      625 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 05:19

```
sahte_oncul progress   2026-12-11 05:19:58

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [896/1558 of this run] 83c3c2c9f247 I: Diyabeti olan ve BP düzeyi yüksek olan yetişkinlerin ç  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2082/2746   75.8%  ~2d 6h left        297s/item
  output    6002 questions, 5794 passed the judge (97%)
  overall   ~2d 6h left, around Sun 13 Dec 12:06
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [633/2603 of this run] ['gemtuzumab ozogamisin'] MYLOTARG 5 mg IV İnfüzyonluk Çözelti Hazırla  (started 6s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 4h left        173s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 5h left, around Wed 16 Dec 10:37
  note      636 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 05:50

```
sahte_oncul progress   2026-12-11 05:50:05

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [902/1558 of this run] 5e1d04d503cd I: Miyokard infarktüsü öyküsü olup kan basıncı düşürücü t  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2088/2746   76.0%  ~2d 5h left        295s/item
  output    6020 questions, 5811 passed the judge (97%)
  overall   ~2d 5h left, around Sun 13 Dec 11:44
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [642/2603 of this run] ['secukinumab'] VERXANT 150 mg/1 mL enjeksiyonluk çözelti içeren kulla  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 7h left        177s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 8h left, around Wed 16 Dec 13:59
  note      645 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 06:20

```
sahte_oncul progress   2026-12-11 06:20:13

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [908/1558 of this run] 7028a3cc8c1f III: Renal arter anjiyoplastisi, hemodinamik olarak anlam  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2094/2746   76.3%  ~2d 6h left        299s/item
  output    6038 questions, 5829 passed the judge (97%)
  overall   ~2d 6h left, around Sun 13 Dec 12:28
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [651/2603 of this run] ['brivudin'] ZOSTEX 125 mg tablet: 1 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       184s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 13h left, around Wed 16 Dec 19:56
  note      654 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 06:50

```
sahte_oncul progress   2026-12-11 06:50:21

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [914/1558 of this run] d48645e31d51 I: i.v. labetalol, oral metildopa veya oral nifedipin ile  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2100/2746   76.5%  ~2d 4h left        294s/item
  output    6053 questions, 5843 passed the judge (97%)
  overall   ~2d 4h left, around Sun 13 Dec 11:34
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [661/2603 of this run] ['glibenklamid', 'metformin'] İNSUCOMB 500 mg/5 mg film kaplı tablet:   (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 8h left        178s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 9h left, around Wed 16 Dec 16:06
  note      664 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 07:20

```
sahte_oncul progress   2026-12-11 07:20:28

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [922/1558 of this run] 4e62c8851718 I: Sıkıştırılamayan ayak bileği arterleri veya ABI >1.40   (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2108/2746   76.8%  ~2d 2h left        283s/item
  output    6076 questions, 5866 passed the judge (97%)
  overall   ~2d 2h left, around Sun 13 Dec 09:28
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [670/2603 of this run] ['timolol', 'travoprost'] DUOTRAV® Steril Oftalmik Çözelti: 1 use case  (started 50s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       189s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Thu 17 Dec 00:13
  note      673 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 07:50

```
sahte_oncul progress   2026-12-11 07:50:36

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [929/1558 of this run] 014d8c42b82f I: CCT veya CMR ile çift oblik teknik (aksiyel görüntüler  (started 42s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2115/2746   77.0%  ~2d 1h left        282s/item
  output    6097 questions, 5885 passed the judge (97%)
  overall   ~2d 1h left, around Sun 13 Dec 09:19
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [680/2603 of this run] ['kalsiyum karbonat', 'magnezyum karbonat'] GASTREN® 680 mg/80 mg çiğn  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 17h left       190s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Thu 17 Dec 01:48
  note      683 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 08:20

```
sahte_oncul progress   2026-12-11 08:20:43

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [934/1558 of this run] 61b73227e97c I: PAAD'li hastalarda, AD, MI, ölüm ve ekstremite iskemi   (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2120/2746   77.2%  ~2d 2h left        288s/item
  output    6112 questions, 5898 passed the judge (96%)
  overall   ~2d 2h left, around Sun 13 Dec 10:21
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [688/2603 of this run] ['sotalol'] TALOZİN 80 mg tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 21h left       196s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Thu 17 Dec 06:23
  note      691 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 08:50

```
sahte_oncul progress   2026-12-11 08:50:51

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [941/1558 of this run] 98956a055ad2 I: Aterosklerotik PAAD'li hastalarda lipid düşürücü tedav  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2127/2746   77.5%  ~2d 1h left        288s/item
  output    6132 questions, 5918 passed the judge (97%)
  overall   ~2d 1h left, around Sun 13 Dec 10:23
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [698/2603 of this run] ['tacrolin', 'takrolimusa'] TACROLİN® % 0,03 merhem: 3 use cases  (started 10s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 0h left        199s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 0h left, around Thu 17 Dec 09:09
  note      701 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 09:20

```
sahte_oncul progress   2026-12-11 09:20:59

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [946/1558 of this run] 33cf97af3efb I: Statin intoleransı olan, aterosklerotik PAAD'li, yükse  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2132/2746   77.6%  ~2d 1h left        290s/item
  output    6146 questions, 5931 passed the judge (97%)
  overall   ~2d 1h left, around Sun 13 Dec 10:49
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [708/2603 of this run] ['lg pfu'] VARİVİO 0,5 mL SC Enjeksiyonluk Süspansiyon Hazırlamak İçin  (started 22s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 20h left       194s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Thu 17 Dec 06:30
  note      711 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 09:51

```
sahte_oncul progress   2026-12-11 09:51:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [954/1558 of this run] a1f1f7175e7d I: Dinlenim ABI'si normal olan diyabet veya renal yetmezl  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2140/2746   77.9%  ~1d 22h left       276s/item
  output    6169 questions, 5954 passed the judge (97%)
  overall   ~1d 22h left, around Sun 13 Dec 08:17
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [718/2603 of this run] ['vardenafil'] VAREKSİL 5 mg film kaplı tablet: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       188s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Thu 17 Dec 02:39
  note      721 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 10:21

```
sahte_oncul progress   2026-12-11 10:21:14

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [960/1558 of this run] a72ef8678570 I: Semptomatik PAD'li hastalarda MACE'nin azaltılması içi  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#######################.......]  2146/2746   78.2%  ~1d 21h left       274s/item
  output    6186 questions, 5969 passed the judge (96%)
  overall   ~1d 21h left, around Sun 13 Dec 08:00
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [729/2603 of this run] ['larotrektinib'] VITRAKVI® 100 mg sert kapsül: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       185s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Thu 17 Dec 00:25
  note      732 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 10:51

```
sahte_oncul progress   2026-12-11 10:51:22

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [967/1558 of this run] ff0d24ec45f6 III: PAD'li hastalarda, tek amaç CLTI'ye ilerlemeyi önlem  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2153/2746   78.4%  ~1d 21h left       278s/item
  output    6205 questions, 5988 passed the judge (97%)
  overall   ~1d 21h left, around Sun 13 Dec 08:43
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [738/2603 of this run] ['epcoritamab', 'konsantrasyonda'] TEPKİNLY 48 mg enjeksiyonluk çözelt  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 10h left       180s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 10h left, around Wed 16 Dec 21:44
  note      741 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 11:21

```
sahte_oncul progress   2026-12-11 11:21:30

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [975/1558 of this run] a5419585d204 III: Alt ekstremite egzersiz eğitimi, CLTI ve yarası olan  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2161/2746   78.7%  ~1d 20h left       273s/item
  output    6226 questions, 6009 passed the judge (97%)
  overall   ~1d 20h left, around Sun 13 Dec 07:45
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [747/2603 of this run] ['beta', 'peginterferon', 'peginterferon beta', 'plegrıdy'] PLEGRIDY 6  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 9h left        179s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 10h left, around Wed 16 Dec 21:35
  note      750 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 11:51

```
sahte_oncul progress   2026-12-11 11:51:37

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [981/1558 of this run] 6f517e78d6d9 I: Takipte klinik, hemodinamik ve fonksiyonel durum, ekst  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2167/2746   78.9%  ~1d 21h left       280s/item
  output    6243 questions, 6025 passed the judge (97%)
  overall   ~1d 21h left, around Sun 13 Dec 08:57
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [757/2603 of this run] ['budesonid'] BUDECORT STERİ-NEB® 0.5 mg/mL nebülizasyon için inhalasy  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 12h left       183s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 12h left, around Thu 17 Dec 00:42
  note      760 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 12:21

```
sahte_oncul progress   2026-12-11 12:21:45

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [988/1558 of this run] 99293cc0c1a6 I: ALI hastalarında kapsamlı bir tıbbi öykü alınması ve t  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2174/2746   79.2%  ~1d 18h left       269s/item
  output    6263 questions, 6045 passed the judge (97%)
  overall   ~1d 18h left, around Sun 13 Dec 07:04
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [767/2603 of this run] ['everolimus'] AFINITOR 10 mg tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 12h left       184s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 13h left, around Thu 17 Dec 01:34
  note      770 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 12:51

```
sahte_oncul progress   2026-12-11 12:51:53

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [994/1558 of this run] 69b1e36943a6 I: DAPT, ICA stenozu olan hastalarda revaskülarizasyon ya  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2180/2746   79.4%  ~1d 17h left       267s/item
  output    6281 questions, 6063 passed the judge (97%)
  overall   ~1d 17h left, around Sun 13 Dec 06:50
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [776/2603 of this run] ['kullanıma hazır şırınga', 'metoksi polietilen glikol-'] MIRCERA 360   (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 17h left       190s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Thu 17 Dec 06:42
  note      779 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 13:22

```
sahte_oncul progress   2026-12-11 13:22:01

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1002/1558 of this run] 07ccea03c0d0 I: ICA revaskülarizasyonu sonrasında uzun süreli aspirin   (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2188/2746   79.7%  ~1d 17h left       268s/item
  output    6305 questions, 6085 passed the judge (97%)
  overall   ~1d 17h left, around Sun 13 Dec 06:57
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [785/2603 of this run] ['propiverin'] MICTONORM® 15 mg kaplı tablet: 2 use cases  (started 1s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 23h left       198s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 23h left, around Thu 17 Dec 13:10
  note      788 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 13:52

```
sahte_oncul progress   2026-12-11 13:52:08

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1010/1558 of this run] 98c75da4808a III: Aterosklerotik unilateral RAS'ı olan hastalarda ruti  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2196/2746   80.0%  ~1d 14h left       254s/item
  output    6327 questions, 6107 passed the judge (97%)
  overall   ~1d 14h left, around Sun 13 Dec 04:37
  note      1 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [796/2603 of this run] ['risedronat'] ACTEDAY 5 mg film tablet: 2 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 15h left       186s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 15h left, around Thu 17 Dec 05:13
  note      799 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 14:22

```
sahte_oncul progress   2026-12-11 14:22:16

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1017/1558 of this run] 66187cdbb4cb I: Embolik olayı ve aort arkı ateromu kanıtı olan hastala  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2202/2746   80.2%  ~1d 14h left       252s/item
  output    6343 questions, 6123 passed the judge (97%)
  overall   ~1d 14h left, around Sun 13 Dec 04:22
  note      2 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [807/2603 of this run] ['klorazepat dipotasyum'] ANKSEN 10 mg kapsül: 3 use cases  (started 33s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 12h left       183s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 12h left, around Thu 17 Dec 02:52
  note      810 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 14:52

```
sahte_oncul progress   2026-12-11 14:52:24

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1024/1558 of this run] 421b336410d4 I: 50–55 mm AAA'lı erkeklerde ve 45–50 mm AAA'lı kadınlar  (started 6s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2209/2746   80.4%  ~1d 14h left       258s/item
  output    6362 questions, 6142 passed the judge (97%)
  overall   ~1d 14h left, around Sun 13 Dec 05:23
  note      2 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [815/2603 of this run] ['tenofovir'] DORO® 245 mg film kaplı tablet: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       186s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Thu 17 Dec 05:43
  note      818 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 15:22

```
sahte_oncul progress   2026-12-11 15:22:31

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1031/1558 of this run] f72ac6346c89 I: HTAD'siz ruptüre olmayan DTA anevrizması olan hastalar  (started 1s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2216/2746   80.7%  ~1d 13h left       255s/item
  output    6382 questions, 6160 passed the judge (97%)
  overall   ~1d 13h left, around Sun 13 Dec 04:56
  note      2 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [825/2603 of this run] ['sefadroksil'] CEFRADUR l g tablet: 3 use cases  (started 17s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       186s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Thu 17 Dec 06:17
  note      828 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-11 15:52

```
sahte_oncul progress   2026-12-11 15:52:39

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1037/1558 of this run] 8d5cd0987714 III: AAA'sı ve sınırlı yaşam beklentisi (<2 yıl) olan has  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2222/2746   80.9%  ~1d 13h left       261s/item
  output    6400 questions, 6177 passed the judge (97%)
  overall   ~1d 13h left, around Sun 13 Dec 05:52
  note      2 calls failed for good in the latest run (wrong_rec_20261206_232733_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  now on    generate [834/2603 of this run] ['aflibersept'] ZALTRAP 100 mg/4 ml I.V. infüzyonluk çözelti hazırlama  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 11h left       181s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 11h left, around Thu 17 Dec 03:19
  note      837 calls failed for good in the latest run (drug_context_20261206_232733_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 10:21

```
sahte_oncul progress   2026-12-14 10:20:48

wrong_rec.py  (RUNNING, current step: generate)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ~1d 13h left       262s/item
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~1d 13h left, around Wed 16 Dec 00:14

drug_context.py  (RUNNING, current step: extract)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-06 23:28)
  extract   [##############################]  2643/2647   99.8%  ~18m left          276s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       189s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Sun 20 Dec 03:31

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 10:51

```
sahte_oncul progress   2026-12-14 10:51:11

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_102048_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 10:21)
  extract   [##############################]  2643/2647   99.8%  ~17m left          262s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~17m left, around Mon 14 Dec 11:08
  note      2607 calls failed for good in the latest run (drug_context_20261214_102048_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 11:21

```
sahte_oncul progress   2026-12-14 11:21:20

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_102048_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 10:21)
  extract   [##############################]  2643/2647   99.8%  ~17m left          262s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~17m left, around Mon 14 Dec 11:38
  note      2607 calls failed for good in the latest run (drug_context_20261214_102048_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 11:52

```
sahte_oncul progress   2026-12-14 11:52:09

wrong_rec.py  (RUNNING, current step: generate)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left

drug_context.py  (RUNNING, current step: extract)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 10:21)
  extract   [##############################]  2643/2647   99.8%  ~17m left          262s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~17m left, around Mon 14 Dec 12:09

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 12:23

```
sahte_oncul progress   2026-12-14 12:23:08

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 12:39
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 12:53

```
sahte_oncul progress   2026-12-14 12:53:16

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 13:09
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 13:23

```
sahte_oncul progress   2026-12-14 13:23:24

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 13:39
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 13:53

```
sahte_oncul progress   2026-12-14 13:53:33

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 14:09
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 14:23

```
sahte_oncul progress   2026-12-14 14:23:41

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 14:39
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 14:53

```
sahte_oncul progress   2026-12-14 14:53:50

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 15:10
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 15:23

```
sahte_oncul progress   2026-12-14 15:23:59

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 15:40
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 15:54

```
sahte_oncul progress   2026-12-14 15:54:07

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 16:10
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 16:24

```
sahte_oncul progress   2026-12-14 16:24:16

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 16:40
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 16:54

```
sahte_oncul progress   2026-12-14 16:54:24

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 17:10
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 17:24

```
sahte_oncul progress   2026-12-14 17:24:32

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 17:40
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 17:54

```
sahte_oncul progress   2026-12-14 17:54:41

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 18:10
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 18:24

```
sahte_oncul progress   2026-12-14 18:24:49

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 18:41
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 18:54

```
sahte_oncul progress   2026-12-14 18:54:57

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 19:11
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 19:25

```
sahte_oncul progress   2026-12-14 19:25:05

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 19:41
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 19:55

```
sahte_oncul progress   2026-12-14 19:55:13

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 20:11
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 20:25

```
sahte_oncul progress   2026-12-14 20:25:21

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 20:41
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 20:55

```
sahte_oncul progress   2026-12-14 20:55:29

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 21:11
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 21:25

```
sahte_oncul progress   2026-12-14 21:25:37

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 21:41
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 21:55

```
sahte_oncul progress   2026-12-14 21:55:45

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 22:12
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 22:25

```
sahte_oncul progress   2026-12-14 22:25:54

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 22:42
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 22:56

```
sahte_oncul progress   2026-12-14 22:56:02

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 23:12
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 23:26

```
sahte_oncul progress   2026-12-14 23:26:10

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Mon 14 Dec 23:42
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-14 23:56

```
sahte_oncul progress   2026-12-14 23:56:18

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 00:12
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 00:26

```
sahte_oncul progress   2026-12-15 00:26:30

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 00:42
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 00:56

```
sahte_oncul progress   2026-12-15 00:56:38

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 01:12
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 01:26

```
sahte_oncul progress   2026-12-15 01:26:46

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 01:43
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 01:56

```
sahte_oncul progress   2026-12-15 01:56:54

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 02:13
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 02:27

```
sahte_oncul progress   2026-12-15 02:27:02

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 02:43
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 02:57

```
sahte_oncul progress   2026-12-15 02:57:10

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 03:13
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 03:27

```
sahte_oncul progress   2026-12-15 03:27:19

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 03:43
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 03:57

```
sahte_oncul progress   2026-12-15 03:57:27

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 04:13
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 04:27

```
sahte_oncul progress   2026-12-15 04:27:35

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 04:43
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 04:57

```
sahte_oncul progress   2026-12-15 04:57:43

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 05:13
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 05:27

```
sahte_oncul progress   2026-12-15 05:27:51

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 05:44
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 05:57

```
sahte_oncul progress   2026-12-15 05:57:59

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 06:14
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 06:28

```
sahte_oncul progress   2026-12-15 06:28:07

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 06:44
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 06:58

```
sahte_oncul progress   2026-12-15 06:58:15

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 07:14
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 07:28

```
sahte_oncul progress   2026-12-15 07:28:23

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 07:44
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 07:58

```
sahte_oncul progress   2026-12-15 07:58:31

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 08:14
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 08:28

```
sahte_oncul progress   2026-12-15 08:28:39

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 08:44
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 08:58

```
sahte_oncul progress   2026-12-15 08:58:48

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 09:15
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 09:28

```
sahte_oncul progress   2026-12-15 09:28:56

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 09:45
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 09:59

```
sahte_oncul progress   2026-12-15 09:59:04

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 10:15
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 10:29

```
sahte_oncul progress   2026-12-15 10:29:12

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 10:45
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 10:59

```
sahte_oncul progress   2026-12-15 10:59:20

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 11:15
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 11:29

```
sahte_oncul progress   2026-12-15 11:29:28

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261214_115204_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 11:45
  note      2607 calls failed for good in the latest run (drug_context_20261214_115204_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 11:33

```
sahte_oncul progress   2026-12-15 11:33:06

wrong_rec.py  (RUNNING, current step: generate)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left

drug_context.py  (RUNNING, current step: extract)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-14 11:53)
  extract   [##############################]  2643/2647   99.8%  ~16m left          244s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~16m left, around Tue 15 Dec 11:49

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 12:03

```
sahte_oncul progress   2026-12-15 12:03:42

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 12:18
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 12:33

```
sahte_oncul progress   2026-12-15 12:33:51

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 12:48
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 13:04

```
sahte_oncul progress   2026-12-15 13:03:59

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 13:18
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 13:34

```
sahte_oncul progress   2026-12-15 13:34:09

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 13:49
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 14:04

```
sahte_oncul progress   2026-12-15 14:04:18

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 14:19
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 14:34

```
sahte_oncul progress   2026-12-15 14:34:27

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 14:49
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 15:04

```
sahte_oncul progress   2026-12-15 15:04:36

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 15:19
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 15:34

```
sahte_oncul progress   2026-12-15 15:34:45

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 15:49
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 16:04

```
sahte_oncul progress   2026-12-15 16:04:53

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 16:19
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 16:35

```
sahte_oncul progress   2026-12-15 16:35:02

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 16:50
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 17:05

```
sahte_oncul progress   2026-12-15 17:05:10

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 17:20
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 17:35

```
sahte_oncul progress   2026-12-15 17:35:19

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_113306_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 17:50
  note      2607 calls failed for good in the latest run (drug_context_20261215_113306_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 18:12

```
sahte_oncul progress   2026-12-15 18:10:29

wrong_rec.py  (RUNNING, current step: generate)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left

drug_context.py  (RUNNING, current step: extract)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 11:34)
  extract   [##############################]  2643/2647   99.8%  ~14m left          224s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ETA ? (no timing yet)            total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 18:27

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 18:43

```
sahte_oncul progress   2026-12-15 18:43:10

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_181029_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 18:13)
  extract   [##############################]  2643/2647   99.8%  ~13m left          206s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~52s left            0s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 18:57
  note      2607 calls failed for good in the latest run (drug_context_20261215_181029_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 19:13

```
sahte_oncul progress   2026-12-15 19:13:19

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left
  note      520 calls failed for good in the latest run (wrong_rec_20261215_181029_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 18:13)
  extract   [##############################]  2643/2647   99.8%  ~13m left          206s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~52s left            0s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 19:27
  note      2607 calls failed for good in the latest run (drug_context_20261215_181029_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 19:32

```
sahte_oncul progress   2026-12-15 19:32:48

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1/520 of this run] a0c9afdb8022 I: DCM, NDLVC veya ARVC olan ve erkeklerde CHA2DS2-VASc s  (started 1s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2226/2746   81.1%  ETA ? (no timing yet)          
  output    6411 questions, 6187 passed the judge (97%)
  overall   ~0s left

drug_context.py  (RUNNING, current step: extract)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 18:13)
  extract   [##############################]  2643/2647   99.8%  ~13m left          206s/item  5838 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~52s left            0s/item  total projected
  output    24 questions, 24 passed the judge (100%)
  overall   ~14m left, around Tue 15 Dec 19:47

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 20:02

```
sahte_oncul progress   2026-12-15 20:02:57

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [7/520 of this run] dc9214cc586f I: EVAR sonrası takip görüntülemesi, postoperatif 1. ve 1  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2232/2746   81.3%  ~4h 30m left        32s/item
  output    6429 questions, 6204 passed the judge (97%)
  overall   ~4h 30m left, around Wed 16 Dec 00:33

drug_context.py  (RUNNING, current step: generate)
  now on    generate [8/2607 of this run] ['lenalidomid'] KOMPLİA 10 mg sert kapsül: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~15h 15m left       21s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~15h 15m left, around Wed 16 Dec 11:18
  note      7 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 20:33

```
sahte_oncul progress   2026-12-15 20:33:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [14/520 of this run] b946e4c430c6 I: İntravenöz BBs (ör. labetalol veya esmolol) birinci ba  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [########################......]  2239/2746   81.5%  ~9h 40m left        69s/item
  output    6450 questions, 6225 passed the judge (97%)
  overall   ~9h 40m left, around Wed 16 Dec 06:13

drug_context.py  (RUNNING, current step: generate)
  now on    generate [19/2607 of this run] ['metilfenidat'] MEDİKİNET® 10 mg değiştirilmiş salımlı kapsül: 2 use   (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~1d 17h left        57s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~1d 17h left, around Thu 17 Dec 14:06
  note      18 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 21:03

```
sahte_oncul progress   2026-12-15 21:03:15

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [21/520 of this run] 306b782a178f I: Akut TAAD nedeniyle aort onarımı yapılan hastalarda, s  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2246/2746   81.8%  ~14h 52m left      107s/item
  output    6471 questions, 6244 passed the judge (96%)
  overall   ~14h 52m left, around Wed 16 Dec 11:55

drug_context.py  (RUNNING, current step: generate)
  now on    generate [28/2607 of this run] ['terlipressin'] GASOPRES 1 mg I.V. enjeksiyonluk çözelti hazırlamak i  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~2d 20h left        94s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~2d 20h left, around Fri 18 Dec 17:04
  note      27 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 21:33

```
sahte_oncul progress   2026-12-15 21:33:24

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [28/520 of this run] db73b42e8d03 I: Kronik TBAD'da malperfüzyon, rüptür veya hastalık iler  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2253/2746   82.0%  ~19h 25m left      142s/item
  output    6492 questions, 6265 passed the judge (97%)
  overall   ~19h 25m left, around Wed 16 Dec 16:58

drug_context.py  (RUNNING, current step: generate)
  now on    generate [38/2607 of this run] ['fonksiyonel', 'steril', 'yaklaşık'] LUNGZYME 500 mg IV infüzyonluk ç  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~3d 21h left       128s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~3d 21h left, around Sat 19 Dec 18:35
  note      37 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 22:03

```
sahte_oncul progress   2026-12-15 22:03:34

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [37/520 of this run] 916a8e03ed54 I: Type B PAU vakalarında, dikkatli izlem altında başlang  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2262/2746   82.4%  ~23h 57m left      178s/item
  output    6518 questions, 6291 passed the judge (97%)
  overall   ~23h 57m left, around Wed 16 Dec 22:01

drug_context.py  (RUNNING, current step: generate)
  now on    generate [46/2607 of this run] ['kaspofungin'] CASPOBİEM 70 mg I.V.İnfüzyon İçin Liyofilize Toz: 3 us  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~4d 20h left       161s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~4d 20h left, around Sun 20 Dec 18:51
  note      45 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 22:33

```
sahte_oncul progress   2026-12-15 22:33:43

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [43/520 of this run] d292c85937e4 I: TAI şüphesi olan vakalarda CCT önerilir.  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2268/2746   82.6%  ~1d 4h left        211s/item
  output    6535 questions, 6307 passed the judge (97%)
  overall   ~1d 4h left, around Thu 17 Dec 02:38

drug_context.py  (RUNNING, current step: generate)
  now on    generate [57/2607 of this run] ['flukonazol'] CANDİNAZOL 150 mg sert kapsül: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 12h left       182s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 12h left, around Mon 21 Dec 10:43
  note      56 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 23:03

```
sahte_oncul progress   2026-12-15 23:03:52

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [50/520 of this run] 978b551a76b3 I: Aort kökü/çıkış anevrizmaları veya torasik aort diseks  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2275/2746   82.8%  ~1d 8h left        252s/item
  output    6556 questions, 6325 passed the judge (96%)
  overall   ~1d 8h left, around Thu 17 Dec 07:58

drug_context.py  (RUNNING, current step: generate)
  now on    generate [67/2607 of this run] ['apremilast', 'aripemil'] ARİPEMİL 10 mg+20 mg+30 mg film kaplı table  (started 12s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       186s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Mon 21 Dec 13:56
  note      66 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-15 23:34

```
sahte_oncul progress   2026-12-15 23:34:01

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [56/520 of this run] 61760ba7eaeb I: vEDS hastalarında, aort ve periferik arterlerin DUS, C  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2281/2746   83.1%  ~1d 9h left        261s/item
  output    6574 questions, 6341 passed the judge (96%)
  overall   ~1d 9h left, around Thu 17 Dec 09:13

drug_context.py  (RUNNING, current step: generate)
  now on    generate [77/2607 of this run] ['ibuprofen', 'levomentol'] İBUMENT %5+ %3 Jel: 3 use cases  (started 5s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       188s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Mon 21 Dec 15:40
  note      76 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 00:04

```
sahte_oncul progress   2026-12-16 00:04:10

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [61/520 of this run] 8a55ccc9cba9 I: Aort kökü replasmanı geçirmiş MFS hastalarında, toraka  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2286/2746   83.2%  ~1d 10h left       270s/item
  output    6588 questions, 6353 passed the judge (96%)
  overall   ~1d 10h left, around Thu 17 Dec 10:34

drug_context.py  (RUNNING, current step: generate)
  now on    generate [86/2607 of this run] ['brimonidin'] BREMON %0.2 göz damlası: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       188s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Mon 21 Dec 16:14
  note      85 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 00:34

```
sahte_oncul progress   2026-12-16 00:34:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [68/520 of this run] dbad9fb428d0 I: Gebelik sırasında aort çapı ve büyümesine göre belirle  (started 5s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2293/2746   83.5%  ~1d 9h left        269s/item
  output    6609 questions, 6372 passed the judge (96%)
  overall   ~1d 9h left, around Thu 17 Dec 10:27

drug_context.py  (RUNNING, current step: generate)
  now on    generate [95/2607 of this run] ['setroreliks'] OXOTİDE 250 mcg enjeksiyonluk çözelti hazırlamak için   (started 17s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 20h left       195s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 20h left, around Mon 21 Dec 21:33
  note      94 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 01:04

```
sahte_oncul progress   2026-12-16 01:04:28

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [77/520 of this run] eb74c7af2108 I: Aortun CMR/CCT ile 3–5 yılda bir görüntülenmesi öneril  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2302/2746   83.8%  ~1d 8h left        261s/item
  output    6635 questions, 6398 passed the judge (96%)
  overall   ~1d 8h left, around Thu 17 Dec 09:12

drug_context.py  (RUNNING, current step: generate)
  now on    generate [103/2607 of this run] ['zuklopentiksol dihidroklorür'] CLOPIXOL® 20 mg/ml oral damla, çözelt  (started 38s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       196s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Mon 21 Dec 23:22
  note      102 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 01:34

```
sahte_oncul progress   2026-12-16 01:34:37

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [84/520 of this run] 1824e22af9d0 I: Native veya onarılmış koarktasyonu olan hastalarda, ao  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2309/2746   84.1%  ~1d 8h left        265s/item
  output    6656 questions, 6418 passed the judge (96%)
  overall   ~1d 8h left, around Thu 17 Dec 09:47

drug_context.py  (RUNNING, current step: generate)
  now on    generate [112/2607 of this run] ['prednizolon'] DELTACORTRİL 5 mg tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 0h left        200s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 0h left, around Tue 22 Dec 02:21
  note      111 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 02:04

```
sahte_oncul progress   2026-12-16 02:04:47

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [88/520 of this run] 24142b8b5db7 I: PVD'li hastalarda, bazal değere göre ≥50% LDL-C azaltı  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2312/2746   84.2%  ~1d 10h left       284s/item
  output    6665 questions, 6427 passed the judge (96%)
  overall   ~1d 10h left, around Thu 17 Dec 12:18
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [119/2607 of this run] ['sefdinir'] TAMCEF 600 mg efervesan tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 6h left        207s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 6h left, around Tue 22 Dec 08:12
  note      118 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 02:34

```
sahte_oncul progress   2026-12-16 02:34:56

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [94/520 of this run] 5fd62df17bfd I: mWHO 2.0° sınıf II ve üzeri CVD'ye sahip kadınlar veya  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2318/2746   84.4%  ~1d 9h left        281s/item
  output    6683 questions, 6444 passed the judge (96%)
  overall   ~1d 9h left, around Thu 17 Dec 11:58
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [130/2607 of this run] ['lidokain', 'prilokain'] JETEX® %5 krem: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 3h left        204s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 3h left, around Tue 22 Dec 06:01
  note      129 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 03:05

```
sahte_oncul progress   2026-12-16 03:05:05

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [99/520 of this run] c89ee00237d3 III: DOAC'lar gebelik sırasında önerilmez.  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2323/2746   84.6%  ~1d 9h left        288s/item
  output    6697 questions, 6458 passed the judge (96%)
  overall   ~1d 9h left, around Thu 17 Dec 12:58
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [141/2607 of this run] ['gadobutrol'] GENBUTROL 15 mmol/15 mL enjeksiyonluk çözelti: 3 use ca  (started 5s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       196s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Tue 22 Dec 01:11
  note      140 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 03:35

```
sahte_oncul progress   2026-12-16 03:35:14

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [106/520 of this run] 3d775f6e810e III: Miyozin inhibitörleri, güvenlik verilerinin olmaması  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#########################.....]  2330/2746   84.9%  ~1d 9h left        289s/item
  output    6718 questions, 6479 passed the judge (96%)
  overall   ~1d 9h left, around Thu 17 Dec 12:56
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [152/2607 of this run] ['olopatadin'] PRURİVİA %0,2 göz damlası, çözelti: 1 use cases  (started 9s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 15h left       187s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 15h left, around Mon 21 Dec 19:00
  note      151 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 04:05

```
sahte_oncul progress   2026-12-16 04:05:23

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [112/520 of this run] 0d571c8a2dcc I: Çocuk doğurma potansiyeli olan ve hamile kalmak isteye  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2336/2746   85.1%  ~1d 8h left        285s/item
  output    6736 questions, 6497 passed the judge (96%)
  overall   ~1d 8h left, around Thu 17 Dec 12:30
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [160/2607 of this run] ['vazopressine'] VASOGUS 20 ünite/ml enjeksiyonluk çözelti: 3 use case  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       184s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 13h left, around Mon 21 Dec 17:07
  note      159 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 04:35

```
sahte_oncul progress   2026-12-16 04:35:33

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [119/520 of this run] 5cb29caffaa2 I: Kardiyak arresti olan (≥20 hafta) gebe kadınlarda CPR   (started 18s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2343/2746   85.3%  ~1d 7h left        286s/item
  output    6755 questions, 6515 passed the judge (96%)
  overall   ~1d 7h left, around Thu 17 Dec 12:35
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [169/2607 of this run] ['bosentan'] DİAMOND 32 mg dağılabilir tablet: 3 use cases  (started 8m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 4h left        172s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 4h left, around Mon 21 Dec 09:28
  note      168 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 05:05

```
sahte_oncul progress   2026-12-16 05:05:42

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [125/520 of this run] 35f97f8ca9a0 I: HFrEF'li kadınlara gebelik ve peripartum dönemde kardi  (started 11s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2349/2746   85.5%  ~1d 8h left        299s/item
  output    6772 questions, 6532 passed the judge (96%)
  overall   ~1d 8h left, around Thu 17 Dec 14:04
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [180/2607 of this run] ['mesalazin'] ASACOL® 4 g/100 ml enema: 3 use cases  (started 3s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 12h left       183s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 12h left, around Mon 21 Dec 17:17
  note      179 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 05:35

```
sahte_oncul progress   2026-12-16 05:35:51

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [129/520 of this run] 15b57424732a III: ACE-Is, ARBs, ARNIs, MRAs, ivabradine ve SGLT2 inhib  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2353/2746   85.7%  ~1d 10h left       316s/item
  output    6784 questions, 6544 passed the judge (96%)
  overall   ~1d 10h left, around Thu 17 Dec 16:06
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [188/2607 of this run] ['naproksen'] NAPROFF %10 Jel: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       188s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Mon 21 Dec 21:40
  note      187 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 06:06

```
sahte_oncul progress   2026-12-16 06:06:00

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [136/520 of this run] 0026e914338d I: Kardiyotoksik kanser tedavisi gerektiren kanserli gebe  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2360/2746   85.9%  ~1d 7h left        296s/item
  output    6805 questions, 6565 passed the judge (96%)
  overall   ~1d 7h left, around Thu 17 Dec 13:53
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [198/2607 of this run] ['için yaklaşık', 'pertuzumab', 'yaklaşık'] PERJETA 420 mg/ 14 mL kons  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       188s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Mon 21 Dec 22:23
  note      197 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 06:36

```
sahte_oncul progress   2026-12-16 06:36:09

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [144/520 of this run] 0a0838618672 I: KVD olan kadınlara, prosedürün risklerini en aza indir  (started 11s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2368/2746   86.2%  ~1d 7h left        298s/item
  output    6827 questions, 6587 passed the judge (96%)
  overall   ~1d 7h left, around Thu 17 Dec 13:51
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [209/2607 of this run] ['demir ııı'] HİDROFER 50 mg/ml oral damla, çözelti: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       188s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Mon 21 Dec 22:41
  note      208 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 07:06

```
sahte_oncul progress   2026-12-16 07:06:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [151/520 of this run] 471f60ca73e4 I: VKAs'ın bırakılması ve 36. gebelik haftasında veya pla  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2375/2746   86.5%  ~1d 4h left        279s/item
  output    6845 questions, 6605 passed the judge (96%)
  overall   ~1d 4h left, around Thu 17 Dec 11:50
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [218/2607 of this run] ['hidroksiklorokin'] KİNOVİR 200 mg film kaplı tablet: 3 use cases  (started 26s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 19h left       193s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 19h left, around Tue 22 Dec 02:58
  note      217 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 07:36

```
sahte_oncul progress   2026-12-16 07:36:28

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [158/520 of this run] b6f5fdf3458d I: CMP'li kadınlarda, bireysel riske bağlı olarak, gebeli  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2382/2746   86.7%  ~1d 4h left        277s/item
  output    6865 questions, 6625 passed the judge (97%)
  overall   ~1d 4h left, around Thu 17 Dec 11:38
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [228/2607 of this run] ['ioflupane'] STRİASCAN 74 Megabekerel (MBq)/mL Enjeksiyonluk Çözelti:  (started 47s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       188s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Mon 21 Dec 23:58
  note      227 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 08:06

```
sahte_oncul progress   2026-12-16 08:06:37

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [165/520 of this run] 7fa53c52427a I: Hiperemezis çeken primer aritmi sendromları olan gebel  (started 20s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2389/2746   87.0%  ~1d 3h left        273s/item
  output    6885 questions, 6644 passed the judge (96%)
  overall   ~1d 3h left, around Thu 17 Dec 11:09
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [238/2607 of this run] ['siprofloksasin'] ROFLAZİN 500 mg Film Kaplı Tablet: 3 use cases  (started 44s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 12h left       183s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 12h left, around Mon 21 Dec 20:48
  note      237 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 08:36

```
sahte_oncul progress   2026-12-16 08:36:47

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [171/520 of this run] b2a3a5b8ac2d I: CPVT'si olan ve gebelik öncesi beta-blokerler (tercih   (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2395/2746   87.2%  ~1d 2h left        274s/item
  output    6903 questions, 6662 passed the judge (97%)
  overall   ~1d 2h left, around Thu 17 Dec 11:16
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [248/2607 of this run] ['sodyum valproat', 'sodyum valproat aktivitesine', 'valproik asit'] D  (started 23s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       185s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Mon 21 Dec 22:41
  note      247 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 09:06

```
sahte_oncul progress   2026-12-16 09:06:56

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [176/520 of this run] a33148fedf48 I: BAV ile ilişkili aort dilatasyonu olan kadınlarda, geb  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2400/2746   87.4%  ~1d 3h left        281s/item
  output    6918 questions, 6675 passed the judge (96%)
  overall   ~1d 3h left, around Thu 17 Dec 12:07
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [257/2607 of this run] ['tolterodin'] URISTAT 4 mg uzatılmış salımlı sert kapsül: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       188s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Tue 22 Dec 01:36
  note      256 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 09:37

```
sahte_oncul progress   2026-12-16 09:37:05

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [181/520 of this run] 0e246238c98a I: Bilinen aort dilatasyonu, disseksiyon öyküsü veya aort  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2405/2746   87.6%  ~1d 2h left        276s/item
  output    6933 questions, 6690 passed the judge (96%)
  overall   ~1d 2h left, around Thu 17 Dec 11:43
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [265/2607 of this run] ['avelumab'] BAVENCIO® 200 mg/10 mL I.V. infüzyonluk çözelti hazırlama  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 20h left       194s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 20h left, around Tue 22 Dec 05:51
  note      264 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 10:07

```
sahte_oncul progress   2026-12-16 10:07:15

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [187/520 of this run] e5a453122c5d I: MYH11, ACTA2, PRKG1 veya MYLK'de PILP varyantları bulu  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2411/2746   87.8%  ~1d 2h left        284s/item
  output    6951 questions, 6706 passed the judge (96%)
  overall   ~1d 2h left, around Thu 17 Dec 12:34
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [274/2607 of this run] ['ekonazol nitrat'] TOPİKAZOL %1 krem: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 23h left       198s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 23h left, around Tue 22 Dec 09:40
  note      273 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 10:37

```
sahte_oncul progress   2026-12-16 10:37:24

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [194/520 of this run] 89a67b71570a I: Fontan dolaşımı olan ve gebelik isteyen tüm kadınlara,  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2418/2746   88.1%  ~1d 1h left        284s/item
  output    6971 questions, 6726 passed the judge (96%)
  overall   ~1d 1h left, around Thu 17 Dec 12:31
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [284/2607 of this run] ['etofenamat'] RHEUMON İ.M. 1g/2 mL enjeksiyonluk çözelti içeren ampul  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 21h left       195s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Tue 22 Dec 07:44
  note      283 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 11:07

```
sahte_oncul progress   2026-12-16 11:07:34

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [201/520 of this run] 5909be7293ed I: VTE açısından yüksek riskli gebelerde veya postpartum   (started 48s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##########################....]  2425/2746   88.3%  ~1d 2h left        292s/item
  output    6990 questions, 6744 passed the judge (96%)
  overall   ~1d 2h left, around Thu 17 Dec 13:09
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [292/2607 of this run] ['gentamisine'] Genthaver 20 mg/2 mL IM/IV infüzyonluk çözelti: 3 use   (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 2h left        202s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 2h left, around Tue 22 Dec 13:10
  note      291 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 11:37

```
sahte_oncul progress   2026-12-16 11:37:43

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [208/520 of this run] 8ed061b30511 I: DAPT gerekli ise, gebelikte tercih edilen P2Y12 inhibi  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2432/2746   88.6%  ~1d 1h left        290s/item
  output    7011 questions, 6765 passed the judge (96%)
  overall   ~1d 1h left, around Thu 17 Dec 12:54
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [301/2607 of this run] ['klorfeniramin', 'parasetamol', 'psödoefedrin'] GRİPORT COLD 650 mg/   (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 1h left        200s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 1h left, around Tue 22 Dec 12:39
  note      300 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 12:07

```
sahte_oncul progress   2026-12-16 12:07:52

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [215/520 of this run] e08369d30531 I: Labetalol, metoprolol ve dihidropiridin kalsiyum kanal  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2439/2746   88.8%  ~1d 0h left        286s/item
  output    7032 questions, 6785 passed the judge (96%)
  overall   ~1d 0h left, around Thu 17 Dec 12:29
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [310/2607 of this run] ['imatinib'] GLİOTİN 100 mg sert kapsül: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 0h left        200s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 0h left, around Tue 22 Dec 12:36
  note      309 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 12:38

```
sahte_oncul progress   2026-12-16 12:38:02

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [223/520 of this run] 47f7d3a95541 I: İntravenöz beta-blokerler (metoprolol), AF veya korunm  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2447/2746   89.1%  ~22h 40m left      273s/item
  output    7056 questions, 6807 passed the judge (96%)
  overall   ~22h 40m left, around Thu 17 Dec 11:18
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [320/2607 of this run] ['levotiroksin'] LEVOTİRON 100 mcg tablet: 1 use cases  (started 52s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       197s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Tue 22 Dec 11:30
  note      319 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 13:08

```
sahte_oncul progress   2026-12-16 13:08:11

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [229/520 of this run] 407cb3f2b427 I: İdiyopatik sürenli VT'nin önlenmesi için beta-blokerle  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2453/2746   89.3%  ~21h 51m left      269s/item
  output    7072 questions, 6821 passed the judge (96%)
  overall   ~21h 51m left, around Thu 17 Dec 10:59
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [331/2607 of this run] ['ranolazin'] ANJİLEX 1000 mg uzatılmış salımlı tablet: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 19h left       193s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 19h left, around Tue 22 Dec 08:46
  note      330 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 13:38

```
sahte_oncul progress   2026-12-16 13:38:21

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [236/520 of this run] 220a788fd234 III: Asemptomatik konjenital AV blok, normal kardiyak ana  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2460/2746   89.6%  ~20h 43m left      261s/item
  output    7092 questions, 6841 passed the judge (96%)
  overall   ~20h 43m left, around Thu 17 Dec 10:22
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [340/2607 of this run] ['peramivir'] Influviran 200 mg/20 mL IV infüzyonluk çözelti hazırlama  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       185s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 13h left, around Tue 22 Dec 03:17
  note      339 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 14:08

```
sahte_oncul progress   2026-12-16 14:08:30

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [243/520 of this run] 85cdca96ac79 I: Diüretikler, regürjitif lezyonları olan gebelerde konj  (started 45s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2467/2746   89.8%  ~20h 28m left      264s/item
  output    7113 questions, 6858 passed the judge (96%)
  overall   ~20h 28m left, around Thu 17 Dec 10:37
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [348/2607 of this run] ['amoksisilin dc'] KLAVON BID 1000 mg film kaplı tablet: 3 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       186s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Tue 22 Dec 04:51
  note      347 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 14:38

```
sahte_oncul progress   2026-12-16 14:38:39

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [249/520 of this run] c03372e1f9cb I: MHV'li ve terapötik doz LMWH kullanan gebelerde, tepe   (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2473/2746   90.1%  ~19h 35m left      258s/item
  output    7131 questions, 6875 passed the judge (96%)
  overall   ~19h 35m left, around Thu 17 Dec 10:14
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [358/2607 of this run] ['sapropterin dihidroklorür'] SAPTERA 100 mg çözünebilir tablet: 2 use  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 17h left       190s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Tue 22 Dec 08:26
  note      357 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 15:08

```
sahte_oncul progress   2026-12-16 15:08:49

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [256/520 of this run] c09a2e324525 I: Kardiyojenik şoklu gebe kadınlarda levosimendan, dobut  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2480/2746   90.3%  ~19h 01m left      258s/item
  output    7152 questions, 6895 passed the judge (96%)
  overall   ~19h 01m left, around Thu 17 Dec 10:10
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [367/2607 of this run] ['levofloksasin'] QUFONS 500 mg film kaplı tablet: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       189s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Tue 22 Dec 07:47
  note      366 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 15:38

```
sahte_oncul progress   2026-12-16 15:38:58

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [264/520 of this run] 8b617df4eff9 I: Doğum sonrası 6 haftadan 3 aya kadar süren kalıcı post  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2488/2746   90.6%  ~18h 36m left      260s/item
  output    7176 questions, 6919 passed the judge (96%)
  overall   ~18h 36m left, around Thu 17 Dec 10:15
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [377/2607 of this run] ['löprolid'] LUCRİN DEPOT 3 AY IM/SC 11,25 mg kullanıma hazır toz ve ç  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 18h left       191s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 18h left, around Tue 22 Dec 10:06
  note      376 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 16:09

```
sahte_oncul progress   2026-12-16 16:09:08

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [271/520 of this run] 703ec54d1580 I: Orta- ve yüksek riskli miyokarditi olan hastalarda izl  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2495/2746   90.9%  ~18h 19m left      263s/item
  output    7195 questions, 6936 passed the judge (96%)
  overall   ~18h 19m left, around Thu 17 Dec 10:28
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [385/2607 of this run] ['essitalopram oksalat'] ESLONG 15 mg efervesan tablet: 3 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 21h left       196s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Tue 22 Dec 14:08
  note      384 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 16:39

```
sahte_oncul progress   2026-12-16 16:39:17

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [278/520 of this run] b7ecd3dd126d I: CMR, şüpheli perikarditi olan hastalarda klinik kriter  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2502/2746   91.1%  ~17h 34m left      259s/item
  output    7216 questions, 6957 passed the judge (96%)
  overall   ~17h 34m left, around Thu 17 Dec 10:13
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [395/2607 of this run] ['telmisartan'] TELORA 80 mg tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 23h left       198s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 23h left, around Tue 22 Dec 16:23
  note      394 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 17:09

```
sahte_oncul progress   2026-12-16 17:09:26

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [284/520 of this run] e12917ffbfc3 III: Korunmuş LV fonksiyonu olan akut miyokarditte immüns  (started 7s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2508/2746   91.3%  ~17h 24m left      263s/item
  output    7233 questions, 6974 passed the judge (96%)
  overall   ~17h 24m left, around Thu 17 Dec 10:34
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [403/2607 of this run] ['desmopressine', 'octostım'] OCTOSTIM 15 mcg/ml IV/SC enjeksiyon için  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 0h left        199s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 0h left, around Tue 22 Dec 17:19
  note      402 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 17:39

```
sahte_oncul progress   2026-12-16 17:39:36

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [290/520 of this run] 50fd681b98e7 I: Ekokardiyografi, BT veya floroskopi yönlendirmeli peri  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [###########################...]  2514/2746   91.6%  ~17h 07m left      266s/item
  output    7251 questions, 6992 passed the judge (96%)
  overall   ~17h 07m left, around Thu 17 Dec 10:46
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [409/2607 of this run] ['dekstroz anhidrit', 'osmolarite'] %20 DEKSTROZ OSEL sudaki IV infüzy  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 3h left        204s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 3h left, around Tue 22 Dec 21:20
  note      408 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 18:09

```
sahte_oncul progress   2026-12-16 18:09:46

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [296/520 of this run] a7cae9607b41 I: Miyokarditi olan tüm hastalarda, potansiyel progresyon  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2520/2746   91.8%  ~16h 55m left      270s/item
  output    7269 questions, 7008 passed the judge (96%)
  overall   ~16h 55m left, around Thu 17 Dec 11:05
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [420/2607 of this run] ['tramadol'] CONTRATEK 100 mg Efervesan tablet: 1 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 3h left        204s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 3h left, around Tue 22 Dec 21:58
  note      419 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 18:39

```
sahte_oncul progress   2026-12-16 18:39:55

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [303/520 of this run] 4d99498e2310 I: ICD implantasyonu, SCD'yi önlemek için CS ve sürekli v  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2527/2746   92.0%  ~16h 30m left      271s/item
  output    7288 questions, 7026 passed the judge (96%)
  overall   ~16h 30m left, around Thu 17 Dec 11:10
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [427/2607 of this run] ['adrenalin'] ADRENALİN ALTOBİO 1 mg/ 1 mL IM/IV/SC enjeksiyonluk çöze  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 11h left       214s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 11h left, around Wed 23 Dec 05:46
  note      426 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 19:10

```
sahte_oncul progress   2026-12-16 19:10:04

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [310/520 of this run] 51bc91a2f56b I: Endemik bölgelerde yaşayan ve ekssudatif perikardiyal   (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2534/2746   92.3%  ~15h 44m left      267s/item
  output    7309 questions, 7047 passed the judge (96%)
  overall   ~15h 44m left, around Thu 17 Dec 10:54
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [435/2607 of this run] ['nivolumab'] OPDIVO® 100 mg/10 mL IV infüzyonluk çözelti konsantresi   (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 14h left       219s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 14h left, around Wed 23 Dec 10:04
  note      434 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 19:40

```
sahte_oncul progress   2026-12-16 19:40:14

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [317/520 of this run] 90bbd7a68513 I: Neoplastik etiyolojinin doğrulandığı olgularda, primer  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2541/2746   92.5%  ~15h 19m left      269s/item
  output    7329 questions, 7066 passed the judge (96%)
  overall   ~15h 19m left, around Thu 17 Dec 10:59
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [443/2607 of this run] ['tizanidin'] SIRDALUD 2 mg tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 21h left       228s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 21h left, around Wed 23 Dec 16:44
  note      442 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 20:10

```
sahte_oncul progress   2026-12-16 20:10:23

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [324/520 of this run] ec34197090bd I: Kalıcı konstriksiyonu olan hastalarda, aktif inflamasy  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2548/2746   92.8%  ~14h 54m left      271s/item
  output    7350 questions, 7086 passed the judge (96%)
  overall   ~14h 54m left, around Thu 17 Dec 11:05
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [451/2607 of this run] ['pramipeksol dihidroklorür'] PİDREX 0,125 mg ağızda dağılan tablet: 3  (started 34s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 19h left       226s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 19h left, around Wed 23 Dec 16:03
  note      450 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 20:40

```
sahte_oncul progress   2026-12-16 20:40:33

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [328/520 of this run] 12b5c9d64513 I: Miyokardit ve/veya perikardit şüphesi olan tüm hastala  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2552/2746   92.9%  ~15h 40m left      291s/item
  output    7362 questions, 7098 passed the judge (96%)
  overall   ~15h 40m left, around Thu 17 Dec 12:21
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [462/2607 of this run] ['salisilik asit'] SALSİL®-2 Jel: 2 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 6h left        208s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 6h left, around Wed 23 Dec 03:31
  note      461 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 21:10

```
sahte_oncul progress   2026-12-16 21:10:42

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [334/520 of this run] 131cdf754b2f III: Miyokardit ve/veya perikarditli hastalarda, hepatit   (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2558/2746   93.2%  ~14h 52m left      285s/item
  output    7380 questions, 7116 passed the judge (96%)
  overall   ~14h 52m left, around Thu 17 Dec 12:03
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [471/2607 of this run] ['allopurinol'] ÜRİKOLİZ® 300 mg tablet: 3 use cases  (started 38s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 11h left       215s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 11h left, around Wed 23 Dec 08:47
  note      470 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 21:40

```
sahte_oncul progress   2026-12-16 21:40:52

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [341/520 of this run] d8526574e417 I: SCD ile <50 yaşında tüm hastalarda, akut miyokardit va  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2565/2746   93.4%  ~14h 16m left      284s/item
  output    7400 questions, 7136 passed the judge (96%)
  overall   ~14h 16m left, around Thu 17 Dec 11:57
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [480/2607 of this run] ['amisülpirid'] SOLİAN 200 mg tablet: 3 use cases  (started 42s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 7h left        209s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 7h left, around Wed 23 Dec 04:59
  note      479 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 22:11

```
sahte_oncul progress   2026-12-16 22:11:02

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [348/520 of this run] 7939e7179ce1 III: Belirli bir endikasyon olmadan perikardit tedavisi a  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2572/2746   93.7%  ~13h 26m left      278s/item
  output    7421 questions, 7157 passed the judge (96%)
  overall   ~13h 26m left, around Thu 17 Dec 11:37
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [487/2607 of this run] ['sefuroksim'] ENFEXİA 1.5 g I.V. enjeksiyonluk toz içeren flakon: 3 u  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 1h left        200s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 1h left, around Tue 22 Dec 23:11
  note      486 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 22:41

```
sahte_oncul progress   2026-12-16 22:41:11

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [354/520 of this run] 5c756ae5dbb9 I: Perikardiyal konstriksiyonu ve ciddi triküspit kapak y  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2578/2746   93.9%  ~13h 05m left      280s/item
  output    7439 questions, 7175 passed the judge (96%)
  overall   ~13h 05m left, around Thu 17 Dec 11:46
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [497/2607 of this run] ['dekstrometorfan', 'parasetamol', 'psödoefedrin'] BENİCAL COLD® 500 m  (started 5s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 0h left        200s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 0h left, around Tue 22 Dec 23:25
  note      496 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 23:11

```
sahte_oncul progress   2026-12-16 23:11:21

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [363/520 of this run] 491816c34512 I: ICD implantasyonu, SCD'yi önlemek için CS ve sürekli v  (started 36s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2587/2746   94.2%  ~12h 13m left      277s/item
  output    7463 questions, 7196 passed the judge (96%)
  overall   ~12h 13m left, around Thu 17 Dec 11:24
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [505/2607 of this run] ['eculizumab'] ELIZARIA® 300 mg/30 ml konsantre infüzyon çözeltisi: 3   (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       197s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Tue 22 Dec 22:06
  note      504 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-16 23:41

```
sahte_oncul progress   2026-12-16 23:41:31

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [369/520 of this run] 79f227805faa I: Tüberküloz perikarditi şüphesi olan tüm hastalarda, ta  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2593/2746   94.4%  ~11h 48m left      278s/item
  output    7480 questions, 7213 passed the judge (96%)
  overall   ~11h 48m left, around Thu 17 Dec 11:30
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [516/2607 of this run] ['oksikodon'] OXOPANE® 10 mg kapsül: 1 use cases  (started 58s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~6d 2h left        202s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~6d 2h left, around Wed 23 Dec 02:01
  note      515 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 00:11

```
sahte_oncul progress   2026-12-17 00:11:40

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [375/520 of this run] a65b05d9b4f0 I: Şüpheli veya kesin neoplastik perikardiyal efüzyonu ol  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2599/2746   94.6%  ~11h 25m left      280s/item
  output    7497 questions, 7228 passed the judge (96%)
  overall   ~11h 25m left, around Thu 17 Dec 11:36
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [526/2607 of this run] ['tenoksikam', 'tenoksikam elde edilir'] TİCOTEN 20 mg/2 ml I.M./I.V.   (started 47s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 23h left       198s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 23h left, around Tue 22 Dec 23:50
  note      525 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 00:41

```
sahte_oncul progress   2026-12-17 00:41:50

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [381/520 of this run] 859aa7b8be2f I: Pürülan perikardit şüphesi olan hastalarda tanı koymak  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [############################..]  2605/2746   94.9%  ~10h 32m left      269s/item
  output    7514 questions, 7245 passed the judge (96%)
  overall   ~10h 32m left, around Thu 17 Dec 11:14
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [537/2607 of this run] ['tukatinib'] TUKYSA 150 mg film kaplı tablet: 1 use cases  (started 9s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       188s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Tue 22 Dec 16:56
  note      536 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 01:12

```
sahte_oncul progress   2026-12-17 01:12:00

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [388/520 of this run] 5b2cc6f8ff9a I: Orta veya daha düşük (≤%50) ön test olasılığı olan obs  (started 5m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2612/2746   95.1%  ~9h 57m left       267s/item
  output    7534 questions, 7264 passed the judge (96%)
  overall   ~9h 57m left, around Thu 17 Dec 11:09
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [547/2607 of this run] ['duloksetin'] DUXALTA® 60 mg gastro-rezistan sert kapsül: 3 use cases  (started 46s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 10h left       180s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 10h left, around Tue 22 Dec 11:39
  note      546 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 01:42

```
sahte_oncul progress   2026-12-17 01:42:09

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [395/520 of this run] dda187eea31f I: Kapak cerrahisi geçiren AF hastalarında, kardiyembolik  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2619/2746   95.4%  ~9h 31m left       270s/item
  output    7555 questions, 7282 passed the judge (96%)
  overall   ~9h 31m left, around Thu 17 Dec 11:13
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [555/2607 of this run] ['safinamid metansülfonat'] XADAGO 100 mg film kaplı tablet: 1 use cas  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 14h left       186s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 14h left, around Tue 22 Dec 16:10
  note      554 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 02:12

```
sahte_oncul progress   2026-12-17 02:12:19

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [401/520 of this run] 16710a3cd2ad I: Ağır PMR'li hastaların tedavisinde, sonuç kalıcı olara  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2625/2746   95.6%  ~9h 16m left       276s/item
  output    7571 questions, 7298 passed the judge (96%)
  overall   ~9h 16m left, around Thu 17 Dec 11:28
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [565/2607 of this run] ['drospirenon', 'etinilestradiol'] DROSETİL 3 mg / 0.03 mg film kaplı   (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       184s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 13h left, around Tue 22 Dec 15:46
  note      564 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 02:42

```
sahte_oncul progress   2026-12-17 02:42:29

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [407/520 of this run] 5cc550be966c I: LA dilatasyonu, LAVI ≥60 mL/m² veya LA çapı ≥55 mm ola  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2631/2746   95.8%  ~8h 47m left       275s/item
  output    7587 questions, 7314 passed the judge (96%)
  overall   ~8h 47m left, around Thu 17 Dec 11:29
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [576/2607 of this run] ['dekspantenol', 'ksilometazolin'] NASOWELL pediyatrik 0,5 mg/ml + 50   (started 37s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 11h left       181s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 11h left, around Tue 22 Dec 13:53
  note      575 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 03:12

```
sahte_oncul progress   2026-12-17 03:12:38

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [413/520 of this run] 27f8d58ad317 I: PMC için uygun olmayan semptomlu hastalarda MV cerrahi  (started 3m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2637/2746   96.0%  ~8h 39m left       286s/item
  output    7603 questions, 7327 passed the judge (96%)
  overall   ~8h 39m left, around Thu 17 Dec 11:52
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [585/2607 of this run] ['zofenopril'] ZOPROTEC 30 mg film kaplı tablet: 2 use cases  (started 4s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 15h left       188s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 15h left, around Tue 22 Dec 19:06
  note      584 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 03:42

```
sahte_oncul progress   2026-12-17 03:42:48

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [417/520 of this run] e787d2c6e06b I: AV cerrahisi, başka bir kapak için cerrahi geçiren ağı  (started 8m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2641/2746   96.2%  ~8h 39m left       297s/item
  output    7615 questions, 7336 passed the judge (96%)
  overall   ~8h 39m left, around Thu 17 Dec 12:22
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [596/2607 of this run] ['butenafin'] BUTAFLY %1 krem: 3 use cases  (started 9s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 15h left       187s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 15h left, around Tue 22 Dec 19:11
  note      595 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 04:12

```
sahte_oncul progress   2026-12-17 04:12:57

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [423/520 of this run] 6aeaeda92355 I: Adekuat kalitede VKA ile antikoagülasyonun olası olmad  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2647/2746   96.4%  ~8h 17m left       301s/item
  output    7633 questions, 7354 passed the judge (96%)
  overall   ~8h 17m left, around Thu 17 Dec 12:30
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [605/2607 of this run] ['sevelamer karbonat'] RENALAMER CO3 800 mg film tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 12h left       183s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 12h left, around Tue 22 Dec 16:33
  note      604 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 04:43

```
sahte_oncul progress   2026-12-17 04:43:07

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [429/520 of this run] 4daba02cace4 III: MHV'li hastalarda tromboz önlemek için DOAC'lar ve/v  (started 25s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2653/2746   96.6%  ~7h 52m left       305s/item
  output    7651 questions, 7372 passed the judge (96%)
  overall   ~7h 52m left, around Thu 17 Dec 12:35
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [614/2607 of this run] ['omeprazol'] OMEPRAZİD 20 mg mikropellet kapsül: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 13h left       185s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 13h left, around Tue 22 Dec 18:40
  note      613 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 05:13

```
sahte_oncul progress   2026-12-17 05:13:17

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [436/520 of this run] 3907661eef63 I: PVL endokardit ile ilişkiliyse veya tekrarlayan kan tr  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2660/2746   96.9%  ~7h 19m left       306s/item
  output    7670 questions, 7390 passed the judge (96%)
  overall   ~7h 19m left, around Thu 17 Dec 12:32
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [623/2607 of this run] ['genmadex', 'sugammadeks'] GENMADEX 200 mg/2 mL I.V. Enjeksiyonluk Çö  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 17h left       190s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Tue 22 Dec 22:51
  note      622 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 05:43

```
sahte_oncul progress   2026-12-17 05:43:27

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [442/520 of this run] 7f99983fcac2 I: CCTA, obstrüktif CAD için orta veya daha düşük (≤50%)   (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2666/2746   97.1%  ~6h 42m left       302s/item
  output    7687 questions, 7404 passed the judge (96%)
  overall   ~6h 42m left, around Thu 17 Dec 12:26
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [631/2607 of this run] ['kullanıma hazır', 'teriparatid'] TERİCENT 600 mcg/2,4 mL enjeksiyonl  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 21h left       195s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Wed 23 Dec 03:07
  note      630 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 06:13

```
sahte_oncul progress   2026-12-17 06:13:36

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [448/520 of this run] b58f85bdd16d I: Kapak cerrahisi geçiren AF hastalarında, kardiyembolik  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2672/2746   97.3%  ~6h 17m left       306s/item
  output    7705 questions, 7421 passed the judge (96%)
  overall   ~6h 17m left, around Thu 17 Dec 12:31
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [642/2607 of this run] ['secukinumab'] VERXANT 150 mg/1 mL enjeksiyonluk çözelti içeren kulla  (started 59s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       189s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Tue 22 Dec 22:46
  note      641 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 06:43

```
sahte_oncul progress   2026-12-17 06:43:46

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [455/520 of this run] 02bb07cbe3f4 I: AS'nin ciddi olduğu dikkatli bir şekilde onaylandıktan  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2679/2746   97.6%  ~5h 32m left       298s/item
  output    7725 questions, 7440 passed the judge (96%)
  overall   ~5h 32m left, around Thu 17 Dec 12:16
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [652/2607 of this run] ['irbesartan'] REBEVEA® 150 mg Film Tablet: 2 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 20h left       194s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 20h left, around Wed 23 Dec 03:27
  note      651 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 07:13

```
sahte_oncul progress   2026-12-17 07:13:56

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [459/520 of this run] 50de87d5e1d2 I: TAVI, anatomisi uygun olan ≥70 yaşındaki triküspit AV   (started 8m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2683/2746   97.7%  ~5h 25m left       310s/item
  output    7737 questions, 7452 passed the judge (96%)
  overall   ~5h 25m left, around Thu 17 Dec 12:39
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [662/2607 of this run] ['enoksaparin'] CLEXANE 4000 anti-Xa IU/0,4 mL enjeksiyonluk çözelti i  (started 35s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 19h left       192s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 19h left, around Wed 23 Dec 02:20
  note      661 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 07:44

```
sahte_oncul progress   2026-12-17 07:44:06

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [464/520 of this run] 74f5b67a43fc I: Heart Team tarafından operabl kabul edilen semptomlu a  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2688/2746   97.9%  ~5h 05m left       316s/item
  output    7752 questions, 7466 passed the judge (96%)
  overall   ~5h 05m left, around Thu 17 Dec 12:49
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [671/2607 of this run] ['l-ornitin-l-aspartat'] LORNATAT 3 g granül: 2 use cases  (started 0s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 16h left       189s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 16h left, around Wed 23 Dec 00:21
  note      670 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 08:14

```
sahte_oncul progress   2026-12-17 08:14:16

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [471/520 of this run] 4af44da5f3d5 I: CABG geçiren ağır ventriküler SMR'li hastalarda MV cer  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2695/2746   98.1%  ~4h 14m left       299s/item
  output    7771 questions, 7484 passed the judge (96%)
  overall   ~4h 14m left, around Thu 17 Dec 12:28
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [680/2607 of this run] ['kalsiyum karbonat', 'magnezyum karbonat'] GASTREN® 680 mg/80 mg çiğn  (started 42s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 21h left       195s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Wed 23 Dec 05:39
  note      679 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 08:44

```
sahte_oncul progress   2026-12-17 08:44:25

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [475/520 of this run] ec481b86f879 I: PMC için uygun olmayan semptomlu hastalarda MV cerrahi  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [#############################.]  2699/2746   98.3%  ~4h 02m left       309s/item
  output    7783 questions, 7495 passed the judge (96%)
  overall   ~4h 02m left, around Thu 17 Dec 12:46
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [689/2607 of this run] ['propiltiourasil'] PROPYCİL 50 mg tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 18h left       191s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 18h left, around Wed 23 Dec 03:13
  note      688 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 09:14

```
sahte_oncul progress   2026-12-17 09:14:35

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [480/520 of this run] 59b0f897c6bf I: Sol taraflı kapak müdahalesi geçiren ağır TS'li hastal  (started 6m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2704/2746   98.5%  ~3h 39m left       313s/item
  output    7797 questions, 7506 passed the judge (96%)
  overall   ~3h 39m left, around Thu 17 Dec 12:53
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [698/2607 of this run] ['tacrolin', 'takrolimusa'] TACROLİN® % 0,03 merhem: 3 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 17h left       190s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 17h left, around Wed 23 Dec 03:01
  note      697 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 09:44

```
sahte_oncul progress   2026-12-17 09:44:45

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [485/520 of this run] c42a0ccd666e I: Semptomsuz, karışık orta dereceli AV stenozu ve orta d  (started 7m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2709/2746   98.7%  ~3h 20m left       325s/item
  output    7812 questions, 7518 passed the judge (96%)
  overall   ~3h 20m left, around Thu 17 Dec 13:04
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [708/2607 of this run] ['lg pfu'] VARİVİO 0,5 mL SC Enjeksiyonluk Süspansiyon Hazırlamak İçin  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 19h left       192s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 19h left, around Wed 23 Dec 04:50
  note      707 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 10:14

```
sahte_oncul progress   2026-12-17 10:14:55

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [494/520 of this run] 15f4aa51a84f III: MHV'li hastalarda tromboz önlemek için DOAC'lar ve/v  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2718/2746   99.0%  ~2h 28m left       319s/item
  output    7835 questions, 7541 passed the judge (96%)
  overall   ~2h 28m left, around Thu 17 Dec 12:43
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [718/2607 of this run] ['vardenafil'] VAREKSİL 5 mg film kaplı tablet: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 18h left       191s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 18h left, around Wed 23 Dec 04:23
  note      717 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 10:45

```
sahte_oncul progress   2026-12-17 10:45:05

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [499/520 of this run] 016a8cf363c5 III: TAVI sonrası trombozunu önlemek için DAPT, açık bir   (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2723/2746   99.2%  ~2h 04m left       324s/item
  output    7850 questions, 7553 passed the judge (96%)
  overall   ~2h 04m left, around Thu 17 Dec 12:49
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [727/2607 of this run] ['regorafenib'] STIVARGA® 40 mg film kaplı tablet: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 18h left       191s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 18h left, around Wed 23 Dec 05:10
  note      726 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 11:15

```
sahte_oncul progress   2026-12-17 11:15:15

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [506/520 of this run] 945b000deafa I: Kapak trombozuyla ilişkilendirilemeyen anlamlı kapak d  (started 1m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2730/2746   99.4%  ~1h 25m left       321s/item
  output    7868 questions, 7570 passed the judge (96%)
  overall   ~1h 25m left, around Thu 17 Dec 12:40
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [735/2607 of this run] ['polisakkarid serotip'] PREVENAR 20® 0,5 mL IM enjeksiyonluk süspansi  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       196s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Wed 23 Dec 09:21
  note      734 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 11:45

```
sahte_oncul progress   2026-12-17 11:45:25

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [512/520 of this run] dd8622e62258 I: SCORE2-OP, görünürde sağlıklı, 70 yaş ve üzeri, yerleş  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2736/2746   99.6%  ~51m left          308s/item
  output    7885 questions, 7584 passed the judge (96%)
  overall   ~51m left, around Thu 17 Dec 12:36
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [745/2607 of this run] ['sodyum bikarbonat', 'tartarik asit'] PURGYL %11 + %12,5 Oral Çözelti  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       196s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Wed 23 Dec 09:51
  note      744 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 12:15

```
sahte_oncul progress   2026-12-17 12:15:34

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [517/520 of this run] acca9b610b9e I: HIV'li, ≥40 yaşında birincil koruma grubundaki kişiler  (started 4m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2741/2746   99.8%  ~25m left          305s/item
  output    7900 questions, 7599 passed the judge (96%)
  overall   ~25m left, around Thu 17 Dec 12:41
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [754/2607 of this run] ['budesonid', 'formoterol'] COMBİPACK EASYHALER 12mcg/200mcg inhalasyo  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 20h left       195s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 20h left, around Wed 23 Dec 09:14
  note      753 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 12:45

```
sahte_oncul progress   2026-12-17 12:45:44

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2745/2746  100.0%  ~5m left           311s/item
  output    7907 questions, 7605 passed the judge (96%)
  overall   ~5m left, around Thu 17 Dec 12:50
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [764/2607 of this run] ['köpük', 'minoksidil'] ANDROVİUM % 2 Topikal Köpük: 1 use cases  (started 54s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 21h left       195s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Wed 23 Dec 10:01
  note      763 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 12:53

```
sahte_oncul progress   2026-12-17 12:53:28

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2745/2746  100.0%  ~5m left           311s/item
  output    7907 questions, 7605 passed the judge (96%)
  overall   ~5m left, around Thu 17 Dec 12:58
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [767/2607 of this run] ['everolimus'] AFINITOR 10 mg tablet: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 19h left       193s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 19h left, around Wed 23 Dec 08:24
  note      766 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 12:53

```
sahte_oncul progress   2026-12-17 12:53:37

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2745/2746  100.0%  ~5m left           311s/item
  output    7907 questions, 7605 passed the judge (96%)
  overall   ~5m left, around Thu 17 Dec 12:58
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [767/2607 of this run] ['everolimus'] AFINITOR 10 mg tablet: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-15 19:33)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 19h left       193s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 19h left, around Wed 23 Dec 08:24
  note      766 calls failed for good in the latest run (drug_context_20261215_193232_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 13:23

```
sahte_oncul progress   2026-12-17 13:23:48

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2745/2746  100.0%  ~5m left           311s/item
  output    7907 questions, 7605 passed the judge (96%)
  overall   ~5m left, around Thu 17 Dec 13:28
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [9/2607 of this run] ['mentol', 'metil salisilat'] KAMFOLİN® 150 mg/g+100 mg/g Merhem: 3 us  (started 58s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 12:54)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 21h left       195s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 21h left, around Wed 23 Dec 10:43
  note      8 calls failed for good in the latest run (drug_context_20261217_125343_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 13:53

```
sahte_oncul progress   2026-12-17 13:53:57

wrong_rec.py  (not running, current step: generate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2745/2746  100.0%  ~5m left           311s/item
  output    7907 questions, 7605 passed the judge (96%)
  overall   ~5m left, around Thu 17 Dec 13:59
  note      1 calls failed for good in the latest run (wrong_rec_20261215_193232_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: generate)
  now on    generate [18/2607 of this run] ['demir ıı', 'çinko'] ZİNCİRON 40 mg+15 mg/5 ml şurup: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 12:54)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 18h left       191s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 18h left, around Wed 23 Dec 08:25
  note      17 calls failed for good in the latest run (drug_context_20261217_125343_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 14:03

```
sahte_oncul progress   2026-12-17 14:03:25

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1/1 of this run] 1824e22af9d0 I: Native veya onarılmış koarktasyonu olan hastalarda, ao  (started 3s ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2745/2746  100.0%  ~5m left           311s/item
  output    7907 questions, 7605 passed the judge (96%)
  overall   ~5m left, around Thu 17 Dec 14:08

drug_context.py  (RUNNING, current step: generate)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 12:54)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       196s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Wed 23 Dec 12:14

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 14:05

```
sahte_oncul progress   2026-12-17 14:05:52

wrong_rec.py  (RUNNING, current step: generate)
  now on    generate [1/1 of this run] 1824e22af9d0 I: Native veya onarılmış koarktasyonu olan hastalarda, ao  (started 2m ago)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2745/2746  100.0%  ~5m left           311s/item
  output    7907 questions, 7605 passed the judge (96%)
  overall   ~5m left, around Thu 17 Dec 14:11

drug_context.py  (RUNNING, current step: generate)
  now on    generate [1/2607 of this run] ['losartan'] LOSARTİL® 100 mg film kaplı tablet: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     4/2611    0.2%  ~5d 22h left       196s/item
  output    24 questions, 24 passed the judge (100%)
  overall   ~5d 22h left, around Wed 23 Dec 12:16

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 14:36

```
sahte_oncul progress   2026-12-17 14:36:03

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [5/2607 of this run] ['empagliflozin'] JARDIANCE 10 mg film kaplı tablet: 3 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]     8/2611    0.3%  ~6d 9h left        213s/item
  output    40 questions, 36 passed the judge (90%)
  overall   ~6d 9h left, around Thu 24 Dec 00:28

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 15:06

```
sahte_oncul progress   2026-12-17 15:06:13

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [8/2607 of this run] ['lenalidomid'] KOMPLİA 10 mg sert kapsül: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    11/2611    0.4%  ~7d 4h left        238s/item
  output    56 questions, 52 passed the judge (93%)
  overall   ~7d 4h left, around Thu 24 Dec 19:17

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 15:36

```
sahte_oncul progress   2026-12-17 15:36:23

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [9/2607 of this run] ['mentol', 'metil salisilat'] KAMFOLİN® 150 mg/g+100 mg/g Merhem: 3 us  (started 18m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    12/2611    0.5%  ~7d 14h left       253s/item
  output    62 questions, 58 passed the judge (94%)
  overall   ~7d 14h left, around Fri 25 Dec 06:14

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 16:06

```
sahte_oncul progress   2026-12-17 16:06:34

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [14/2607 of this run] ['lerkanidipin'] LERNİPİN® 20 mg film kaplı tablet: 1 use cases  (started 43s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    17/2611    0.7%  ~8d 19h left       293s/item
  output    82 questions, 76 passed the judge (93%)
  overall   ~8d 19h left, around Sat 26 Dec 11:10

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 16:36

```
sahte_oncul progress   2026-12-17 16:36:44

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [18/2607 of this run] ['demir ıı', 'çinko'] ZİNCİRON 40 mg+15 mg/5 ml şurup: 1 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    21/2611    0.8%  ~9d 8h left        312s/item
  output    98 questions, 90 passed the judge (92%)
  overall   ~9d 8h left, around Sun 27 Dec 01:17

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 17:06

```
sahte_oncul progress   2026-12-17 17:06:54

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [21/2607 of this run] ['tadalafil'] TADARTER 20 mg film kaplı tablet: 2 use cases  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    24/2611    0.9%  ~9d 21h left       330s/item
  output    108 questions, 100 passed the judge (93%)
  overall   ~9d 21h left, around Sun 27 Dec 14:08

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 17:37

```
sahte_oncul progress   2026-12-17 17:37:05

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [25/2607 of this run] ['midazolam'] DEMİZOLAM 5 mg/5 mL IM/IV Enjektabl Solüsyon İçeren Ampu  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    28/2611    1.1%  ~10d 8h left       347s/item
  output    120 questions, 112 passed the judge (93%)
  overall   ~10d 8h left, around Mon 28 Dec 02:26

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 18:07

```
sahte_oncul progress   2026-12-17 18:07:15

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [27/2607 of this run] ['kapesitabin'] KAPEDA 150 mg film kaplı tablet: 3 use cases  (started 15m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    30/2611    1.1%  ~11d 0h left       368s/item
  output    132 questions, 119 passed the judge (90%)
  overall   ~11d 0h left, around Mon 28 Dec 18:12

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 18:37

```
sahte_oncul progress   2026-12-17 18:37:25

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [30/2607 of this run] ['azasitidin'] AZADİN 100 mg SC enjeksiyonluk süspansiyon için toz içe  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    33/2611    1.3%  ~12d 0h left       403s/item
  output    148 questions, 135 passed the judge (91%)
  overall   ~12d 0h left, around Tue 29 Dec 19:05

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 19:07

```
sahte_oncul progress   2026-12-17 19:07:35

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [33/2607 of this run] ['remifentanil'] OPIVA 2 mg IV enjeksiyonluk çözelti hazırlamak için l  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    36/2611    1.4%  ~13d 1h left       438s/item
  output    162 questions, 149 passed the judge (92%)
  overall   ~13d 1h left, around Wed 30 Dec 20:24

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 19:37

```
sahte_oncul progress   2026-12-17 19:37:45

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [37/2607 of this run] ['lurasidon'] LUNİVEX® 60 mg film kaplı tablet: 3 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    40/2611    1.5%  ~13d 12h left      454s/item
  output    176 questions, 163 passed the judge (93%)
  overall   ~13d 12h left, around Thu 31 Dec 07:38

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 20:07

```
sahte_oncul progress   2026-12-17 20:07:56

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [40/2607 of this run] ['gabapentin'] NEURONTİN 600 mg çentikli film kaplı tablet: 3 use cas  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [..............................]    43/2611    1.6%  ~14d 5h left       479s/item
  output    190 questions, 175 passed the judge (92%)
  overall   ~14d 5h left, around Fri 01 Jan 02:00

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 20:38

```
sahte_oncul progress   2026-12-17 20:38:06

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [43/2607 of this run] ['boğmaca toksoidi', 'difteri toksoidi', 'tetanoz toksoidi'] ADACEL 0,  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    46/2611    1.8%  ~14d 17h left      496s/item
  output    204 questions, 189 passed the judge (93%)
  overall   ~14d 17h left, around Fri 01 Jan 13:56

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 21:08

```
sahte_oncul progress   2026-12-17 21:08:16

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [46/2607 of this run] ['kaspofungin'] CASPOBİEM 70 mg I.V.İnfüzyon İçin Liyofilize Toz: 3 us  (started 38s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    49/2611    1.9%  ~15d 16h left      529s/item
  output    220 questions, 203 passed the judge (92%)
  overall   ~15d 16h left, around Sat 02 Jan 13:45

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 21:38

```
sahte_oncul progress   2026-12-17 21:38:25

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [48/2607 of this run] ['ankükolin', 'arasında değişen hacimde', 'dakikadır', 'gbq', 'gbq ara  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    51/2611    2.0%  ~16d 6h left       549s/item
  output    232 questions, 214 passed the judge (92%)
  overall   ~16d 6h left, around Sun 03 Jan 04:13

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 22:08

```
sahte_oncul progress   2026-12-17 22:08:35

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [51/2607 of this run] ['aşağıdakileri'] AREXVY-GSK 0,5 ml IM enjeksiyonluk süspansiyon hazır  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    54/2611    2.1%  ~17d 1h left       576s/item
  output    248 questions, 227 passed the judge (92%)
  overall   ~17d 1h left, around Sun 03 Jan 23:36

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 22:38

```
sahte_oncul progress   2026-12-17 22:38:45

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [54/2607 of this run] ['fondaparinuks'] ARİXTRA® 2,5 mg/0,5 ml Enjeksiyonluk Çözelti: 3 use   (started 8m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    57/2611    2.2%  ~17d 1h left       578s/item
  output    260 questions, 239 passed the judge (92%)
  overall   ~17d 1h left, around Mon 04 Jan 00:26

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 23:08

```
sahte_oncul progress   2026-12-17 23:08:55

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [57/2607 of this run] ['flukonazol'] CANDİNAZOL 150 mg sert kapsül: 3 use cases  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    60/2611    2.3%  ~17d 4h left       582s/item
  output    276 questions, 251 passed the judge (91%)
  overall   ~17d 4h left, around Mon 04 Jan 03:17

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-17 23:39

```
sahte_oncul progress   2026-12-17 23:39:05

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [59/2607 of this run] ['moksifloksasin'] MOXİPREC 400 mg film tablet: 3 use cases  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    62/2611    2.4%  ~17d 9h left       590s/item
  output    288 questions, 261 passed the judge (91%)
  overall   ~17d 9h left, around Mon 04 Jan 09:36

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 00:09

```
sahte_oncul progress   2026-12-18 00:09:15

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [63/2607 of this run] ['piroksikam'] FELDEN FLASH 20 mg tablet: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    66/2611    2.5%  ~17d 6h left       587s/item
  output    304 questions, 277 passed the judge (91%)
  overall   ~17d 6h left, around Mon 04 Jan 07:01

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 00:39

```
sahte_oncul progress   2026-12-18 00:39:25

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [65/2607 of this run] ['kalsiyum karbonat'] EFERCAL 1000 mg efervesan tablet: 3 use cases  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    68/2611    2.6%  ~17d 17h left      602s/item
  output    314 questions, 285 passed the judge (91%)
  overall   ~17d 17h left, around Mon 04 Jan 18:00

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 01:09

```
sahte_oncul progress   2026-12-18 01:09:35

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [69/2607 of this run] ['de'] FUNGIZONE 50 mg infüzyonluk çözelti hazırlamak için toz: 3 use   (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    72/2611    2.8%  ~17d 18h left      605s/item
  output    332 questions, 301 passed the judge (91%)
  overall   ~17d 18h left, around Mon 04 Jan 20:03

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 01:39

```
sahte_oncul progress   2026-12-18 01:39:45

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [71/2607 of this run] ['asetilsalisilik asit', 'rosuvastatin'] ASELİP® 20 mg / 100 mg eferve  (started 12m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    74/2611    2.8%  ~17d 20h left      608s/item
  output    344 questions, 311 passed the judge (90%)
  overall   ~17d 20h left, around Mon 04 Jan 21:54

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 02:09

```
sahte_oncul progress   2026-12-18 02:09:55

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [77/2607 of this run] ['ibuprofen', 'levomentol'] İBUMENT %5+ %3 Jel: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    80/2611    3.1%  ~17d 10h left      596s/item
  output    366 questions, 333 passed the judge (91%)
  overall   ~17d 10h left, around Mon 04 Jan 12:54

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 02:40

```
sahte_oncul progress   2026-12-18 02:40:06

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [80/2607 of this run] ['bimekizumab', 'kullanıma hazır'] BİMZELX 160 mg/mL SC enjeksiyonluk   (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    83/2611    3.2%  ~17d 5h left       589s/item
  output    384 questions, 347 passed the judge (90%)
  overall   ~17d 5h left, around Mon 04 Jan 08:15

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 03:10

```
sahte_oncul progress   2026-12-18 03:10:16

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [83/2607 of this run] ['biotin'] BİOSHİNE 5000 mcg sert kapsül: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    86/2611    3.3%  ~16d 21h left      579s/item
  output    400 questions, 363 passed the judge (91%)
  overall   ~16d 21h left, around Mon 04 Jan 01:04

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 03:40

```
sahte_oncul progress   2026-12-18 03:40:26

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [86/2607 of this run] ['brimonidin'] BREMON %0.2 göz damlası: 3 use cases  (started 11m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    89/2611    3.4%  ~16d 19h left      576s/item
  output    412 questions, 372 passed the judge (90%)
  overall   ~16d 19h left, around Sun 03 Jan 23:15

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 04:10

```
sahte_oncul progress   2026-12-18 04:10:36

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [89/2607 of this run] ['doksorubisin', 'kapsüllenmiş'] DOKSOMED 50 mg/25 mL infüzyonluk çöze  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    92/2611    3.5%  ~17d 8h left       596s/item
  output    430 questions, 390 passed the judge (91%)
  overall   ~17d 8h left, around Mon 04 Jan 13:00

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 04:40

```
sahte_oncul progress   2026-12-18 04:40:45

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [92/2607 of this run] ['bosutinib'] BOSULİF® 400 mg film kaplı tablet: 2 use cases  (started 3s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    95/2611    3.6%  ~17d 6h left       594s/item
  output    444 questions, 404 passed the judge (91%)
  overall   ~17d 6h left, around Mon 04 Jan 11:39

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 05:10

```
sahte_oncul progress   2026-12-18 05:10:55

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [96/2607 of this run] ['eliglustat'] CERDELGA 84 mg sert kapsül: 1 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]    99/2611    3.8%  ~16d 18h left      577s/item
  output    458 questions, 416 passed the judge (91%)
  overall   ~16d 18h left, around Sun 03 Jan 23:30

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 05:41

```
sahte_oncul progress   2026-12-18 05:41:06

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [99/2607 of this run] ['klaritromisin'] KLACİD 500 mg film kaplı tablet: 3 use cases  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   102/2611    3.9%  ~16d 7h left       562s/item
  output    470 questions, 422 passed the judge (90%)
  overall   ~16d 7h left, around Sun 03 Jan 13:37

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 06:11

```
sahte_oncul progress   2026-12-18 06:11:16

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [101/2607 of this run] ['gadolinyum oksit', 'gadoterik aside'] GADONET 7,5 mmol/15 mL enjeksi  (started 16m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   104/2611    4.0%  ~16d 8h left       564s/item
  output    482 questions, 432 passed the judge (90%)
  overall   ~16d 8h left, around Sun 03 Jan 15:07

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 06:41

```
sahte_oncul progress   2026-12-18 06:41:26

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [104/2607 of this run] ['zuklopentiksol'] CLOPIXOL® 2 mg film kaplı tablet: 3 use cases  (started 43s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   106/2611    4.1%  ~17d 1h left       589s/item
  output    494 questions, 442 passed the judge (89%)
  overall   ~17d 1h left, around Mon 04 Jan 08:24
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 07:11

```
sahte_oncul progress   2026-12-18 07:11:36

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [107/2607 of this run] ['zuklopentiksol dekanoat'] CLOPIXOL® DEPOT 200 mg/ml IM enjeksiyonluk  (started 30s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   109/2611    4.2%  ~17d 0h left       588s/item
  output    510 questions, 456 passed the judge (89%)
  overall   ~17d 0h left, around Mon 04 Jan 07:55
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 07:41

```
sahte_oncul progress   2026-12-18 07:41:46

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [110/2607 of this run] ['dakarbazin'] DETİCENE 200 mg liyofilize toz içeren flakon: 3 use cas  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   112/2611    4.3%  ~16d 6h left       563s/item
  output    524 questions, 468 passed the judge (89%)
  overall   ~16d 6h left, around Sun 03 Jan 14:28
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 08:11

```
sahte_oncul progress   2026-12-18 08:11:56

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [112/2607 of this run] ['prednizolon'] DELTACORTRİL 5 mg tablet: 3 use cases  (started 8m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   114/2611    4.4%  ~16d 21h left      584s/item
  output    536 questions, 478 passed the judge (89%)
  overall   ~16d 21h left, around Mon 04 Jan 05:16
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 08:42

```
sahte_oncul progress   2026-12-18 08:42:06

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [115/2607 of this run] ['sodyum valproat'] DEPAKİN % 20 oral çözelti: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   117/2611    4.5%  ~16d 22h left      587s/item
  output    550 questions, 492 passed the judge (89%)
  overall   ~16d 22h left, around Mon 04 Jan 07:15
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 09:12

```
sahte_oncul progress   2026-12-18 09:12:16

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [117/2607 of this run] ['deksketoprofen', 'tiyokolşikosid'] FLEXMUS 25 mg/8 mg efervesan tabl  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   119/2611    4.6%  ~17d 8h left       601s/item
  output    562 questions, 503 passed the judge (90%)
  overall   ~17d 8h left, around Mon 04 Jan 17:33
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 09:42

```
sahte_oncul progress   2026-12-18 09:42:26

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [119/2607 of this run] ['sefdinir'] TAMCEF 600 mg efervesan tablet: 3 use cases  (started 8m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   121/2611    4.6%  ~17d 16h left      613s/item
  output    574 questions, 515 passed the judge (90%)
  overall   ~17d 16h left, around Tue 05 Jan 01:54
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 10:12

```
sahte_oncul progress   2026-12-18 10:12:37

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [122/2607 of this run] ['ibuprofen', 'klorfenamin', 'psödoefedrin'] DROFLU COLD PLUS 100 mg +  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   124/2611    4.7%  ~17d 15h left      613s/item
  output    592 questions, 531 passed the judge (90%)
  overall   ~17d 15h left, around Tue 05 Jan 01:43
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 10:42

```
sahte_oncul progress   2026-12-18 10:42:47

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [125/2607 of this run] ['kalsiyum dobesilat'] DOKSİLAT 500 mg sert kapsül: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   127/2611    4.9%  ~18d 6h left       635s/item
  output    604 questions, 539 passed the judge (89%)
  overall   ~18d 6h left, around Tue 05 Jan 16:56
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 11:12

```
sahte_oncul progress   2026-12-18 11:12:57

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [127/2607 of this run] ['deksketoprofen', 'parasetamol'] DEXPASS 50/300 mg film kaplı tablet:  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#.............................]   129/2611    4.9%  ~18d 14h left      648s/item
  output    616 questions, 551 passed the judge (89%)
  overall   ~18d 14h left, around Wed 06 Jan 02:02
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 11:43

```
sahte_oncul progress   2026-12-18 11:43:07

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [130/2607 of this run] ['lidokain', 'prilokain'] JETEX® %5 krem: 3 use cases  (started 11m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   132/2611    5.1%  ~18d 8h left       640s/item
  output    628 questions, 563 passed the judge (90%)
  overall   ~18d 8h left, around Tue 05 Jan 20:21
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 12:13

```
sahte_oncul progress   2026-12-18 12:13:17

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [134/2607 of this run] ['erlotinib'] TARTADA 25 mg film kaplı tablet: 2 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   136/2611    5.2%  ~18d 6h left       638s/item
  output    648 questions, 582 passed the judge (90%)
  overall   ~18d 6h left, around Tue 05 Jan 18:49
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 12:43

```
sahte_oncul progress   2026-12-18 12:43:27

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [136/2607 of this run] ['etanersept'] ENBREL® 25 mg/0,5 ml SC enjeksiyonluk çözelti için kull  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   138/2611    5.3%  ~18d 16h left      653s/item
  output    658 questions, 591 passed the judge (90%)
  overall   ~18d 16h left, around Wed 06 Jan 05:22
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 13:13

```
sahte_oncul progress   2026-12-18 13:13:37

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [141/2607 of this run] ['gadobutrol'] GENBUTROL 15 mmol/15 mL enjeksiyonluk çözelti: 3 use ca  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   143/2611    5.5%  ~17d 15h left      617s/item
  output    678 questions, 607 passed the judge (90%)
  overall   ~17d 15h left, around Tue 05 Jan 04:28
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 13:43

```
sahte_oncul progress   2026-12-18 13:43:48

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [145/2607 of this run] ['seftriakson'] CEPHAXON 1 g IM enjeksiyonluk çözelti hazırlamak için   (started 15s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   147/2611    5.6%  ~17d 18h left      623s/item
  output    694 questions, 623 passed the judge (90%)
  overall   ~17d 18h left, around Tue 05 Jan 08:14
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 14:13

```
sahte_oncul progress   2026-12-18 14:13:58

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [147/2607 of this run] ['seftriakson', 'seftriakson baz’a'] DESEFİN 0,5 g I.M. enjeksiyonluk   (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   149/2611    5.7%  ~18d 2h left       636s/item
  output    702 questions, 629 passed the judge (90%)
  overall   ~18d 2h left, around Tue 05 Jan 17:11
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 14:44

```
sahte_oncul progress   2026-12-18 14:44:08

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [150/2607 of this run] ['tezepelumab'] TEZSPIRE™ 210 mg/1,91 mL enjeksiyonluk çözelti içeren   (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   152/2611    5.8%  ~18d 7h left       644s/item
  output    720 questions, 647 passed the judge (90%)
  overall   ~18d 7h left, around Tue 05 Jan 22:37
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 15:14

```
sahte_oncul progress   2026-12-18 15:14:18

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [153/2607 of this run] ['pomalidomid'] POLMİDA® 2 mg sert kapsül: 3 use cases  (started 11m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   155/2611    5.9%  ~17d 12h left      617s/item
  output    730 questions, 657 passed the judge (90%)
  overall   ~17d 12h left, around Tue 05 Jan 04:07
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 15:44

```
sahte_oncul progress   2026-12-18 15:44:29

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [158/2607 of this run] ['kandesartan'] UCAND 8 mg tablet: 3 use cases  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   160/2611    6.1%  ~17d 0h left       599s/item
  output    748 questions, 675 passed the judge (90%)
  overall   ~17d 0h left, around Mon 04 Jan 15:49
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 16:14

```
sahte_oncul progress   2026-12-18 16:14:39

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [160/2607 of this run] ['vazopressine'] VASOGUS 20 ünite/ml enjeksiyonluk çözelti: 3 use case  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   162/2611    6.2%  ~17d 9h left       613s/item
  output    760 questions, 685 passed the judge (90%)
  overall   ~17d 9h left, around Tue 05 Jan 01:15
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 16:44

```
sahte_oncul progress   2026-12-18 16:44:49

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [163/2607 of this run] ['amlodipin', 'hidroklorotiyazid', 'olmesartan'] EXCALİBA® PLUS 40 mg/  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   165/2611    6.3%  ~16d 23h left      599s/item
  output    778 questions, 699 passed the judge (90%)
  overall   ~16d 23h left, around Mon 04 Jan 15:53
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 17:15

```
sahte_oncul progress   2026-12-18 17:14:59

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [166/2607 of this run] ['klorpromazin klorhidrat'] LARGACTİL 100 mg kaplı tablet: 3 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   168/2611    6.4%  ~16d 17h left      592s/item
  output    790 questions, 711 passed the judge (90%)
  overall   ~16d 17h left, around Mon 04 Jan 10:51
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 17:45

```
sahte_oncul progress   2026-12-18 17:45:10

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [170/2607 of this run] ['levetirasetam'] VETRiA® i 00 mg/ml oral çözelti: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   172/2611    6.6%  ~16d 4h left       573s/item
  output    810 questions, 731 passed the judge (90%)
  overall   ~16d 4h left, around Sun 03 Jan 22:10
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 18:15

```
sahte_oncul progress   2026-12-18 18:15:20

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [173/2607 of this run] ['hidroksizin dihidroklorür'] ATARAX 2 mg/mL şurup: 2 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   175/2611    6.7%  ~16d 5h left       575s/item
  output    824 questions, 743 passed the judge (90%)
  overall   ~16d 5h left, around Sun 03 Jan 23:20
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 18:45

```
sahte_oncul progress   2026-12-18 18:45:30

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [176/2607 of this run] ['akalabrutinib'] CALQUENCETM 100 mg film kaplı tablet: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   178/2611    6.8%  ~15d 21h left      565s/item
  output    836 questions, 755 passed the judge (90%)
  overall   ~15d 21h left, around Sun 03 Jan 16:29
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 19:15

```
sahte_oncul progress   2026-12-18 19:15:40

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [179/2607 of this run] ['famotidin'] GASTEROL 40 mg Film Kaplı Tablet: 3 use cases  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   181/2611    6.9%  ~15d 12h left      552s/item
  output    850 questions, 767 passed the judge (90%)
  overall   ~15d 12h left, around Sun 03 Jan 07:43
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 19:45

```
sahte_oncul progress   2026-12-18 19:45:51

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [182/2607 of this run] ['polietilen glikol'] BARSOLAX 8.5 g Oral Çözelti Hazırlamak için Toz:  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   184/2611    7.0%  ~15d 14h left      556s/item
  output    866 questions, 783 passed the judge (90%)
  overall   ~15d 14h left, around Sun 03 Jan 10:25
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 20:16

```
sahte_oncul progress   2026-12-18 20:16:01

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [186/2607 of this run] ['boğmaca toksoidi', 'difteri toksoidi', 'edilmiştir', 'tetanoz toksoi  (started 57s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   188/2611    7.2%  ~15d 12h left      554s/item
  output    886 questions, 801 passed the judge (90%)
  overall   ~15d 12h left, around Sun 03 Jan 09:09
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 20:46

```
sahte_oncul progress   2026-12-18 20:46:11

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [189/2607 of this run] ['kolekalsiferol'] VİDEROL-3 300.000 I.U./ml I.M. çözelti: 1 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   191/2611    7.3%  ~15d 13h left      556s/item
  output    902 questions, 814 passed the judge (90%)
  overall   ~15d 13h left, around Sun 03 Jan 10:17
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 21:16

```
sahte_oncul progress   2026-12-18 21:16:21

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [191/2607 of this run] ['entekavir'] EPERİA 1 mg film kaplı tablet: 3 use cases  (started 13m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   193/2611    7.4%  ~15d 20h left      567s/item
  output    910 questions, 822 passed the judge (90%)
  overall   ~15d 20h left, around Sun 03 Jan 18:07
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 21:46

```
sahte_oncul progress   2026-12-18 21:46:32

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [196/2607 of this run] ['latanoprost'] LATARAMİS % 0,005 göz damlası, çözelti: 2 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   198/2611    7.6%  ~15d 10h left      553s/item
  output    928 questions, 840 passed the judge (91%)
  overall   ~15d 10h left, around Sun 03 Jan 08:20
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 22:16

```
sahte_oncul progress   2026-12-18 22:16:43

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [198/2607 of this run] ['için yaklaşık', 'pertuzumab', 'yaklaşık'] PERJETA 420 mg/ 14 mL kons  (started 15m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   200/2611    7.7%  ~15d 12h left      556s/item
  output    938 questions, 848 passed the judge (90%)
  overall   ~15d 12h left, around Sun 03 Jan 10:36
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 22:46

```
sahte_oncul progress   2026-12-18 22:46:54

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [201/2607 of this run] ['eplontersen'] VEYNUATM 45 mg/0,8 mL enjeksiyonluk çözelti içeren kul  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   203/2611    7.8%  ~15d 19h left      567s/item
  output    954 questions, 863 passed the judge (90%)
  overall   ~15d 19h left, around Sun 03 Jan 18:17
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 23:17

```
sahte_oncul progress   2026-12-18 23:17:04

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [206/2607 of this run] ['guselkumab', 'kullanıma hazır'] TREMFYA 100 mg/mL enjeksiyonluk çöze  (started 36s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   208/2611    8.0%  ~15d 12h left      559s/item
  output    972 questions, 878 passed the judge (90%)
  overall   ~15d 12h left, around Sun 03 Jan 12:08
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-18 23:47

```
sahte_oncul progress   2026-12-18 23:47:15

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [210/2607 of this run] ['siproheptadin'] VİNA elixir: 3 use cases  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   212/2611    8.1%  ~15d 2h left       544s/item
  output    986 questions, 890 passed the judge (90%)
  overall   ~15d 2h left, around Sun 03 Jan 02:26
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 00:17

```
sahte_oncul progress   2026-12-19 00:17:25

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [214/2607 of this run] ['posakonazol'] POSAKSİN® 100 mg gastro rezistan tablet: 3 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [##............................]   216/2611    8.3%  ~14d 16h left      530s/item
  output    1002 questions, 904 passed the judge (90%)
  overall   ~14d 16h left, around Sat 02 Jan 17:04
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 00:47

```
sahte_oncul progress   2026-12-19 00:47:36

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [217/2607 of this run] ['setirizin dihidroklorür'] ALLERSET® 10 mg/ml oral damla, çözelti: 2   (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   219/2611    8.4%  ~14d 15h left      530s/item
  output    1018 questions, 918 passed the judge (90%)
  overall   ~14d 15h left, around Sat 02 Jan 16:40
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 01:17

```
sahte_oncul progress   2026-12-19 01:17:46

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [221/2607 of this run] ['dimetil'] TN15DttToeWcJ.pdf: 1 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   223/2611    8.5%  ~14d 14h left      528s/item
  output    1034 questions, 932 passed the judge (90%)
  overall   ~14d 14h left, around Sat 02 Jan 15:21
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 01:47

```
sahte_oncul progress   2026-12-19 01:47:57

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [225/2607 of this run] ['omalizumab'] OMLYCLO 150 mg/mL enjeksiyonluk çözelti içeren kullanım  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   227/2611    8.7%  ~14d 0h left       508s/item
  output    1048 questions, 942 passed the judge (90%)
  overall   ~14d 0h left, around Sat 02 Jan 02:01
  note      1 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 02:18

```
sahte_oncul progress   2026-12-19 02:18:07

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [227/2607 of this run] ['ursodeoksikolik asit'] URSABAY 250 mg kapsül: 3 use cases  (started 12s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   228/2611    8.7%  ~14d 17h left      534s/item
  output    1050 questions, 944 passed the judge (90%)
  overall   ~14d 17h left, around Sat 02 Jan 19:36
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 02:48

```
sahte_oncul progress   2026-12-19 02:48:17

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [230/2607 of this run] ['antikor molekülüne yaklaşık', 'sacituzumab govitekan'] TRODELVY® 200  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   231/2611    8.8%  ~14d 16h left      533s/item
  output    1062 questions, 956 passed the judge (90%)
  overall   ~14d 16h left, around Sat 02 Jan 19:13
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 03:18

```
sahte_oncul progress   2026-12-19 03:18:28

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [234/2607 of this run] ['finerenon'] KERENDIA® 10 mg film kaplı tablet: 2 use cases  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   235/2611    9.0%  ~14d 8h left       522s/item
  output    1078 questions, 972 passed the judge (90%)
  overall   ~14d 8h left, around Sat 02 Jan 12:00
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 03:48

```
sahte_oncul progress   2026-12-19 03:48:38

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [237/2607 of this run] ['bendamustin'] BEASTİN 25 mg İ.V. infüzyon için liyofilize toz içeren  (started 11m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   238/2611    9.1%  ~14d 8h left       523s/item
  output    1090 questions, 982 passed the judge (90%)
  overall   ~14d 8h left, around Sat 02 Jan 12:46
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 04:18

```
sahte_oncul progress   2026-12-19 04:18:48

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [239/2607 of this run] ['kolesevelam'] KOVEL 625 mg film kaplı tablet: 3 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   240/2611    9.2%  ~14d 18h left      539s/item
  output    1102 questions, 992 passed the judge (90%)
  overall   ~14d 18h left, around Sat 02 Jan 23:18
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 04:48

```
sahte_oncul progress   2026-12-19 04:48:59

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [243/2607 of this run] ['insülin glarjin'] LANTUS® SoloStar® 100 U/mL S.C. Enjeksiyonluk Çöze  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   244/2611    9.3%  ~14d 3h left       516s/item
  output    1118 questions, 1006 passed the judge (90%)
  overall   ~14d 3h left, around Sat 02 Jan 08:00
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 05:19

```
sahte_oncul progress   2026-12-19 05:19:09

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [247/2607 of this run] ['tamsulosin'] ÜROMAX® 0,4 mg MR değiştirilmiş salımlı sert kapsül: 1   (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   248/2611    9.5%  ~14d 17h left      539s/item
  output    1134 questions, 1021 passed the judge (90%)
  overall   ~14d 17h left, around Sat 02 Jan 23:17
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 05:49

```
sahte_oncul progress   2026-12-19 05:49:19

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [252/2607 of this run] ['sunitinib malat'] SUNUBİS 25 mg sert kapsül: 3 use cases  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   253/2611    9.7%  ~13d 18h left      505s/item
  output    1152 questions, 1037 passed the judge (90%)
  overall   ~13d 18h left, around Sat 02 Jan 00:21
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 06:19

```
sahte_oncul progress   2026-12-19 06:19:30

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [259/2607 of this run] ['guselkumab'] TREMFYA 200 mg/20 mL infüzyonluk çözelti hazırlamak içi  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   260/2611   10.0%  ~13d 1h left       480s/item
  output    1172 questions, 1055 passed the judge (90%)
  overall   ~13d 1h left, around Fri 01 Jan 07:27
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 06:49

```
sahte_oncul progress   2026-12-19 06:49:40

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [262/2607 of this run] ['hidroksikarbamid'] HYDMOXİA 500 mg sert kapsül: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   263/2611   10.1%  ~13d 11h left      496s/item
  output    1188 questions, 1071 passed the judge (90%)
  overall   ~13d 11h left, around Fri 01 Jan 18:13
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 07:19

```
sahte_oncul progress   2026-12-19 07:19:50

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [264/2607 of this run] ['linezolid'] MULTİFLEX LİNEZOSEL 2 mg/ml i.v. infüzyon çözeltisi: 3 u  (started 14m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   265/2611   10.1%  ~13d 10h left      495s/item
  output    1198 questions, 1081 passed the judge (90%)
  overall   ~13d 10h left, around Fri 01 Jan 17:49
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 07:50

```
sahte_oncul progress   2026-12-19 07:50:01

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [268/2607 of this run] ['anastrozol'] ANAZOL 1 mg film kaplı tablet: 2 use cases  (started 22s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   269/2611   10.3%  ~13d 16h left      504s/item
  output    1222 questions, 1101 passed the judge (90%)
  overall   ~13d 16h left, around Fri 01 Jan 23:56
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 08:20

```
sahte_oncul progress   2026-12-19 08:20:11

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [271/2607 of this run] ['besifloksasin'] BESIVANCE 6 mg/ml göz damlası, süspansiyon: 3 use ca  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   272/2611   10.4%  ~13d 12h left      500s/item
  output    1234 questions, 1113 passed the judge (90%)
  overall   ~13d 12h left, around Fri 01 Jan 21:18
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 08:50

```
sahte_oncul progress   2026-12-19 08:50:22

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [276/2607 of this run] ['flutikazon', 'salmeterol ksinafoat'] VELSA Sanohaler 50/250 mcg inha  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   277/2611   10.6%  ~12d 18h left      472s/item
  output    1252 questions, 1127 passed the judge (90%)
  overall   ~12d 18h left, around Fri 01 Jan 02:58
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 09:20

```
sahte_oncul progress   2026-12-19 09:20:32

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [283/2607 of this run] ['benralizumab'] FASENRA® 30 mg/ mL SC kullanıma hazır enjeksiyon kale  (started 25s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   284/2611   10.9%  ~12d 1h left       449s/item
  output    1272 questions, 1143 passed the judge (90%)
  overall   ~12d 1h left, around Thu 31 Dec 11:20
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 09:50

```
sahte_oncul progress   2026-12-19 09:50:43

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [285/2607 of this run] ['fenfluramin'] FİNTEPLA 2,2 mg/mL oral çözelti: 2 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   286/2611   11.0%  ~12d 11h left      464s/item
  output    1282 questions, 1153 passed the judge (90%)
  overall   ~12d 11h left, around Thu 31 Dec 21:41
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 10:20

```
sahte_oncul progress   2026-12-19 10:20:53

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [287/2607 of this run] ['fingolimod'] GLİMSAR® 0,5 mg sert kapsül: 2 use cases  (started 21m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   288/2611   11.0%  ~12d 8h left       459s/item
  output    1290 questions, 1159 passed the judge (90%)
  overall   ~12d 8h left, around Thu 31 Dec 18:27
  note      2 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 10:51

```
sahte_oncul progress   2026-12-19 10:51:04

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [289/2607 of this run] ['demir'] FERDEPO 500 mg/10 mL I.V. enjeksiyonluk/infüzyonluk çözelti:  (started 12m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   289/2611   11.1%  ~12d 9h left       461s/item
  output    1296 questions, 1165 passed the judge (90%)
  overall   ~12d 9h left, around Thu 31 Dec 20:24
  note      3 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 11:21

```
sahte_oncul progress   2026-12-19 11:21:14

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [293/2607 of this run] ['gentamisin'] GENTHAVER 80 mg/2 mL IM/IV infüzyonluk çözelti: 3 use c  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   293/2611   11.2%  ~12d 16h left      473s/item
  output    1314 questions, 1181 passed the judge (90%)
  overall   ~12d 16h left, around Fri 01 Jan 03:45
  note      3 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 11:51

```
sahte_oncul progress   2026-12-19 11:51:25

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [295/2607 of this run] ['kafein', 'parasetamol'] GRİPAL 500 mg/30 mg tablet: 3 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   295/2611   11.3%  ~13d 3h left       490s/item
  output    1326 questions, 1192 passed the judge (90%)
  overall   ~13d 3h left, around Fri 01 Jan 15:24
  note      3 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 12:21

```
sahte_oncul progress   2026-12-19 12:21:35

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [298/2607 of this run] ['metformin'] GLUCOTARD 1000 mg film kaplı tablet: 3 use cases  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   298/2611   11.4%  ~13d 4h left       493s/item
  output    1340 questions, 1206 passed the judge (90%)
  overall   ~13d 4h left, around Fri 01 Jan 17:17
  note      3 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 12:51

```
sahte_oncul progress   2026-12-19 12:51:45

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [304/2607 of this run] ['glimepirid'] TİDECA 1 mg tablet: 1 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [###...........................]   304/2611   11.6%  ~13d 2h left       490s/item
  output    1362 questions, 1228 passed the judge (90%)
  overall   ~13d 2h left, around Fri 01 Jan 15:02
  note      3 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 13:21

```
sahte_oncul progress   2026-12-19 13:21:56

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [308/2607 of this run] ['terbinafin'] MİKODAY 500 mg tablet: 3 use cases  (started 13m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   308/2611   11.8%  ~13d 7h left       500s/item
  output    1372 questions, 1233 passed the judge (90%)
  overall   ~13d 7h left, around Fri 01 Jan 21:12
  note      3 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 13:52

```
sahte_oncul progress   2026-12-19 13:52:06

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [311/2607 of this run] ['jidren', 'tolvaptan'] JİDREN 30 mg + 60 mg tablet, tedavi paketi: 1   (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   311/2611   11.9%  ~13d 19h left      519s/item
  output    1390 questions, 1249 passed the judge (90%)
  overall   ~13d 19h left, around Sat 02 Jan 09:39
  note      3 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 14:22

```
sahte_oncul progress   2026-12-19 14:22:17

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [314/2607 of this run] ['adalimumab'] AMGEVİTA® 40 mg/0,8 ml enjeksiyonluk çözelti içeren kul  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   314/2611   12.0%  ~13d 18h left      518s/item
  output    1402 questions, 1259 passed the judge (90%)
  overall   ~13d 18h left, around Sat 02 Jan 08:45
  note      3 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 14:52

```
sahte_oncul progress   2026-12-19 14:52:27

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [315/2607 of this run] ['durvalumab'] IMFINZITM 120 mg/2.4 mL infüzyonluk çözelti hazırlamak   (started 18m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   315/2611   12.1%  ~13d 19h left      520s/item
  output    1408 questions, 1265 passed the judge (90%)
  overall   ~13d 19h left, around Sat 02 Jan 10:46
  note      3 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 15:22

```
sahte_oncul progress   2026-12-19 15:22:38

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [318/2607 of this run] ['karbamazepin'] TERİL® CR 200 mg tablet: 3 use cases  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   317/2611   12.1%  ~14d 5h left       536s/item
  output    1416 questions, 1271 passed the judge (90%)
  overall   ~14d 5h left, around Sat 02 Jan 20:44
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 15:52

```
sahte_oncul progress   2026-12-19 15:52:48

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [322/2607 of this run] ['verapamil'] 3946ff5e58848.pdf: 3 use cases  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   321/2611   12.3%  ~13d 23h left      527s/item
  output    1428 questions, 1283 passed the judge (90%)
  overall   ~13d 23h left, around Sat 02 Jan 14:59
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 16:22

```
sahte_oncul progress   2026-12-19 16:22:59

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [325/2607 of this run] ['lenvatinib'] LENVAPEM 10 mg sert kapsül: 3 use cases  (started 11m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   324/2611   12.4%  ~14d 4h left       536s/item
  output    1442 questions, 1297 passed the judge (90%)
  overall   ~14d 4h left, around Sat 02 Jan 21:05
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 16:53

```
sahte_oncul progress   2026-12-19 16:53:09

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [330/2607 of this run] ['feksofenadin'] ALERTEC 120 mg film tablet: 1 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   329/2611   12.6%  ~14d 16h left      557s/item
  output    1462 questions, 1316 passed the judge (90%)
  overall   ~14d 16h left, around Sun 03 Jan 09:40
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 17:23

```
sahte_oncul progress   2026-12-19 17:23:21

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [334/2607 of this run] ['eribulin'] ERLİNAT 0,88 mg/2 mL enjeksiyonluk çözelti: 2 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   333/2611   12.8%  ~14d 17h left      559s/item
  output    1474 questions, 1326 passed the judge (90%)
  overall   ~14d 17h left, around Sun 03 Jan 10:59
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 17:53

```
sahte_oncul progress   2026-12-19 17:53:32

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [339/2607 of this run] ['asetilsalisilik asit', 'kafein anhidrus', 'parasetamol'] MULTİCOLD 2  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   338/2611   12.9%  ~13d 16h left      520s/item
  output    1492 questions, 1344 passed the judge (90%)
  overall   ~13d 16h left, around Sat 02 Jan 10:21
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 18:23

```
sahte_oncul progress   2026-12-19 18:23:42

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [343/2607 of this run] ['bortezomib'] BORTİREL 3,5 mg IV/SC enjeksiyonluk çözelti hazırlamak   (started 19s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   342/2611   13.1%  ~13d 9h left       511s/item
  output    1508 questions, 1356 passed the judge (90%)
  overall   ~13d 9h left, around Sat 02 Jan 04:22
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 18:53

```
sahte_oncul progress   2026-12-19 18:53:53

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [346/2607 of this run] ['ketamin'] KETALAR® 500 mg/10 ml enjeksiyonluk çözelti: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   345/2611   13.2%  ~13d 2h left       500s/item
  output    1524 questions, 1372 passed the judge (90%)
  overall   ~13d 2h left, around Fri 01 Jan 21:25
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 19:24

```
sahte_oncul progress   2026-12-19 19:24:03

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [348/2607 of this run] ['amoksisilin dc'] KLAVON BID 1000 mg film kaplı tablet: 3 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   347/2611   13.3%  ~13d 9h left       512s/item
  output    1536 questions, 1383 passed the judge (90%)
  overall   ~13d 9h left, around Sat 02 Jan 05:18
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 19:54

```
sahte_oncul progress   2026-12-19 19:54:14

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [350/2607 of this run] ['ketiapin'] QUELEPT 400 mg film kaplı tablet: 3 use cases  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   349/2611   13.4%  ~13d 21h left      530s/item
  output    1548 questions, 1395 passed the judge (90%)
  overall   ~13d 21h left, around Sat 02 Jan 16:59
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 20:24

```
sahte_oncul progress   2026-12-19 20:24:24

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [352/2607 of this run] ['karfilzomib'] CAFİZO 60 mg I.V. enjeksiyonluk çözelti hazırlamak içi  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   351/2611   13.4%  ~14d 7h left       548s/item
  output    1560 questions, 1407 passed the judge (90%)
  overall   ~14d 7h left, around Sun 03 Jan 04:07
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 20:54

```
sahte_oncul progress   2026-12-19 20:54:35

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [356/2607 of this run] ['permetrin'] KWASKAB %5 krem: 2 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   355/2611   13.6%  ~14d 17h left      564s/item
  output    1580 questions, 1427 passed the judge (90%)
  overall   ~14d 17h left, around Sun 03 Jan 14:35
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 21:24

```
sahte_oncul progress   2026-12-19 21:24:45

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [361/2607 of this run] ['teofilin etilendiamin'] FİLİNSEL 24 mg/mL IV infüzyon için çözelti i  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   360/2611   13.8%  ~14d 3h left       543s/item
  output    1598 questions, 1439 passed the judge (90%)
  overall   ~14d 3h left, around Sun 03 Jan 00:43
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 21:54

```
sahte_oncul progress   2026-12-19 21:54:56

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [364/2607 of this run] ['laktüloz'] LAXAMOT 667 mg/ml şurup: 3 use cases  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   363/2611   13.9%  ~14d 3h left       544s/item
  output    1612 questions, 1449 passed the judge (90%)
  overall   ~14d 3h left, around Sun 03 Jan 01:45
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 22:25

```
sahte_oncul progress   2026-12-19 22:25:06

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [368/2607 of this run] ['lamotrijin'] LATRİGAL 200 mg çiğneme tableti: 3 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   367/2611   14.1%  ~13d 5h left       509s/item
  output    1628 questions, 1463 passed the judge (90%)
  overall   ~13d 5h left, around Sat 02 Jan 03:33
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 22:55

```
sahte_oncul progress   2026-12-19 22:55:17

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [372/2607 of this run] ['etodolak'] TADOLAK FORT 500 mg film kaplı tablet: 3 use cases  (started 18s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   371/2611   14.2%  ~13d 10h left      519s/item
  output    1644 questions, 1479 passed the judge (90%)
  overall   ~13d 10h left, around Sat 02 Jan 09:35
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 23:25

```
sahte_oncul progress   2026-12-19 23:25:28

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [375/2607 of this run] ['lubiproston'] LUBİCONST 24 mcg yumuşak kapsül: 3 use cases  (started 2m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   374/2611   14.3%  ~13d 9h left       518s/item
  output    1658 questions, 1489 passed the judge (90%)
  overall   ~13d 9h left, around Sat 02 Jan 08:59
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-19 23:55

```
sahte_oncul progress   2026-12-19 23:55:39

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [378/2607 of this run] ['latanoprost', 'timolol'] LATİCOM %0.005 + %0.5 göz damlası, çözelti:  (started 1s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   377/2611   14.4%  ~13d 16h left      530s/item
  output    1676 questions, 1505 passed the judge (90%)
  overall   ~13d 16h left, around Sat 02 Jan 16:36
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 00:25

```
sahte_oncul progress   2026-12-20 00:25:50

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [380/2607 of this run] ['içeriğinde', 'losartan', 'potasyum'] LOXİBİN® 100 mg film kaplı tabl  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   379/2611   14.5%  ~13d 23h left      540s/item
  output    1686 questions, 1515 passed the judge (90%)
  overall   ~13d 23h left, around Sat 02 Jan 23:26
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 00:56

```
sahte_oncul progress   2026-12-20 00:56:00

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [383/2607 of this run] ['meropenem'] MOPEM 500 mg IV enjeksiyonluk çözelti hazırlamak için to  (started 37s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   382/2611   14.6%  ~14d 14h left      566s/item
  output    1700 questions, 1527 passed the judge (90%)
  overall   ~14d 14h left, around Sun 03 Jan 15:29
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 01:26

```
sahte_oncul progress   2026-12-20 01:26:11

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [385/2607 of this run] ['essitalopram oksalat'] ESLONG 15 mg efervesan tablet: 3 use cases  (started 9m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   384/2611   14.7%  ~14d 14h left      566s/item
  output    1710 questions, 1535 passed the judge (90%)
  overall   ~14d 14h left, around Sun 03 Jan 15:37
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 01:56

```
sahte_oncul progress   2026-12-20 01:56:22

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [389/2607 of this run] ['pleriksafor'] MİYELEKSOR 24 mg/1,2 ml S.C. enjeksiyonluk çözelti: 2   (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   388/2611   14.9%  ~14d 18h left      574s/item
  output    1726 questions, 1551 passed the judge (90%)
  overall   ~14d 18h left, around Sun 03 Jan 20:07
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 02:26

```
sahte_oncul progress   2026-12-20 02:26:32

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [392/2607 of this run] ['metoklopramid'] PRİMPERAN İ.M.lİ.V. 10 mg/2 ml ampul: 3 use cases  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [####..........................]   391/2611   15.0%  ~14d 21h left      580s/item
  output    1742 questions, 1565 passed the judge (90%)
  overall   ~14d 21h left, around Mon 04 Jan 00:01
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 02:56

```
sahte_oncul progress   2026-12-20 02:56:43

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [395/2607 of this run] ['telmisartan'] TELORA 80 mg tablet: 3 use cases  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   394/2611   15.1%  ~15d 1h left       586s/item
  output    1760 questions, 1581 passed the judge (90%)
  overall   ~15d 1h left, around Mon 04 Jan 03:59
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 03:26

```
sahte_oncul progress   2026-12-20 03:26:53

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [399/2607 of this run] ['desitabin'] MYELOVEX 50 mg I.V. infüzyonluk çözelti hazırlamada kull  (started 8m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   398/2611   15.2%  ~14d 7h left       559s/item
  output    1776 questions, 1597 passed the judge (90%)
  overall   ~14d 7h left, around Sun 03 Jan 11:22
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 03:57

```
sahte_oncul progress   2026-12-20 03:57:04

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [403/2607 of this run] ['desmopressine', 'octostım'] OCTOSTIM 15 mcg/ml IV/SC enjeksiyon için  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   402/2611   15.4%  ~13d 15h left      533s/item
  output    1796 questions, 1615 passed the judge (90%)
  overall   ~13d 15h left, around Sat 02 Jan 19:05
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 04:27

```
sahte_oncul progress   2026-12-20 04:27:15

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [405/2607 of this run] ['tenofovir disoproksil'] ZENTOVİR 245 mg film kaplı tablet: 3 use cas  (started 12m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   404/2611   15.5%  ~13d 15h left      534s/item
  output    1808 questions, 1623 passed the judge (90%)
  overall   ~13d 15h left, around Sat 02 Jan 19:38
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 04:57

```
sahte_oncul progress   2026-12-20 04:57:25

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [409/2607 of this run] ['dekstroz anhidrit', 'osmolarite'] %20 DEKSTROZ OSEL sudaki IV infüzy  (started 42s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   408/2611   15.6%  ~14d 2h left       553s/item
  output    1828 questions, 1639 passed the judge (90%)
  overall   ~14d 2h left, around Sun 03 Jan 07:14
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 05:27

```
sahte_oncul progress   2026-12-20 05:27:36

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [412/2607 of this run] ['lisinopril'] SİNOPRYL 5 mg tablet: 3 use cases  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   411/2611   15.7%  ~14d 5h left       558s/item
  output    1838 questions, 1649 passed the judge (90%)
  overall   ~14d 5h left, around Sun 03 Jan 10:40
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 05:57

```
sahte_oncul progress   2026-12-20 05:57:46

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [415/2607 of this run] ['oksikonazol nitrat'] OCERAL % 1 deriye uygulanacak sprey, çözelti: 3  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   414/2611   15.9%  ~14d 8h left       564s/item
  output    1856 questions, 1665 passed the judge (90%)
  overall   ~14d 8h left, around Sun 03 Jan 14:20
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 06:27

```
sahte_oncul progress   2026-12-20 06:27:57

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [418/2607 of this run] ['hiyosin-n-butilbromür'] HİYOSPAZM 20 mg/mL IM/IV/SC enjeksiyonluk çö  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   417/2611   16.0%  ~14d 17h left      579s/item
  output    1872 questions, 1675 passed the judge (89%)
  overall   ~14d 17h left, around Sun 03 Jan 23:36
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 06:58

```
sahte_oncul progress   2026-12-20 06:58:08

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [421/2607 of this run] ['karbamazepin', 'tegretol'] TEGRETOL® 100 mg/5 ml oral süspansiyon: 3  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   420/2611   16.1%  ~14d 16h left      580s/item
  output    1886 questions, 1687 passed the judge (89%)
  overall   ~14d 16h left, around Sun 03 Jan 23:49
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 07:28

```
sahte_oncul progress   2026-12-20 07:28:18

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [426/2607 of this run] ['lidokain', 'seftriakson'] ONCEFT 0.5 g IM enjeksiyonluk çözelti hazı  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   425/2611   16.3%  ~14d 8h left       568s/item
  output    1910 questions, 1711 passed the judge (90%)
  overall   ~14d 8h left, around Sun 03 Jan 16:10
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 07:58

```
sahte_oncul progress   2026-12-20 07:58:29

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [427/2607 of this run] ['adrenalin'] ADRENALİN ALTOBİO 1 mg/ 1 mL IM/IV/SC enjeksiyonluk çöze  (started 10m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   426/2611   16.3%  ~14d 14h left      578s/item
  output    1916 questions, 1717 passed the judge (90%)
  overall   ~14d 14h left, around Sun 03 Jan 22:40
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 08:28

```
sahte_oncul progress   2026-12-20 08:28:40

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [431/2607 of this run] ['sefiksim'] CEPHİX 100 mg/ 5ml Pediatrik Süspansiyon Hazırlamak İçin   (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   430/2611   16.5%  ~14d 2h left       558s/item
  output    1934 questions, 1735 passed the judge (90%)
  overall   ~14d 2h left, around Sun 03 Jan 10:46
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 08:58

```
sahte_oncul progress   2026-12-20 08:58:50

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [433/2607 of this run] ['semaglutid'] OZEMPIC® 0,25 mg enjeksiyonluk çözelti içeren kullanıma  (started 11m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   432/2611   16.5%  ~14d 6h left       566s/item
  output    1946 questions, 1747 passed the judge (90%)
  overall   ~14d 6h left, around Sun 03 Jan 15:41
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 09:29

```
sahte_oncul progress   2026-12-20 09:29:01

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [436/2607 of this run] ['klobazam'] GENOBAZ 10 mg tablet: 3 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   435/2611   16.7%  ~14d 7h left       569s/item
  output    1964 questions, 1765 passed the judge (90%)
  overall   ~14d 7h left, around Sun 03 Jan 17:26
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 09:59

```
sahte_oncul progress   2026-12-20 09:59:11

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [440/2607 of this run] ['pemetrekset'] RELİTREXED 100 mg I.V. infüzyonluk çözelti hazırlamada  (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   439/2611   16.8%  ~14d 11h left      577s/item
  output    1980 questions, 1780 passed the judge (90%)
  overall   ~14d 11h left, around Sun 03 Jan 21:50
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 10:29

```
sahte_oncul progress   2026-12-20 10:29:22

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [443/2607 of this run] ['tizanidin'] SIRDALUD 2 mg tablet: 3 use cases  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   442/2611   16.9%  ~14d 7h left       570s/item
  output    1992 questions, 1790 passed the judge (90%)
  overall   ~14d 7h left, around Sun 03 Jan 17:56
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 10:59

```
sahte_oncul progress   2026-12-20 10:59:33

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [446/2607 of this run] ['flutikazon furoat', 'vilanterol'] RELVAR ELLIPTA 100 mcg/25 mcg kull  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   445/2611   17.0%  ~14d 7h left       571s/item
  output    2008 questions, 1802 passed the judge (90%)
  overall   ~14d 7h left, around Sun 03 Jan 18:49
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 11:29

```
sahte_oncul progress   2026-12-20 11:29:44

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [449/2607 of this run] ['nirmatrelvir', 'ritonavir'] PAXLOVID® 150 mg/100 mg film kaplı table  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   448/2611   17.2%  ~14d 15h left      586s/item
  output    2024 questions, 1816 passed the judge (90%)
  overall   ~14d 15h left, around Mon 04 Jan 03:23
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 11:59

```
sahte_oncul progress   2026-12-20 11:59:55

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [452/2607 of this run] ['amantadin'] PK-MERZ® i.v. İnfüzyon Çözeltisi: 3 use cases  (started 6m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   451/2611   17.3%  ~14d 13h left      583s/item
  output    2038 questions, 1826 passed the judge (90%)
  overall   ~14d 13h left, around Mon 04 Jan 01:41
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 12:30

```
sahte_oncul progress   2026-12-20 12:30:05

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [456/2607 of this run] ['prednisolon'] PREDNİSOLON Ampul: 3 use cases  (started 12m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   455/2611   17.4%  ~14d 0h left       562s/item
  output    2050 questions, 1836 passed the judge (90%)
  overall   ~14d 0h left, around Sun 03 Jan 13:16
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 13:00

```
sahte_oncul progress   2026-12-20 13:00:16

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [460/2607 of this run] ['apomorfin'] PARKOFF 20 mg/2 ml Enjeksiyonluk/İnfüzyonluk Çözelti: 1   (started 1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   459/2611   17.6%  ~13d 23h left      562s/item
  output    2070 questions, 1856 passed the judge (90%)
  overall   ~13d 23h left, around Sun 03 Jan 12:51
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 13:30

```
sahte_oncul progress   2026-12-20 13:30:27

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [463/2607 of this run] ['pioglitazon'] PİOGTAN 15 mg tablet: 3 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   462/2611   17.7%  ~14d 4h left       570s/item
  output    2082 questions, 1866 passed the judge (90%)
  overall   ~14d 4h left, around Sun 03 Jan 17:45
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 14:00

```
sahte_oncul progress   2026-12-20 14:00:37

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [466/2607 of this run] ['delafloksasin', 'delafloksasin meglumin', 'sulandırmanın ardından',   (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   465/2611   17.8%  ~14d 2h left       568s/item
  output    2098 questions, 1880 passed the judge (90%)
  overall   ~14d 2h left, around Sun 03 Jan 16:53
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 14:30

```
sahte_oncul progress   2026-12-20 14:30:48

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [470/2607 of this run] ['rifampisin'] RİFCAP 100 mg/5 mL Oral Süspansiyon: 3 use cases  (started 7m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   469/2611   18.0%  ~13d 17h left      553s/item
  output    2114 questions, 1890 passed the judge (89%)
  overall   ~13d 17h left, around Sun 03 Jan 07:35
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 15:01

```
sahte_oncul progress   2026-12-20 15:00:59

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [472/2607 of this run] ['insan normal immünglobulini', 'normal insan immünglobulin', 'ıga içe  (started 15m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   471/2611   18.0%  ~13d 20h left      559s/item
  output    2126 questions, 1900 passed the judge (89%)
  overall   ~13d 20h left, around Sun 03 Jan 11:31
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 15:31

```
sahte_oncul progress   2026-12-20 15:31:10

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [475/2607 of this run] ['hidroklorotiyazid', 'losartan', 'potasyum'] SARVASTAN FORT® 100/25 m  (started 4m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   474/2611   18.2%  ~14d 9h left       582s/item
  output    2144 questions, 1918 passed the judge (89%)
  overall   ~14d 9h left, around Mon 04 Jan 01:12
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 16:01

```
sahte_oncul progress   2026-12-20 16:01:21

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [478/2607 of this run] ['sodyum'] %20 Sodyum Klorür Çözeltisi İçeren Ampul: 3 use cases  (started 3m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#####.........................]   477/2611   18.3%  ~14d 4h left       574s/item
  output    2160 questions, 1932 passed the judge (89%)
  overall   ~14d 4h left, around Sun 03 Jan 20:02
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 16:31

```
sahte_oncul progress   2026-12-20 16:31:32

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  now on    generate [480/2607 of this run] ['amisülpirid'] SOLİAN 200 mg tablet: 3 use cases  (started 5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [######........................]   479/2611   18.3%  ~14d 10h left      585s/item
  output    2172 questions, 1944 passed the judge (90%)
  overall   ~14d 10h left, around Mon 04 Jan 02:53
  note      4 calls failed for good in the latest run (drug_context_20261217_140322_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 16:53

```
sahte_oncul progress   2026-12-20 16:53:15

wrong_rec.py  (RUNNING, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-17 14:04)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [######........................]   482/2611   18.5%  ~14d 6h left       579s/item
  output    2184 questions, 1954 passed the judge (89%)
  overall   ~14d 6h left, around Sun 03 Jan 23:09

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 17:23

```
sahte_oncul progress   2026-12-20 17:23:27

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  last done generate [17/2129 of this run] ['pentoksifilin'] TRENTİLİN® 600 mg retard film tablet: 3 use cases  (20s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-20 16:54)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [######........................]   499/2611   19.1%  ~10d 5h left       418s/item
  output    2256 questions, 2014 passed the judge (89%)
  overall   ~10d 5h left, around Wed 30 Dec 22:29

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 17:53

```
sahte_oncul progress   2026-12-20 17:53:38

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  last done generate [37/2129 of this run] ['flumazenil'] ANTİZEPİN 1 mg/10 mL iv enjeksiyonluk çözelti: 3 use ca  (5m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-20 16:54)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [######........................]   519/2611   19.9%  ~6d 1h left        250s/item
  output    2342 questions, 2098 passed the judge (90%)
  overall   ~6d 1h left, around Sat 26 Dec 19:03

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 18:23

```
sahte_oncul progress   2026-12-20 18:23:49

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  last done generate [60/2129 of this run] ['metilprednisolon'] PREDNOL® 16 mg tablet: 3 use cases  (1m ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-20 16:54)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [######........................]   542/2611   20.8%  ~2d 0h left         85s/item
  output    2458 questions, 2203 passed the judge (90%)
  overall   ~2d 0h left, around Tue 22 Dec 19:05

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-20 18:54

```
sahte_oncul progress   2026-12-20 18:54:00

wrong_rec.py  (not running, all steps complete)
  translate [##############################]  2750/2750  100.0%  done                18s/item  4 failed number check
  generate  [##############################]  2746/2746  100.0%  done               311s/item
  output    7910 questions, 7608 passed the judge (96%)
  overall   complete

drug_context.py  (RUNNING, current step: generate)
  last done generate [84/2129 of this run] ['anti-programlı ölüm-ligandı', 'atezolizumab', 'monoklonal'] TECENTRI  (30s ago)
  prep      done: 2647 drugs (kubkt_drugs.jsonl from 2026-12-20 16:54)
  extract   [##############################]  2647/2647  100.0%  done               205s/item  5846 use cases, 95 failed number check
  generate  [#######.......................]   566/2611   21.7%  ~1d 23h left        83s/item
  output    2568 questions, 2305 passed the judge (90%)
  overall   ~1d 23h left, around Tue 22 Dec 18:17

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```
