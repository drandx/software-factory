"""End-to-end tests for the deterministic factory CLI (no agents involved).
Run: python3 -m unittest discover -s tests
"""
import json, subprocess, tempfile, unittest
from pathlib import Path

CLI = str(Path(__file__).resolve().parent.parent / 'bin' / 'factory')


def run(args, cwd, ok=True):
    r = subprocess.run(['python3', CLI, *args], cwd=cwd, capture_output=True, text=True)
    if ok and r.returncode != 0:
        raise AssertionError(f'{args} -> {r.returncode}\n{r.stdout}\n{r.stderr}')
    return r


def git(args, cwd):
    subprocess.run(['git', *args], cwd=cwd, check=True, capture_output=True)


class FactoryCLI(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        git(['init', '-q', '-b', 'main'], self.repo)
        git(['config', 'user.email', 't@example.com'], self.repo)
        git(['config', 'user.name', 'T'], self.repo)
        (self.repo / 'app.py').write_text('X = 1\n')
        (self.repo / 'test_app.py').write_text('import app\nassert app.X == 1\n')
        git(['add', '-A'], self.repo)
        git(['commit', '-qm', 'init'], self.repo)
        run(['init', '--test-cmd', 'python3 test_app.py', '--escalate', 'secrets/*'], self.repo)

    def tearDown(self):
        self.tmp.cleanup()

    def new_job(self, title='Add a greeting'):
        return json.loads(run(['new', title], self.repo).stdout)

    def commit_in(self, job, rel, text):
        wt = Path(job['worktree'])
        (wt / rel).parent.mkdir(parents=True, exist_ok=True)
        (wt / rel).write_text(text)
        git(['add', '-A'], wt)
        git(['commit', '-qm', 'change'], wt)

    def status(self, jid):
        return json.loads((self.repo / 'factory' / 'jobs' / jid / 'status.json').read_text())

    def pass_reviews(self, jid):
        for r in ('security', 'code', 'tests'):
            run(['verdict', jid, r, 'pass'], self.repo)

    def test_factory_dir_is_git_excluded_and_tree_stays_clean(self):
        self.new_job()
        out = subprocess.run(['git', 'status', '--porcelain'], cwd=self.repo, capture_output=True, text=True).stdout
        self.assertEqual(out.strip(), '')

    def test_happy_path_auto_merges(self):
        j = self.new_job()
        self.commit_in(j, 'greet.py', 'def hi():\n    return "hi"\n')
        run(['test', j['id']], self.repo)
        self.pass_reviews(j['id'])
        r = json.loads(run(['decide', j['id'], 'approve', '--reason', 'ok'], self.repo).stdout)
        self.assertEqual(r['decision'], 'approve')
        self.assertEqual(self.status(j['id'])['phase'], 'merged')
        self.assertTrue((self.repo / 'greet.py').exists())
        self.assertFalse(Path(j['worktree']).exists())

    def test_escalation_path_forces_human(self):
        j = self.new_job('Touch secrets')
        self.commit_in(j, 'secrets/key.txt', 'nope\n')
        run(['test', j['id']], self.repo)
        self.pass_reviews(j['id'])
        r = json.loads(run(['decide', j['id'], 'approve', '--reason', 'looks fine'], self.repo).stdout)
        self.assertEqual(r['decision'], 'escalate')
        self.assertEqual(self.status(j['id'])['phase'], 'needs-human')
        run(['approve', j['id']], self.repo)
        self.assertEqual(self.status(j['id'])['phase'], 'merged')

    def test_failing_tests_or_reviews_block_auto_merge(self):
        j = self.new_job('Break it')
        self.commit_in(j, 'app.py', 'X = 2\n')
        r = run(['test', j['id']], self.repo, ok=False)
        self.assertEqual(r.returncode, 3)
        run(['verdict', j['id'], 'code', 'changes'], self.repo)
        d = json.loads(run(['decide', j['id'], 'approve', '--reason', 'x'], self.repo).stdout)
        self.assertEqual(d['decision'], 'escalate')
        self.assertTrue(any('test' in f for f in d['forced_by_policy']))

    def test_rework_limit(self):
        j = self.new_job()
        run(['phase', j['id'], 'rework'], self.repo)
        run(['phase', j['id'], 'rework'], self.repo)
        r = run(['phase', j['id'], 'rework'], self.repo, ok=False)
        self.assertEqual(r.returncode, 2)

    def test_dirty_main_blocks_new_job(self):
        (self.repo / 'app.py').write_text('X = 3\n')
        r = run(['new', 'anything'], self.repo, ok=False)
        self.assertIn('precondition failed', r.stdout)

    def test_backlog_next_marks_items(self):
        bl = self.repo / 'factory' / 'backlog.md'
        bl.write_text(bl.read_text() + '- [ ] First thing\n- [ ] Second thing\n')
        j = json.loads(run(['next'], self.repo).stdout)
        self.assertEqual(j['title'], 'First thing')
        self.commit_in(j, 'one.py', 'A = 1\n')
        run(['test', j['id']], self.repo)
        self.pass_reviews(j['id'])
        run(['decide', j['id'], 'approve', '--reason', 'ok'], self.repo)
        self.assertIn('- [x] First thing', bl.read_text())
        self.assertIn('- [ ] Second thing', bl.read_text())

    def test_commit_and_diff_helpers(self):
        j = self.new_job()
        (Path(j['worktree']) / 'new.py').write_text('Y = 2\n')
        (Path(j['worktree']) / '__pycache__').mkdir()
        (Path(j['worktree']) / '__pycache__' / 'x.pyc').write_text('junk')
        r = json.loads(run(['commit', j['id'], '-m', 'add new'], self.repo).stdout)
        self.assertTrue(r['committed'])
        d = run(['diff', j['id']], self.repo).stdout
        self.assertIn('new.py', d)
        self.assertNotIn('x.pyc', d.split('# uncommitted')[0])
        again = json.loads(run(['commit', j['id'], '-m', 'noop'], self.repo).stdout)
        self.assertFalse(again['committed'])

    def test_cli_works_from_inside_a_worktree(self):
        j = self.new_job()
        r = json.loads(run(['phase', j['id'], 'spec'], j['worktree']).stdout)
        self.assertEqual(r['phase'], 'spec')


if __name__ == '__main__':
    unittest.main()
