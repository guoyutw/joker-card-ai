# 巴拉戳 Full Coach｜整局自主遊玩候選 v1

這是獨立的 Full 玩法；Mini v0.3 六課與舊局紀錄仍保留。Full 以 Jackdaw 1.3.0 Rust 引擎計算，Python 可調式戰術執行，不要求每手重新呼叫模型。不宣稱所有原版機制或策略已驗證。

## 開始遊戲

首選：使用完整候選 bundle（正式發布後由 Repo Release 提供）。ZIP 內包含 full/coach.py、文件、測試與原封不動的官方 Wheel。下載並上傳到具 Python 執行工具的 AI 對話，要求實際解壓、核對清單與執行。沒有網路的 Python 沙箱不能自行下載外部檔案；若 GitHub connector 可下載 Actions Artifact，亦可取候選工作流程對應 exact commit 的 full-coach-candidate ZIP。外層 Actions ZIP 包含 full-coach.zip、COMMIT、SHA256SUMS；先核對 SHA 再解內層。不要依賴會過期的 Artifact 作永久唯一來源。

官方長期 Wheel 來源：[Jackdaw v1.3.0 Linux Wheel](https://github.com/TylerFlar/jackdaw-balatro/releases/download/v1.3.0/jackdaw-1.3.0-cp312-abi3-manylinux_2_28_x86_64.whl)。官方 release asset SHA-256: bf0acb666bb023d18556bea0aea4eefb655f0857ab9f7ee9ae39cda241de11f5。需要 CPython 3.12+、Linux x86_64、manylinux glibc 2.28+，原生模組可載入。Wheel 含 MIT notice。亦接受核對過的原始 Actions ZIP。其餘平台未驗證。

在解壓後的工作目錄執行：

    python full/coach.py --wheel full/jackdaw-1.3.0-cp312-abi3-manylinux_2_28_x86_64.whl run trial-001
    python full/coach.py review trial-001 --summary
    python full/coach.py review trial-001 --group "Ante 1 / Round 1"
    python full/coach.py --wheel full/jackdaw-1.3.0-cp312-abi3-manylinux_2_28_x86_64.whl verify trial-001

可複製到新對話：
> 我要玩巴拉戳 Full Coach。讀取我上傳的 ZIP 內的 full/README.md，實際執行 full/coach.py 跑完整一局。不要逐行轉錄原始碼，不要模擬執行結果。完賽後依實際紀錄產生小說式戰記與逐關覆盤；所有批註一次送出後再開始下一局。無法執行就報告 HOLD。請保留工作目錄及 run ID，提供真實 report.json 供下載。

若只有 Repo 網址，先取檔並真正執行；無相容下載路徑時請玩家下載上傳完整 bundle，不假稱已執行。Mini 是不同規則的選修體驗，不是等價備援。

## 教練覆盤

使用 review --summary 查看全部關卡及決策範圍，逐關 --group 取得盤面、選項、理由、實際分數與結果。完整 report.json 保存所有盤面。小說旁白是敘事加工，不是模型隱藏思考；任何事實須引用實際決策 i，不捏造。若對話支援互動元件，可提供可展開逐關批註及總體意見欄；不支援就用決策 i 的文字清單。一次提交全部意見，不要求每手回覆。不要把 AI 建議當成玩家已核准戰術。

例如，保存玩家原文至 private/feedback.json：

    {"general":"不要過度囤積","decisions":[{"i":8,"note":"應優先投資小丑"}]}

將核准的戰術翻譯為 private/patch.json；範例不是已核准戰術：

    {"reserve":25,"rerolls":2,"prefer_four":30,"weights":{"j_square":30},"planets_add":["c_mercury"]}

    python full/coach.py --wheel full/jackdaw-1.3.0-cp312-abi3-manylinux_2_28_x86_64.whl run trial-002 --parent trial-001 --feedback private/feedback.json --patch private/patch.json
    python full/coach.py compare trial-001 trial-002

父局必須完賽且實際重播通過。政策繼承：weights 逐 key 合併；planets 是完整替換，新增刪除使用 planets_add/planets_remove，不得同時用兩種寫法。其他欄位只修改指定值。初始基準 reserve=0（主動投資的預設策略），reserve 與 buy_threshold 是硬條件，不因初期小丑少而忽略；負權重不購買。支援 reserve、rerolls、replace_margin、buy_threshold、prefer_four、discard_ratio、planets、weights。若教練意見超出欄位支援，明確告知，不默默改引擎。對玩家原意有實質歧義才確認，不要求再次批准已清楚指令。

## 證據與限制

每個 run ID 唯一，預設存於 Repo 根的 private/full-runs/<run_id>/，不得提交私有資料。request.json、actions.jsonl、report.json 交叉核對。缺最終報告時回 UNKNOWN，保留原 ID 與已記錄動作；不得盲重試。同種子比較及新種子泛化分離；單局提升不等於因果證明。Schema 2 不自動遷移 Schema 1。ACTION_CAP_REACHED 為未完賽。replay_verified 僅證明引擎動作、盤面及分數重播一致，不是政策理由或伺服器防作弊證明。compare 讀取本機已存驗證旗標，verify 可重跑。

只以 player_view 的可見資訊建構估分 shadow，固定獨立估分 seed；不讀實際 seed、未來牌序、RNG。蓋牌手牌或小丑時不做估分，以固定順序選合法牌。引擎 check 僅用於確認合法性。估分不保證實際分數（隱藏計數可能不同）。尚未加入完整塔羅、幻靈、卡包、優惠券、排序等策略選擇，與底層卡牌實作分開。遇到 NotPortedError、平台不相容或工具不可靠，回 HOLD 並保留證據，不虛構結果。無伺服器與額外 LLM API；跨對話持久性與不同 AI 客戶端需實測。上游 MIT notice 保留在 Wheel 內，不含原版美術與音樂的額外素材。
