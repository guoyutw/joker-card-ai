import random, json
from collections import Counter
from itertools import combinations, permutations

SUITS = ("S", "H", "D", "C")
RANK_NAME = {11: "J", 12: "Q", 13: "K", 14: "A"}
BASE_HANDS = {
    "High Card": (5, 1, 10, 1), "Pair": (10, 2, 15, 1), "Two Pair": (20, 2, 20, 1),
    "Three of a Kind": (30, 3, 20, 2), "Straight": (30, 4, 30, 3), "Flush": (35, 4, 15, 2),
    "Full House": (40, 4, 25, 2), "Four of a Kind": (60, 7, 30, 3), "Straight Flush": (100, 8, 40, 4),
}
JOKERS = {
    "J01": ("基礎丑角", 2, "+4 Mult"),
    "J02": ("雙子戲法", 3, "牌型含對子: +8 Mult"),
    "J03": ("紅心狂熱", 5, "每張計分紅心牌: +3 Mult"),
    "J04": ("奇數算師", 4, "每張計分奇數牌(A/9/7/5/3): +31 Chips"),
    "J05": ("肖像底片", 5, "首張計分人頭牌(J/Q/K): x2 Mult"),
    "J06": ("空席狂徒", 8, "每個空小丑位(含自身): x1 Mult (最多5位)"),
    "J07": ("順流引擎", 8, "打出順子: x3 Mult"),
    "J08": ("同花透鏡", 7, "打出同花: x2 Mult"),
    "J09": ("黃金帳簿", 4, "過關結算: +$4"),
    "J10": ("藍圖鏡像", 10, "複製緊鄰右側小丑效果"),
}
BLINDS = [
    (1, "Small", 300, 3, None), (1, "Big", 450, 4, None), (1, "Boss", 600, 5, "DEBUFF_HEARTS"),
    (2, "Small", 800, 3, None), (2, "Big", 1200, 4, None), (2, "Boss", 1600, 5, "DEBUFF_FACE"),
]

def card_str(c): return f"{RANK_NAME.get(c[0], str(c[0]))}{c[1]}"
def chip_val(r): return 11 if r == 14 else (10 if r >= 11 else r)

def detect_hand(cards):
    ranks = sorted([c[0] for c in cards], reverse=True)
    counts = Counter(ranks)
    freq = sorted(counts.values(), reverse=True)
    is_flush = len(cards) == 5 and len({c[1] for c in cards}) == 1
    is_straight = len(cards) == 5 and len(counts) == 5 and (max(ranks) - min(ranks) == 4 or set(ranks) == {14, 2, 3, 4, 5})
    if is_flush and is_straight: return "Straight Flush", cards
    if freq[0] == 4: return "Four of a Kind", [c for c in cards if counts[c[0]] == 4]
    if freq == [3, 2]: return "Full House", cards
    if is_flush: return "Flush", cards
    if is_straight: return "Straight", cards
    if freq[0] == 3: return "Three of a Kind", [c for c in cards if counts[c[0]] == 3]
    if freq[:2] == [2, 2]: return "Two Pair", [c for c in cards if counts[c[0]] == 2]
    if freq[0] == 2: return "Pair", [c for c in cards if counts[c[0]] == 2]
    hi = max(ranks)
    return "High Card", [next(c for c in cards if c[0] == hi)]

