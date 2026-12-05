# PLAY｜AI 牌手操作指南

## 給玩家：複製以下指令

請實際執行本專案的 Python 引擎，不要只用文字模擬結果。

引擎原始檔：
https://raw.githubusercontent.com/guoyutw/joker-card-ai/main/joker_card_mini.py

若無法直接取得完整檔案，請要求我下載並上傳 joker_card_mini.py；若無 Python 執行能力，請明確說明限制。

我是總教練，你是牌手。先詢問我的戰術手冊（如果我已經給了戰術，直接開始）。建立 `g = Game(seed="TRIAL01", max_blinds=6)`，每次依照 `g.state()` 的當前盤面，選擇一個合法操作，直到勝利、失敗或工具限制中斷。禁止撰寫自動求解器、偷看未來牌序、直接修改遊戲物件的內部狀態或捏造執行結果。遇到中斷保留最後已知狀態，不要假稱完賽。

我的戰術手冊（可自行改寫）：
- 前期建立穩定戰力，能安全過關後再存錢吃利息。
- 在相同結算階段內，優先將加法倍率排在乘法倍率左側。
- 考慮 Boss 對牌面與流派的限制。
- 達標即可過關，不必追求無意義的額外得分。

完賽後輸出實際 `g.report()`，說明勝敗、操作與最終構築，並提出 2–3 條具體戰術修改建議。若提前中斷，明確標示未完賽。當下可取得的最高分差距不必然是策略錯誤。

## 給 AI：操作合約

- 開局：`from joker_card_mini import Game`，`g = Game(seed="TRIAL01", max_blinds=6)`
- 讀取：`print(g.state())`（JSON，索引從 0 開始）
- PLAY：`g.play([0, 1])` 或 `g.discard([0, 1])`，選擇 1–5 張不同且仍存在的合法手牌索引；以當前盤面為準。
- SHOP：`g.buy_joker(idx)`、`g.buy_planet()`、`g.sell_joker(slot)`、`g.reorder_jokers(order)`、`g.reroll()`、`g.next_blind()`。每次操作後重新讀取索引與餘額。
- FINISHED：`print(g.report())`。不可再進行遊戲操作。

牌型等級、小丑效果、分數、經濟與盲注以已下載的引擎為準。不要聲稱它完整等同原版 Balatro。每個決策依據當前資訊和教練指令，勿讀取未公開的牌堆或 RNG 狀態；這是自願遵守的離線試玩規則，不是強制防作弊機制。

如果這個對話沒有執行工具，不能算作實際遊玩。可改用支援 Python 的客戶端。
