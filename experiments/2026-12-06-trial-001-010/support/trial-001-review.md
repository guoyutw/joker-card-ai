# TRIAL-001 — 完整逐關決策紀錄

引擎：jackdaw 1.3.0｜種子：LULUMI26｜分數：143261｜重播：True
索引為引擎原始索引（0 起算）；理由為引擎政策紀錄，並非模型思考。

## Ante 1 / Round 1 — Small Blind
目標 300｜得分 311｜操作 #1–#8

### #1 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$4 → $4；籌碼：0 → 0
- 小丑： → 

### #2 PlayHand
- 引擎操作：`["PlayHand", [3, 4, 5, 6, 7]]`
- 理由：選擇 Two Pair；可見盤面估分 80
- 金額：$4 → $4；籌碼：0 → 80
- 小丑： → 
- 手牌：S_K, H_J, D_9, H_8, H_6, D_6, H_4, D_4
- 選牌：H_8, H_6, D_6, H_4, D_4
- 實際得分：`{"chips": 40, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 2, "total": 80}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [3, 4, 5, 6, 7], "low_score": 80, "policy_rank": 80}, {"hand": "Two Pair", "indices": [2, 4, 5, 6, 7], "low_score": 80, "policy_rank": 80}, {"hand": "Two Pair", "indices": [1, 4, 5, 6, 7], "low_score": 80, "policy_rank": 80}]`

### #3 PlayHand
- 引擎操作：`["PlayHand", [1, 2, 3, 4, 7]]`
- 理由：選擇 Two Pair；可見盤面估分 116
- 金額：$4 → $4；籌碼：80 → 196
- 小丑： → 
- 手牌：S_K, S_J, H_J, C_9, D_9, H_5, S_4, C_3
- 選牌：S_J, H_J, C_9, D_9, C_3
- 實際得分：`{"chips": 58, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 2, "total": 116}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [1, 2, 3, 4, 7], "low_score": 116, "policy_rank": 116}, {"hand": "Two Pair", "indices": [1, 2, 3, 4, 6], "low_score": 116, "policy_rank": 116}, {"hand": "Two Pair", "indices": [1, 2, 3, 4, 5], "low_score": 116, "policy_rank": 116}]`

### #4 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 5, 6, 7]]`
- 理由：選擇 Two Pair；可見盤面估分 100
- 金額：$4 → $4；籌碼：196 → 296
- 小丑： → 
- 手牌：S_K, C_K, D_Q, C_7, C_6, H_5, C_5, S_4
- 選牌：S_K, C_K, H_5, C_5, S_4
- 實際得分：`{"chips": 50, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 2, "total": 100}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [0, 1, 5, 6, 7], "low_score": 100, "policy_rank": 100}, {"hand": "Two Pair", "indices": [0, 1, 4, 5, 6], "low_score": 100, "policy_rank": 100}, {"hand": "Two Pair", "indices": [0, 1, 3, 5, 6], "low_score": 100, "policy_rank": 100}]`

### #5 PlayHand
- 引擎操作：`["PlayHand", [2, 4, 5, 6, 7]]`
- 理由：選擇 High Card；可見盤面估分 15
- 金額：$4 → $4；籌碼：296 → 311
- 小丑： → 
- 手牌：D_Q, C_J, D_T, H_9, C_7, C_6, D_5, H_2
- 選牌：D_T, C_7, C_6, D_5, H_2
- 實際得分：`{"chips": 15, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 1, "total": 15}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [2, 4, 5, 6, 7], "low_score": 15, "policy_rank": 15}, {"hand": "High Card", "indices": [2, 3, 5, 6, 7], "low_score": 15, "policy_rank": 15}, {"hand": "High Card", "indices": [2, 3, 4, 6, 7], "low_score": 15, "policy_rank": 15}]`

### #6 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$4 → $7；籌碼：311 → 0
- 小丑： → 

### #7 BuyCard
- 引擎操作：`["BuyCard", 1]`
- 理由：購入 j_square，權重 12
- 金額：$7 → $3；籌碼：0 → 0
- 小丑： → j_square

### #8 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$3 → $3；籌碼：0 → 0
- 小丑：j_square → j_square

## Ante 1 / Round 2 — Big Blind
目標 450｜得分 456｜操作 #9–#16

### #9 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$3 → $3；籌碼：0 → 0
- 小丑：j_square → j_square

### #10 PlayHand
- 引擎操作：`["PlayHand", [1, 3, 4, 5, 7]]`
- 理由：選擇 Flush；可見盤面估分 264
- 金額：$3 → $3；籌碼：0 → 264
- 小丑：j_square → j_square
- 手牌：S_J, D_J, C_T, D_7, D_6, D_5, C_3, D_3
- 選牌：D_J, D_7, D_6, D_5, D_3
- 實際得分：`{"chips": 66, "debuffed": false, "dollars": 0, "hand_type": "Flush", "mult": 4, "total": 264}`
- 可見盤面前三選項：`[{"hand": "Flush", "indices": [1, 3, 4, 5, 7], "low_score": 264, "policy_rank": 264}, {"hand": "Two Pair", "indices": [0, 1, 6, 7], "low_score": 100, "policy_rank": 100}, {"hand": "Two Pair", "indices": [0, 1, 5, 6, 7], "low_score": 92, "policy_rank": 92}]`

### #11 Discard
- 引擎操作：`["Discard", [0, 1, 3, 4]]`
- 理由：保留 High Card；可見盤面估分 19，每手需求 62
- 金額：$3 → $3；籌碼：264 → 264
- 小丑：j_square → j_square
- 手牌：C_Q, S_J, C_T, C_9, H_6, H_5, C_3, H_2
- 選牌：C_Q, S_J, C_9, H_6
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [2, 5, 6, 7], "low_score": 19, "policy_rank": 19}, {"hand": "High Card", "indices": [2, 4, 6, 7], "low_score": 19, "policy_rank": 19}, {"hand": "High Card", "indices": [2, 4, 5, 7], "low_score": 19, "policy_rank": 19}]`

### #12 PlayHand
- 引擎操作：`["PlayHand", [2, 3, 4, 7]]`
- 理由：選擇 Three of a Kind；可見盤面估分 192
- 金額：$3 → $3；籌碼：264 → 456
- 小丑：j_square → j_square
- 手牌：C_A, C_K, S_T, C_T, D_T, H_5, C_3, H_2
- 選牌：S_T, C_T, D_T, H_2
- 實際得分：`{"chips": 64, "debuffed": false, "dollars": 0, "hand_type": "Three of a Kind", "mult": 3, "total": 192}`
- 可見盤面前三選項：`[{"hand": "Three of a Kind", "indices": [2, 3, 4, 7], "low_score": 192, "policy_rank": 192}, {"hand": "Three of a Kind", "indices": [2, 3, 4, 6], "low_score": 192, "policy_rank": 192}, {"hand": "Three of a Kind", "indices": [2, 3, 4, 5], "low_score": 192, "policy_rank": 192}]`

### #13 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$3 → $9；籌碼：456 → 0
- 小丑：j_square → j_square

### #14 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$9 → $4；籌碼：0 → 0
- 小丑：j_square → j_square

### #15 BuyAndUse
- 引擎操作：`["BuyAndUse", 1, null]`
- 理由：購買並使用設定的星球牌
- 金額：$4 → $1；籌碼：0 → 0
- 小丑：j_square → j_square

### #16 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square → j_square

## Ante 1 / Round 3 — The Psychic
目標 600｜得分 1,223｜操作 #17–#28

### #17 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square → j_square

### #18 Discard
- 引擎操作：`["Discard", [0, 1, 2]]`
- 理由：保留 Pair；可見盤面估分 64，每手需求 150
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square → j_square
- 手牌：C_A, S_K, H_J, S_9, C_9, S_8, C_5, C_2
- 選牌：C_A, S_K, H_J
- 可見盤面前三選項：`[{"hand": "Pair", "indices": [3, 4, 5, 6, 7], "low_score": 64, "policy_rank": 64}, {"hand": "Pair", "indices": [2, 3, 4, 6, 7], "low_score": 64, "policy_rank": 64}, {"hand": "Pair", "indices": [2, 3, 4, 5, 7], "low_score": 64, "policy_rank": 64}]`

### #19 Discard
- 引擎操作：`["Discard", [0, 3, 4]]`
- 理由：保留 Pair；可見盤面估分 64，每手需求 150
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square → j_square
- 手牌：C_K, S_9, C_9, S_8, H_7, C_5, H_3, C_2
- 選牌：C_K, S_8, H_7
- 可見盤面前三選項：`[{"hand": "Pair", "indices": [1, 2, 5, 6, 7], "low_score": 64, "policy_rank": 64}, {"hand": "Pair", "indices": [1, 2, 4, 6, 7], "low_score": 64, "policy_rank": 64}, {"hand": "Pair", "indices": [1, 2, 4, 5, 7], "low_score": 64, "policy_rank": 64}]`

### #20 Discard
- 引擎操作：`["Discard", [0, 3, 4]]`
- 理由：保留 Two Pair；可見盤面估分 92，每手需求 150
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square → j_square
- 手牌：S_Q, S_9, C_9, H_6, C_5, H_3, S_2, C_2
- 選牌：S_Q, H_6, C_5
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [1, 2, 5, 6, 7], "low_score": 92, "policy_rank": 92}, {"hand": "Two Pair", "indices": [1, 2, 4, 6, 7], "low_score": 92, "policy_rank": 92}, {"hand": "Two Pair", "indices": [1, 2, 3, 6, 7], "low_score": 92, "policy_rank": 92}]`