def evaluate(cards, jokers, levels, boss=None):
    htype, scoring = detect_hand(cards)
    bc, bm, uc, um = BASE_HANDS[htype]
    lvl = levels[htype]
    chips, mult = bc + (lvl - 1) * uc, float(bm + (lvl - 1) * um)
    eff = [jokers[i + 1] if j == "J10" and i + 1 < len(jokers) else (None if j == "J10" else j) for i, j in enumerate(jokers)]
    counts = Counter(c[0] for c in cards)
    has_pair = max(counts.values()) >= 2
    first_face_used = False
    for c in scoring:
        debuffed = (boss == "DEBUFF_HEARTS" and c[1] == "H") or (boss == "DEBUFF_FACE" and c[0] in (11, 12, 13))
        if debuffed: continue
        chips += chip_val(c[0])
        is_face = c[0] in (11, 12, 13)
        for j in eff:
            if j == "J03" and c[1] == "H": mult += 3
            elif j == "J04" and c[0] in (14, 9, 7, 5, 3): chips += 31
            elif j == "J05" and is_face and not first_face_used: mult *= 2
        if is_face: first_face_used = True
    stencil_x = max(1, 5 - len(jokers) + sum(1 for j in jokers if j == "J06"))
    for j in eff:
        if j == "J01": mult += 4
        elif j == "J02" and has_pair: mult += 8
        elif j == "J06": mult *= stencil_x
        elif j == "J07" and htype in ("Straight", "Straight Flush"): mult *= 3
        elif j == "J08" and htype in ("Flush", "Straight Flush"): mult *= 2
    return int(chips * mult), htype, chips, round(mult, 2)

