# 巴拉戳｜固定新手教學 v1

所有新手使用同一組六堂教材與驗收。從 repo 根目錄執行：

```sh
python coach.py tutorial
```

AI 每次只呈現目前的 lesson.title、prompt、options，不透露答案。讓玩家自己用自然語言選 A 或 B，確認後再呼叫：

```sh
python coach.py tutorial-answer --revision 0 --choice A
```

上例只是語法，並非答案。必須使用最新 revision 與玩家實際選擇。將 feedback 的實算證據與 explanation 解釋給玩家；答錯留在原課，重新選擇。答對進入下一課。中斷後重新執行 tutorial 即可恢復；不替玩家答題或跳關。過期 revision 不改動紀錄。

六課：
1. 認識分數：高牌與對子的籌碼、倍率。
2. 認識小丑牌：同一結算階段，加法與乘法順序。
3. 認識經濟：固定可過關情境的購買成本與利息。
4. 認識 Boss：削弱人頭的實際分數。
5. 認識 AI 錯誤：固定重複索引拒絕與修正。
6. 第一次改善 Prompt：固定排序改進實驗與可測假設。

全部通過才可建立自由局。教學採固定引擎情境及受控 fixture，不是正式自由局，也不代表實測 AI 自主進步。教學分數不列入正式紀錄。進度保存在 gitignored `private/tutorial.json`，同一工作目錄共享進度；不同玩家請使用獨立 clone 或目錄。離線模式不是防作弊或身份驗證系統。

進入自由局後，沒有自訂戰術就先建立 baseline，完賽再一起討論。使用 `python coach.py records` 查看相同種子、關數與引擎環境的個人最佳紀錄（先比較通關數，再比較分數）。