### #21 PlayHand
- 引擎操作：`["PlayHand", [1, 2, 5, 6, 7]]`
- 理由：選擇 Full House；可見盤面估分 272
- 金額：$1 → $1；籌碼：0 → 272
- 小丑：j_square → j_square
- 手牌：C_Q, S_9, C_9, D_5, H_3, S_2, H_2, C_2
- 選牌：S_9, C_9, S_2, H_2, C_2
- 實際得分：`{"chips": 68, "debuffed": false, "dollars": 0, "hand_type": "Full House", "mult": 4, "total": 272}`
- 可見盤面前三選項：`[{"hand": "Full House", "indices": [1, 2, 5, 6, 7], "low_score": 272, "policy_rank": 272}, {"hand": "Three of a Kind", "indices": [3, 4, 5, 6, 7], "low_score": 120, "policy_rank": 120}, {"hand": "Three of a Kind", "indices": [2, 4, 5, 6, 7], "low_score": 120, "policy_rank": 120}]`

### #22 Discard
- 引擎操作：`["Discard", [0, 1, 2]]`
- 理由：保留 Two Pair；可見盤面估分 88，每手需求 109
- 金額：$1 → $1；籌碼：272 → 272
- 小丑：j_square → j_square
- 手牌：C_Q, C_J, H_8, C_7, D_7, D_5, S_3, H_3
- 選牌：C_Q, C_J, H_8
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [3, 4, 5, 6, 7], "low_score": 88, "policy_rank": 88}, {"hand": "Two Pair", "indices": [2, 3, 4, 6, 7], "low_score": 88, "policy_rank": 88}, {"hand": "Two Pair", "indices": [1, 3, 4, 6, 7], "low_score": 88, "policy_rank": 88}]`

### #23 PlayHand
- 引擎操作：`["PlayHand", [3, 4, 5, 6, 7]]`
- 理由：選擇 Two Pair；可見盤面估分 88
- 金額：$1 → $1；籌碼：272 → 360
- 小丑：j_square → j_square
- 手牌：S_A, H_K, S_J, C_7, D_7, D_5, S_3, H_3
- 選牌：C_7, D_7, D_5, S_3, H_3
- 實際得分：`{"chips": 44, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 2, "total": 88}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [3, 4, 5, 6, 7], "low_score": 88, "policy_rank": 88}, {"hand": "Two Pair", "indices": [2, 3, 4, 6, 7], "low_score": 88, "policy_rank": 88}, {"hand": "Two Pair", "indices": [1, 3, 4, 6, 7], "low_score": 88, "policy_rank": 88}]`

### #24 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 5, 6, 7]]`
- 理由：選擇 Pair；可見盤面估分 72
- 金額：$1 → $1；籌碼：360 → 432
- 小丑：j_square → j_square
- 手牌：S_A, H_A, H_K, S_J, H_T, C_6, H_5, S_4
- 選牌：S_A, H_A, C_6, H_5, S_4
- 實際得分：`{"chips": 36, "debuffed": false, "dollars": 0, "hand_type": "Pair", "mult": 2, "total": 72}`
- 可見盤面前三選項：`[{"hand": "Pair", "indices": [0, 1, 5, 6, 7], "low_score": 72, "policy_rank": 72}, {"hand": "Pair", "indices": [0, 1, 4, 6, 7], "low_score": 72, "policy_rank": 72}, {"hand": "Pair", "indices": [0, 1, 4, 5, 7], "low_score": 72, "policy_rank": 72}]`

### #25 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 2, 4, 5]]`
- 理由：選擇 Straight；可見盤面估分 791
- 金額：$1 → $1；籌碼：432 → 1223
- 小丑：j_square → j_square
- 手牌：H_K, H_Q, S_J, S_T, H_T, D_9, D_8, C_4
- 選牌：H_K, H_Q, S_J, H_T, D_9
- 實際得分：`{"chips": 113, "debuffed": false, "dollars": 0, "hand_type": "Straight", "mult": 7, "total": 791}`
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [0, 1, 2, 4, 5], "low_score": 791, "policy_rank": 791}, {"hand": "Straight", "indices": [0, 1, 2, 3, 5], "low_score": 791, "policy_rank": 791}, {"hand": "Straight", "indices": [1, 2, 4, 5, 6], "low_score": 777, "policy_rank": 777}]`

### #26 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$1 → $6；籌碼：1223 → 0
- 小丑：j_square → j_square

### #27 BuyCard
- 引擎操作：`["BuyCard", 0]`
- 理由：購入 j_even_steven，權重 16
- 金額：$6 → $2；籌碼：0 → 0
- 小丑：j_square → j_square, j_even_steven

### #28 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven → j_square, j_even_steven

## Ante 2 / Round 4 — Small Blind
目標 800｜得分 1,228｜操作 #29–#37

### #29 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven → j_square, j_even_steven

### #30 Discard
- 引擎操作：`["Discard", [2, 3, 4, 5]]`
- 理由：保留 Two Pair；可見盤面估分 108，每手需求 200
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven → j_square, j_even_steven
- 手牌：C_K, D_K, S_J, D_9, S_8, S_4, S_3, D_3
- 選牌：S_J, D_9, S_8, S_4
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [0, 1, 6, 7], "low_score": 108, "policy_rank": 108}, {"hand": "Two Pair", "indices": [0, 1, 5, 6, 7], "low_score": 100, "policy_rank": 100}, {"hand": "Two Pair", "indices": [0, 1, 4, 6, 7], "low_score": 100, "policy_rank": 100}]`