class Game:
    def __init__(self, seed="TRIAL01", max_blinds=6):
        self.rng = random.Random(seed)
        self.max_blinds = min(max_blinds, len(BLINDS))
        self.levels = {k: 1 for k in BASE_HANDS}
        self.jokers, self.money, self.blind_idx = [], 4, 0
        self.phase, self.status = "PLAY", "RUNNING"
        self.shop_jokers, self.shop_planet, self.reroll_cost = [], None, 5
        self.diag = {"hands_played": 0, "actual_sum": 0, "best_play_sum": 0, "best_order_sum": 0,
                     "play_loss": 0, "order_loss": 0, "interest_total": 0, "log": []}
        self._start_blind()

    def _start_blind(self):
        self.ante, self.bname, self.target, self.reward, self.boss = BLINDS[self.blind_idx]
        self.deck = [(r, s) for s in SUITS for r in range(2, 15)]
        self.rng.shuffle(self.deck)
        self.hand = [self.deck.pop() for _ in range(8)]
        self.score, self.hands_left, self.discards_left, self.phase = 0, 4, 3, "PLAY"

    def _roll_shop(self):
        pool = [k for k in JOKERS if k not in self.jokers]
        self.shop_jokers = self.rng.sample(pool, k=min(2, len(pool)))
        self.shop_planet = self.rng.choice(list(BASE_HANDS.keys()))

    def state(self):
        nxt_boss = BLINDS[(self.blind_idx // 3) * 3 + 2][4]
        base = {"status": self.status, "phase": self.phase, "ante": self.ante, "blind": f"{self.bname}({self.blind_idx+1}/{self.max_blinds})",
                "boss_this_ante": nxt_boss, "active_boss_debuff": self.boss, "score": f"{self.score}/{self.target}",
                "hands_left": self.hands_left, "discards_left": self.discards_left, "money": self.money,
                "jokers": [{"slot": i, "id": j, "name": JOKERS[j][0], "effect": JOKERS[j][2]} for i, j in enumerate(self.jokers)]}
        if self.phase == "PLAY":
            base["hand"] = [{"idx": i, "card": card_str(c)} for i, c in enumerate(self.hand)]
            base["levels"] = {k: v for k, v in self.levels.items() if v > 1}
        elif self.phase == "SHOP":
            base["shop_jokers"] = [{"idx": i, "id": j, "name": JOKERS[j][0], "cost": JOKERS[j][1], "effect": JOKERS[j][2]} for i, j in enumerate(self.shop_jokers)]
            base["shop_planet"] = {"hand": self.shop_planet, "cost": 3} if self.shop_planet else None
            base["reroll_cost"] = self.reroll_cost
        return json.dumps(base, ensure_ascii=False)

    def play(self, idxs):
        assert self.phase == "PLAY" and 1 <= len(idxs) <= 5 and len(set(idxs)) == len(idxs)
        cards = [self.hand[i] for i in idxs]
        pts, htype, ch, mu = evaluate(cards, self.jokers, self.levels, self.boss)
        best_play = max(evaluate(list(comb), self.jokers, self.levels, self.boss)[0]
                        for k in range(1, min(5, len(self.hand)) + 1) for comb in combinations(self.hand, k))
        best_order = max(evaluate(cards, list(p), self.levels, self.boss)[0] for p in permutations(self.jokers)) if len(self.jokers) > 1 else pts
        self.diag["hands_played"] += 1
        self.diag["actual_sum"] += pts; self.diag["best_play_sum"] += best_play; self.diag["best_order_sum"] += best_order
        self.diag["play_loss"] += max(0, best_play - pts); self.diag["order_loss"] += max(0, best_order - pts)
        self.diag["log"].append(f"A{self.ante}-{self.bname}: {[card_str(c) for c in cards]} -> {htype} ({ch}x{mu}={pts}, play_loss={best_play-pts}, order_loss={best_order-pts})")
        self.score += pts; self.hands_left -= 1
        for i in sorted(idxs, reverse=True): self.hand.pop(i)
        while len(self.hand) < 8 and self.deck: self.hand.append(self.deck.pop())
        if self.score >= self.target:
            interest = min(5, self.money // 5)
            econ_joker = 4 * sum(1 for i, j in enumerate(self.jokers) if j == "J09" or (j == "J10" and i + 1 < len(self.jokers) and self.jokers[i+1] == "J09"))
            self.diag["interest_total"] += interest
            self.money += self.reward + self.hands_left + interest + econ_joker
            if self.blind_idx + 1 >= self.max_blinds:
                self.phase, self.status = "FINISHED", "WON"
            else:
                self.phase, self.reroll_cost = "SHOP", 5; self._roll_shop()
        elif self.hands_left == 0:
            self.phase, self.status = "FINISHED", f"LOST_AT_A{self.ante}_{self.bname}"
        return self.state()

    def discard(self, idxs):
        assert self.phase == "PLAY" and self.discards_left > 0 and 1 <= len(idxs) <= 5
        self.discards_left -= 1
        for i in sorted(idxs, reverse=True): self.hand.pop(i)
        while len(self.hand) < 8 and self.deck: self.hand.append(self.deck.pop())
        return self.state()

    def buy_joker(self, idx):
        assert self.phase == "SHOP" and len(self.jokers) < 5
        j = self.shop_jokers[idx]; cost = JOKERS[j][1]
        assert self.money >= cost
        self.money -= cost; self.jokers.append(self.shop_jokers.pop(idx))
        return self.state()

    def buy_planet(self):
        assert self.phase == "SHOP" and self.shop_planet and self.money >= 3
        self.money -= 3; self.levels[self.shop_planet] += 1; self.shop_planet = None
        return self.state()

    def sell_joker(self, slot):
        assert self.phase == "SHOP"
        j = self.jokers.pop(slot); self.money += max(1, JOKERS[j][1] // 2)
        return self.state()

    def reorder_jokers(self, new_order):
        assert self.phase == "SHOP" and sorted(new_order) == list(range(len(self.jokers)))
        self.jokers = [self.jokers[i] for i in new_order]
        return self.state()

    def reroll(self):
        assert self.phase == "SHOP" and self.money >= self.reroll_cost
        self.money -= self.reroll_cost; self.reroll_cost += 1; self._roll_shop()
        return self.state()

    def next_blind(self):
        assert self.phase == "SHOP"
        self.blind_idx += 1; self._start_blind()
        return self.state()

    def report(self):
        d = self.diag
        return json.dumps({
            "result": self.status, "final_money": self.money, "final_jokers": [JOKERS[j][0] for j in self.jokers],
            "play_efficiency": f"{(d['actual_sum']/max(1,d['best_play_sum']))*100:.1f}%", "play_score_loss": d["play_loss"],
            "order_efficiency": f"{(d['actual_sum']/max(1,d['best_order_sum']))*100:.1f}%", "order_score_loss": d["order_loss"],
            "interest_earned": d["interest_total"], "hands_log": d["log"]
        }, ensure_ascii=False, indent=2)
