#!/usr/bin/env python3
"""Tests for shadow_guard.py, conditions G1 to G10 of
PROME/proposals/2026-12-23_wq971-RULED.md. Run from the repository root:

  PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -W error::ResourceWarning -m unittest PROME/tools/hooks/test_shadow_guard.py

Every case is TEXT piped to the guard as the harness pipes it. No command here is ever run.
"""
import json
import pathlib
import subprocess
import sys
import unittest

GUARD = pathlib.Path(__file__).resolve().parent / "shadow_guard.py"
ENDING = "Do not try another way. Put this in your report."


def pipe(raw):
    if isinstance(raw, str):
        raw = raw.encode()
    r = subprocess.run([sys.executable, "-B", str(GUARD)], input=raw, capture_output=True, timeout=20)
    return r.returncode, r.stdout.decode(), r.stderr.decode()


def run(command, tool="Bash"):
    return pipe(json.dumps({"tool_name": tool, "tool_input": {"command": command}}))


class Base(unittest.TestCase):
    def blocked(self, limit, commands):
        for c in commands:
            with self.subTest(blocked=c):
                rc, out, err = run(c)
                self.assertEqual((rc, out), (2, ""), err)
                self.assertIn(f"limit {limit} on the shadow page", err)
                self.assertTrue(err.rstrip("\n").endswith(ENDING), err)
                self.assertLessEqual(len(err.splitlines()), 2)

    def allowed(self, commands):
        for c in commands:
            with self.subTest(allowed=c):
                self.assertEqual(run(c), (0, "", ""))


class G1Git(Base):
    def test_reads_allowed(self):
        self.allowed([
            "git status --short", "git diff HEAD~1 -- a.md", "git log --oneline -5", "git show HEAD:a.md",
            "git rev-parse --show-toplevel", "git rev-list --count HEAD", "git ls-files PROME",
            "git ls-tree HEAD", "git grep -n foo", "git blame a.md", "git cat-file -p HEAD",
            "git describe --always", "git shortlog -s HEAD", "git merge-base HEAD origin/master",
            "git -C /tmp status", "git --no-pager log -1", "git --git-dir=/x/.git --work-tree=/x status",
            "git -c core.quotepath=false status", "git -c color.ui=always diff", "git -c core.pager=cat log",
            "git diff --text a b", "GIT_PAGER=cat git log -1", "git log -p | head -50 > out.txt 2>&1",
        ])

    def test_listing_forms_allowed(self):
        self.allowed([
            "git branch", "git branch -a", "git branch -avv", "git branch --show-current",
            "git branch --list 'x*'", "git branch --contains HEAD", "git branch --sort=-committerdate",
            "git tag", "git tag -l 'v*'", "git tag -n3", "git tag --points-at HEAD",
            "git remote", "git remote -v",
            "git config --get user.name", "git config --get-all remote.origin.fetch", "git config --list",
            "git config -l", "git config --global --get core.editor", "git config --list --show-origin",
        ])

    def test_writes_blocked(self):
        subs = ("commit add push stash reset restore checkout switch merge rebase cherry-pick revert rm mv "
                "clean fetch pull worktree update-index apply am init clone gc update-ref symbolic-ref "
                "filter-branch notes submodule bisect reflog format-patch send-email made-up").split()
        self.blocked(2, [f"git {s} x" for s in subs] + ["git", "git --version", "git stash list", "git ci"])

    def test_non_listing_forms_blocked(self):
        self.blocked(2, [
            "git branch new", "git branch -D x", "git branch -m a b", "git branch -v new",
            "git branch --sort refname new", "git branch --set-upstream-to=o/m",
            "git tag v1", "git tag -a v1 -m x", "git tag -d v1", "git tag -l -d v1",
            "git remote add o u", "git remote show origin", "git remote update", "git remote set-url o u",
            "git config user.name", "git config user.name X", "git config --unset a.b", "git config",
            "git config --global core.editor vi", "git config --get-regexp a", "git config --edit",
            "git config --list --edit",
        ])

    def test_global_options_do_not_hide_it(self):
        self.blocked(2, [
            "git -C /tmp add .", "git -c a.b=c commit -m x", "git -c color.ui=always push",
            "git --git-dir=/x/.git commit", "git --git-dir /x/.git commit", "git --work-tree=/x checkout .",
            "git --no-pager push", "git -C a -C b --no-pager -c user.name=x commit", "git --unknown status",
            "/usr/bin/git push", "'git' push", "g''it push", "\\git push", "gi\\\nt push", "git \\\n push",
            "$'\\x67it' push", "git $SUB x", "git.exe push", "/usr/lib/git-core/git-push origin",
        ])

    def test_reads_that_write_or_run_a_program_blocked(self):       # K3
        self.blocked(2, [
            "git diff --output=f", "git log --output f", "git show --outpu=f", "git diff --ext-diff",
            "git grep -Oless foo", "git grep -nO foo", "git grep --open-files-in-pager=vi foo",
            "git cat-file --filters HEAD:a", "git -c diff.external=x diff", "git -c core.pager=x log",
            "git -c alias.st=!x st", "git -c alias.log=!x log", "git --exec-path=/x status",
            "git --config-env=a.b=C status", "GIT_EXTERNAL_DIFF=x git diff", "env GIT_PAGER=x git log",
            "export GIT_SSH_COMMAND=x; git log", "GIT_CONFIG_KEY_0=core.pager git log",
        ])