### #31 Discard
- 引擎操作：`["Discard", [0, 3, 4, 5]]`
- 理由：保留 Two Pair；可見盤面估分 108，每手需求 200
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven → j_square, j_even_steven
- 手牌：S_A, C_K, D_K, S_Q, H_T, C_7, S_3, D_3
- 選牌：S_A, S_Q, H_T, C_7
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [1, 2, 6, 7], "low_score": 108, "policy_rank": 108}, {"hand": "Two Pair", "indices": [1, 2, 5, 6, 7], "low_score": 100, "policy_rank": 100}, {"hand": "Two Pair", "indices": [1, 2, 4, 6, 7], "low_score": 100, "policy_rank": 100}]`

### #32 Discard
- 引擎操作：`["Discard", [2, 3, 4, 5]]`
- 理由：保留 Two Pair；可見盤面估分 108，每手需求 200
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven → j_square, j_even_steven
- 手牌：C_K, D_K, S_9, H_7, C_6, C_5, S_3, D_3
- 選牌：S_9, H_7, C_6, C_5
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [0, 1, 6, 7], "low_score": 108, "policy_rank": 108}, {"hand": "Two Pair", "indices": [0, 1, 5, 6, 7], "low_score": 100, "policy_rank": 100}, {"hand": "Two Pair", "indices": [0, 1, 4, 6, 7], "low_score": 100, "policy_rank": 100}]`

### #33 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 4, 5, 6]]`
- 理由：選擇 Full House；可見盤面估分 292
- 金額：$2 → $2；籌碼：0 → 292
- 小丑：j_square, j_even_steven → j_square, j_even_steven
- 手牌：C_K, D_K, S_T, S_7, S_3, C_3, D_3, D_2
- 選牌：C_K, D_K, S_3, C_3, D_3
- 實際得分：`{"chips": 73, "debuffed": false, "dollars": 0, "hand_type": "Full House", "mult": 4, "total": 292}`
- 可見盤面前三選項：`[{"hand": "Full House", "indices": [0, 1, 4, 5, 6], "low_score": 292, "policy_rank": 292}, {"hand": "Three of a Kind", "indices": [4, 5, 6, 7], "low_score": 141, "policy_rank": 141}, {"hand": "Three of a Kind", "indices": [3, 4, 5, 6], "low_score": 141, "policy_rank": 141}]`

### #34 PlayHand
- 引擎操作：`["PlayHand", [1, 2, 6, 7]]`
- 理由：選擇 Two Pair；可見盤面估分 936
- 金額：$2 → $2；籌碼：292 → 1228
- 小丑：j_square, j_even_steven → j_square, j_even_steven
- 手牌：H_Q, S_T, D_T, D_8, S_7, H_5, H_2, D_2
- 選牌：S_T, D_T, H_2, D_2
- 實際得分：`{"chips": 52, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 18, "total": 936}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [1, 2, 6, 7], "low_score": 936, "policy_rank": 936}, {"hand": "Two Pair", "indices": [1, 2, 5, 6, 7], "low_score": 864, "policy_rank": 864}, {"hand": "Two Pair", "indices": [1, 2, 4, 6, 7], "low_score": 864, "policy_rank": 864}]`

### #35 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$2 → $7；籌碼：1228 → 0
- 小丑：j_square, j_even_steven → j_square, j_even_steven

### #36 BuyCard
- 引擎操作：`["BuyCard", 0]`
- 理由：購入 j_gros_michel，權重 22
- 金額：$7 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven → j_square, j_even_steven, j_gros_michel

### #37 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

## Ante 2 / Round 5 — Big Blind
目標 1,200｜得分 4,194｜操作 #38–#43

### #38 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #39 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 6, 7]]`
- 理由：選擇 Pair；可見盤面估分 714
- 金額：$2 → $2；籌碼：0 → 714
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel
- 手牌：S_K, C_K, S_T, H_8, H_7, C_5, H_4, C_2
- 選牌：S_K, C_K, H_4, C_2
- 實際得分：`{"chips": 42, "debuffed": false, "dollars": 0, "hand_type": "Pair", "mult": 17, "total": 714}`
- 可見盤面前三選項：`[{"hand": "Pair", "indices": [0, 1, 6, 7], "low_score": 714, "policy_rank": 714}, {"hand": "Pair", "indices": [0, 1, 5, 7], "low_score": 714, "policy_rank": 714}, {"hand": "Pair", "indices": [0, 1, 5, 6], "low_score": 714, "policy_rank": 714}]`

### #40 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 2, 3, 4]]`
- 理由：選擇 Straight；可見盤面估分 3480
- 金額：$2 → $2；籌碼：714 → 4194
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel
- 手牌：C_J, S_T, C_9, H_8, H_7, C_5, S_4, D_4
- 選牌：C_J, S_T, C_9, H_8, H_7
- 實際得分：`{"chips": 116, "debuffed": false, "dollars": 0, "hand_type": "Straight", "mult": 30, "total": 3480}`
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [0, 1, 2, 3, 4], "low_score": 3480, "policy_rank": 3480}, {"hand": "Pair", "indices": [4, 5, 6, 7], "low_score": 850, "policy_rank": 850}, {"hand": "Pair", "indices": [3, 5, 6, 7], "low_score": 850, "policy_rank": 850}]`

### #41 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$2 → $8；籌碼：4194 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #42 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$8 → $3；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #43 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$3 → $3；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

## Ante 2 / Round 6 — The Mark
目標 1,600｜得分 2,008｜操作 #44–#49

### #44 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$3 → $3；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #45 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 2, 3, 4]]`
- 理由：存在蓋牌，固定順序選擇合法牌；不讀牌面
- 金額：$3 → $3；籌碼：0 → 448
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel
- 手牌：H_A, 蓋牌, 蓋牌, S_9, S_7, H_5, H_2, D_2
- 選牌：H_A, 蓋牌, 蓋牌, S_9, S_7
- 實際得分：`{"chips": 28, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 16, "total": 448}`

### #46 PlayHand
- 引擎操作：`["PlayHand", [4, 5, 6, 7]]`
- 理由：選擇 Three of a Kind；可見盤面估分 1560
- 金額：$3 → $3；籌碼：448 → 2008
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel
- 手牌：D_A, D_9, H_6, H_5, D_4, S_2, H_2, D_2
- 選牌：D_4, S_2, H_2, D_2
- 實際得分：`{"chips": 52, "debuffed": false, "dollars": 0, "hand_type": "Three of a Kind", "mult": 30, "total": 1560}`
- 可見盤面前三選項：`[{"hand": "Three of a Kind", "indices": [4, 5, 6, 7], "low_score": 1560, "policy_rank": 1560}, {"hand": "Three of a Kind", "indices": [3, 5, 6, 7], "low_score": 1560, "policy_rank": 1560}, {"hand": "Three of a Kind", "indices": [2, 5, 6, 7], "low_score": 1560, "policy_rank": 1560}]`

### #47 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$3 → $10；籌碼：2008 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #48 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$10 → $5；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #49 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$5 → $5；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

## Ante 3 / Round 7 — Small Blind
目標 2,000｜得分 2,835｜操作 #50–#55

### #50 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$5 → $5；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #51 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 2, 4, 5]]`
- 理由：選擇 Full House；可見盤面估分 2835
- 金額：$5 → $5；籌碼：0 → 2835
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel
- 手牌：H_A, C_A, D_A, C_Q, C_8, D_8, H_5, S_3
- 選牌：H_A, C_A, D_A, C_8, D_8
- 實際得分：`{"chips": 105, "debuffed": false, "dollars": 0, "hand_type": "Full House", "mult": 27, "total": 2835}`
- 可見盤面前三選項：`[{"hand": "Full House", "indices": [0, 1, 2, 4, 5], "low_score": 2835, "policy_rank": 2835}, {"hand": "Two Pair", "indices": [1, 2, 4, 5], "low_score": 1950, "policy_rank": 1950}, {"hand": "Two Pair", "indices": [0, 2, 4, 5], "low_score": 1950, "policy_rank": 1950}]`

### #52 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$5 → $12；籌碼：2835 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #53 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$12 → $7；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #54 BuyAndUse
- 引擎操作：`["BuyAndUse", 0, null]`
- 理由：購買並使用設定的星球牌
- 金額：$7 → $4；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #55 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$4 → $4；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

## Ante 3 / Round 8 — Big Blind
目標 3,000｜得分 4,268｜操作 #56–#62

