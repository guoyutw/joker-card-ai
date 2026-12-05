# PLAY｜AI 牌手操作合約

先讀 SKILL.md、TUTORIAL.md 和 RULES.md。CLI 的 JSON 輸出固定為 UTF-8（讀取端須以 UTF-8 解碼）。以下命令需要完整 Repo 以及 Python 執行環境；如果工具無法取得或執行，回報卡點。不要用想像的戰報代替執行。

## 開局與恢復

從 Repo 根目錄操作。第一次必須由玩家完成固定六課（詳見 TUTORIAL.md）；完成後不要求玩家先寫 Prompt，直接建立空白基準：

```sh
python coach.py start trial-001 --seed TRIAL01 --version baseline
python coach.py state trial-001
```

收到玩家確認的新版戰術時，將原文存入 private/playbook-v1.md：

```sh
python coach.py start trial-002 --seed TRIAL01 --version v1 --playbook-file private/playbook-v1.md
python coach.py state trial-002
```

可用 --model 記錄模型自述（不能證明模型身份）。預設六關，可用 --blinds 1 到 6。每局 ID 唯一，不覆蓋舊 run。

## 單步操作

每個 action 是 JSON 物件。以最新 state 中的 revision 為準，索引從 0 開始。以下命令中的 revision 0 與索引僅為語法示例，不代表最佳出牌。

```sh
python coach.py act trial-001 --revision 0 --action '{"op":"play","indices":[0,1]}'
```

在 Windows 或遇到 shell 引號問題，把 JSON 寫入 private/action.json，再用：

```sh
python coach.py act trial-001 --revision 0 --action-file private/action.json
```

| 階段 | JSON action |
|---|---|
| PLAY | {"op":"play","indices":[0,1]} |
| PLAY | {"op":"discard","indices":[2,3]} |
| SHOP | {"op":"buy_joker","index":0} |
| SHOP | {"op":"buy_planet"} |
| SHOP | {"op":"sell_joker","slot":0} |
| SHOP | {"op":"reorder_jokers","order":[1,0]} |
| SHOP | {"op":"reroll"} |
| SHOP | {"op":"next_blind"} |

只用當下合法的索引、金額與動作，觀察回傳盤面後再決策。state 會顯示完整牌型等級、next_boss 和 legal_actions（可能仍須檢查個別商品價格）。無需自行求解器、模擬未來或讀取隱藏牌序。

進行中的局，JSON 可解析但無效的 action 或過期 revision 會留下拒絕紀錄，不改動遊戲盤面，但 journal revision 會增加。完賽後紀錄凍結，任何 action 回 RUN_FINISHED，不再計入統計。錯誤回傳 exit 2；讀取最新 state 後再判斷。無法解析的 JSON、命令解析失敗、工具未到達、鎖定或檔案故障不算已記錄的 action，不可宣稱已計入。

## 覆盤、改版、再挑戰

```sh
python coach.py report trial-001
python coach.py history trial-001
python coach.py playbook trial-001
python coach.py compare trial-001 trial-002
python coach.py records
```

history 只在覆盤時完整讀取；平時使用 state 避免膨脹上下文。未完賽報告 complete=false；compare 僅對相同種子、規則、引擎、Python 版本與關數且兩局完賽提供差值。模型為自述，須另外確認比較條件。相同種子仍可能因商店／手牌共用 RNG 產生不同後續抽牌。

每局最多記錄 500 次 action。runs/<run_id>.json 保存版本與完整重播，原子寫入。中斷後同一目錄執行 state 與 playbook；若 lock 存在，先確認原操作是否仍在執行，不自行刪除。只有確認沒有任何活躍寫入者後，玩家可移除該 run 的遺留 .lock 檔並讀回 state。不得把離線紀錄當可信競技證明；玩家可修改本機檔案。記錄不含真實 Token、總工具呼叫或客戶端失敗（除非另有實測）。

新手覆盤時用一個最重要的實際事件教玩家一條規則，將改進假設記在 `private/lessons.md`（不得修改根目錄公開模板 LESSONS.md 或 PLAYBOOK.md），等玩家確認再開始下一局。不要把未證實的猜測當成已學會的知識。
