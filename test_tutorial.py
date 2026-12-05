import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import coach
from joker_card_mini import Game

class TutorialTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        for name, value in (("RUNS", root / "runs"), ("TUTORIAL_PATH", root / "private" / "tutorial.json")):
            p = patch.object(coach, name, value)
            p.start()
            self.addCleanup(p.stop)

    def finish(self):
        for answer in "BABABA":
            state = coach.tutorial_state()
            res = coach.tutorial_answer(state["revision"], answer)
            self.assertTrue(res["feedback"]["passed"])
        self.assertTrue(coach.tutorial_state()["complete"])

    def test_gate_wrong_answer_and_resume(self):
        with self.assertRaisesRegex(coach.RunError, "TUTORIAL_REQUIRED"):
            coach.create("a","TRIAL01",6,"baseline","")
        s = coach.tutorial_state()
        self.assertEqual(s["completed"],0)
        wrong = coach.tutorial_answer(0,"A")
        self.assertFalse(wrong["feedback"]["passed"])
        self.assertEqual(wrong["completed"],0)
        self.assertEqual(coach.tutorial_state()["revision"],1)
        with self.assertRaisesRegex(coach.RunError,"STALE_TUTORIAL_REVISION"):
            coach.tutorial_answer(0,"B")
        self.finish()
        self.assertTrue(coach.create("a","TRIAL01",6,"baseline","")["state"])
        with self.assertRaisesRegex(coach.RunError,"TUTORIAL_COMPLETE"):
            coach.tutorial_answer(7,"B")
        self.assertEqual(coach.records()["scenarios"],[])

    def test_fixed_engine_evidence(self):
        expected = [
            ("B", lambda e: e["B"]["score"] > e["A"]["score"]),
            ("A", lambda e: e["A"]["score"] > e["B"]["score"]),
            ("B", lambda e: e["A"]["status"] == e["B"]["status"] == "WON" and e["B"]["cash_after_win"]-e["A"]["cash_after_win"]==3),
            ("A", lambda e: e["A"]["score"] > e["B"]["score"]),
            ("B", lambda e: e["rejection"]=="INVALID_INDICES" and e["board_unchanged"] and e["repair_error"] is None and e["repair_score"]==56),
            ("A", lambda e: e["delta"]==e["revised"]["score"]-e["baseline"]["score"]>0),
        ]
        for i,(answer,verify) in enumerate(expected):
            r=coach.tutorial_answer(i,answer)
            self.assertTrue(r["feedback"]["passed"])
            self.assertTrue(verify(r["feedback"]["evidence"]))
        self.assertTrue(coach.tutorial_state()["complete"])

    def test_tutorial_tamper(self):
        coach.tutorial_answer(0,"B")
        doc=json.loads(coach.TUTORIAL_PATH.read_text(encoding="utf-8"))
        doc["events"][0]["result"]["passed"]=False
        coach.TUTORIAL_PATH.write_text(json.dumps(doc),encoding="utf-8")
        with self.assertRaisesRegex(coach.RunError,"TUTORIAL_REPLAY_MISMATCH"):
            coach.tutorial_state()

    def test_tuple_json_normalization(self):
        self.finish()
        coach.create("a","TRIAL01",6,"baseline","")
        r=coach.act("a",0,{"op":"play","indices":(0,)})
        self.assertTrue(r["accepted"])
        self.assertEqual(coach.current(*coach.load("a"))["state"],r["state"])

    def test_next_boss_short_and_finished(self):
        for n in (1,2):
            self.assertIsNone(coach.visible(Game(max_blinds=n))["next_boss"])
        for n in (4,5):
            g=Game(max_blinds=n)
            g.blind_idx=3
            g._start_blind()
            self.assertIsNone(coach.visible(g)["next_boss"])
        g=Game()
        g.phase="FINISHED"
        self.assertIsNone(coach.visible(g)["next_boss"])

    def test_utf8_and_bom(self):
        self.finish()
        raw=Path(self.tmp.name)/"book.md"
        raw.write_text("私人戰術",encoding="utf-8-sig")
        out=io.StringIO()
        with patch("sys.argv",["coach.py","start","a","--playbook-file",str(raw)]),patch("sys.stdout",out):
            self.assertEqual(coach.main(),0)
        self.assertEqual(coach.load("a")[0]["playbook"],"私人戰術")
        out=io.StringIO()
        with patch("sys.stdout",out):
            coach.emit({"text":"私人戰術"})
        self.assertIn("私人戰術",out.getvalue())

    def test_cli_utf8_redirected_stream(self):
        buf=io.BytesIO()
        out=io.TextIOWrapper(buf,encoding="cp950")
        try:
            with patch("sys.argv",["coach.py","tutorial"]),patch("sys.stdout",out):
                self.assertEqual(coach.main(),0)
            out.flush()
            self.assertEqual(json.loads(buf.getvalue().decode("utf-8"))["lesson"]["title"],"認識分數")
        finally:
            out.detach()

    def test_records_and_compare(self):
        self.finish()
        for name in ("a","b"):
            coach.create(name,"TRIAL01",1,"baseline","")
        for i in range(4):
            r=coach.act("a",i,{"op":"play","indices":[0]})
            if r["state"]["phase"]=="FINISHED":
                break
        rec=coach.records()["scenarios"]
        self.assertEqual(len(rec),1)
        self.assertEqual(rec[0]["personal_best"]["run_id"],"a")
        self.assertEqual(len(rec[0]["completed_runs"]),1)
        c=coach.compare("a","b")
        self.assertEqual(c["first"]["seed"],"TRIAL01")
        self.assertEqual(c["first"]["max_blinds"],1)
        self.assertEqual(c["first"]["result"],coach.report("a")["result"])
        self.assertIsNone(c["delta"])

if __name__=="__main__":
    unittest.main()