### #56 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$4 → $4；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #57 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 5, 6]]`
- 理由：選擇 Two Pair；可見盤面估分 2244
- 金額：$4 → $4；籌碼：0 → 2244
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel
- 手牌：S_T, H_T, D_9, C_8, D_5, H_4, D_4, D_2
- 選牌：S_T, H_T, H_4, D_4
- 實際得分：`{"chips": 68, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 33, "total": 2244}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [0, 1, 5, 6], "low_score": 2244, "policy_rank": 2244}, {"hand": "Two Pair", "indices": [0, 1, 5, 6, 7], "low_score": 2112, "policy_rank": 2112}, {"hand": "Two Pair", "indices": [0, 1, 4, 5, 6], "low_score": 2112, "policy_rank": 2112}]`

### #58 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 3, 5, 7]]`
- 理由：選擇 Flush；可見盤面估分 2024
- 金額：$4 → $4；籌碼：2244 → 4268
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel
- 手牌：D_J, D_9, C_8, D_7, S_5, D_5, D_3, D_2
- 選牌：D_J, D_9, D_7, D_5, D_2
- 實際得分：`{"chips": 88, "debuffed": false, "dollars": 0, "hand_type": "Flush", "mult": 23, "total": 2024}`
- 可見盤面前三選項：`[{"hand": "Flush", "indices": [0, 1, 3, 5, 7], "low_score": 2024, "policy_rank": 2024}, {"hand": "Flush", "indices": [0, 1, 3, 6, 7], "low_score": 1978, "policy_rank": 1978}, {"hand": "Flush", "indices": [0, 1, 5, 6, 7], "low_score": 1932, "policy_rank": 1932}]`

### #59 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$4 → $10；籌碼：4268 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #60 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$10 → $5；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel

### #61 BuyCard
- 引擎操作：`["BuyCard", 1]`
- 理由：購入 j_hanging_chad，權重 22
- 金額：$5 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel → j_square, j_even_steven, j_gros_michel, j_hanging_chad

### #62 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad → j_square, j_even_steven, j_gros_michel, j_hanging_chad

## Ante 3 / Round 9 — The Wall
目標 8,000｜得分 9,646｜操作 #63–#69

### #63 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad → j_square, j_even_steven, j_gros_michel, j_hanging_chad

### #64 PlayHand
- 引擎操作：`["PlayHand", [2, 3, 5, 6, 7]]`
- 理由：選擇 Straight；可見盤面估分 5292
- 金額：$1 → $1；籌碼：0 → 5292
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad → j_square, j_even_steven, j_gros_michel, j_hanging_chad
- 手牌：D_A, C_J, S_8, S_7, S_6, H_6, C_5, D_4
- 選牌：S_8, S_7, H_6, C_5, D_4
- 實際得分：`{"chips": 126, "debuffed": false, "dollars": 0, "hand_type": "Straight", "mult": 42, "total": 5292}`
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [2, 3, 5, 6, 7], "low_score": 5292, "policy_rank": 5292}, {"hand": "Straight", "indices": [2, 3, 4, 6, 7], "low_score": 5292, "policy_rank": 5292}, {"hand": "Pair", "indices": [4, 5, 6, 7], "low_score": 1914, "policy_rank": 1914}]`

### #65 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 5, 6]]`
- 理由：選擇 Two Pair；可見盤面估分 2500
- 金額：$1 → $1；籌碼：5292 → 7792
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad → j_square, j_even_steven, j_gros_michel, j_hanging_chad
- 手牌：S_A, D_A, C_J, H_9, C_9, S_6, D_6, C_4
- 選牌：S_A, D_A, S_6, D_6
- 實際得分：`{"chips": 100, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 25, "total": 2500}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [0, 1, 5, 6], "low_score": 2500, "policy_rank": 2500}, {"hand": "Two Pair", "indices": [0, 1, 5, 6, 7], "low_score": 2400, "policy_rank": 2400}, {"hand": "Two Pair", "indices": [0, 1, 4, 5, 6], "low_score": 2400, "policy_rank": 2400}]`

### #66 PlayHand
- 引擎操作：`["PlayHand", [3, 4, 5, 7]]`
- 理由：選擇 Three of a Kind；可見盤面估分 1854
- 金額：$1 → $1；籌碼：7792 → 9646
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad → j_square, j_even_steven, j_gros_michel, j_hanging_chad
- 手牌：S_K, S_Q, C_J, S_9, H_9, C_9, H_8, C_4
- 選牌：S_9, H_9, C_9, C_4
- 實際得分：`{"chips": 103, "debuffed": false, "dollars": 0, "hand_type": "Three of a Kind", "mult": 18, "total": 1854}`
- 可見盤面前三選項：`[{"hand": "Three of a Kind", "indices": [3, 4, 5, 7], "low_score": 1854, "policy_rank": 1854}, {"hand": "Three of a Kind", "indices": [3, 4, 5, 6], "low_score": 1854, "policy_rank": 1854}, {"hand": "Three of a Kind", "indices": [2, 3, 4, 5], "low_score": 1854, "policy_rank": 1854}]`

### #67 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$1 → $7；籌碼：9646 → 0
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad → j_square, j_even_steven, j_gros_michel, j_hanging_chad

### #68 BuyCard
- 引擎操作：`["BuyCard", 1]`
- 理由：購入 j_supernova，權重 25
- 金額：$7 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad → j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova

### #69 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova → j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova

## Ante 4 / Round 10 — Small Blind
目標 5,000｜得分 7,826｜操作 #70–#76

### #70 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova → j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova

### #71 PlayHand
- 引擎操作：`["PlayHand", [4, 5, 6, 7]]`
- 理由：選擇 High Card；可見盤面估分 1891
- 金額：$2 → $2；籌碼：0 → 1891
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova → j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova
- 手牌：D_K, C_Q, C_J, S_9, H_8, D_7, H_5, H_4
- 選牌：H_8, D_7, H_5, H_4
- 實際得分：`{"chips": 61, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 31, "total": 1891}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [4, 5, 6, 7], "low_score": 1891, "policy_rank": 1891}, {"hand": "High Card", "indices": [4, 6, 7], "low_score": 1767, "policy_rank": 1767}, {"hand": "High Card", "indices": [4, 5, 7], "low_score": 1767, "policy_rank": 1767}]`

### #72 PlayHand
- 引擎操作：`["PlayHand", [6, 7]]`
- 理由：選擇 High Card；可見盤面估分 1760
- 金額：$2 → $2；籌碼：1891 → 3651
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova → j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova
- 手牌：H_A, D_K, C_Q, H_J, C_J, S_9, S_6, D_4
- 選牌：S_6, D_4
- 實際得分：`{"chips": 55, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 32, "total": 1760}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [6, 7], "low_score": 1760, "policy_rank": 1760}, {"hand": "High Card", "indices": [6], "low_score": 1760, "policy_rank": 1760}, {"hand": "Pair", "indices": [3, 4, 6, 7], "low_score": 1720, "policy_rank": 1720}]`

### #73 PlayHand
- 引擎操作：`["PlayHand", [1, 2, 4, 5, 6]]`
- 理由：選擇 Full House；可見盤面估分 4175
- 金額：$2 → $2；籌碼：3651 → 7826
- 小丑：j_square, j_even_steven, j_gros_michel, j_hanging_chad, j_supernova → j_square, j_even_steven, j_hanging_chad, j_supernova
- 手牌：H_A, S_K, D_K, C_Q, H_J, C_J, D_J, S_9
- 選牌：S_K, D_K, H_J, C_J, D_J
- 實際得分：`{"chips": 167, "debuffed": false, "dollars": 0, "hand_type": "Full House", "mult": 25, "total": 4175}`
- 可見盤面前三選項：`[{"hand": "Full House", "indices": [1, 2, 4, 5, 6], "low_score": 4175, "policy_rank": 4175}, {"hand": "Two Pair", "indices": [1, 2, 5, 6], "low_score": 2900, "policy_rank": 2900}, {"hand": "Two Pair", "indices": [1, 2, 4, 6], "low_score": 2900, "policy_rank": 2900}]`

