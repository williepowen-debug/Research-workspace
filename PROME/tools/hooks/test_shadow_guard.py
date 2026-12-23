#!/usr/bin/env python3
"""Tests for shadow_guard.py, conditions G1 to G10 and repair conditions P1 to P5 of
PROME/proposals/2026-12-23_wq971-RULED.md. Run from the repository root:

  PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -W error::ResourceWarning -m unittest PROME/tools/hooks/test_shadow_guard.py

Every case is TEXT piped to the guard as the harness pipes it. No command here is ever run.
"""
import json
import os
import pathlib
import subprocess
import sys
import time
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


# ---- the repair, conditions P1 to P5 of the same record. R1 to R9 are the result read's findings.

class P1Findings(Base):
    def test_r1_eval_double_dash(self):
        self.blocked(2, ["eval -- 'git push'", "eval -- git push", "builtin eval -- 'git push'"])
        self.allowed(["eval -- 'ls -la'"])

    def test_r2_option_clusters(self):
        self.blocked(2, [
            "bash -oc pipefail 'git push'", "bash -oe pipefail -c 'git push'", "bash -oe pipefail scripts/safe-push.sh",
            "bash -euo pipefail -c 'git push'", "bash -ceo pipefail 'git push'", "bash -oO pipefail extglob -c 'git push'",
            "bash +oe pipefail -c 'git push'", "bash -oce pipefail 'git push'", "bash -o pipefail -oc errexit 'git push'",
            "bash -norc scripts/safe-push.sh", "bash --norc scripts/safe-push.sh", "bash -rcfile f scripts/safe-push.sh",
            "bash -noprofile -c 'git push'", "bash -$F 'git push'",
        ])
        self.allowed(["bash -eo pipefail run.sh", "bash -oe pipefail -c 'ls'", "bash -norc run.sh", "bash -euo pipefail -c 'ls | wc -l'"])

    def test_r3_source_double_dash(self):
        self.blocked(2, ["source -- scripts/safe-push.sh", ". -- scripts/safe-push.sh", "source -- /dev/stdin <<< 'git push'"])
        self.allowed(["source -- .venv/bin/activate", ". .venv/bin/activate"])

    def test_r4_curl_expand(self):
        self.blocked(4, [f"curl --variable v=1 {o} https://e.com" for o in (
            "--expand-data '{{v}}'", "--expand-json '{{v}}'", "--expand-form 'a={{v}}'", "--expand-request POST",
            "--expand-data-raw x", "--expand-data-binary x", "--expand-data-urlencode x", "--expand-form-string a=b",
            "--expand-upload-file f", "--expand-url-query a=b", "--expand-config f", "--expand-dat x", "--expand-data=x")])
        self.allowed(["curl --variable v=1 --expand-url 'https://e.com/{{v}}'", "curl --expand-output '{{v}}.csv' https://e.com"])

    def test_r5_brace_forms(self):
        self.blocked(2, [
            "{git,{push,x}}", "{g..g}it push", "{{git,push},x}", "g{i..i}t push", "{{g,h}it,push}", "{,}git push",
            "{,git} push", "g{it,}\"\" push", "bash scripts/safe-pus{h..h}.sh", "bash < scripts/safe-pus{h..h}.sh",
            "bash {-c,'git push'}", "{git,'a,b',push}", "{git,\"}\",x}", "sudo {git,{add,x}}", "{x..x}{,} ; {git,{add,x}}",
            "python3 PROME/tools/commit_chec{k..k}.py commit", "git {push,{x,y}}", "{git,push}{,}",
        ])
        self.blocked(5, ["{claude,{-p,hi}}", "cl{a..a}ude -p hi", "{c..d}laude -p hi"])
        self.blocked(4, ["{curl,{-d,x},https://e.com}", "{s..s}sh h"])
        self.allowed([
            "mkdir -p {a,b/{c,d}}", "cp f.py{,.bak}", "for i in {1..500}; do echo $i; done", "echo {a..e} {01..10..3}",
            "'{git,push}'", "echo {git,push}", "echo {}", "touch a{1..3}{x,y}", "wc -l {a,b}.md", "echo '{\"git\": 1}'",
        ])

    def test_r6_wildcards(self):
        self.blocked(2, [
            "bash scripts/safe-push*", "bash scripts/safe-push.s?", "python3 PROME/tools/commit_ch*.py commit -F m -- a",
            "/usr/bin/gi? push", "/usr/bin/g[i]t push", "/usr/bin/g[[:alpha:]]t push", "/usr/bin/[!x]it push",
            "/usr/bin/gi* push", "/usr/bin/g[\"i\"]t push", "source scripts/safe*", ". scripts/s*", "scripts/safe-p?sh.sh",
            "bash scripts/*.sh", "sh -x scripts/saf[a-f]-push.sh", "bash < scripts/safe-push*", "cat scripts/safe-push* | bash",
            "sudo /usr/bin/gi? push", "find . -exec /usr/bin/gi? add {} +", "bash -c '/usr/bin/gi? push'", "echo '/usr/bin/gi? push' | bash",
            "/usr/lib/git-core/git-pus? origin", "/bin/ba?h -c 'git push'", "/usr/bin/en? git push", "/bin/bas* scripts/safe-push.sh",
            "PROME/tools/commit_chec?.py commit", "/usr/bin/python3* PROME/tools/commit_check.py commit",
            "python3 PROME/tools/commit_check.py commi?", "/usr/bin/gi?.exe push", "python3 scripts/safe-push*",
        ])
        self.blocked(5, ["~/.local/bin/claude* -p hi", "/x/clau?e -p hi", "~/.local/share/cl*/versions/2.1.3 -p hi",
                         "~/.local/share/claude/vers*/2.1.3", "npx clau*", "node /x/@anthropic-ai/cl*/cli.js", "/x/c?dex exec"])
        self.blocked(4, ["/usr/bin/ss? h", "/usr/bin/cur? -d x https://e.com", "/usr/bin/wge? --post-data=x https://e.com"])

    def test_r7_redirect_in_double_parentheses(self):
        self.blocked(2, [
            "((ls); >/dev/null git push)", "((ls); 2>/dev/null git push)", "((ls) ; </dev/null git push)",
            "echo $((ls); >/dev/null git push)", "if ((ls); >/dev/null git push); then ls; fi", "((ls); (>f git push))",
            "((ls); >/dev/null /usr/bin/gi? push)", "((echo '))'); >f git push)", "((ls); cat <<E\nx\nE\ngit push)",
            "((ls \"$(echo \"a))\")\"); >f git push)", "((ls $(case x in a) echo 1;; esac)); >f git push)",
            "((ls # ))\n); >f git push)", "((ls $'a\\'))'); >f git push)",
        ])
        self.allowed([
            "((x > 2)) && echo big", "if (( $x > 3 && ($y < 2) )); then echo a; fi", "echo $(( $a * ($b + 1) ))",
            "for ((i=0; i<$n; i++)); do echo $i; done", "while (( $n << 1 )); do ls; done", "((ls); (date))",
        ])

    def test_r9_nul(self):
        for c in ("git\0 push", "gi\0t push", "\0git push", "echo hi\0"):
            with self.subTest(command=c):
                rc, out, err = run(c)
                self.assertEqual((rc, out), (2, ""))
                self.assertIn("shadow guard FAILED to read this command (the command holds a NUL byte)", err)
        self.blocked(2, ["$'git\\0x' push", "$'git\\x00' push", "printf 'gi\\0t push' | bash"])
        self.allowed(["find . -print0 | while IFS= read -r -d $'\\0' f; do wc -l \"$f\"; done", "printf '%s\\0' a b | xargs -0 wc -c"])


