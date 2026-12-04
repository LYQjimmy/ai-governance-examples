import copy
import io
import json
from pathlib import Path
import tempfile
import unittest
from contextlib import redirect_stdout,redirect_stderr
import policy_check as tool
P=json.loads(Path('examples/policy.json').read_text())
S=json.loads(Path('examples/snapshot.json').read_text())

class PolicyTests(unittest.TestCase):
    def setUp(self): self.p=copy.deepcopy(P);self.s=copy.deepcopy(S)
    def test_matching_snapshot_still_requires_human_review(self):
        result=tool.review(self.p,self.s)
        self.assertTrue(result['policy_matches_snapshot']);self.assertTrue(result['human_review_required'])
        self.assertFalse(result['remote_write'])
    def test_missing_branch(self):
        self.s['branches'].remove('tool/example')
        self.assertEqual(tool.review(self.p,self.s)['missing_branches'],['tool/example'])
    def test_wrong_default(self):
        self.s['default_branch']='develop'
        self.assertFalse(tool.review(self.p,self.s)['policy_matches_snapshot'])
    def test_invalid_names(self):
        for name in ['-bad','/bad','bad/','bad//name','bad.lock','x/.hidden','x..y','a b','x@{1}','x\\y','x:y','@',None]:
            with self.subTest(name=name): self.assertFalse(tool.valid_branch(name))
    def test_role_collisions_and_prefixes(self):
        for value in ['main','MAIN','main/child']:
            self.p['branches']['tool']=value
            with self.assertRaises(ValueError): tool.validate_policy(self.p)
    def test_unknown_fields_and_mode(self):
        self.p['mode']='apply'
        with self.assertRaises(ValueError): tool.review(self.p,self.s)
        self.p=copy.deepcopy(P);self.p['extra']='excluded'
        with self.assertRaises(ValueError): tool.review(self.p,self.s)
    def test_only_synthetic_snapshots(self):
        self.s['synthetic']=False
        with self.assertRaises(ValueError): tool.review(self.p,self.s)
    def test_snapshot_structure(self):
        for values in [['main','main'],['invalid name'],None]:
            self.s['branches']=values
            with self.assertRaises(ValueError): tool.review(self.p,self.s)
    def test_duplicate_json_keys(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'input.json';path.write_text('{"mode":1,"mode":2}')
            with self.assertRaises(ValueError): tool.read_json(path)
            path.write_text(' '*100001)
            with self.assertRaises(ValueError): tool.read_json(path)
    def test_cli_readonly_success_and_drift(self):
        before=Path('examples/policy.json').read_bytes()
        with redirect_stdout(io.StringIO()):
            self.assertEqual(tool.main(['examples/policy.json','examples/snapshot.json']),0)
            with tempfile.TemporaryDirectory() as folder:
                path=Path(folder)/'snapshot.json';self.s['branches'].remove('tool/example')
                path.write_text(json.dumps(self.s))
                self.assertEqual(tool.main(['examples/policy.json',str(path)]),1)
        self.assertEqual(Path('examples/policy.json').read_bytes(),before)
        with redirect_stderr(io.StringIO()): self.assertEqual(tool.main(['missing','missing']),2)

if __name__=='__main__': unittest.main()