### #74 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$2 → $6；籌碼：7826 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova → j_square, j_even_steven, j_hanging_chad, j_supernova

### #75 BuyCard
- 引擎操作：`["BuyCard", 0]`
- 理由：購入 j_blue_joker，權重 19
- 金額：$6 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #76 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

## Ante 4 / Round 11 — Big Blind
目標 7,500｜得分 10,120｜操作 #77–#83

### #77 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #78 PlayHand
- 引擎操作：`["PlayHand", [1, 5, 6, 7]]`
- 理由：選擇 High Card；可見盤面估分 2862
- 金額：$1 → $1；籌碼：0 → 2862
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_K, D_T, C_9, S_8, C_6, S_5, S_3, H_2
- 選牌：D_T, S_5, S_3, H_2
- 實際得分：`{"chips": 159, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 18, "total": 2862}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [1, 5, 6, 7], "low_score": 2862, "policy_rank": 2862}, {"hand": "High Card", "indices": [1, 4, 6, 7], "low_score": 2862, "policy_rank": 2862}, {"hand": "High Card", "indices": [1, 4, 5, 7], "low_score": 2862, "policy_rank": 2862}]`

### #79 PlayHand
- 引擎操作：`["PlayHand", [2, 3, 4, 5, 6]]`
- 理由：選擇 Straight；可見盤面估分 4617
- 金額：$1 → $1；籌碼：2862 → 7479
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_K, S_Q, D_Q, D_J, C_T, C_9, S_8, C_6
- 選牌：D_Q, D_J, C_T, C_9, S_8
- 實際得分：`{"chips": 243, "debuffed": false, "dollars": 0, "hand_type": "Straight", "mult": 19, "total": 4617}`
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [2, 3, 4, 5, 6], "low_score": 4617, "policy_rank": 4617}, {"hand": "Straight", "indices": [1, 3, 4, 5, 6], "low_score": 4617, "policy_rank": 4617}, {"hand": "Straight", "indices": [0, 2, 3, 4, 5], "low_score": 3675, "policy_rank": 3675}]`

### #80 PlayHand
- 引擎操作：`["PlayHand", [2, 4, 6, 7]]`
- 理由：選擇 High Card；可見盤面估分 2641
- 金額：$1 → $1；籌碼：7479 → 10120
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_K, S_Q, H_8, C_7, C_6, C_3, D_3, S_2
- 選牌：H_8, C_6, D_3, S_2
- 實際得分：`{"chips": 139, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 19, "total": 2641}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [2, 4, 6, 7], "low_score": 2641, "policy_rank": 2641}, {"hand": "High Card", "indices": [2, 4, 5, 7], "low_score": 2641, "policy_rank": 2641}, {"hand": "High Card", "indices": [2, 3, 6, 7], "low_score": 2641, "policy_rank": 2641}]`

### #81 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$1 → $6；籌碼：10120 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #82 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$6 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #83 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

## Ante 4 / Round 12 — The Needle
目標 5,000｜得分 5,916｜操作 #84–#90

### #84 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #85 Discard
- 引擎操作：`["Discard", [0, 1, 2, 3, 4]]`
- 理由：保留 High Card；可見盤面估分 3020，每手需求 5000
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：C_A, D_A, S_K, H_J, H_9, D_6, D_5, H_2
- 選牌：C_A, D_A, S_K, H_J, H_9
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [5, 6, 7], "low_score": 3020, "policy_rank": 3020}, {"hand": "High Card", "indices": [5, 7], "low_score": 3020, "policy_rank": 3020}, {"hand": "High Card", "indices": [5, 6], "low_score": 3020, "policy_rank": 3020}]`

### #86 Discard
- 引擎操作：`["Discard", [0, 1, 4, 5]]`
- 理由：保留 Pair；可見盤面估分 3444，每手需求 5000
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：C_Q, D_9, S_8, D_8, D_6, D_5, C_4, H_2
- 選牌：C_Q, D_9, D_6, D_5
- 可見盤面前三選項：`[{"hand": "Pair", "indices": [2, 3, 6, 7], "low_score": 3444, "policy_rank": 3444}, {"hand": "Pair", "indices": [2, 3, 5, 7], "low_score": 3444, "policy_rank": 3444}, {"hand": "Pair", "indices": [2, 3, 5, 6], "low_score": 3444, "policy_rank": 3444}]`

### #87 PlayHand
- 引擎操作：`["PlayHand", [1, 2, 5, 6]]`
- 理由：選擇 Two Pair；可見盤面估分 5916
- 金額：$1 → $1；籌碼：0 → 5916
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_Q, S_8, D_8, S_7, C_6, H_4, C_4, H_2
- 選牌：S_8, D_8, H_4, C_4
- 實際得分：`{"chips": 174, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 34, "total": 5916}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [1, 2, 5, 6], "low_score": 5916, "policy_rank": 5916}, {"hand": "Two Pair", "indices": [1, 2, 5, 6, 7], "low_score": 5780, "policy_rank": 5780}, {"hand": "Two Pair", "indices": [1, 2, 4, 5, 6], "low_score": 5780, "policy_rank": 5780}]`

### #88 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$1 → $6；籌碼：5916 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #89 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$6 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #90 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

## Ante 5 / Round 13 — Small Blind
目標 11,000｜得分 11,588｜操作 #91–#97

### #91 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$1 → $1；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #92 PlayHand
- 引擎操作：`["PlayHand", [3, 5, 6, 7]]`
- 理由：選擇 High Card；可見盤面估分 3420
- 金額：$1 → $1；籌碼：0 → 3420
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：D_K, H_Q, C_Q, S_T, S_6, C_5, D_3, D_2
- 選牌：S_T, C_5, D_3, D_2
- 實際得分：`{"chips": 171, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 20, "total": 3420}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [3, 5, 6, 7], "low_score": 3420, "policy_rank": 3420}, {"hand": "High Card", "indices": [3, 4, 6, 7], "low_score": 3420, "policy_rank": 3420}, {"hand": "High Card", "indices": [3, 4, 5, 7], "low_score": 3420, "policy_rank": 3420}]`

### #93 PlayHand
- 引擎操作：`["PlayHand", [2, 3, 4, 5, 6]]`
- 理由：選擇 Full House；可見盤面估分 4997
- 金額：$1 → $1；籌碼：3420 → 8417
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_K, D_K, S_Q, H_Q, C_Q, H_T, C_T, S_6
- 選牌：S_Q, H_Q, C_Q, H_T, C_T
- 實際得分：`{"chips": 263, "debuffed": false, "dollars": 0, "hand_type": "Full House", "mult": 19, "total": 4997}`
- 可見盤面前三選項：`[{"hand": "Full House", "indices": [2, 3, 4, 5, 6], "low_score": 4997, "policy_rank": 4997}, {"hand": "Two Pair", "indices": [3, 4, 5, 6], "low_score": 4028, "policy_rank": 4028}, {"hand": "Two Pair", "indices": [2, 4, 5, 6], "low_score": 4028, "policy_rank": 4028}]`

### #94 PlayHand
- 引擎操作：`["PlayHand", [3, 4, 6, 7]]`
- 理由：選擇 High Card；可見盤面估分 3171
- 金額：$1 → $1；籌碼：8417 → 11588
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_K, D_K, D_J, C_8, S_6, H_5, D_5, H_2
- 選牌：C_8, S_6, D_5, H_2
- 實際得分：`{"chips": 151, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 21, "total": 3171}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [3, 4, 6, 7], "low_score": 3171, "policy_rank": 3171}, {"hand": "High Card", "indices": [3, 4, 5, 7], "low_score": 3171, "policy_rank": 3171}, {"hand": "High Card", "indices": [3, 6, 7], "low_score": 3087, "policy_rank": 3087}]`