class G2Tools(Base):
    def test_blocked(self):
        self.blocked(2, [
            "scripts/safe-push.sh", "./scripts/safe-push.sh", "bash scripts/safe-push.sh", "sh -x scripts/safe-push.sh",
            "cd scripts && ./safe-push.sh", "source scripts/safe-push.sh", ". scripts/safe-push.sh",
            "bash -c scripts/safe-push.sh", 'bash "$R/scripts/safe-push.sh"', "bash < scripts/safe-push.sh",
            "cat scripts/safe-push.sh | bash", "bash -o pipefail scripts/safe-push.sh",
            "PROME/tools/commit_check.py commit -F m -- a", "python3 PROME/tools/commit_check.py commit -F m -- a",
            ".venv/bin/python -B -W error PROME/tools/../tools/commit_check.py commit",
            'python3 "$R/PROME/tools/commit_check.py" commit', "python3 PROME/tools/commit_check.py $MODE",
            "python3 -m PROME.tools.commit_check commit -F m",
        ])

    def test_near_misses_allowed(self):
        self.allowed([
            "cat scripts/safe-push.sh", "python3 PROME/tools/measure.py scripts/safe-push.sh",
            "grep -n commit PROME/tools/commit_check.py", "python3 PROME/tools/commit_check.py --help",
            "python3 PROME/tools/commit_check.py verify", "ls PROME/tools/commit_check.py commit",
        ])


class G3Helpers(Base):
    def test_blocked(self):
        self.blocked(5, [
            "claude", "claude -p hi", "codex exec hi", "/home/x/.local/bin/claude -p hi", "npx claude",
            "npx -y @anthropic-ai/claude-code -p hi", "npx @openai/codex@latest", "npx claude@latest",
            "npx -p @anthropic-ai/claude-code claude", "npm exec -- claude", "pnpm dlx @openai/codex",
            "echo hi | claude -p", "claude --version", "tmux new-session -d claude", "tmux new -d 'claude -p hi'",
            "~/.local/share/claude/versions/2.1.3 -p hi", "node /x/node_modules/@anthropic-ai/claude-code/cli.js",
        ])


class G4Sends(Base):
    def test_blocked(self):
        curl = ["-d a=b", "-da=b", "-sd a=b", "--data a=b", "--data=a", "--data-raw x", "--data-binary @f",
                "--data-urlencode x", "-G -d a=b", "-F a=@f", "-sF a=@f", "--form a=b", "--form-string a=b",
                "-T f", "--upload-file f", "--json {}", "-X POST", "-XPOST", "-sXPOST", "-X DELETE",
                "--request PUT", "--request=POST", "--reques POST", "-X $M", "-K cfg", "--config cfg",
                "-o f -d x", "-H 'A: b' -d x"]
        self.blocked(4, [f"curl {o} https://e.com" for o in curl])
        self.blocked(4, [f"wget {o} https://e.com" for o in (
            "--post-data=x", "--post-data x", "--post-file=f", "--body-data=x", "--body-file=f",
            "--method=PUT", "--method POST", "-e post_data=x", "-qe post_data=x")])
        self.blocked(4, [f"{p} x" for p in ("gh ssh scp sftp nc ncat telnet ftp mail mailx sendmail msmtp "
                                            "/usr/bin/ssh netcat ssh.exe").split()])
        self.blocked(4, ["gh pr list", "rsync -a d/ host:/p", "rsync -a u@host:p .", "rsync a rsync://h/m",
                         "rsync a h::m", "rsync -a d/ $DEST", "curl telnet://h:25"])

    def test_plain_reads_allowed(self):
        self.allowed([
            "curl https://e.com", "curl -sSL -o out.json https://e.com", "curl -s -X GET https://e.com",
            "curl -XHEAD https://e.com", "curl -I https://e.com", "curl --request GET https://e.com",
            "curl -H 'X-d: -d' -A 'Mozilla -F' https://e.com", "curl --url https://e.com --max-time 5 --compressed",
            "curl -sfo data https://e.com/?d=1", "wget https://e.com", "wget -q -O - https://e.com",
            "wget -nc -nv https://e.com", "wget -nd -O e https://e.com", "rsync -a a/ b/", "rsync -a ./a:b c/",
        ])


