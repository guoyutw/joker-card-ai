import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import coach
from joker_card_mini import Game

class CoachTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.patch = patch.object(coach, "RUNS", Path(self.tmp.name))
        self.patch.start()
        self.addCleanup(self.patch.stop)
        gate=patch.object(coach,"tutorial_state",return_value={"complete":True})
        gate.start()
        self.addCleanup(gate.stop)

    def start(self, name="trial", **kw):
        return coach.create(name, kw.get("seed","TRIAL01"), kw.get("blinds",6),
                            kw.get("version","baseline"), kw.get("playbook",""))

    def test_resume_and_reject_without_mutation(self):
        s = self.start()
        a = coach.act("trial",0,{"op":"discard","indices":[0,0]})
        self.assertFalse(a["accepted"])
        self.assertEqual(a["state"],s["state"])
        a = coach.act("trial",1,{"op":"play","indices":[-1]})
        self.assertEqual(a["error"],"INVALID_INDICES")
        a = coach.act("trial",2,{"op":"discard","indices":[0]})
        self.assertTrue(a["accepted"])
        self.assertEqual(a["revision"],3)
        stale=coach.act("trial",2,{"op":"discard","indices":[0]})
        self.assertEqual(stale["error"],"STALE_REVISION")
        self.assertEqual(stale["state"],a["state"])
        doc,g=coach.load("trial")
        self.assertEqual(coach.visible(g),a["state"])
        self.assertEqual(len(doc["events"]),4)
        self.assertEqual(coach.report("trial")["rejected_actions"],3)

    def test_invalid_fields_and_types(self):
        s=self.start()
        for i,action in enumerate([{"op":"play","indices":[True]},
                {"op":"play","indices":[8]},{"op":"next_blind"},
                {"op":"play","indices":[0],"extra":1},{"op":"unknown"},None]):
            a=coach.act("trial",i,action)
            self.assertFalse(a["accepted"])
            self.assertEqual(a["state"],s["state"])

    def test_game_parity_and_complete_report(self):
        self.start(blinds=1)
        g=Game(seed="TRIAL01",max_blinds=1)
        # Fixed low-score actions exercise actual engine termination, not an AI result.
        for i in range(4):
            expected=json.loads(g.play([0]))
            actual=coach.act("trial",i,{"op":"play","indices":[0]})
            self.assertTrue(actual["accepted"])
            self.assertEqual(actual["state"]["score"],expected["score"])
            self.assertEqual(actual["state"]["status"],expected["status"])
            if g.status!="RUNNING":
                break
        r=coach.report("trial")
        self.assertTrue(r["complete"])
        self.assertEqual(r["total_score"],g.diag["actual_sum"])
        self.assertEqual(r["cleared_blinds"],int(g.status=="WON"))
        with self.assertRaisesRegex(coach.RunError,"RUN_FINISHED"):
            coach.act("trial",r["revision"],{"op":"play","indices":[0]})
        self.assertEqual(coach.report("trial"),r)

    def test_playbook_and_comparison(self):
        self.start("a",playbook="rule A")
        self.start("b",playbook="rule B",version="v1")
        self.start("c",seed="OTHER")
        a,b=coach.load("a")[0],coach.load("b")[0]
        self.assertNotEqual(a["playbook_sha256"],b["playbook_sha256"])
        self.assertEqual(a["playbook"],"rule A")
        self.assertTrue(coach.compare("a","b")["same_scenario"])
        self.assertIsNone(coach.compare("a","b")["delta"])
        self.assertFalse(coach.compare("a","c")["same_scenario"])

    def test_no_overwrite_and_tamper(self):
        self.start()
        with self.assertRaisesRegex(coach.RunError,"RUN_EXISTS"):
            self.start()
        with self.assertRaisesRegex(coach.RunError,"INVALID_RUN_ID"):
            self.start("../outside")
        coach.act("trial",0,{"op":"discard","indices":[0]})
        p=coach.path_for("trial")
        d=json.loads(p.read_text(encoding="utf-8"))
        d["events"][0]["after"]["money"]+=1
        p.write_text(json.dumps(d),encoding="utf-8")
        with self.assertRaisesRegex(coach.RunError,"REPLAY_AFTER_MISMATCH"):
            coach.load("trial")

    def test_lock(self):
        self.start()
        p=coach.path_for("trial")
        with coach.writer(p):
            with self.assertRaisesRegex(coach.RunError,"RUN_LOCKED"):
                coach.act("trial",0,{"op":"discard","indices":[0]})
        self.assertEqual(coach.load("trial")[0]["events"],[])

if __name__=="__main__":
    unittest.main()