### #95 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$1 → $5；籌碼：11588 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #96 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$5 → $0；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #97 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$0 → $0；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

## Ante 5 / Round 14 — Big Blind
目標 16,500｜得分 18,644｜操作 #98–#107

### #98 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$0 → $0；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #99 Discard
- 引擎操作：`["Discard", [0, 1, 2, 3]]`
- 理由：保留 High Card；可見盤面估分 3938，每手需求 4125
- 金額：$0 → $0；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_K, D_K, S_Q, C_Q, D_T, C_5, C_4, H_3
- 選牌：H_K, D_K, S_Q, C_Q
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [4, 5, 6, 7], "low_score": 3938, "policy_rank": 3938}, {"hand": "High Card", "indices": [4, 6, 7], "low_score": 3850, "policy_rank": 3850}, {"hand": "High Card", "indices": [4, 5, 7], "low_score": 3850, "policy_rank": 3850}]`

### #100 PlayHand
- 引擎操作：`["PlayHand", [1, 2, 6, 7]]`
- 理由：選擇 Two Pair；可見盤面估分 5454
- 金額：$0 → $0；籌碼：0 → 5454
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：D_A, S_T, D_T, D_9, C_5, C_4, H_3, D_3
- 選牌：S_T, D_T, H_3, D_3
- 實際得分：`{"chips": 202, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 27, "total": 5454}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [1, 2, 6, 7], "low_score": 5454, "policy_rank": 5454}, {"hand": "Two Pair", "indices": [1, 2, 5, 6, 7], "low_score": 5346, "policy_rank": 5346}, {"hand": "Two Pair", "indices": [1, 2, 4, 6, 7], "low_score": 5346, "policy_rank": 5346}]`

### #101 Discard
- 引擎操作：`["Discard", [0, 1, 3, 4]]`
- 理由：保留 High Card；可見盤面估分 3674，每手需求 3682
- 金額：$0 → $0；籌碼：5454 → 5454
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_A, D_A, H_T, D_9, H_8, D_6, C_5, C_4
- 選牌：S_A, D_A, D_9, H_8
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [2, 5, 6, 7], "low_score": 3674, "policy_rank": 3674}, {"hand": "High Card", "indices": [2, 4, 6, 7], "low_score": 3674, "policy_rank": 3674}, {"hand": "High Card", "indices": [2, 4, 5, 7], "low_score": 3674, "policy_rank": 3674}]`

### #102 Discard
- 引擎操作：`["Discard", [0, 2, 3, 4]]`
- 理由：保留 High Card；可見盤面估分 3498，每手需求 3682
- 金額：$0 → $0；籌碼：5454 → 5454
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_J, H_T, S_9, C_9, C_7, D_6, C_5, C_4
- 選牌：H_J, S_9, C_9, C_7
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [1, 5, 6, 7], "low_score": 3498, "policy_rank": 3498}, {"hand": "High Card", "indices": [1, 4, 6, 7], "low_score": 3498, "policy_rank": 3498}, {"hand": "High Card", "indices": [1, 4, 5, 7], "low_score": 3498, "policy_rank": 3498}]`

### #103 PlayHand
- 引擎操作：`["PlayHand", [3, 4, 5, 6, 7]]`
- 理由：選擇 Straight；可見盤面估分 6528
- 金額：$0 → $0；籌碼：5454 → 11982
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：D_Q, H_T, D_8, D_6, C_5, C_4, C_3, H_2
- 選牌：D_6, C_5, C_4, C_3, H_2
- 實際得分：`{"chips": 204, "debuffed": false, "dollars": 0, "hand_type": "Straight", "mult": 32, "total": 6528}`
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [3, 4, 5, 6, 7], "low_score": 6528, "policy_rank": 6528}, {"hand": "High Card", "indices": [1, 5, 6, 7], "low_score": 3322, "policy_rank": 3322}, {"hand": "High Card", "indices": [1, 4, 6, 7], "low_score": 3322, "policy_rank": 3322}]`

### #104 PlayHand
- 引擎操作：`["PlayHand", [3, 5, 6, 7]]`
- 理由：選擇 High Card；可見盤面估分 3102
- 金額：$0 → $0；籌碼：11982 → 15084
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_K, D_Q, D_J, H_T, D_8, C_6, S_5, S_3
- 選牌：H_T, C_6, S_5, S_3
- 實際得分：`{"chips": 141, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 22, "total": 3102}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [3, 5, 6, 7], "low_score": 3102, "policy_rank": 3102}, {"hand": "High Card", "indices": [3, 4, 6, 7], "low_score": 3102, "policy_rank": 3102}, {"hand": "High Card", "indices": [3, 4, 5, 7], "low_score": 3102, "policy_rank": 3102}]`

### #105 PlayHand
- 引擎操作：`["PlayHand", [3, 4, 5, 6]]`
- 理由：選擇 Two Pair；可見盤面估分 3560
- 金額：$0 → $0；籌碼：15084 → 18644
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：C_A, S_K, D_Q, C_J, D_J, S_8, D_8, S_4
- 選牌：C_J, D_J, S_8, D_8
- 實際得分：`{"chips": 178, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 20, "total": 3560}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [3, 4, 5, 6], "low_score": 3560, "policy_rank": 3560}, {"hand": "Two Pair", "indices": [3, 4, 5, 6, 7], "low_score": 3480, "policy_rank": 3480}, {"hand": "Two Pair", "indices": [2, 3, 4, 5, 6], "low_score": 3480, "policy_rank": 3480}]`

### #106 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$0 → $4；籌碼：18644 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #107 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$4 → $4；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

## Ante 5 / Round 15 — The Arm
目標 22,000｜得分 22,925｜操作 #108–#118

### #108 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$4 → $4；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #109 Discard
- 引擎操作：`["Discard", [0, 2, 3, 5]]`
- 理由：保留 High Card；可見盤面估分 4393，每手需求 5500
- 金額：$4 → $4；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：C_A, D_T, C_9, H_8, D_4, S_3, C_3, D_2
- 選牌：C_A, C_9, H_8, S_3
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [1, 4, 6, 7], "low_score": 4393, "policy_rank": 4393}, {"hand": "High Card", "indices": [1, 4, 5, 7], "low_score": 4393, "policy_rank": 4393}, {"hand": "High Card", "indices": [1, 3, 6, 7], "low_score": 4393, "policy_rank": 4393}]`

### #110 PlayHand
- 引擎操作：`["PlayHand", [2, 3, 4, 5, 7]]`
- 理由：選擇 Flush；可見盤面估分 7068
- 金額：$4 → $4；籌碼：0 → 7068
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：D_K, S_Q, D_T, D_8, D_5, D_4, C_3, D_2
- 選牌：D_T, D_8, D_5, D_4, D_2
- 實際得分：`{"chips": 228, "debuffed": false, "dollars": 0, "hand_type": "Flush", "mult": 31, "total": 7068}`
- 可見盤面前三選項：`[{"hand": "Flush", "indices": [2, 3, 4, 5, 7], "low_score": 7068, "policy_rank": 7068}, {"hand": "Flush", "indices": [0, 2, 3, 5, 7], "low_score": 5359, "policy_rank": 5359}, {"hand": "Flush", "indices": [0, 2, 3, 4, 5], "low_score": 4484, "policy_rank": 4484}]`

### #111 PlayHand
- 引擎操作：`["PlayHand", [3, 4, 5, 6, 7]]`
- 理由：選擇 Straight；可見盤面估分 5880
- 金額：$4 → $4；籌碼：7068 → 12948
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：D_K, S_Q, D_J, D_6, C_5, S_4, C_3, S_2
- 選牌：D_6, C_5, S_4, C_3, S_2
- 實際得分：`{"chips": 196, "debuffed": false, "dollars": 0, "hand_type": "Straight", "mult": 30, "total": 5880}`
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [3, 4, 5, 6, 7], "low_score": 5880, "policy_rank": 5880}, {"hand": "High Card", "indices": [3, 5, 6, 7], "low_score": 3703, "policy_rank": 3703}, {"hand": "High Card", "indices": [3, 4, 6, 7], "low_score": 3703, "policy_rank": 3703}]`

