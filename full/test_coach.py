import json
import pathlib
import tempfile
import unittest
import coach

class PolicyTests(unittest.TestCase):
    def test_patch_preserves_base(self):
        p=coach.policy_merge(coach.DEFAULT,{"reserve":25,"weights":{"j_square":30}})
        self.assertEqual(p["reserve"],25)
        self.assertEqual(p["weights"]["j_square"],30)
        self.assertEqual(p["weights"]["j_joker"],15)
        self.assertEqual(coach.DEFAULT["reserve"],10)
    def test_invalid_patch(self):
        for patch in ({"unknown":1},{"rerolls":6},{"reserve":True},{"weights":{"a":100}},{"discard_ratio":float("nan")}):
            with self.assertRaises(ValueError): coach.policy_merge(coach.DEFAULT,patch)
    def test_feedback_batch(self):
        parent={"actions":[{"i":1},{"i":2}]}
        n={"general":"test","decisions":[{"i":1,"note":"a"},{"i":2,"note":"b"}]}
        self.assertEqual(coach.validate_feedback(n,parent),n)
        for bad in ({"decisions":[{"i":3,"note":"a"}]}, {"decisions":[{"i":1,"note":"a"},{"i":1,"note":"b"}]}):
            with self.assertRaises(ValueError): coach.validate_feedback(bad,parent)
    def test_run_id(self):
        for x in ("../bad","a/b",""):
            with self.assertRaises(ValueError): coach.run_path("private",x)
    def test_wrong_wheel(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=pathlib.Path(tmp)
            p=root/"bad.whl";p.write_bytes(b"bad")
            with self.assertRaises((ValueError,RuntimeError)): coach.install_local(p,root)

    def test_review_groups_every_action_once(self):
        def view(ante,rnd):
            return {"phase":"blind_select","game":{"ante":ante,"round":rnd,"dollars":4}}
        def row(i,action,before,after):
            return {"i":i,"action":[action],"before":before,"after":after,"reason":"test","top_options":[]}
        result={"run_id":"test","complete":True,"replay_verified":True,"won":False,"total_score":0,"policy":coach.DEFAULT,"actions":[
            row(1,"SelectBlind",view(1,0),view(1,1)),
            row(2,"CashOut",view(1,1),view(1,1)),
            row(3,"SelectBlind",view(1,1),view(1,2)),
            row(4,"SelectBlind",view(1,2),view(2,3)),
        ]}
        groups=coach.review(result)["groups"]
        self.assertEqual(list(groups),["Ante 1 / Round 1","Ante 1 / Round 2","Ante 2 / Round 3"])
        self.assertEqual([r["i"] for rows in groups.values() for r in rows],[1,2,3,4])

if __name__=="__main__":
    unittest.main()