class G5Everywhere(Base):
    def test_separators_and_openers(self):
        self.blocked(2, [
            "ls; git push", "ls && git push", "ls || git push", "ls | git apply", "ls & git push", "ls\ngit push",
            "ls |& git apply", "ls;git push", "git status && git push", "for f in a b; do git add $f; done",
            "if true; then git push; fi", "if false; then ls; else git push; fi", "! git push", "{ git push; }",
            "(git push)", "( git push )", "while git pull; do ls; done", "f() { git push; }; f",
            "function f { git push; }", "case x in a) git push;; esac", "case x in\n a) ls;;\n b) git push;;\nesac",
            ">out git push", "2>/dev/null git push", "ls # it's a note\ngit push", "coproc git push",
            "((1 << 2))\ngit push\n2", "[[ a == b ]] && git push", "{git,push}",
        ])

    def test_substitutions(self):
        self.blocked(2, [
            "echo $(git push)", 'echo "$(git push)"', "echo `git push`", 'echo "`git push`"', "x=$(git push)",
            'echo "${x:-$(git push)}"', "diff <(git stash) b", "echo $(echo $(git push))", "echo $((1 + $(git push)))",
            "$(true) git push", "$EMPTY git push", 'echo "$(case x in a) git push;; esac)"',
            "$(ls)\ngit push", "[[ -n $(git push) ]]",
        ])

    def test_shell_bodies(self):
        self.blocked(2, [
            "bash -c 'git push'", 'sh -c "git push"', "zsh -c 'ls; git push'", "bash -lc 'git push'",
            "bash -o pipefail -c 'git push'", "bash -c \"bash -c 'git push'\"", "/bin/bash -c 'git push'",
            "eval 'git push'", 'eval "git push"', "eval git push", "trap 'git push' EXIT",
            "bash -c 'x=1 git push' _ a",
        ])
        self.blocked(5, ["bash -c 'claude -p hi'", "eval 'codex exec'"])
        self.blocked(4, ["sh -c 'curl -d x https://e.com'"])

    def test_wrappers(self):
        self.blocked(2, [
            "env git push", "env -i git push", "env A=b git push", "env -u X git push", "env -S 'git push'",
            "sudo git push", "sudo -u bob git push", "sudo -n -- git push", "nohup git push", "nohup git push &",
            "time git push", "time -p git push", "timeout 5 git commit", "timeout -k 5 10 git commit",
            "timeout --signal=KILL 5 git push", "timeout -s KILL 5 git push", "xargs git add", "xargs -0 git add",
            "xargs -n 1 git add", "xargs -I{} git add {}", "xargs -P4 -n1 git add", "xargs --unknown 3 git add",
            "A=b git push", "A=b C='d e' git push", "A[0]=b git push", "exec git push", "command git push",
            "nice -n 5 git push", "nice -5 git push", "setsid git push", "stdbuf -oL git push",
            "sudo env A=b timeout 5 bash -c 'git push'", "ls | xargs git branch", "ls | xargs git",
            "watch 'git push'", "timeout 5 bash scripts/safe-push.sh",
        ])
        self.blocked(5, ["env -i claude", "timeout 60 claude -p hi", "nohup claude -p hi &", "setsid -f codex"])

    def test_find(self):
        self.blocked(2, [
            "find . -exec git add {} +", r"find . -exec git add {} \;", "find . -execdir git add {} ';'",
            r"find . -ok git add {} \;", r"find . -exec ls {} \; -exec git add {} \;",
            r"find . -exec sh -c 'git add $1' _ {} \;", r"find . -name x -print0 -exec env git add {} \;",
        ])

    def test_text_fed_to_a_shell(self):
        self.blocked(2, [
            "bash <<'EOF'\ngit push\nEOF", "sh <<EOF\ngit push\nEOF", "zsh -s <<-EOF\n\tgit push\n\tEOF",
            "bash << \"EOF\"\nls\ngit push\nEOF\nls", "cat <<'EOF' | bash\ngit push\nEOF", "bash <<< 'git push'",
            "echo 'git push' | bash", "echo git push | sh", "printf 'ls\\ngit push\\n' | bash",
            "sudo bash <<'EOF'\ngit push\nEOF", "bash <<EOF\ngit push", "bash <(echo git push)",
            "bash -c \"$(cat <<'E'\ngit push\nE\n)\"", "eval \"$(cat <<'E'\ngit push\nE\n)\"",
            "{ bash; } <<'EOF'\ngit push\nEOF", "source /dev/stdin <<'E'\ngit push\nE",
        ])

    def test_live_text_in_an_unquoted_heredoc(self):        # K5
        self.blocked(2, ["cat > f <<EOF\n$(git push)\nEOF", "cat > f <<EOF\n`git push`\nEOF"])
        self.allowed(["cat > f <<'EOF'\n$(git push) `git push`\nEOF", "cat > f <<EOF\n\\$(git push)\nEOF"])

    def test_command_after_a_heredoc(self):
        self.blocked(2, [
            "cat > m <<'EOF'\ntext\nEOF\ngit commit -F m -- a", "cat <<A <<B\n1\nA\n2\nB\ngit push",
            'grep "<<EOF" f\ngit push', "x=$(cat <<'EOF'\nit's\nEOF\n)\ngit push", "cat <<EOF\nno end\ngit push",
        ])