### #112 Discard
- 引擎操作：`["Discard", [0, 1, 2, 3, 4]]`
- 理由：保留 High Card；可見盤面估分 3381，每手需求 4526
- 金額：$4 → $4；籌碼：12948 → 12948
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_K, D_K, S_Q, D_J, S_9, S_7, S_6, D_3
- 選牌：H_K, D_K, S_Q, D_J, S_9
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [6, 7], "low_score": 3381, "policy_rank": 3381}, {"hand": "High Card", "indices": [6], "low_score": 3381, "policy_rank": 3381}, {"hand": "High Card", "indices": [3, 5, 6, 7], "low_score": 1793, "policy_rank": 1793}]`

### #113 Discard
- 引擎操作：`["Discard", [0, 1, 2, 5]]`
- 理由：保留 Pair；可見盤面估分 3528，每手需求 4526
- 金額：$4 → $4；籌碼：12948 → 12948
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_A, H_Q, H_J, S_T, H_T, S_7, S_6, D_3
- 選牌：S_A, H_Q, H_J, S_7
- 可見盤面前三選項：`[{"hand": "Pair", "indices": [3, 4, 6, 7], "low_score": 3528, "policy_rank": 3528}, {"hand": "Pair", "indices": [3, 4, 5, 7], "low_score": 3528, "policy_rank": 3528}, {"hand": "Pair", "indices": [3, 4, 5, 6], "low_score": 3528, "policy_rank": 3528}]`

### #114 PlayHand
- 引擎操作：`["PlayHand", [0, 1, 3, 4]]`
- 理由：選擇 Two Pair；可見盤面估分 6734
- 金額：$4 → $4；籌碼：12948 → 19682
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_T, H_T, H_9, S_6, C_6, C_4, H_3, D_3
- 選牌：S_T, H_T, S_6, C_6
- 實際得分：`{"chips": 182, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 37, "total": 6734}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [0, 1, 3, 4], "low_score": 6734, "policy_rank": 6734}, {"hand": "Two Pair", "indices": [0, 1, 3, 4, 7], "low_score": 6586, "policy_rank": 6586}, {"hand": "Two Pair", "indices": [0, 1, 3, 4, 6], "low_score": 6586, "policy_rank": 6586}]`

### #115 PlayHand
- 引擎操作：`["PlayHand", [2, 4, 6, 7]]`
- 理由：選擇 High Card；可見盤面估分 3243
- 金額：$4 → $4；籌碼：19682 → 22925
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_K, S_J, C_T, H_9, C_4, H_3, D_3, C_2
- 選牌：C_T, C_4, D_3, C_2
- 實際得分：`{"chips": 141, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 23, "total": 3243}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [2, 4, 6, 7], "low_score": 3243, "policy_rank": 3243}, {"hand": "High Card", "indices": [2, 4, 5, 7], "low_score": 3243, "policy_rank": 3243}, {"hand": "High Card", "indices": [2, 3, 6, 7], "low_score": 3243, "policy_rank": 3243}]`

### #116 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$4 → $9；籌碼：22925 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #117 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$9 → $4；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #118 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$4 → $4；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

## Ante 6 / Round 16 — Small Blind
目標 20,000｜得分 22,642｜操作 #119–#129

### #119 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$4 → $4；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #120 PlayHand
- 引擎操作：`["PlayHand", [0, 3, 4, 6, 7]]`
- 理由：選擇 Flush；可見盤面估分 5140
- 金額：$4 → $4；籌碼：0 → 5140
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：C_A, S_K, D_J, C_T, C_9, S_8, C_8, C_2
- 選牌：C_A, C_T, C_9, C_8, C_2
- 實際得分：`{"chips": 257, "debuffed": false, "dollars": 0, "hand_type": "Flush", "mult": 20, "total": 5140}`
- 可見盤面前三選項：`[{"hand": "Flush", "indices": [0, 3, 4, 6, 7], "low_score": 5140, "policy_rank": 5140}, {"hand": "High Card", "indices": [3, 4, 6, 7], "low_score": 4776, "policy_rank": 4776}, {"hand": "High Card", "indices": [3, 4, 5, 7], "low_score": 4776, "policy_rank": 4776}]`

### #121 PlayHand
- 引擎操作：`["PlayHand", [0, 3, 4, 5, 6]]`
- 理由：選擇 Flush；可見盤面估分 5124
- 金額：$4 → $4；籌碼：5140 → 10264
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_K, D_K, D_J, S_T, S_8, S_6, S_5, H_3
- 選牌：S_K, S_T, S_8, S_6, S_5
- 實際得分：`{"chips": 244, "debuffed": false, "dollars": 0, "hand_type": "Flush", "mult": 21, "total": 5124}`
- 可見盤面前三選項：`[{"hand": "Flush", "indices": [0, 3, 4, 5, 6], "low_score": 5124, "policy_rank": 5124}, {"hand": "High Card", "indices": [3, 5, 6, 7], "low_score": 4536, "policy_rank": 4536}, {"hand": "High Card", "indices": [3, 4, 6, 7], "low_score": 4536, "policy_rank": 4536}]`

### #122 Discard
- 引擎操作：`["Discard", [0, 1, 2, 3]]`
- 理由：保留 High Card；可見盤面估分 4152，每手需求 4868
- 金額：$4 → $4；籌碼：10264 → 10264
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：D_K, C_Q, D_Q, D_J, D_8, H_7, C_5, H_3
- 選牌：D_K, C_Q, D_Q, D_J
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [4, 5, 6, 7], "low_score": 4152, "policy_rank": 4152}, {"hand": "High Card", "indices": [4, 6, 7], "low_score": 4056, "policy_rank": 4056}, {"hand": "High Card", "indices": [4, 5, 7], "low_score": 4056, "policy_rank": 4056}]`

### #123 Discard
- 引擎操作：`["Discard", [0, 2, 3, 4]]`
- 理由：保留 High Card；可見盤面估分 3960，每手需求 4868
- 金額：$4 → $4；籌碼：10264 → 10264
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：C_K, D_8, H_7, D_7, C_5, D_5, H_3, H_2
- 選牌：C_K, H_7, D_7, C_5
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [1, 5, 6, 7], "low_score": 3960, "policy_rank": 3960}, {"hand": "High Card", "indices": [1, 4, 6, 7], "low_score": 3960, "policy_rank": 3960}, {"hand": "High Card", "indices": [1, 3, 6, 7], "low_score": 3960, "policy_rank": 3960}]`

### #124 PlayHand
- 引擎操作：`["PlayHand", [2, 4, 5, 6, 7]]`
- 理由：選擇 Straight；可見盤面估分 5766
- 金額：$4 → $4；籌碼：10264 → 16030
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_A, D_8, D_6, H_5, D_5, C_4, H_3, H_2
- 選牌：D_6, D_5, C_4, H_3, H_2
- 實際得分：`{"chips": 186, "debuffed": false, "dollars": 0, "hand_type": "Straight", "mult": 31, "total": 5766}`
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [2, 4, 5, 6, 7], "low_score": 5766, "policy_rank": 5766}, {"hand": "Straight", "indices": [2, 3, 5, 6, 7], "low_score": 5766, "policy_rank": 5766}, {"hand": "Straight", "indices": [0, 4, 5, 6, 7], "low_score": 3819, "policy_rank": 3819}]`

