#!/usr/bin/env bash
# Scratch test of AGENTS/ORACLE/tools/daily_pull.sh sync-first (PROME brief 2026-11-09) and the
# WQ-859 A push-only-when-alone branch + merge=union attribute (cases 10-19, 2026-12-08).
# Never touches the live repo: bare "origin" + clones boxA/boxB in a mktemp dir, stub pullers
# (no market calls). Usage: bash AGENTS/ORACLE/tools/test_daily_pull_sync.sh   (rc 0 = all pass)
# Holds /tmp/oracle_daily_pull.lock briefly in case 6: do not run it across a cron slot (:15).
set -u
LIVE="$(git rev-parse --show-toplevel)"
NEW_SCRIPT="${NEW_SCRIPT:-$LIVE/AGENTS/ORACLE/tools/daily_pull.sh}"   # env override: test a candidate before install
OLD_SCRIPT_REV="${OLD_REV:-45a7701876~1}"   # pre-sync-first version, for the "exactly as before" comparison
T="$(mktemp -d "${TMPDIR:-/tmp}/oracle_sync_test.XXXXXX")/synctest"; trap 'rm -rf "$(dirname "$T")"' EXIT
PASS=0; FAIL=0
ok()  { echo "  PASS: $1"; PASS=$((PASS+1)); }
bad() { echo "  FAIL: $1"; FAIL=$((FAIL+1)); }
chk() { if eval "$1"; then ok "$2"; else bad "$2  [cond: $1]"; fi; }
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t

UNION_LINES="AGENTS/ORACLE/workbook/ODDS_LOG.tsv merge=union\nAGENTS/ORACLE/workbook/KALSHI_ODDS_LOG.tsv merge=union\nAGENTS/ORACLE/workbook/DISRUPTION_SUPPLY_SPREAD.tsv merge=union\nAGENTS/ORACLE/workbook/ROUTINE_RUNS.tsv merge=union"
setup() {   # $1 = script source file to install; $2 = "union" seeds a root .gitattributes with UNION_LINES
  rm -rf "$T"; mkdir -p "$T"
  git init -q --bare -b master "$T/origin.git"
  local S="$T/seed"; git init -q -b master "$S"
  mkdir -p "$S/AGENTS/ORACLE/tools" "$S/AGENTS/ORACLE/scripts" "$S/AGENTS/ORACLE/workbook" "$S/AGENTS/OTHER"
  cp "$1" "$S/AGENTS/ORACLE/tools/daily_pull.sh"
  for f in polymarket:ODDS_LOG:3 kalshi:KALSHI_ODDS_LOG:2; do
    IFS=: read -r name log n <<<"$f"
    cat > "$S/AGENTS/ORACLE/scripts/$name.py" <<PY
import datetime, os, subprocess
if '$name' == 'kalshi' and os.environ.get('RACE'): subprocess.run(os.environ['RACE'], shell=True)  # mid-run event hook
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'workbook', '$log.tsv')
ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
with open(p, 'a') as fh:
    box = os.path.abspath(__file__).split(os.sep)[-5]   # boxA / boxB: rows differ per box, as host and prices do live
    for i in range($n): fh.write(f"{ts}\tstub-$name-{i}\t0.5\t{box}\n")
print("logged $n rows to $log.tsv")
PY
  done
  cat > "$S/AGENTS/ORACLE/tools/disruption_supply_spread.py" <<'PY'
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'workbook', 'DISRUPTION_SUPPLY_SPREAD.tsv')
with open(p, 'a') as fh: fh.write("stub\t+77.0\n")
print("  Spread = 90.0 - 13.0 = +77.0pp")
PY
  printf 'ts_utc\tslug\tprob\n2026-11-06T15:15Z\tseed\t0.4\n' > "$S/AGENTS/ORACLE/workbook/ODDS_LOG.tsv"
  printf 'ts_utc\tticker\tprob\n' > "$S/AGENTS/ORACLE/workbook/KALSHI_ODDS_LOG.tsv"
  printf 'date\tspread\r\n2026-11-06\t+90.0\r\n' > "$S/AGENTS/ORACLE/workbook/DISRUPTION_SUPPLY_SPREAD.tsv"   # CRLF rows, as the live file has
  printf 'run_ts_utc\tet_date\thost\tstatus\tpm_rc\tpm_rows\tkalshi_rc\tkalshi_rows\tspread_rc\tnote\n' > "$S/AGENTS/ORACLE/workbook/ROUTINE_RUNS.tsv"
  printf 'line one\nline two\n' > "$S/AGENTS/OTHER/x.md"
  [ "${2:-}" = union ] && printf '%b\n' "$UNION_LINES" > "$S/.gitattributes"
  (cd "$S" && git add -A && git commit -qm seed && git remote add origin "$T/origin.git" && git push -q origin master)
  git -C "$T/origin.git" symbolic-ref HEAD refs/heads/master
  git clone -q "$T/origin.git" "$T/boxA"; git clone -q "$T/origin.git" "$T/boxB"
  [ -f "$T/boxA/AGENTS/ORACLE/tools/daily_pull.sh" ] && [ -n "$(git -C "$T/boxA" rev-parse -q --verify HEAD)" ] \
    || { echo "SETUP FAILED: boxA has no seeded checkout; aborting (no vacuous passes)"; exit 99; }
}
run() { RUN_OUT="$(bash "$1/AGENTS/ORACLE/tools/daily_pull.sh" 2>&1)"; RUN_RC=$?; echo "    [rc=$RUN_RC] ${RUN_OUT:-<no output>}"; }
snap() {    # everything a "repo as found" claim covers, incl. tracked-file mtimes
  (cd "$1" && git rev-parse HEAD && git status --porcelain --branch --untracked-files=all \
   && git diff | sha1sum && git diff --cached | sha1sum && git stash list \
   && ls "$(git rev-parse --git-path rebase-merge)" "$(git rev-parse --git-path rebase-apply)" 2>/dev/null; true)
}
mtimes() { (cd "$1" && git ls-files -z | xargs -0 stat -c '%n %y'); }
commit_on_B() { (cd "$T/boxB" && printf '%s\n' "$1" >> AGENTS/OTHER/x.md && git commit -qam "B: $1" && git push -q origin master); }
origin_tip() { git -C "$T/origin.git" rev-parse master; }
today_rows() { local et; et="$(TZ=America/New_York date +%F)"; grep -c "	$et	" "$1/AGENTS/ORACLE/workbook/ROUTINE_RUNS.tsv"; }