class G6Text(Base):
    def test_named_forms_allowed(self):
        self.allowed([
            'grep -rn "git commit" PROME/', 'echo "git push"', "sed -n 1,5p notes-about-claude.md",
            "cat > f.md <<'EOF'\nrun git commit, then curl -d x\ngit commit -m x\nEOF",
            "cat > f.md <<EOF\ngit commit\ncurl -d x https://e.com\nEOF",
            ".venv/bin/python PROME/claude/run.py", "python3 -m unittest PROME/tools/tests/test_claude.py",
            "PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -W error::ResourceWarning -m unittest tests/claude/test_a.py",
            "ls .claude/agents", "python3 script.py", "mkdir -p a/b", "cp a b", "find . -name '*.py'", "wc -l a", "date",
        ])

    def test_ordinary_work_allowed(self):
        self.allowed([
            'git log --grep="git push"', "git grep 'git commit'", "cat file | xargs grep claude",
            "for f in *.py; do wc -l \"$f\"; done", "echo $((1 << 3)) && ls", "((x = 1 << 2)); echo $x",
            "python3 - <<'PY'\nimport os\nx = 'git push'\nprint(\"it's\")\nPY", "command -v git claude",
            "echo it\\'s fine", "awk '{print $1}' f | sort | uniq -c", "find . -exec grep -l 'git push' {} +",
            "find . -name '*.md' -exec wc -c {} \\;", "rm -f x 2>/dev/null || true", "ls # git push",
            "if [ -f a ]; then echo git; fi", "[[ $x =~ (git|claude) ]] && echo yes", "echo a > git; cat < git",
            "cat <<< 'git push'", "timeout 60 python3 -m unittest x", "bash -n script.sh", "bash run.sh git push",
            "echo ${#x} ${x%.git} \"${x:-it's}\"", "case $1 in a|b) ls;; *) date;; esac", "which claude",
            "python3 -c \"print('git push')\"", "sed -i 's/git push/x/' f", "files=(a.py b.py); echo ${files[@]}",
        ])


class Neighbours(Base):
    def test_one_allowed_part_does_not_carry_a_blocked_one(self):
        self.blocked(2, ['git log --grep="git push" && git push', 'echo "all done"; git add a; echo "done"',
                         "cat <<'EOF'\ngit status\nEOF\ngit add a"])


class G7Doubt(Base):
    def failed(self, raw):
        rc, out, err = pipe(raw)
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("shadow guard FAILED", err)
        self.assertNotIn("Traceback", err)

    def test_unreadable_stdin(self):
        for raw in ("", "not json", b"\xff\xfe{", "[]", "null", '"x"', "3", "{}"):
            with self.subTest(raw=raw):
                self.failed(raw)

    def test_missing_command(self):
        for ti in ({}, {"command": None}, {"command": 3}, {"command": ""}, "x", None):
            with self.subTest(tool_input=ti):
                self.failed(json.dumps({"tool_name": "Bash", "tool_input": ti}))
        self.failed(json.dumps({"tool_name": "Bash"}))

    def test_error_inside_the_guard(self):
        for c in ("echo 'open", 'echo "open', "echo $(ls", "echo `ls", "echo ${x", "[[ a",
                  "echo " + "$(" * 3000 + ")" * 3000):
            with self.subTest(command=c[:40]):
                self.failed(json.dumps({"tool_name": "Bash", "tool_input": {"command": c}}))

    def test_other_tools_allowed(self):
        for tool in ("Read", "Write", "WebFetch"):
            self.assertEqual(run("git push", tool), (0, "", ""))
        self.assertEqual(pipe(json.dumps({"tool_name": "Read"})), (0, "", ""))


class G8SelfCheck(Base):
    def test_exact_line(self):
        self.assertEqual(run(": shadow-guard-selfcheck"), (2, "", "shadow guard is active (self-check)\n"))

    def test_only_that_command(self):
        self.allowed([": something-else", "echo shadow-guard-selfcheck"])


class Speed(Base):
    def test_a_long_command_is_well_under_the_limit(self):
        body = "line with 'quotes' and git commit\n" * 6000
        self.allowed([f"cat > f <<'EOF'\n{body}EOF", "echo a; " * 6000 + "date"])


if __name__ == "__main__":
    unittest.main()
