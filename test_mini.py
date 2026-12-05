import json
import unittest
from joker_card_mini import Game, BASE_HANDS, evaluate

class MiniSmokeTest(unittest.TestCase):
    def test_seed_and_initial_state(self):
        a = Game(seed="TRIAL01", max_blinds=6)
        b = Game(seed="TRIAL01", max_blinds=6)
        self.assertEqual(a.state(), b.state())
        s = json.loads(a.state())
        self.assertEqual(s["phase"], "PLAY")
        self.assertEqual(s["blind"], "Small(1/6)")
        self.assertEqual(len(s["hand"]), 8)
        self.assertEqual(len(set(a.hand)), 8)
        self.assertEqual(len(a.deck), 44)

    def test_straight_flush_and_joker_order(self):
        levels = dict.fromkeys(BASE_HANDS, 1)
        cards = [(10,"S"),(11,"S"),(12,"S"),(13,"S"),(14,"S")]
        pts, hand, _, _ = evaluate(cards, [], levels)
        self.assertEqual(hand, "Straight Flush")
        self.assertEqual(pts, 1208)
        pair = [(5,"S"),(5,"C")]
        self.assertGreater(evaluate(pair, ["J01","J06"], levels)[0],
                           evaluate(pair, ["J06","J01"], levels)[0])

    def test_fixture_shop_and_finish(self):
        # Controlled fixture: exercises transitions, not an AI playthrough.
        g = Game(seed="SMOKE", max_blinds=2)
        hand = [(10,"S"),(11,"S"),(12,"S"),(13,"S"),(14,"S"),(2,"C"),(3,"C"),(4,"C")]
        g.hand = hand.copy()
        g.deck = [c for c in g.deck if c not in hand]
        state = json.loads(g.play([0,1,2,3,4]))
        self.assertEqual(state["phase"], "SHOP")
        self.assertGreaterEqual(state["money"], 5)
        if state["shop_jokers"] and state["money"] >= state["shop_jokers"][0]["cost"]:
            g.buy_joker(0)
        g.next_blind()
        self.assertEqual(g.blind_idx, 1)
        g.hand = hand.copy()
        g.deck = [c for c in g.deck if c not in hand]
        state = json.loads(g.play([0,1,2,3,4]))
        self.assertEqual(state["status"], "WON")
        report = json.loads(g.report())
        self.assertEqual(report["result"], "WON")
        self.assertEqual(len(report["hands_log"]), 2)

if __name__ == "__main__":
    unittest.main()
