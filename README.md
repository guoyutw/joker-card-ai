# Joker Card｜巴拉戳

**你負責寫戰術，AI 負責打牌。**

這是獨立的 AI 總教練卡牌遊戲試玩原型：52 張撲克牌、六關（Ante 1–2）、10 種小丑、出牌與棄牌、商店、Boss 限制與賽後診斷。

## 新版 Full Coach（候選）

想讓 AI 一次跑完一整局、看小說式戰報並批次提交教練意見，請使用 [Full Coach](full/README.md)。需要相容的 Python 執行環境與官方 Jackdaw Wheel；下載、上傳及真正執行說明見該文件。此版本與下面的 Mini 教學獨立，未完成發布驗收前不宣稱所有客戶端皆可一鍵開始。

## Mini 立即試玩

把這個網址貼給具備本機 Python 執行工具與持久工作目錄的 AI Agent：

https://github.com/guoyutw/joker-card-ai

> 請取得完整 Repo，讀 SKILL.md、TUTORIAL.md、PLAY.md、RULES.md。開始遊戲：先帶我完成固定六堂新手教學，每堂等我選擇後實際執行。完成後由你打一場基準局，用 coach.py 保存操作紀錄，完賽後教我如何改善戰術，再和我一起挑戰下一局。

固定六課完成後進入學習循環：**開始遊戲 → 覆盤 → 改善戰術 → 再次挑戰**。你的 AI 既是牌手，也是教你怎麼指揮 AI 的教練助理。

- [固定新手教學](TUTORIAL.md) · [AI 教練 Skill](SKILL.md) · [遊玩操作合約](PLAY.md) · [實際規則](RULES.md)
- [戰術模板](PLAYBOOK.md) · [經驗模板](LESSONS.md)
- [紀錄與恢復 CLI](coach.py) · [引擎](joker_card_mini.py)
- [單檔原始試玩版](https://raw.githubusercontent.com/guoyutw/joker-card-ai/main/joker_card_mini.py)：只支援具 Python 執行能力的環境，沒有新版紀錄與跨對話恢復功能。

## 本機執行

需要 Python 3（建議 3.10+），不需安裝第三方套件。從 Repo 根目錄執行：

```sh
python coach.py tutorial
# 依 TUTORIAL.md 完成六課後：
python coach.py start first --seed TRIAL01
python coach.py state first
python coach.py report first
python coach.py records
```

實際操作見 PLAY.md；每次呼叫回傳 revision 與盤面，重開對話可用同一工作目錄與 run ID 恢復。`runs/` 和 `private/` 預設不進 Git。測試：`python -m unittest -v`。

## 版本與限制

本版是公開離線學習循環原型（Coach v0.3，Mini v0.1 算分規則保持不變），不是完整 Balatro 重製版，也不是具伺服器權威的競技服務。沒有 Cloudflare API、MCP、排行榜、站長 LLM 呼叫或帳號系統。AI 平台是否支援讀取連結、上傳與 Python 執行，須依實際客戶端測試。

保留第一階段原始遊戲引擎。新版 coach.py 在入口嚴格驗證索引、提供 next_boss、記錄操作並以 revision 防止重送。仍有共用 RNG、僅商店可排序、局部算分比較不等於長期策略損失等限制。相同種子不等於相同後續牌序；離線環境不提供防作弊保證。未發布的 v0.2 候選局紀錄（schema 1）不會自動遷移至 schema 2；原始檔保留。教學進度按本機工作目錄保存，不代表登入身份或跨裝置同步。

本專案受 Balatro 的玩法啟發，為獨立、非官方實驗，未宣稱與原作或其發行商存在合作或授權關係。本版沒有匯入原作美術、音樂或其他候選引擎。公開原始碼不代表已授予開源再散布授權；正式授權條款待確認。
