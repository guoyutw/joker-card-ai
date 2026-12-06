# 巴拉戳 Full Coach｜開發候選 v1

這是獨立候選入口，不會更動 Mini v0.3 的固定六課、存檔或操作合約。尚未發布。

## 取得與執行

使用 Jackdaw 1.3.0 的 Linux x86_64 CPython 3.12+ 官方 Wheel。上游為 TylerFlar/jackdaw-balatro commit 8a26e59a9675eb4bb63a3ae94ca9cf43f1e6e975（MIT）。先取得原始 Artifact 15905506202（可能過期），或取得相同 SHA-256 的 Wheel。程式會核對 SHA-256 才解壓，不需 pip 或 Rust 編譯器。不承諾其他平台或 AI 客戶端可執行。不要再散布原版美術、音樂、程式碼。

在 Repo 根目錄，以工具真正執行：

    python full/coach.py --wheel /path/to/jackdaw-linux-wheels.zip run trial-001
    python full/coach.py review trial-001
    python full/coach.py --wheel /path/to/jackdaw-linux-wheels.zip verify trial-001

若無法下載、執行或原生模組不相容，明確回報 HOLD，不能用文字代替實際結果。Mini 版保留作為不同規則的選修體驗，不是 Full 的等價備援。

## 一輪對話＝一局

AI 先將玩家核准的自然語言策略轉為 JSON 政策 patch，真正執行整局，再根據 report.json 撰寫小說式戰記；每個故事情節與數字須對應實際事件 i。旁白是敘事加工，不是模型隱藏思考。不能自行虛構卡牌、勝負或決策。逐關列出決策 i、盤面、選項、採用理由及結果。玩家可以一次批註全部關卡；若客戶端支援互動元件，提供可展開逐關批註與總教練意見欄，全部一次提交；不支援就列出帶 i 的文字清單。不要要求每一手都回覆。不要把 AI 自己提出的建議當成玩家已核准戰術。

在 private 目錄保存本次玩家意見 feedback.json，例如：

    {"general":"留資金但不要過度囤積","decisions":[{"i":8,"note":"這裡應該優先投資小丑"}]}

AI 依實際事件翻譯成 policy patch（示例數值不是預設核准戰術）：

    {"reserve":25,"rerolls":2,"prefer_four":30,"weights":{"j_square":30}}

在同一輪確認玩家的原意與翻譯；若超出目前支援欄位，明確指出，不悄悄改寫引擎。只把已同意的 patch 執行一次：

    python full/coach.py --wheel /path/to/jackdaw-linux-wheels.zip run trial-002 --parent trial-001 --feedback private/feedback.json --patch private/patch.json
    python full/coach.py compare trial-001 trial-002

新局承襲父局的完整政策，weights 只覆蓋有指定的 key。原始批註（決策 i 必須在父局存在）、patch、政策、seed、完整玩家可見狀態、動作與重播雜湊都保存於 private/full-runs/<run_id>/。不覆寫舊局。相同 seed 為策略比較，另用 --seed 測泛化；單次分數差不是因果證明。只有 complete 和 replay_verified 同時為 true 才稱為完賽。中斷時保留 request.json、actions.jsonl 與原 run ID，無 report.json 則 UNKNOWN，不盲重試。此候選尚無自動續跑。

## 政策介面與限制

目前為可調式決策程式，不是每手再次呼叫 LLM。字段 reserve、rerolls（每商店）、replace_margin、buy_threshold、prefer_four（方形小丑的四張牌偏好分）、discard_ratio、planets、weights。以最低運氣預覽出牌（蓋牌不讀取），購買或替換小丑、星球牌、棄牌、重骰。尚未加入完整塔羅、幻靈、卡包、優惠券、排序等**戰術選擇**；底層引擎規則與策略能力是兩回事。引擎可能回報 NotPortedError，必須 HOLD 而非補編結果。預覽僅供策略使用，實際計分由引擎決定。無對外 API 費用或伺服器；依賴具備相容原生模組的本機工具，AI 平台限額與跨對話持久性未驗證。

所有遊戲、批註、手冊預設私有，不提交至 GitHub。雜湊重播是本機一致性驗證，不是伺服器防作弊或官方原作完全一致證明。原版名稱僅作相容性描述。上游程式使用前需保留其授權通知。
