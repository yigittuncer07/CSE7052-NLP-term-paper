# sahte_oncul progress reports

Appended by `report.py --watch` at start and every 30 minutes, oldest first.

## 2026-12-21 01:10

```
sahte_oncul progress   2026-12-21 01:10:52   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  translate [..............................]     0/1992    0.0%  ETA ? (no timing yet)            0 unusable (number check / not self-contained)
  generate  [..............................]     0/1992    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/1992    0.0%  ETA ? (no timing yet)            total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?

drug_context.py  (RUNNING, current step: prep)
  prep      not done yet (kubkt_drugs.jsonl missing)
  extract   [..............................]     0/0       0.0%  done                          0 use cases, 0 failed number check
  generate  [..............................]     0/0       0.0%  done                        
  control   [..............................]     0/0       0.0%  done                          use cases
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ~0s left

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 01:40

```
sahte_oncul progress   2026-12-21 01:40:57   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done translate [834/1992 of this run] 948a8458372a: It is recommended to assess glycaemic status at initial   (1s ago)
  translate [#############.................]   833/1992   41.8%  ~52m left            3s/item  11 unusable (number check / not self-contained)
  generate  [..............................]     0/1966    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/1966    0.0%  ETA ? (no timing yet)            total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?
  note      1 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done extract [352/2509 of this run] ['empagliflozin', 'linagliptin'] GLYXAMBI 10 mg/5 mg film kaplı tablet  (3s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [####..........................]   349/2509   13.9%  ~2h 34m left         4s/item  830 use cases, 1 failed number check
  generate  [..............................]     0/2509    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/5960    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?
  note      3 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 02:11

```
sahte_oncul progress   2026-12-21 02:11:01   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done translate [1329/1992 of this run] 1636c4fad264: The use of one or more of the following test results is   (13s ago)
  translate [####################..........]  1323/1992   66.4%  ~51m left            5s/item  36 unusable (number check / not self-contained)
  generate  [..............................]     0/1938    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/1938    0.0%  ETA ? (no timing yet)            total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?
  note      6 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done extract [705/2509 of this run] ['secukinumab'] VERXANT 150 mg/1 mL enjeksiyonluk çözelti içeren kulla  (1s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [########......................]   700/2509   27.9%  ~3h 04m left         6s/item  1664 use cases, 1 failed number check
  generate  [..............................]     0/2509    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/5961    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?
  note      5 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 02:41

```
sahte_oncul progress   2026-12-21 02:41:05   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done translate [1992/1992 of this run] acca9b610b9e: Statin therapy is recommended for people in primary prev  (6s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?
  note      12 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done extract [1104/2509 of this run] ['daptomisin'] DAPTOPOL 350 mg I.V. enjeksiyonluk/infüzyonluk çözelti   (8s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [#############.................]  1096/2509   43.7%  ~1h 36m left         4s/item  2568 use cases, 11 failed number check
  generate  [..............................]     0/2498    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/5854    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?
  note      8 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 03:11

```
sahte_oncul progress   2026-12-21 03:11:09   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [67/1932 of this run] 4b165ebaaa7a I: Basit lezyonları onarılmış ve pre-kapiler PH'si olan d  (5s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#.............................]    67/1944    3.4%  ~13h 54m left       27s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    158 false-premise questions, 124 passed the judge (78%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      12 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done extract [1504/2509 of this run] ['afatinib dimaleat'] GIOTRIF 30 mg film kaplı tablet  (2s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##################............]  1494/2509   59.5%  ~1h 19m left         5s/item  3493 use cases, 19 failed number check
  generate  [..............................]     0/2497    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/5834    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?
  note      10 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 03:41

```
sahte_oncul progress   2026-12-21 03:41:13   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [136/1932 of this run] 942f78e9237c I: LQTS'li egzersiz yapan bireylerin QT uzatan ilaçlardan  (32s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [##............................]   133/1944    6.8%  ~12h 21m left       25s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    314 false-premise questions, 255 passed the judge (81%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      15 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done extract [1896/2509 of this run] ['budesonid', 'nebülizasyon'] BUDENOSİN® 0,25 mg/1 mL nebülizasyon süs  (3s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [#######################.......]  1885/2509   75.1%  ~52m left            5s/item  4354 use cases, 25 failed number check
  generate  [..............................]     0/2497    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/5762    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?
  note      11 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 04:11

```
sahte_oncul progress   2026-12-21 04:11:17   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [208/1932 of this run] ad04aeed698d III: SND ile ilişkili bradiaritmi olan semptomsuz veya dü  (32s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [###...........................]   205/1944   10.5%  ~11h 23m left       24s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    486 false-premise questions, 393 passed the judge (81%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      15 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done extract [2331/2509 of this run] ['mometazon', 'mometazon furoat'] MONALİZ %0,05 burun spreyi, süspansi  (2s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [############################..]  2319/2509   92.4%  ~11m left            4s/item  5346 use cases, 28 failed number check
  generate  [..............................]     0/2498    0.0%  ETA ? (no timing yet)            total projected
  control   [..............................]     0/5754    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    no false-premise questions yet
  controls  no true-premise questions yet
  overall   ETA ?
  note      12 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 04:41

```
sahte_oncul progress   2026-12-21 04:41:22   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [277/1932 of this run] cd516a7c7c85 I: Metformin, böbrek fonksiyonunun değerlendirilmesinin a  (16s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [####..........................]   272/1944   14.0%  ~12h 29m left       27s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    650 false-premise questions, 528 passed the judge (81%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      17 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [12/2484 of this run] ['dekstroz anhidrat', 'osmolarite'] TURKFLEKS %10 DEKSTROZ IV infüzyon  (22s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [..............................]    10/2497    0.4%  ~1d 12h left        53s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    50 false-premise questions, 50 passed the judge (100%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      15 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 05:11

```
sahte_oncul progress   2026-12-21 05:11:27   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [342/1932 of this run] 9263c6b3a80d I: Muhtemel genetik temelli ve VA ve SCD riski olan bir d  (2s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#####.........................]   334/1944   17.2%  ~13h 09m left       29s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    797 false-premise questions, 657 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      20 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [57/2484 of this run] ['erdostein'] ERDOMUX 300 mg sert kapsül: 2 use cases  (19s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#.............................]    47/2497    1.9%  ~1d 3h left         41s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    228 false-premise questions, 223 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      23 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 05:41

```
sahte_oncul progress   2026-12-21 05:41:32   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [407/1932 of this run] cec7ffb05cd3 I: Primer önleme hastalarında, atriyal veya AV ardışık pa  (24s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [######........................]   398/1944   20.5%  ~11h 10m left       26s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    947 false-premise questions, 786 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      21 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [98/2484 of this run] ['traneksamik asit'] TRANEXEL 250 mg/5 mL IV Enjeksiyonluk Çözelti: 3   (41s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#.............................]    82/2497    3.3%  ~1d 5h left         44s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    400 false-premise questions, 393 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      29 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 06:11

```
sahte_oncul progress   2026-12-21 06:11:37   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [475/1932 of this run] dc3e3c5bd104 I: ERS tanısı olan ve CA'dan sağ kurtulan hastalarda ICD   (5s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#######.......................]   465/1944   23.9%  ~11h 01m left       27s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    1098 false-premise questions, 907 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      22 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [136/2484 of this run] ['klaritromisin'] KLACİD 500 mg film kaplı tablet: 3 use cases  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#.............................]   117/2497    4.7%  ~1d 6h left         47s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    570 false-premise questions, 555 passed the judge (97%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      32 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 06:41

```
sahte_oncul progress   2026-12-21 06:41:43   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [538/1932 of this run] ffb0e0263d70 I: NCS planlanan yakın dönem PCI'li hastalarda antiplatel  (11s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [########......................]   527/1944   27.1%  ~11h 42m left       30s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    1246 false-premise questions, 1037 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      23 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [172/2484 of this run] ['lidokain', 'prilokain'] JETEX® %5 krem: 3 use cases  (2s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [##............................]   148/2497    5.9%  ~1d 8h left         50s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    732 false-premise questions, 714 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      37 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 07:11

```
sahte_oncul progress   2026-12-21 07:11:48   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [605/1932 of this run] 4c5403edf8e3 I: Kötü fonksiyonel kapasitesi olan veya anlamlı risk fak  (30s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#########.....................]   591/1944   30.4%  ~10h 06m left       27s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    1392 false-premise questions, 1156 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      26 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [215/2484 of this run] ['klorpromazin klorhidrat'] LARGACTİL 100 mg kaplı tablet: 3 use cases  (21s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [##............................]   185/2497    7.4%  ~1d 2h left         42s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    902 false-premise questions, 882 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      43 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 07:41

```
sahte_oncul progress   2026-12-21 07:41:54   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [679/1932 of this run] 2dc9bf720f24 I: PH'li çocuklarda, tanıyı ve spesifik etiyolojiyi doğru  (6s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [##########....................]   665/1944   34.2%  ~8h 29m left        24s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    1560 false-premise questions, 1301 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      26 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [259/2484 of this run] ['vinorelbin'] NAVELBINE 10 mg/1 ml enjeksiyonluk çözelti: 2 use cases  (9s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [###...........................]   225/2497    9.0%  ~1d 1h left         40s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    1078 false-premise questions, 1054 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      47 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 08:12

```
sahte_oncul progress   2026-12-21 08:12:00   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [752/1932 of this run] e3e640d59618 I: Semptom başlangıcından itibaren >12 h geçen ve STEMI t  (7s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [###########...................]   736/1944   37.9%  ~8h 35m left        26s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    1727 false-premise questions, 1443 passed the judge (84%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      28 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [300/2484 of this run] ['sunitinib malat'] SUNUBİS 25 mg sert kapsül: 3 use cases  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [###...........................]   261/2497   10.5%  ~1d 2h left         42s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    1246 false-premise questions, 1217 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      52 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 08:42

```
sahte_oncul progress   2026-12-21 08:42:06   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [816/1932 of this run] e992de224852 I: Hastanın daha önce reperfüzyon tedavisi almamış olması  (8s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [############..................]   800/1944   41.2%  ~9h 17m left        29s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    1876 false-premise questions, 1565 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      28 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [342/2484 of this run] ['primidon'] MYSOLİNE 250 mg tablet: 3 use cases  (3s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [####..........................]   300/2497   12.0%  ~1d 2h left         44s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    1402 false-premise questions, 1368 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      55 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 09:12

```
sahte_oncul progress   2026-12-21 09:12:12   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [880/1932 of this run] f755b69fa755 I: ATTR ile ilişkili kardiyak amiloidoz şüphesi olan hast  (34s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############.................]   860/1944   44.2%  ~8h 00m left        27s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    2020 false-premise questions, 1681 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      32 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [388/2484 of this run] ['diğer tıbbi ürünler', 'potasyum', 'prohelix'] KB_6204e752-b2e5-4975-  (20s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [####..........................]   340/2497   13.6%  ~1d 1h left         42s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    1576 false-premise questions, 1541 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      61 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 09:42

```
sahte_oncul progress   2026-12-21 09:42:18   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [944/1932 of this run] ec73a61ca0ff I: 65 yaş altı, birinci derece akrabasında kardiyomiyopat  (41s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [##############................]   923/1944   47.5%  ~7h 49m left        28s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    2176 false-premise questions, 1802 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      33 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [420/2484 of this run] ['metilprednizolon'] PRECORT 16 mg Tablet: 3 use cases  (20s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [####..........................]   369/2497   14.8%  ~1d 4h left         48s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    1722 false-premise questions, 1683 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      64 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 10:12

```
sahte_oncul progress   2026-12-21 10:12:25   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1009/1932 of this run] 7c59283944ab I: HFrEF ve diyabeti olan tüm hastalarda kalp yetmezliği   (10s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [###############...............]   987/1944   50.8%  ~7h 41m left        29s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    2333 false-premise questions, 1931 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      34 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [460/2484 of this run] ['dekstroz anhidrit', 'osmolarite'] %20 DEKSTROZ OSEL sudaki IV infüzy  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#####.........................]   403/2497   16.1%  ~1d 3h left         48s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    1886 false-premise questions, 1844 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      70 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 10:42

```
sahte_oncul progress   2026-12-21 10:42:32   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1077/1932 of this run] 712c3d904c9a I: Cerrahi gerektiren tüm IE vakalarında intraoperatif ek  (18s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [################..............]  1055/1944   54.3%  ~6h 21m left        26s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    2497 false-premise questions, 2067 passed the judge (83%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      34 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [497/2484 of this run] ['kapivasertib'] TRUQAP 160 mg film kaplı tablet: 2 use cases  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#####.........................]   431/2497   17.3%  ~1d 3h left         48s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    2020 false-premise questions, 1974 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      79 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 11:12

```
sahte_oncul progress   2026-12-21 11:12:39   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1140/1932 of this run] 28dea4f4ad67 I: İnme sonrası, koma yoksa ve serebral kanama varlığı kr  (24s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#################.............]  1117/1944   57.5%  ~6h 31m left        28s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    2664 false-premise questions, 2195 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      35 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [538/2484 of this run] ['seleksipag'] SELEGRİ ® 400 mcg film kaplı tablet: 3 use cases  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [######........................]   460/2497   18.4%  ~1d 1h left         45s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    2154 false-premise questions, 2105 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      91 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 11:42

```
sahte_oncul progress   2026-12-21 11:42:46   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1203/1932 of this run] ee98c49fa0e8 I: Tromboembolik risk azaltma amacıyla kardiyoversiyon uy  (10s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [##################............]  1176/1944   60.5%  ~5h 58m left        28s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    2805 false-premise questions, 2310 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      39 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [576/2484 of this run] ['trabektedin'] YOLİSAR 1 mg I.V. infüzyonluk çözelti hazırlamada kull  (25s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [######........................]   492/2497   19.7%  ~1d 2h left         48s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    2304 false-premise questions, 2249 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      97 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 12:12

```
sahte_oncul progress   2026-12-21 12:12:53   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1271/1932 of this run] 7e70f33c81b3 III: Obstrüktif KAH'a yönelik düşük veya orta düzeyde (>%  (1m ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [###################...........]  1244/1944   64.0%  ~4h 44m left        24s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    2961 false-premise questions, 2435 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      39 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [615/2484 of this run] ['anti-programlı ölüm-ligandı', 'atezolizumab', 'monoklonal'] TECENTRI  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [######........................]   528/2497   21.1%  ~1d 1h left         47s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    2468 false-premise questions, 2407 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      100 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 12:43

```
sahte_oncul progress   2026-12-21 12:43:00   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1331/1932 of this run] 5d3485b99cf6 I: Uyumu artırmak için davranışsal müdahaleler önerilir.  (1m ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [####################..........]  1300/1944   66.9%  ~5h 00m left        28s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    3095 false-premise questions, 2543 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      43 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [657/2484 of this run] ['ketoprofen'] Bİ-PROFENİD 100 mg uzatılmış salımlı çentikli tablet: 3  (59s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#######.......................]   563/2497   22.5%  ~23h 51m left       44s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    2624 false-premise questions, 2561 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      107 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 13:13

```
sahte_oncul progress   2026-12-21 13:13:08   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1401/1932 of this run] 4ac98d6b0f10 I: CKD ve eGFR >20 mL/min/1.73 m2 olan hipertansif hastal  (4s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#####################.........]  1369/1944   70.4%  ~4h 10m left        26s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    3266 false-premise questions, 2687 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      44 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [705/2484 of this run] ['budesonidden oluşan ölçülü', 'formoterol', 'glikopironyum'] BREZTRI   (21s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#######.......................]   606/2497   24.3%  ~21h 41m left       41s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    2808 false-premise questions, 2741 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      112 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 13:43

```
sahte_oncul progress   2026-12-21 13:43:15   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1474/1932 of this run] 071e83916e2a I: PAAD'lı hastalarda mikrovasküler komplikasyonları azal  (1s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [######################........]  1442/1944   74.2%  ~3h 29m left        25s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    3438 false-premise questions, 2818 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      44 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [755/2484 of this run] ['doravirin', 'lamivudin', 'ler', 'tenofovir disoproksil'] temizkub_10  (40s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [########......................]   642/2497   25.7%  ~18h 25m left       36s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    2962 false-premise questions, 2892 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      126 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 14:13

```
sahte_oncul progress   2026-12-21 14:13:23   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1544/1932 of this run] 9f082523d8b7 I: Embolik olay ve aortik ark aterom kanıtı olan hastalar  (3s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#######################.......]  1511/1944   77.7%  ~3h 04m left        26s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    3599 false-premise questions, 2953 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      45 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [799/2484 of this run] ['sodyum bikarbonat', 'tartarik asit'] PURGYL %11 + %12,5 Oral Çözelti  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [########......................]   678/2497   27.2%  ~19h 50m left       39s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    3110 false-premise questions, 3038 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      134 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 14:43

```
sahte_oncul progress   2026-12-21 14:43:31   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1609/1932 of this run] f9503068765e I: Tip B IMH'de, dikkatli gözetim altında başlangıçta tıb  (1m ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [########################......]  1575/1944   81.0%  ~2h 47m left        27s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    3750 false-premise questions, 3082 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      46 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [837/2484 of this run] ['perindopril tert-butilamin'] ACEPER 4 mg tablet: 3 use cases  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########.....................]   710/2497   28.4%  ~22h 08m left       45s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    3266 false-premise questions, 3186 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      140 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 15:13

```
sahte_oncul progress   2026-12-21 15:13:39   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1677/1932 of this run] 5cb29caffaa2 I: Kardiyak arrestli gebe kadınlarda (≥20 hafta) CPR sıra  (30s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#########################.....]  1641/1944   84.4%  ~2h 09m left        26s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    3901 false-premise questions, 3203 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      48 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [880/2484 of this run] ['kolistimetat', 'kolistin'] COLİMYCİN 2.250.000 IU İ.M./İ.V. Enjeksiy  (15s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########.....................]   743/2497   29.8%  ~21h 28m left       44s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    3430 false-premise questions, 3348 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      150 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 15:43

```
sahte_oncul progress   2026-12-21 15:43:47   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1748/1932 of this run] 9008b77e7c80 I: Preeklampsi riski orta veya yüksek olan kadınlarda (ya  (54s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [##########################....]  1712/1944   88.1%  ~1h 45m left        27s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    4068 false-premise questions, 3335 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      48 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [916/2484 of this run] ['abakavir', 'dolutegravir', 'lamivudin'] TRIUMEQ 50 mg/600 mg/300 mg   (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########.....................]   772/2497   30.9%  ~22h 38m left       47s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    3574 false-premise questions, 3488 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      157 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 16:13

```
sahte_oncul progress   2026-12-21 16:13:55   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1824/1932 of this run] b3be18c1d685 I: İnflamatuar kardiyomiyopatide potansiyel olarak altta   (57s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [############################..]  1788/1944   92.0%  ~59m left           23s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    4245 false-premise questions, 3487 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      48 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [961/2484 of this run] ['lizozim'] LYSOBACT 20 mg / 10 mg pastil: 3 use cases  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [##########....................]   812/2497   32.5%  ~19h 30m left       42s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    3752 false-premise questions, 3659 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      162 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 16:44

```
sahte_oncul progress   2026-12-21 16:44:04   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done generate [1891/1932 of this run] 02858679a198 I: OAC kalitesini artırmak için hasta eğitimi önerilir.  (12s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1854/1944   95.4%  ~39m left           26s/item  total projected
  control   [..............................]     0/1944    0.0%  ETA ? (no timing yet)            total projected
  output    4399 false-premise questions, 3621 passed the judge (82%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      49 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1005/2484 of this run] ['dekstroz', 'kalori'] KANFLEKS % 5 DEKSTROZ SUDAKİ SOLÜSYONU: 2 use c  (18s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [##########....................]   847/2497   33.9%  ~18h 54m left       41s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    3902 false-premise questions, 3808 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      171 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 17:14

```
sahte_oncul progress   2026-12-21 17:14:12   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done control [85/1932 of this run] 354cda9705ce I: Düşme riski olan yaşlı yetişkinlerde, denge ve koordin  (1s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [#.............................]    84/1944    4.3%  ~3h 53m left         8s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  84 true-premise questions, 82 passed the judge (98%)
  overall   ~4h 14m left, around Mon 21 Dec 21:28
  note      50 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1049/2484 of this run] ['iksazomib'] NINLARO® 3 mg kapsül: 1 use cases  (44s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [###########...................]   886/2497   35.5%  ~18h 16m left       41s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    4070 false-premise questions, 3973 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      176 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 17:44

```
sahte_oncul progress   2026-12-21 17:44:21   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done control [304/1932 of this run] bc8a6a583e5c I: Serebrovasküler olay geçiren hastalarda, uygun farmako  (2s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [#####.........................]   303/1944   15.6%  ~3h 40m left         8s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  303 true-premise questions, 296 passed the judge (98%)
  overall   ~4h 01m left, around Mon 21 Dec 21:46
  note      50 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1091/2484 of this run] ['daptomisin'] DAPTOPOL 350 mg I.V. enjeksiyonluk/infüzyonluk çözelti   (55s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [###########...................]   926/2497   37.1%  ~18h 22m left       42s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    4248 false-premise questions, 4149 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      178 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 18:14

```
sahte_oncul progress   2026-12-21 18:14:31   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done control [545/1932 of this run] 3a11699803f8 III: Postoperatif kanama riskini azaltmak için düşük doz   (6s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [########......................]   543/1944   27.9%  ~3h 23m left         9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  543 true-premise questions, 534 passed the judge (98%)
  overall   ~3h 44m left, around Mon 21 Dec 21:59
  note      51 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1134/2484 of this run] ['steril ampisilin'] AMPİSİNA® 250 mg im/iv enjektabl toz içeren flako  (19s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [############..................]   961/2497   38.5%  ~19h 18m left       45s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    4414 false-premise questions, 4310 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      186 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 18:44

```
sahte_oncul progress   2026-12-21 18:44:40   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done control [765/1932 of this run] b753b825b1a4 III: Koroner anatomisi bilinmeyen ve erken invaziv yöneti  (2s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [############..................]   762/1944   39.2%  ~2h 49m left         9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  762 true-premise questions, 751 passed the judge (99%)
  overall   ~3h 11m left, around Mon 21 Dec 21:55
  note      52 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1177/2484 of this run] ['alendronat', 'kalsiyum', 'kalsiyum karbonat', 'vitamin'] FİXOSS 70 m  (2m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [############..................]   997/2497   39.9%  ~17h 57m left       43s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    4572 false-premise questions, 4467 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      193 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 19:14

```
sahte_oncul progress   2026-12-21 19:14:50   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done control [972/1932 of this run] 2dd5203769f5 I: Diyabetli kişilerde ofis kan basıncı ≥140/90 mmHg oldu  (10s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [###############...............]   968/1944   49.8%  ~2h 08m left         8s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  968 true-premise questions, 955 passed the judge (99%)
  overall   ~2h 30m left, around Mon 21 Dec 21:45
  note      53 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1217/2484 of this run] ['asebutolol'] PRENT Film Kaplı Tablet: 3 use cases  (3s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [############..................]  1032/2497   41.3%  ~18h 48m left       46s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    4732 false-premise questions, 4626 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      198 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 19:44

```
sahte_oncul progress   2026-12-21 19:44:59   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done control [1187/1932 of this run] 9d7d357e3fde III: AF hastalarında iskemik inme veya tromboemboliyi önl  (2s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##################............]  1182/1944   60.8%  ~1h 53m left         9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1182 true-premise questions, 1167 passed the judge (99%)
  overall   ~2h 14m left, around Mon 21 Dec 21:59
  note      54 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1264/2484 of this run] ['benzidamin', 'klorheksidin diglukonat'] KLORMERDAMİN Oral Sprey: 3 u  (33s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#############.................]  1075/2497   43.1%  ~17h 14m left       44s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    4928 false-premise questions, 4821 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      202 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 20:15

```
sahte_oncul progress   2026-12-21 20:15:09   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done control [1397/1932 of this run] 83e3ff2da5e6 I: Supine hipertansiyonu olan kişilerde ortostatik hipota  (3s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [#####################.........]  1390/1944   71.5%  ~1h 32m left        10s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1390 true-premise questions, 1374 passed the judge (99%)
  overall   ~1h 54m left, around Mon 21 Dec 22:09
  note      56 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1307/2484 of this run] ['rekombinant', 'rvııı-tek zincir'] AFSTYLA 2000 IU IV enjeksiyonluk ç  (21s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#############.................]  1115/2497   44.7%  ~16h 34m left       43s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    5108 false-premise questions, 4998 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      205 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 20:45

```
sahte_oncul progress   2026-12-21 20:45:19   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done control [1621/1932 of this run] 9954ecdeedf9 I: MFS'li tüm kadınların, maternal CV ve diğer komplikasy  (7s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [#########################.....]  1614/1944   83.0%  ~46m left            8s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1614 true-premise questions, 1596 passed the judge (99%)
  overall   ~1h 08m left, around Mon 21 Dec 21:53
  note      56 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1348/2484 of this run] ['compinazol', 'izokonazol nitrat'] COMPİNAZOL %1 + %0,1 Krem: 1 use c  (8s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [##############................]  1153/2497   46.2%  ~16h 04m left       43s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    5286 false-premise questions, 5175 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      208 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 21:15

```
sahte_oncul progress   2026-12-21 21:15:29   output: data_v2/

wrong_rec.py  (RUNNING, current step: translate)
  last done control [1836/1932 of this run] 61c7c7c24b87 I: Post-miyokard enfarktüsü perikarditi ve halihazırda an  (6s ago)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [############################..]  1828/1944   94.0%  ~14m left            8s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1828 true-premise questions, 1809 passed the judge (99%)
  overall   ~36m left, around Mon 21 Dec 21:51
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1387/2484 of this run] ['magnezyum aljinat', 'sodyum aljinat'] DUGAST 225 mg/87.5 mg toz içer  (17s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [##############................]  1183/2497   47.4%  ~15h 46m left       43s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    5426 false-premise questions, 5313 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      217 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 21:45

```
sahte_oncul progress   2026-12-21 21:45:40   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Mon 21 Dec 22:10
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1443/2484 of this run] ['bikarbonat', 'klorür', 'makrogol', 'potasyum', 'sodyum', 'sodyum bik  (21s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [###############...............]  1227/2497   49.1%  ~11h 08m left       32s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    5618 false-premise questions, 5501 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      229 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 22:15

```
sahte_oncul progress   2026-12-21 22:15:50   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Mon 21 Dec 22:40
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1504/2484 of this run] ['hamamelis virginiana distilat'] HAMETAN %25 merhem: 3 use cases  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [###############...............]  1283/2497   51.4%  ~10h 31m left       31s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    5862 false-premise questions, 5739 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      234 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 22:46

```
sahte_oncul progress   2026-12-21 22:46:01   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Mon 21 Dec 23:10
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1567/2484 of this run] ['çiçeği kuru ekstresi'] KB_8163db70-2017-4fd8-a1aa-81bacab0e06e.pdf:   (46s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [################..............]  1337/2497   53.5%  ~9h 09m left        28s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    6094 false-premise questions, 5966 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      243 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 23:16

```
sahte_oncul progress   2026-12-21 23:16:11   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Mon 21 Dec 23:40
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1627/2484 of this run] ['rizatriptan benzoat'] MİGREOUT 5 mg efervesan tablet: 2 use cases  (21s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#################.............]  1389/2497   55.6%  ~9h 16m left        30s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    6314 false-premise questions, 6181 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      251 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-21 23:46

```
sahte_oncul progress   2026-12-21 23:46:22   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 00:10
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1690/2484 of this run] ['tolterodin l-tartarat'] DETRUSITOL SR 4 mg kapsül: 1 use cases  (19s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#################.............]  1442/2497   57.7%  ~8h 28m left        29s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    6550 false-premise questions, 6410 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      261 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 00:16

```
sahte_oncul progress   2026-12-22 00:16:33   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 00:40
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1751/2484 of this run] ['idarucizumab'] PRAXBIND 50 mg/ml enjeksiyonluk/infüzyonluk çözelti:   (9s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [##################............]  1493/2497   59.8%  ~8h 25m left        30s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    6778 false-premise questions, 6638 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      271 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 00:46

```
sahte_oncul progress   2026-12-22 00:46:43   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 01:11
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1812/2484 of this run] ['pentetik asit'] TECHNESCAN DTPA, 20,8 mg enjeksiyonluk çözelti hazır  (1s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [###################...........]  1544/2497   61.8%  ~7h 51m left        30s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    7006 false-premise questions, 6864 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      281 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 01:16

```
sahte_oncul progress   2026-12-22 01:16:55   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 01:41
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1880/2484 of this run] ['göre', 'koagülasyon faktör vııı'] KOATE-DVI 250 IU / 5 mL IV enjeksi  (4s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [###################...........]  1596/2497   63.9%  ~6h 16m left        25s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    7222 false-premise questions, 7077 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      297 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 01:47

```
sahte_oncul progress   2026-12-22 01:47:06   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 02:11
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1937/2484 of this run] ['fazla', 'protein'] ALVENOAC 10 ml IV enjeksiyonluk çözelti hazırlama  (4s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [####################..........]  1642/2497   65.8%  ~7h 04m left        30s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    7430 false-premise questions, 7285 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      308 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 02:17

```
sahte_oncul progress   2026-12-22 02:17:17   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 02:41
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [1998/2484 of this run] ['fenilefrin', 'guaifenesin', 'parasetamol'] TYLOTUS DAY 500 mg+10 mg+  (19s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [####################..........]  1690/2497   67.7%  ~7h 14m left        32s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    7654 false-premise questions, 7505 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      321 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 02:47

```
sahte_oncul progress   2026-12-22 02:47:28   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 03:11
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [2057/2484 of this run] ['dekstrometorfan', 'difenhidramin'] DEFEKS şurup: 2 use cases  (19s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#####################.........]  1745/2497   69.9%  ~6h 14m left        30s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    7898 false-premise questions, 7746 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      325 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 03:17

```
sahte_oncul progress   2026-12-22 03:17:40   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 03:42
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [2117/2484 of this run] ['kloramfenikol stearat'] GEMYSETİN 125 mg Süspansiyon: 3 use cases  (28s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [######################........]  1795/2497   71.9%  ~5h 56m left        30s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    8128 false-premise questions, 7970 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      335 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 03:47

```
sahte_oncul progress   2026-12-22 03:47:51   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 04:12
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [2176/2484 of this run] ['enerji'] INTRALIPID %10 infüzyonluk emülsiyon: 2 use cases  (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [######################........]  1848/2497   74.0%  ~5h 32m left        31s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    8362 false-premise questions, 8195 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      341 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 04:18

```
sahte_oncul progress   2026-12-22 04:18:03   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 04:42
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [2231/2484 of this run] ['insülin glulizin'] APİDRA® 100 U/ml SoloStar® Enjeksiyonluk Çözelti   (1m ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#######################.......]  1894/2497   75.9%  ~5h 24m left        32s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    8570 false-premise questions, 8399 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      350 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 04:48

```
sahte_oncul progress   2026-12-22 04:48:15   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 05:12
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [2298/2484 of this run] ['potasyum', 'prokain'] PENCAİN-K 800 İ.Ü. IM enjektabl flakon: 1 use   (35s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#######################.......]  1954/2497   78.3%  ~4h 02m left        27s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    8818 false-premise questions, 8642 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      357 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 05:18

```
sahte_oncul progress   2026-12-22 05:18:27   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 05:42
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [2359/2484 of this run] ['elementer çinkoya'] ZHİNCRE Fort 30 mg/5ml Şurup: 2 use cases  (31s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [########################......]  2001/2497   80.1%  ~4h 03m left        29s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    9020 false-premise questions, 8842 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      371 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 05:48

```
sahte_oncul progress   2026-12-22 05:48:39   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 06:12
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [2420/2484 of this run] ['follitropin'] GONAL-f 300 IU/0,48 mL kullanıma hazır dolu enjeksiyon  (22s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2058/2497   82.4%  ~3h 41m left        30s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    9268 false-premise questions, 9081 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      375 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 06:18

```
sahte_oncul progress   2026-12-22 06:18:51   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 06:43
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done generate [2482/2484 of this run] ['l-tirozin', 'lizin', 'sodyum metabisülfit'] PF PEDİATRİAMİNE %6 amin  (7s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2114/2497   84.7%  ~2h 59m left        28s/item  total projected
  control   [..............................]     0/5729    0.0%  ETA ? (no timing yet)            use cases, total projected
  output    9506 false-premise questions, 9314 passed the judge (98%)
  controls  no true-premise questions yet
  overall   ETA ?
  note      381 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 06:49

```
sahte_oncul progress   2026-12-22 06:49:04   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 07:13
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [185/5699 of this run] ['dolutegravir'] DOVIPSA 50 mg/300 mg film kaplı tablet: Dolutegravir   (1s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#.............................]   185/5729    3.2%  ~13h 18m left        9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  185 true-premise questions, 185 passed the judge (100%)
  overall   ~16h 36m left, around Tue 22 Dec 23:25
  note      382 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 07:19

```
sahte_oncul progress   2026-12-22 07:19:16   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 07:43
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [391/5699 of this run] ['prednizolon'] DELTACORTRİL 5 mg tablet: Prednizolon, lenfoma, lösemi  (3s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [##............................]   387/5729    6.8%  ~12h 22m left        8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  387 true-premise questions, 387 passed the judge (100%)
  overall   ~15h 40m left, around Tue 22 Dec 22:59
  note      386 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 07:49

```
sahte_oncul progress   2026-12-22 07:49:29   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 08:13
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [612/5699 of this run] ['guselkumab'] TREMFYA 100 mg/mL enjeksiyonluk çözelti içeren kullanım  (0s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [###...........................]   606/5729   10.6%  ~11h 04m left        8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  606 true-premise questions, 606 passed the judge (100%)
  overall   ~14h 22m left, around Tue 22 Dec 22:11
  note      388 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 08:19

```
sahte_oncul progress   2026-12-22 08:19:41   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 08:44
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [814/5699 of this run] ['etofenamat'] RHEUMON İ.M. 1g/2 mL enjeksiyonluk çözelti içeren ampul  (11s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [####..........................]   808/5729   14.1%  ~12h 44m left        9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  808 true-premise questions, 807 passed the judge (100%)
  overall   ~16h 02m left, around Wed 23 Dec 00:22
  note      388 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 08:49

```
sahte_oncul progress   2026-12-22 08:49:54   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 09:14
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [1022/5699 of this run] ['löprolid'] LUCRİN DEPOT 3 AY IM/SC 11,25 mg kullanıma hazır toz ve ç  (0s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#####.........................]  1015/5729   17.7%  ~10h 47m left        8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  1015 true-premise questions, 1014 passed the judge (100%)
  overall   ~14h 05m left, around Tue 22 Dec 22:55
  note      389 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 09:20

```
sahte_oncul progress   2026-12-22 09:20:08   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 09:44
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [1235/5699 of this run] ['delafloksasin meglumin'] QUOFENİX 450 mg tablet: Delafloksasin meglu  (4s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [######........................]  1226/5729   21.4%  ~10h 34m left        8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  1226 true-premise questions, 1223 passed the judge (100%)
  overall   ~13h 52m left, around Tue 22 Dec 23:13
  note      391 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 09:50

```
sahte_oncul progress   2026-12-22 09:50:21   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 10:14
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [1416/5699 of this run] ['tolnaftat'] MİKODERM %1 çözelti: Tolnaftat, Tinea kruris ve Tinea ko  (8s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#######.......................]  1401/5729   24.5%  ~12h 41m left       11s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  1401 true-premise questions, 1398 passed the judge (100%)
  overall   ~15h 59m left, around Wed 23 Dec 01:50
  note      397 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 10:20

```
sahte_oncul progress   2026-12-22 10:20:35   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 10:44
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [1634/5699 of this run] ['dekstroz anhidrit', 'kalsiyum', 'sodyum'] BİOPERİTONEAL %1,36 Glukoz  (3s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [########......................]  1616/5729   28.2%  ~9h 22m left         8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  1616 true-premise questions, 1613 passed the judge (100%)
  overall   ~12h 40m left, around Tue 22 Dec 23:00
  note      400 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 10:50

```
sahte_oncul progress   2026-12-22 10:50:49   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 11:15
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [1854/5699 of this run] ['nikardipin'] NİCARFLEX PREMİKS 20 mg/200 mL I.V infüzyonluk çözelti:  (3s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [##########....................]  1834/5729   32.0%  ~8h 36m left         8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  1834 true-premise questions, 1830 passed the judge (100%)
  overall   ~11h 54m left, around Tue 22 Dec 22:45
  note      402 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 11:21

```
sahte_oncul progress   2026-12-22 11:21:02   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 11:45
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [2072/5699 of this run] ['elektrolit', 'kalsiyum', 'karışım sonrası oluşan', 'karışım öncesi',  (6s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [###########...................]  2050/5729   35.8%  ~8h 01m left         8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  2050 true-premise questions, 2045 passed the judge (100%)
  overall   ~11h 19m left, around Tue 22 Dec 22:40
  note      404 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 11:51

```
sahte_oncul progress   2026-12-22 11:51:16   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 12:15
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [2276/5699 of this run] ['tobramisin'] COMBİDEX %0.3 + %0.1 göz damlası, çözelti: Tobramisin v  (12s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [############..................]  2250/5729   39.3%  ~8h 20m left         9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  2250 true-premise questions, 2244 passed the judge (100%)
  overall   ~11h 38m left, around Tue 22 Dec 23:30
  note      408 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 12:21

```
sahte_oncul progress   2026-12-22 12:21:31   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 12:45
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [2472/5699 of this run] ['potasyum', 'sodyum'] İSOSOL-P %5 DEKSTROZLU PEDİYATRİK İDAME SOLÜSYO  (7s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############.................]  2443/5729   42.6%  ~8h 34m left         9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  2443 true-premise questions, 2436 passed the judge (100%)
  overall   ~11h 52m left, around Wed 23 Dec 00:14
  note      411 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 12:51

```
sahte_oncul progress   2026-12-22 12:51:45   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 13:16
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [2678/5699 of this run] ['folikül stimülan hormon'] MENOPUR 150 IU IM ve SC enjeksiyon için to  (12s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [##############................]  2643/5729   46.1%  ~7h 37m left         9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  2643 true-premise questions, 2635 passed the judge (100%)
  overall   ~10h 55m left, around Tue 22 Dec 23:47
  note      417 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 13:22

```
sahte_oncul progress   2026-12-22 13:21:59   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 13:46
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [2880/5699 of this run] ['iopamidol'] MİNOTRİYOD® 370 Parenteral İnfüzyon için Çözelti İçeren   (8s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [###############...............]  2841/5729   49.6%  ~8h 12m left        10s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  2841 true-premise questions, 2833 passed the judge (100%)
  overall   ~11h 30m left, around Wed 23 Dec 00:52
  note      421 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 13:52

```
sahte_oncul progress   2026-12-22 13:52:14   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 14:16
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [3092/5699 of this run] ['ibandronat', 'ibandronik aside'] OSİBAN 6 mg/6 ml IV infüzyon için k  (1s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [################..............]  3050/5729   53.2%  ~5h 59m left         8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  3050 true-premise questions, 3040 passed the judge (100%)
  overall   ~9h 17m left, around Tue 22 Dec 23:10
  note      424 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 14:22

```
sahte_oncul progress   2026-12-22 14:22:28   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 14:46
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [3303/5699 of this run] ['satralizumab'] ENSPRYNG 120 mg/ml enjeksiyonluk çözelti içeren kulla  (11s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#################.............]  3257/5729   56.9%  ~5h 46m left         8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  3257 true-premise questions, 3247 passed the judge (100%)
  overall   ~9h 04m left, around Tue 22 Dec 23:27
  note      428 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 14:52

```
sahte_oncul progress   2026-12-22 14:52:43   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 15:17
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [3519/5699 of this run] ['topotekan'] TOPOXİN 4 mg I.V. infüzyonluk çözelti hazırlamak için li  (3s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [##################............]  3471/5729   60.6%  ~5h 19m left         8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  3471 true-premise questions, 3459 passed the judge (100%)
  overall   ~8h 37m left, around Tue 22 Dec 23:30
  note      430 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 15:22

```
sahte_oncul progress   2026-12-22 15:22:58   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 15:47
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [3737/5699 of this run] ['aminoasitler', 'azot', 'glukoz', 'kalsiyum', 'kcal', 'lizin', 'magne  (2s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [###################...........]  3688/5729   64.4%  ~4h 26m left         8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  3688 true-premise questions, 3674 passed the judge (100%)
  overall   ~7h 43m left, around Tue 22 Dec 23:06
  note      431 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 15:53

```
sahte_oncul progress   2026-12-22 15:53:13   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 16:17
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [3933/5699 of this run] ['fluvoksamin'] FAVERİN® 100 mg film kaplı tablet: Fluvoksamin, major   (3s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [####################..........]  3881/5729   67.7%  ~4h 56m left        10s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  3881 true-premise questions, 3864 passed the judge (100%)
  overall   ~8h 14m left, around Wed 23 Dec 00:08
  note      434 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 16:23

```
sahte_oncul progress   2026-12-22 16:23:28   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 16:47
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [4129/5699 of this run] ['losartan', 'potasyum'] SARVAS® 100 mg film tablet: Losartan, protein  (1s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#####################.........]  4075/5729   71.1%  ~3h 49m left         8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  4075 true-premise questions, 4058 passed the judge (100%)
  overall   ~7h 07m left, around Tue 22 Dec 23:30
  note      436 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 16:53

```
sahte_oncul progress   2026-12-22 16:53:42   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 17:18
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [4333/5699 of this run] ['bifonazol'] MYCOSPOR % 1 krem: Bifonazol, Tinea pedis tedavisi için  (2s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [######################........]  4278/5729   74.7%  ~3h 37m left         9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  4278 true-premise questions, 4260 passed the judge (100%)
  overall   ~6h 55m left, around Tue 22 Dec 23:48
  note      437 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 17:23

```
sahte_oncul progress   2026-12-22 17:23:57   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 17:48
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [4532/5699 of this run] ['tetrakosaktid'] SYNACTHEN DEPOT 1 mg/ml İ.M. enjeksiyonluk süspansiy  (1s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#######################.......]  4474/5729   78.1%  ~3h 01m left         9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  4474 true-premise questions, 4455 passed the judge (100%)
  overall   ~6h 19m left, around Tue 22 Dec 23:43
  note      440 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 17:54

```
sahte_oncul progress   2026-12-22 17:54:13   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 18:18
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [4711/5699 of this run] ['glatiramer'] YJYCMnryVvrsW.pdf: Glatiramer, multipl sklerozu (MS) dü  (2s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [########################......]  4650/5729   81.2%  ~2h 48m left         9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  4650 true-premise questions, 4629 passed the judge (100%)
  overall   ~6h 06m left, around Wed 23 Dec 00:00
  note      443 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 18:24

```
sahte_oncul progress   2026-12-22 18:24:28   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 18:48
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [4935/5699 of this run] ['benzil alkol', 'follitropin', 'uygulama elverişli'] GONAL-f 1050 IU/  (2s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [##########################....]  4872/5729   85.0%  ~1h 46m left         7s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  4872 true-premise questions, 4850 passed the judge (100%)
  overall   ~5h 04m left, around Tue 22 Dec 23:28
  note      445 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 18:54

```
sahte_oncul progress   2026-12-22 18:54:43   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 19:19
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [5145/5699 of this run] ['amino asitli', "faktör vııı'in", 'moroktokog alfa', 'proteindir'] RE  (8s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [###########################...]  5078/5729   88.6%  ~1h 52m left        10s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5078 true-premise questions, 5055 passed the judge (100%)
  overall   ~5h 10m left, around Wed 23 Dec 00:05
  note      449 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 19:24

```
sahte_oncul progress   2026-12-22 19:24:59   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 19:49
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [5352/5699 of this run] ['amoksisilin', 'klavulanik'] CROXİLEX®-BID 875 mg / 125 mg Film Kaplı  (6s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [############################..]  5276/5729   92.1%  ~1h 02m left         8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5276 true-premise questions, 5250 passed the judge (100%)
  overall   ~4h 20m left, around Tue 22 Dec 23:45
  note      458 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 19:55

```
sahte_oncul progress   2026-12-22 19:55:14   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 20:19
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (RUNNING, current step: extract)
  last done control [5569/5699 of this run] ['benzokain', 'trimetobenzamid'] EMEDUR 100 mg/20 mg supozituvar: Benz  (5s ago)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5491/5729   95.8%  ~31m left            8s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5491 true-premise questions, 5465 passed the judge (100%)
  overall   ~3h 49m left, around Tue 22 Dec 23:44
  note      460 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 20:25

```
sahte_oncul progress   2026-12-22 20:25:30   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 20:49
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Tue 22 Dec 23:59
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 20:55

```
sahte_oncul progress   2026-12-22 20:55:45   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 21:20
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 00:29
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 21:26

```
sahte_oncul progress   2026-12-22 21:26:01   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 21:50
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 00:59
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 21:56

```
sahte_oncul progress   2026-12-22 21:56:16   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 22:20
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 01:30
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 22:26

```
sahte_oncul progress   2026-12-22 22:26:32   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 22:50
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 02:00
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 22:56

```
sahte_oncul progress   2026-12-22 22:56:47   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 23:21
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 02:30
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 23:27

```
sahte_oncul progress   2026-12-22 23:27:03   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Tue 22 Dec 23:51
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 03:00
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-22 23:57

```
sahte_oncul progress   2026-12-22 23:57:18   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 00:21
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 03:31
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 00:27

```
sahte_oncul progress   2026-12-23 00:27:34   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 00:51
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 04:01
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 00:57

```
sahte_oncul progress   2026-12-23 00:57:49   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 01:22
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 04:31
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 01:28

```
sahte_oncul progress   2026-12-23 01:28:05   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 01:52
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 05:01
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 01:58

```
sahte_oncul progress   2026-12-23 01:58:20   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 02:22
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 05:32
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 02:28

```
sahte_oncul progress   2026-12-23 02:28:36   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 02:52
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 06:02
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 02:58

```
sahte_oncul progress   2026-12-23 02:58:51   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 03:23
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 06:32
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 03:29

```
sahte_oncul progress   2026-12-23 03:29:07   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 03:53
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 07:02
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 03:59

```
sahte_oncul progress   2026-12-23 03:59:22   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 04:23
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 07:33
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 04:29

```
sahte_oncul progress   2026-12-23 04:29:38   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 04:53
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 08:03
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 04:59

```
sahte_oncul progress   2026-12-23 04:59:53   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 05:24
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 08:33
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 05:30

```
sahte_oncul progress   2026-12-23 05:30:09   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 05:54
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 09:04
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 06:00

```
sahte_oncul progress   2026-12-23 06:00:24   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 06:24
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 09:34
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 06:30

```
sahte_oncul progress   2026-12-23 06:30:40   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 06:55
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 10:04
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 07:00

```
sahte_oncul progress   2026-12-23 07:00:55   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 07:25
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 10:34
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 07:31

```
sahte_oncul progress   2026-12-23 07:31:11   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 07:55
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 11:05
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 08:01

```
sahte_oncul progress   2026-12-23 08:01:26   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 08:25
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 11:35
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 08:31

```
sahte_oncul progress   2026-12-23 08:31:42   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 08:56
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 12:05
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 09:01

```
sahte_oncul progress   2026-12-23 09:01:57   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 09:26
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 12:35
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 09:32

```
sahte_oncul progress   2026-12-23 09:32:13   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 09:56
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 13:06
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 10:02

```
sahte_oncul progress   2026-12-23 10:02:28   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 10:26
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 13:36
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 10:32

```
sahte_oncul progress   2026-12-23 10:32:44   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 10:57
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 14:06
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 11:03

```
sahte_oncul progress   2026-12-23 11:02:59   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 11:27
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 14:36
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 11:33

```
sahte_oncul progress   2026-12-23 11:33:15   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 11:57
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 15:07
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 12:03

```
sahte_oncul progress   2026-12-23 12:03:30   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 12:27
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 15:37
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 12:33

```
sahte_oncul progress   2026-12-23 12:33:46   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 12:58
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 16:07
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 13:04

```
sahte_oncul progress   2026-12-23 13:04:01   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 13:28
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 16:37
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 13:34

```
sahte_oncul progress   2026-12-23 13:34:17   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 13:58
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 17:08
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 14:04

```
sahte_oncul progress   2026-12-23 14:04:32   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 14:28
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 17:38
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 14:34

```
sahte_oncul progress   2026-12-23 14:34:48   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 14:59
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 18:08
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 15:05

```
sahte_oncul progress   2026-12-23 15:05:03   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 15:29
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 18:38
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 15:35

```
sahte_oncul progress   2026-12-23 15:35:19   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 15:59
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 19:09
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 16:05

```
sahte_oncul progress   2026-12-23 16:05:34   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 16:29
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 19:39
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 16:35

```
sahte_oncul progress   2026-12-23 16:35:50   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 17:00
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 20:09
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 17:06

```
sahte_oncul progress   2026-12-23 17:06:06   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 17:30
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 20:39
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 17:36

```
sahte_oncul progress   2026-12-23 17:36:21   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 18:00
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 21:10
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 18:06

```
sahte_oncul progress   2026-12-23 18:06:37   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 18:30
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 21:40
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 18:36

```
sahte_oncul progress   2026-12-23 18:36:52   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 19:01
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 22:10
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 19:07

```
sahte_oncul progress   2026-12-23 19:07:07   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 19:31
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 22:40
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 19:37

```
sahte_oncul progress   2026-12-23 19:37:23   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 20:01
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 23:11
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 20:07

```
sahte_oncul progress   2026-12-23 20:07:39   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 20:31
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Wed 23 Dec 23:41
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 20:37

```
sahte_oncul progress   2026-12-23 20:37:54   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 21:02
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 00:11
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 21:08

```
sahte_oncul progress   2026-12-23 21:08:10   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 21:32
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 00:42
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 21:38

```
sahte_oncul progress   2026-12-23 21:38:25   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 22:02
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 01:12
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 22:08

```
sahte_oncul progress   2026-12-23 22:08:41   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 22:33
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 01:42
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 22:38

```
sahte_oncul progress   2026-12-23 22:38:56   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 23:03
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 02:12
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 23:09

```
sahte_oncul progress   2026-12-23 23:09:12   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Wed 23 Dec 23:33
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 02:43
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-23 23:39

```
sahte_oncul progress   2026-12-23 23:39:27   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 00:03
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 03:13
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 00:09

```
sahte_oncul progress   2026-12-24 00:09:43   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 00:34
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 03:43
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 00:39

```
sahte_oncul progress   2026-12-24 00:39:58   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 01:04
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 04:13
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 01:10

```
sahte_oncul progress   2026-12-24 01:10:14   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 01:34
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 04:44
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 01:40

```
sahte_oncul progress   2026-12-24 01:40:29   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 02:04
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 05:14
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 02:10

```
sahte_oncul progress   2026-12-24 02:10:45   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 02:35
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 05:44
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 02:41

```
sahte_oncul progress   2026-12-24 02:41:00   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 03:05
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 06:14
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 03:11

```
sahte_oncul progress   2026-12-24 03:11:16   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 03:35
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 06:45
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 03:41

```
sahte_oncul progress   2026-12-24 03:41:31   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 04:05
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 07:15
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 04:11

```
sahte_oncul progress   2026-12-24 04:11:47   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 04:36
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 07:45
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 04:42

```
sahte_oncul progress   2026-12-24 04:42:02   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 05:06
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 08:15
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 05:12

```
sahte_oncul progress   2026-12-24 05:12:18   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 05:36
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 08:46
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 05:42

```
sahte_oncul progress   2026-12-24 05:42:34   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 06:06
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 09:16
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 06:12

```
sahte_oncul progress   2026-12-24 06:12:49   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 06:37
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 09:46
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 06:43

```
sahte_oncul progress   2026-12-24 06:43:05   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 07:07
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 10:16
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 07:13

```
sahte_oncul progress   2026-12-24 07:13:20   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 07:37
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 10:47
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 07:43

```
sahte_oncul progress   2026-12-24 07:43:36   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 08:07
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 11:17
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 08:13

```
sahte_oncul progress   2026-12-24 08:13:51   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 08:38
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 11:47
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 08:44

```
sahte_oncul progress   2026-12-24 08:44:07   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 09:08
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 12:17
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 09:14

```
sahte_oncul progress   2026-12-24 09:14:23   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 09:38
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 12:48
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 09:44

```
sahte_oncul progress   2026-12-24 09:44:38   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 10:08
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 13:18
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 10:14

```
sahte_oncul progress   2026-12-24 10:14:54   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 10:39
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 13:48
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 10:45

```
sahte_oncul progress   2026-12-24 10:45:09   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 11:09
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 14:19
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 11:15

```
sahte_oncul progress   2026-12-24 11:15:25   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 11:39
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 14:49
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 11:45

```
sahte_oncul progress   2026-12-24 11:45:40   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 12:10
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 15:19
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 12:15

```
sahte_oncul progress   2026-12-24 12:15:56   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 12:40
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 15:49
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 12:46

```
sahte_oncul progress   2026-12-24 12:46:12   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 13:10
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 16:20
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 13:16

```
sahte_oncul progress   2026-12-24 13:16:27   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 13:40
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 16:50
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 13:46

```
sahte_oncul progress   2026-12-24 13:46:43   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 14:11
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 17:20
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 14:16

```
sahte_oncul progress   2026-12-24 14:16:58   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 14:41
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 17:50
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 14:47

```
sahte_oncul progress   2026-12-24 14:47:14   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 15:11
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 18:21
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 15:17

```
sahte_oncul progress   2026-12-24 15:17:30   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 15:41
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 18:51
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 15:47

```
sahte_oncul progress   2026-12-24 15:47:45   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 16:12
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 19:21
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```

## 2026-12-24 16:18

```
sahte_oncul progress   2026-12-24 16:18:01   output: data_v2/

wrong_rec.py  (not running, current step: translate)
  stopped before finishing; rerun to resume (tmuxinator start)
  translate [##############################]  1980/1992   99.4%  ~36s left            3s/item  48 unusable (number check / not self-contained)
  generate  [#############################.]  1895/1944   97.5%  ~20m left           25s/item  total projected
  control   [##############################]  1924/1944   99.0%  ~2m left             9s/item  total projected
  output    4506 false-premise questions, 3712 passed the judge (82%)
  controls  1924 true-premise questions, 1905 passed the judge (99%)
  overall   ~24m left, around Thu 24 Dec 16:42
  note      57 calls failed for good in the latest run (wrong_rec_20261221_011047_all.log); those items are retried on the next run

drug_context.py  (not running, current step: extract)
  stopped before finishing; rerun to resume (tmuxinator start)
  prep      done: 2509 drugs (kubkt_drugs.jsonl from 2026-12-21 01:11)
  extract   [##############################]  2496/2509   99.5%  ~2m left            12s/item  5733 use cases, 34 failed number check
  generate  [#########################.....]  2115/2497   84.7%  ~3h 15m left        31s/item  total projected
  control   [#############################.]  5619/5729   98.1%  ~15m left            9s/item  use cases, total projected
  output    9512 false-premise questions, 9320 passed the judge (98%)
  controls  5619 true-premise questions, 5592 passed the judge (100%)
  overall   ~3h 33m left, around Thu 24 Dec 19:51
  note      462 calls failed for good in the latest run (drug_context_20261221_011047_all.log); those items are retried on the next run

Both generators share the endpoint, so the ETA assumes they keep running side by side.
```
