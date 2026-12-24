"""The doctor's batched git reads (2026-12-24) must give the per-path answers and fail closed. Temporary repos only."""
import subprocess, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import walter_doctor as doctor

BOX = "AGENTS/BROCK/inbox/WALTER/"


class SyncSnapshot(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "work"
        origin = Path(tmp.name) / "origin.git"
        subprocess.run(["git", "init", "-q", "--bare", str(origin)], check=True)
        subprocess.run(["git", "init", "-q", "-b", "master", str(self.repo)], check=True)
        for k, v in (("user.name", "t"), ("user.email", "t@example.invalid")):
            self.git("config", k, v)
        (self.repo / BOX).mkdir(parents=True)
        for name in ("clean", "edited", "ahead"):
            (self.repo / BOX / f"{name}.md").write_text("one\n")
        self.git("add", "."); self.git("commit", "-qm", "base")
        self.git("remote", "add", "origin", str(origin)); self.git("push", "-q", "origin", "master")
        (self.repo / BOX / "ahead.md").write_text("two\n")
        (self.repo / BOX / "new-ahead.md").write_text("x\n")
        self.git("add", "."); self.git("commit", "-qm", "local")
        (self.repo / BOX / "edited.md").write_text("two\n")
        (self.repo / BOX / "untracked with space.md").write_text("x\n")
        p = patch.object(doctor, "REPO", self.repo)
        p.start(); self.addCleanup(p.stop)

    def git(self, *a):
        return subprocess.run(["git", "-C", str(self.repo), *a], check=True, capture_output=True, text=True).stdout

    EXPECT = {"clean.md": "on_origin", "edited.md": "uncommitted", "ahead.md": "ahead",
              "new-ahead.md": "ahead", "untracked with space.md": "uncommitted"}

    def states(self, snapshot, origin="origin/master"):
        with patch.object(doctor, "_SYNC_SNAPSHOT", snapshot):
            return {n: doctor._sync_state(BOX + n, origin) for n in self.EXPECT}

    def test_batched_equals_per_path_and_expected(self):
        snap = doctor._sync_snapshot()
        self.assertIsNotNone(snap)
        self.assertEqual(self.states(None), self.EXPECT)
        self.assertEqual(self.states(snap), self.EXPECT)

    def test_only_the_clean_path_skips_the_exact_query(self):
        snap = doctor._sync_snapshot()
        with patch.object(doctor.subprocess, "run",
                          side_effect=lambda a, **k: subprocess.CompletedProcess(a, 128, "", "boom")):
            got = self.states(snap)
        self.assertEqual({n for n, v in got.items() if v == "on_origin"}, {"clean.md"})
        self.assertEqual({v for n, v in got.items() if n != "clean.md"}, {"unknown"})

    def test_missing_origin_or_failed_git_never_reads_on_origin(self):
        self.assertEqual(self.states(doctor._sync_snapshot(), origin=None)["clean.md"], "no_origin")
        real = subprocess.run
        for broken in ("status", "log"):
            def fake(args, *a, **k):
                if broken in args:
                    return subprocess.CompletedProcess(args, 128, "", "boom")
                return real(args, *a, **k)
            with patch.object(doctor.subprocess, "run", side_effect=fake):
                self.assertIsNone(doctor._sync_snapshot(), broken)


if __name__ == "__main__":
    unittest.main()
