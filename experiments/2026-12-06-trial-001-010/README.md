# Full Coach：前十局實驗封存（2026-12-06）

原始引擎：Jackdaw 1.3.0；基準 commit `16274785f9df485a2ca624b1fa4b103221eb2dda`；Actions artifact 15963529824。保留原始 RUN_ID。十局 actions.jsonl 與 report.json 逐筆相同，總分加總一致；request.json 為開局快照，完賽及驗證旗標以 report.json 為準。replay_verified 為原始報告的驗證旗標，不表示政策理由已被獨立驗證。

| Run | Score | Ante | Round | Actions | Complete | Replay | Seed |
|---|---:|---:|---:|---:|---|---|---|
| trial-001 | 143261 | 6 | 17 | 138 | True | True | LULUMI26 |
| trial-002 | 1163 | 1 | 3 | 23 | True | True | LULUMI26 |
| trial-003 | 41428 | 4 | 12 | 86 | True | True | LULUMI26 |
| trial-004 | 43541 | 4 | 12 | 95 | True | True | LULUMI26 |
| trial-005 | 39962 | 4 | 12 | 87 | True | True | LULUMI26 |
| trial-006 | 41322 | 4 | 12 | 91 | True | True | LULUMI26 |
| trial-007 | 143261 | 6 | 17 | 138 | True | True | LULUMI26 |
| trial-008 | 41428 | 4 | 12 | 86 | True | True | LULUMI26 |
| trial-009 | 78584 | 5 | 14 | 110 | True | True | LULUMI26 |
| trial-010 | 38199 | 4 | 12 | 91 | True | True | LULUMI26 |

## 實驗沿革與決策

001 基準策略；002 固定攻略權重；003 首注基準、後續攻略；004–006 Needle 火力與經濟調整；007 基準重現；008 首 Boss 後切換固定攻略；009 動態攻略；010 六項教練指令。第一局與第七局為最佳基準。第九局差 52 分止步 Ante 5 大盲注；第十局建立 $25 本金但未補足乘算倍率，止步 Needle。

攻略來源：巴哈姆特，永遠的復仇者 (Revenger)，〈小丑牌的攻略技巧與策略組成〉，2025-05-13。僅保留自行實作的戰術與教練指令，未轉載全文。

## 資料

`runs/`：十局原始 request.json、actions.jsonl、report.json。`support/`：現存的戰術 adapter、patch、feedback、第一局完整覆盤及第 1、7 局外部執行收據。其他局沒有獨立 stdout/stderr 收據檔，不補造。`source/`：原始候選版程式、測試、說明及來源清單，Wheel 另依官方來源與 SHA 取得，不重新分發。`SHA256SUMS` 為本封存各檔案校驗。

本封存是實驗證據，不是正式遊戲發布、獨立 reviewer 核准或策略泛化證明。