echo "== PROME CE-A: up to date; ANOTHER desk has STAGED, uncommitted work in the shared index (a modified tracked file and a new file)"
setup "$NEW_SCRIPT" union; O0="$(origin_tip)"
(cd "$T/boxA" && echo "foreign staged edit" >> AGENTS/OTHER/x.md && echo "new foreign file" > AGENTS/OTHER/new.md && git add AGENTS/OTHER/x.md AGENTS/OTHER/new.md)
run "$T/boxA"
chk '[ $RUN_RC -eq 0 ]' "exit 0"
PUSHED_FILES="$(git -C "$T/origin.git" show --name-only --format= master | sort | tr '\n' ' ')"
chk '[ "$(origin_tip)" != "$O0" ] && [ "$(origin_tip)" = "$(git -C "$T/boxA" rev-parse HEAD)" ]' "the routine's commit was pushed and is origin's tip"
chk '[ "$PUSHED_FILES" = "AGENTS/ORACLE/workbook/DISRUPTION_SUPPLY_SPREAD.tsv AGENTS/ORACLE/workbook/KALSHI_ODDS_LOG.tsv AGENTS/ORACLE/workbook/ODDS_LOG.tsv AGENTS/ORACLE/workbook/ROUTINE_RUNS.tsv " ]' "the pushed commit holds exactly the four logs ($PUSHED_FILES)"
chk '[ "$(git -C "$T/origin.git" rev-list --count "$O0"..master)" -eq 1 ]' "origin advanced by exactly one commit"
chk '! git -C "$T/origin.git" cat-file -e master:AGENTS/OTHER/new.md 2>/dev/null && [ "$(git -C "$T/origin.git" show master:AGENTS/OTHER/x.md | wc -l)" -eq 2 ]' "the foreign staged work did NOT reach origin"
chk '[ "$(git -C "$T/boxA" diff --cached --name-only | sort | tr "\n" " ")" = "AGENTS/OTHER/new.md AGENTS/OTHER/x.md " ]' "the foreign work is still staged, untouched, in the shared index"

echo "== PROME CE-B: same, with the live repository's hooks active (pre-commit, commit-msg, pre-push from scripts/githooks)"
setup "$NEW_SCRIPT" union; O0="$(origin_tip)"
git -C "$T/boxA" config core.hooksPath "$LIVE/scripts/githooks"
run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] || [ $RUN_RC -eq 2 ]' "exit 0 (committed) or 2 (a hook refused the commit; rows on disk)"
echo "    origin advanced: $([ "$(origin_tip)" != "$O0" ] && echo yes || echo no) · boxA ahead of its origin/master by $(git -C "$T/boxA" rev-list --count origin/master..HEAD) · last line: $(printf '%s' "$RUN_OUT" | tail -1 | cut -c1-200)"

echo "== PROME CE-C: own commit alone ahead, but the checkout sits on a branch NAMED master whose upstream is a different remote branch"
setup "$NEW_SCRIPT" union; O0="$(origin_tip)"
(cd "$T/boxB" && git checkout -q -b side && echo side >> AGENTS/OTHER/x.md && git commit -qam "side work" && git push -q origin side)
(cd "$T/boxA" && git fetch -q origin && git branch -q --set-upstream-to=origin/side master)
run "$T/boxA"
chk '[ $RUN_RC -eq 0 ]' "exit 0"
chk '[ "$(git -C "$T/origin.git" rev-parse side)" = "$(git -C "$T/boxB" rev-parse side)" ]' "origin's side branch untouched"
echo "    origin master advanced: $([ "$(origin_tip)" != "$O0" ] && echo yes || echo no) · last line: $(printf '%s' "$RUN_OUT" | tail -1 | cut -c1-220)"

echo; echo "RESULT: $PASS passed, $FAIL failed"
