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
if __name__=="__main__":
    unittest.main()
