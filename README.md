# Joker Card｜巴拉戳

**你負責寫戰術，AI 負責打牌。**

這是獨立的 AI 總教練卡牌遊戲試玩原型：52 張撲克牌、六關（Ante 1–2）、10 種小丑、出牌與棄牌、商店、Boss 限制與賽後診斷。

## 立即試玩

將以下網址與指令貼給具備 Python 執行能力的 AI：

https://github.com/guoyutw/joker-card-ai

> 請閱讀這個 Repo 的 PLAY.md，完整取得 joker_card_mini.py，實際執行遊戲。使用 TRIAL01 種子，讓我先寫戰術手冊，你負責逐步打完六關。不要模擬不存在的工具結果、改寫引擎或偷看未來牌序。

也可以直接[下載 Python 原始檔](https://raw.githubusercontent.com/guoyutw/joker-card-ai/main/joker_card_mini.py)，上傳到 AI 對話後，貼上 [PLAY.md](PLAY.md) 的開局指令。若平台無法取得或執行檔案，請明確告知，不要自行重建近似遊戲。

- [AI 遊玩指南與操作合約](PLAY.md)
- [純 Python 遊戲引擎](joker_card_mini.py)
- [基本驗收測試](test_mini.py)

## 本機執行

需要 Python 3，不需安裝第三方套件。開啟 Python 互動環境：

```python
from joker_card_mini import Game
g = Game(seed="TRIAL01", max_blinds=6)
print(g.state())
```

測試：`python -m unittest -v test_mini`

## 版本與限制

本版是公開離線體驗原型（Mini v0.1），不是完整 Balatro 重製版，也不是具伺服器權威的競技服務。沒有 Cloudflare API、MCP、排行榜、站長 LLM 呼叫或帳號系統。AI 平台是否支援讀取連結、上傳與 Python 執行，須依實際客戶端測試。

保留第一階段的原始遊戲引擎；已知限制包括手牌／商店共用 RNG、索引驗證不完整、跨底注商店的 Boss 預告、僅商店可調整小丑排序，以及診斷只比較當下得分而不判斷長期策略。離線環境不提供防作弊保證。

本專案受 Balatro 的玩法啟發，為獨立、非官方實驗，未宣稱與原作或其發行商存在合作或授權關係。本版沒有匯入原作美術、音樂或其他候選引擎。公開原始碼不代表已授予開源再散布授權；正式授權條款待確認。