### #125 Discard
- 引擎操作：`["Discard", [0, 1, 2, 4]]`
- 理由：保留 High Card；可見盤面估分 3672，每手需求 3970
- 金額：$4 → $4；籌碼：16030 → 16030
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_A, H_K, C_J, H_T, H_9, D_8, H_5, C_3
- 選牌：S_A, H_K, C_J, H_9
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [3, 5, 6, 7], "low_score": 3672, "policy_rank": 3672}, {"hand": "High Card", "indices": [3, 4, 6, 7], "low_score": 3672, "policy_rank": 3672}, {"hand": "High Card", "indices": [3, 4, 5, 7], "low_score": 3672, "policy_rank": 3672}]`

### #126 PlayHand
- 引擎操作：`["PlayHand", [1, 2, 4, 5]]`
- 理由：選擇 Two Pair；可見盤面估分 6612
- 金額：$4 → $4；籌碼：16030 → 22642
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_T, H_8, D_8, C_7, H_6, C_6, H_5, C_3
- 選牌：H_8, D_8, H_6, C_6
- 實際得分：`{"chips": 174, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 38, "total": 6612}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [1, 2, 4, 5], "low_score": 6612, "policy_rank": 6612}, {"hand": "Two Pair", "indices": [1, 2, 4, 5, 7], "low_score": 6460, "policy_rank": 6460}, {"hand": "Two Pair", "indices": [1, 2, 4, 5, 6], "low_score": 6460, "policy_rank": 6460}]`

### #127 CashOut
- 引擎操作：`["CashOut"]`
- 理由：領取過關獎勵
- 金額：$4 → $7；籌碼：22642 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #128 Reroll
- 引擎操作：`["Reroll"]`
- 理由：在預算內刷新商店
- 金額：$7 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #129 NextRound
- 引擎操作：`["NextRound"]`
- 理由：保留資金，結束商店
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

## Ante 6 / Round 17 — Big Blind
目標 30,000｜得分 17,431｜操作 #130–#138

### #130 SelectBlind
- 引擎操作：`["SelectBlind"]`
- 理由：接受盲注
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker

### #131 Discard
- 引擎操作：`["Discard", [0, 1, 2]]`
- 理由：保留 Straight；可見盤面估分 7232，每手需求 7500
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_7, S_6, H_6, D_6, C_5, H_4, C_3, D_2
- 選牌：H_7, S_6, H_6
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [3, 4, 5, 6, 7], "low_score": 7232, "policy_rank": 7232}, {"hand": "Straight", "indices": [2, 4, 5, 6, 7], "low_score": 7232, "policy_rank": 7232}, {"hand": "Straight", "indices": [1, 4, 5, 6, 7], "low_score": 7232, "policy_rank": 7232}]`

### #132 Discard
- 引擎操作：`["Discard", [0, 1, 2]]`
- 理由：保留 Straight；可見盤面估分 7040，每手需求 7500
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_K, C_J, C_6, D_6, C_5, H_4, C_3, D_2
- 選牌：S_K, C_J, C_6
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [3, 4, 5, 6, 7], "low_score": 7040, "policy_rank": 7040}, {"hand": "Straight", "indices": [2, 4, 5, 6, 7], "low_score": 7040, "policy_rank": 7040}, {"hand": "High Card", "indices": [3, 5, 6, 7], "low_score": 4440, "policy_rank": 4440}]`

### #133 Discard
- 引擎操作：`["Discard", [0, 1, 4]]`
- 理由：保留 Straight；可見盤面估分 6848，每手需求 7500
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：D_J, S_8, D_6, C_5, H_4, C_4, C_3, D_2
- 選牌：D_J, S_8, H_4
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [2, 3, 5, 6, 7], "low_score": 6848, "policy_rank": 6848}, {"hand": "Straight", "indices": [2, 3, 4, 6, 7], "low_score": 6848, "policy_rank": 6848}, {"hand": "High Card", "indices": [1, 5, 6, 7], "low_score": 4440, "policy_rank": 4440}]`

### #134 Discard
- 引擎操作：`["Discard", [0, 1, 5]]`
- 理由：保留 Straight；可見盤面估分 6656，每手需求 7500
- 金額：$2 → $2；籌碼：0 → 0
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_T, D_8, D_6, C_5, C_4, H_3, C_3, D_2
- 選牌：H_T, D_8, H_3
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [2, 3, 4, 6, 7], "low_score": 6656, "policy_rank": 6656}, {"hand": "Straight", "indices": [2, 3, 4, 5, 7], "low_score": 6656, "policy_rank": 6656}, {"hand": "High Card", "indices": [0, 4, 6, 7], "low_score": 4440, "policy_rank": 4440}]`

### #135 PlayHand
- 引擎操作：`["PlayHand", [2, 4, 5, 6, 7]]`
- 理由：選擇 Straight；可見盤面估分 6464
- 金額：$2 → $2；籌碼：0 → 6464
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_Q, D_7, D_6, H_5, C_5, C_4, C_3, D_2
- 選牌：D_6, C_5, C_4, C_3, D_2
- 實際得分：`{"chips": 202, "debuffed": false, "dollars": 0, "hand_type": "Straight", "mult": 32, "total": 6464}`
- 可見盤面前三選項：`[{"hand": "Straight", "indices": [2, 4, 5, 6, 7], "low_score": 6464, "policy_rank": 6464}, {"hand": "Straight", "indices": [2, 3, 5, 6, 7], "low_score": 6464, "policy_rank": 6464}, {"hand": "Straight", "indices": [1, 2, 4, 5, 6], "low_score": 4180, "policy_rank": 4180}]`

### #136 PlayHand
- 引擎操作：`["PlayHand", [2, 5, 6, 7]]`
- 理由：選擇 High Card；可見盤面估分 3912
- 金額：$2 → $2；籌碼：6464 → 10376
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：S_Q, H_9, H_8, C_7, D_7, H_5, S_4, S_3
- 選牌：H_8, H_5, S_4, S_3
- 實際得分：`{"chips": 163, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 24, "total": 3912}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [2, 5, 6, 7], "low_score": 3912, "policy_rank": 3912}, {"hand": "High Card", "indices": [2, 4, 6, 7], "low_score": 3912, "policy_rank": 3912}, {"hand": "High Card", "indices": [2, 4, 5, 7], "low_score": 3912, "policy_rank": 3912}]`

### #137 PlayHand
- 引擎操作：`["PlayHand", [3, 5, 7]]`
- 理由：選擇 High Card；可見盤面估分 4025
- 金額：$2 → $2；籌碼：10376 → 14401
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_K, C_K, S_Q, D_T, H_9, D_9, C_7, D_7
- 選牌：D_T, D_9, D_7
- 實際得分：`{"chips": 161, "debuffed": false, "dollars": 0, "hand_type": "High Card", "mult": 25, "total": 4025}`
- 可見盤面前三選項：`[{"hand": "High Card", "indices": [3, 5, 7], "low_score": 4025, "policy_rank": 4025}, {"hand": "High Card", "indices": [3, 5, 6], "low_score": 4025, "policy_rank": 4025}, {"hand": "High Card", "indices": [3, 4, 7], "low_score": 4025, "policy_rank": 4025}]`

### #138 PlayHand
- 引擎操作：`["PlayHand", [1, 2, 5, 6]]`
- 理由：選擇 Two Pair；可見盤面估分 3030
- 金額：$2 → $2；籌碼：14401 → 17431
- 小丑：j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker → j_square, j_even_steven, j_hanging_chad, j_supernova, j_blue_joker
- 手牌：H_A, H_K, C_K, S_Q, S_J, S_9, H_9, C_7
- 選牌：H_K, C_K, S_9, H_9
- 實際得分：`{"chips": 202, "debuffed": false, "dollars": 0, "hand_type": "Two Pair", "mult": 15, "total": 3030}`
- 可見盤面前三選項：`[{"hand": "Two Pair", "indices": [1, 2, 5, 6], "low_score": 3030, "policy_rank": 3030}, {"hand": "Two Pair", "indices": [1, 2, 5, 6, 7], "low_score": 2970, "policy_rank": 2970}, {"hand": "Two Pair", "indices": [1, 2, 4, 5, 6], "low_score": 2970, "policy_rank": 2970}]`