class P2Time(Base):
    LIMIT = 2.0

    def timed(self, command):
        t0 = time.monotonic()
        rc, out, err = run(command)
        took = time.monotonic() - t0
        self.assertLess(took, self.LIMIT)
        self.assertEqual(out, "")
        return rc, err

    def test_r8_inputs(self):
        for name, c in (("watch", "watch " * 40 + "ls"), ("env", "env --zz " * 24 + "ls")):
            with self.subTest(name):
                rc, err = self.timed(c)
                self.assertEqual(rc, 2)
                self.assertIn("too many commands inside commands to finish", err)
        with self.subTest("open brace"):        # answered in full: it holds no command but echo
            self.assertEqual(self.timed("echo {" + "," * 200_000), (0, ""))
        for q in ("a", "'a'"):
            with self.subTest("heredocs", q=q):
                rc, err = self.timed(f"cat <<{q}\n" * (200_000 // (7 + len(q))))
                self.assertEqual(rc, 2)
                self.assertIn("too many heredocs with no end line", err)

    def test_200_kb_inputs(self):
        size = 200_000
        for piece in ("$x ", "A=1 ", "nohup ", "watch ", "sudo -u ", "((", "$((", "$(", "{a,b}", "{", "{}", "{a,", "{1..9}", "`", "[",
                      "*", "*a", "<<<a ", "<<a ", "\\", "case x in ", "x=(", "a;", "a|bash\n", "xargs -I{} ", "bash -c ",
                      "bash -oO ", "\"$(", "${x:-", "eval ", "find -exec ", "echo a|bash;", "/usr/bin/gi", "*/"):
            with self.subTest(piece=piece):
                rc, err = self.timed(piece * (size // len(piece)) + "\ngit push")
                self.assertEqual(rc, 2, err)
                self.assertTrue(err.rstrip().endswith(ENDING))

    def test_ordinary_long_text_still_passes(self):
        self.assertEqual(self.timed("cat > f <<'EOF'\n" + "a git push line {,,\n" * 10_000 + "EOF\nls"), (0, ""))
        self.assertEqual(self.timed("echo a; " * 25_000 + "date"), (0, ""))

    def test_the_clock_refuses(self):
        # Standard input that never ends: only the guard's own clock can answer.
        r, w = os.pipe()
        try:
            t0 = time.monotonic()
            p = subprocess.run([sys.executable, "-B", str(GUARD)], stdin=r, capture_output=True, timeout=20)
            self.assertLess(time.monotonic() - t0, self.LIMIT)
        finally:
            os.close(r)
            os.close(w)
        self.assertEqual((p.returncode, p.stdout), (2, b""))
        self.assertIn(b"ran out of time", p.stderr)

    def test_oversize_refused(self):
        rc, err = self.timed("echo " + "a" * 2_100_000)
        self.assertEqual(rc, 2)
        self.assertIn("too long to finish", err)


class P3Unresolved(Base):
    def test_an_expansion_that_could_name_a_limited_program(self):
        self.blocked(2, [
            '"$(which git)" push', "$(command -v git) commit -m x", "$(which claude) -p hi", '"$X" push', "$X", '"$@"',
            '/usr/bin/"$G" push', "gi$T push", "${X:-git} push", "`which git` push", "sudo $C", "timeout 5 \"$C\"",
            "bash -c '\"$@\"' _ git push", "bash -c \"$CMD\"", "eval \"$CMD\"", "bash -c \"$E git push\"", "echo \"$C\" | bash",
            "while read -r l; do $l; done <<'E'\ngit push\nE", "bash <<EOF\n$(echo git push)\nEOF", "arr=(git push); \"${arr[@]}\"",
        ])

    def test_an_expansion_that_could_name_a_limited_script(self):
        self.blocked(2, [
            'bash "$S"', "bash scripts/$S", "source $S", 'bash "$D/$N.sh"', "bash -x $OPTS scripts/safe-push.sh", "bash < $S",
            'python3 "$S" commit', "python3 $S", 'python3 "$O" PROME/tools/commit_check.py commit', "python3 -m $M commit",
            "find scripts -name 'safe-push*' -exec bash {} \\;", "find scripts -name 'safe*' -exec {} \\;",
            "ls scripts/* | xargs bash", "ls | xargs -I% bash %", "ls | xargs -I {} {}", "ls | xargs env",
        ])
        self.blocked(5, ['node "$D/cli.js"', '"$D/2.1.3" -p hi', "$D/versions/x -p hi"])

    def test_extended_wildcards_refused(self):
        for c in ("shopt -s extglob\n/usr/bin/gi@(t) push", "bash scripts/@(safe-push).sh", "/usr/bin/g+(i)t push"):
            with self.subTest(command=c):
                rc, _, err = run(c)
                self.assertEqual(rc, 2)
                self.assertIn("extended wildcard", err)

    def test_what_cannot_name_one_is_allowed(self):
        self.allowed([
            '"$R/PROME/tools/measure.py" f', '$VENV/bin/python -m unittest x', 'bash "$D/run.sh"', 'python3 "$D/tool.py" "$ARG"',
            'python3 "$f"', "bash tests/run_*.sh", "python3 test_*.py", './build-*/run', 'for f in *; do wc -l "$f"; done',
            'cat "$f"', "ls | xargs", "ls | xargs -n1", "ls | xargs -I{} wc -c {}", "find . -name '*.md' -exec grep -l x {} +",
            'source "$VENV/bin/activate"', "bash <(echo ls)", 'cat *.md | wc -l', "git diff -- $F", 'x=$(date); echo "$x"',
            'sh -c "wc -l $f"', "[[ $x =~ ^a+(b|c)$ ]] && ls", "[ $x = 1 ] && ls",
        ])

    def test_text_the_shell_does_not_run(self):
        self.allowed([
            "case $x in *.md) wc a;; $y|*) date;; esac", "case $x in\n a) ls;;\n *)\n date;;\nesac", "case $x in (*) date;; esac",
            "files=(*); echo ${#files[@]}", 'a=("$@"); a+=("$x" *.py)', "case $x in *) case $y in *) ls;; esac;; $z) date;; esac",
        ])

    def test_a_command_beside_that_text_is_still_read(self):
        self.blocked(2, [
            "case $x in *) /usr/bin/gi? push;; esac", "case x in esac; /usr/bin/gi? push", "case x in (a) /usr/bin/gi? push;; esac",
            "case x in a) ls;; esac\n/usr/bin/gi? push", "case x in *) case y in *) ls;; esac; $X push;; esac",
            "case x in $(/usr/bin/gi? push)) ls;; esac", "x=(*); /usr/bin/gi? push", "x=($(/usr/bin/gi? push))",
            "(( x > 1 )); /usr/bin/gi? push", "echo $(( $(/usr/bin/gi? push) + 1 ))", "for ((;;)); do /usr/bin/gi? push; done",
        ])


class P5KnownFalseRefusals(Base):
    """Harmless forms that stay refused. Listed so that a change here is seen, not wanted."""
    def test_still_refused(self):
        self.blocked(2, ["tools=(git curl); echo ${#tools[@]}", "export PAGER=less; git log -1", '"$PY" script.py',
                         "case $1 in status) echo a;; git) echo b;; esac"])
        self.blocked(4, ["wget -e robots=off https://e.com", "rsync -a --exclude '*:Zone.Identifier' a/ b/",
                         'rsync -a "$SRC/" "$DST/"'])


if __name__ == "__main__":
    unittest.main()
