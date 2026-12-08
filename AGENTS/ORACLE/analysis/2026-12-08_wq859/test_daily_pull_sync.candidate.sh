#!/usr/bin/env bash
# Scratch test of AGENTS/ORACLE/tools/daily_pull.sh sync-first (PROME brief 2026-11-09) and the
# WQ-859 A push-only-when-alone branch + merge=union attribute (cases 10-19, 2026-12-08).
# Never touches the live repo: bare "origin" + clones boxA/boxB in a mktemp dir, stub pullers
# (no market calls). Usage: bash AGENTS/ORACLE/tools/test_daily_pull_sync.sh   (rc 0 = all pass)
# Holds /tmp/oracle_daily_pull.lock briefly in case 6: do not run it across a cron slot (:15).
set -u
LIVE="$(cd "$(dirname "$0")/../../../.." && pwd)"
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

echo "== Case 1: ordinary (up to date, no read today) -> reads and commits exactly as before"
OLD="$(dirname "$T")/old.sh";git -C "$LIVE" show "$OLD_SCRIPT_REV:AGENTS/ORACLE/tools/daily_pull.sh" > "$OLD"
setup "$OLD"; run "$T/boxA"; OLD_RC=$RUN_RC
OLD_FILES="$(git -C "$T/boxA" show --name-only --format= HEAD | sort | tr '\n' ' ')"
OLD_SUBJ="$(git -C "$T/boxA" log -1 --format=%s | sed 's/[0-9]\{4\}-[0-9-]*//')"
setup "$NEW_SCRIPT"; run "$T/boxA"
NEW_FILES="$(git -C "$T/boxA" show --name-only --format= HEAD | sort | tr '\n' ' ')"
NEW_SUBJ="$(git -C "$T/boxA" log -1 --format=%s | sed 's/[0-9]\{4\}-[0-9-]*//')"
chk '[ $RUN_RC -eq 0 ] && [ $OLD_RC -eq 0 ]' "both versions exit 0"
chk '[ "$NEW_FILES" = "$OLD_FILES" ]' "same four files committed as the old script ($NEW_FILES)"
chk '[ "$NEW_SUBJ" = "$OLD_SUBJ" ]' "same commit subject shape ($NEW_SUBJ)"
chk '[ "$(today_rows "$T/boxA")" -eq 1 ] && [ -z "$(git -C "$T/boxA" status --porcelain)" ]' "one OK receipt row, tree clean"
B4="$(snap "$T/boxA")"; run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && [ -z "$RUN_OUT" ] && [ "$B4" = "$(snap "$T/boxA")" ]' "second slot same day: silent exit, nothing changed"

echo "== Case 2a: behind + clean, origin holds the other box's read for today -> pull, silent exit"
setup "$NEW_SCRIPT"; run "$T/boxB"; git -C "$T/boxB" push -q origin master
run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && [ -z "$RUN_OUT" ]' "silent exit 0"
chk '[ "$(git -C "$T/boxA" rev-parse HEAD)" = "$(git -C "$T/boxA" rev-parse origin/master)" ]' "boxA now at origin/master, no second commit"
chk '[ "$(today_rows "$T/boxA")" -eq 1 ] && [ -z "$(git -C "$T/boxA" status --porcelain)" ]' "exactly one receipt row (boxB's), tree clean"

echo "== Case 2b: behind + clean, origin newer but no read today -> pull, read, commit on top of origin"
setup "$NEW_SCRIPT"; commit_on_B "other desk work"; O4="$(origin_tip)"
run "$T/boxA"
chk '[ $RUN_RC -eq 0 ]' "exit 0"
chk '[ "$(git -C "$T/boxA" rev-parse HEAD~1)" = "$O4" ] && [ "$(origin_tip)" = "$(git -C "$T/boxA" rev-parse HEAD)" ]' "read commit sits directly on the pre-run origin tip, and (WQ-859 change 3) is now origin's tip  [REVISED check; the 11/09 form fails by design]"
chk '(cd "$T/boxA" && git push -q --dry-run origin master)' "push dry-run is a fast-forward"
chk '[ "$(today_rows "$T/boxA")" -eq 1 ]' "one receipt row"

echo "== Case 3: behind + dirty (tracked file elsewhere modified) -> skip, nothing touched"
setup "$NEW_SCRIPT"; commit_on_B "upstream change"
echo "dirty desk edit" >> "$T/boxA/AGENTS/OTHER/x.md"; git -C "$T/boxA" fetch -q
B4="$(snap "$T/boxA")"; M4="$(mtimes "$T/boxA")"; run "$T/boxA"
chk '[ $RUN_RC -eq 3 ] && printf "%s" "$RUN_OUT" | grep -q "SKIP.*behind origin/master by 1 and tracked files are modified"' "exit 3 with a named SKIP reason"
chk '[ "$B4" = "$(snap "$T/boxA")" ]' "git status / HEAD / diffs identical before and after"
chk '[ "$M4" = "$(mtimes "$T/boxA")" ]' "no tracked file touched (mtimes identical, ROUTINE_RUNS included)"
echo "   (3b: staged instead of modified)"
git -C "$T/boxA" add AGENTS/OTHER/x.md; B4="$(snap "$T/boxA")"; run "$T/boxA"
chk '[ $RUN_RC -eq 3 ] && [ "$B4" = "$(snap "$T/boxA")" ]' "staged file: skip, state identical"

echo "== Case 4: pull conflict (unpushed local commit conflicts with origin) -> abort, skip, as found"
setup "$NEW_SCRIPT"
(cd "$T/boxA" && sed -i 's/line one/line one LOCAL/' AGENTS/OTHER/x.md && git commit -qam "A local unpushed")
(cd "$T/boxB" && sed -i 's/line one/line one REMOTE/' AGENTS/OTHER/x.md && git commit -qam "B remote" && git push -q origin master)
git -C "$T/boxA" fetch -q; B4="$(snap "$T/boxA")"; M4="$(mtimes "$T/boxA")"; run "$T/boxA"
chk '[ $RUN_RC -eq 3 ] && printf "%s" "$RUN_OUT" | grep -q "SKIP.*pull --rebase failed or stopped, rebase aborted"' "exit 3 with a named SKIP reason"
chk '[ "$B4" = "$(snap "$T/boxA")" ]' "HEAD, status, diffs identical; no rebase in progress"
chk '[ "$(today_rows "$T/boxA")" -eq 0 ]' "no read taken, no receipt row"
if [ "$M4" = "$(mtimes "$T/boxA")" ]; then ok "tracked-file mtimes identical"; else
  echo "  NOTE: mtimes changed on: $(diff <(echo "$M4") <(mtimes "$T/boxA") | grep '^>' | cut -d' ' -f2 | tr '\n' ' ')(content identical; the rebase checkout + abort rewrote them)"; fi

echo "== Case 5: fetch fails (unreachable remote URL) -> skip, nothing touched"
setup "$NEW_SCRIPT"; git -C "$T/boxA" remote set-url origin "$T/does-not-exist.git"
B4="$(snap "$T/boxA")"; M4="$(mtimes "$T/boxA")"; run "$T/boxA"
chk '[ $RUN_RC -eq 3 ] && printf "%s" "$RUN_OUT" | grep -q "SKIP.*git fetch origin failed"' "exit 3 with a named SKIP reason"
chk '[ "$B4" = "$(snap "$T/boxA")" ] && [ "$M4" = "$(mtimes "$T/boxA")" ]' "state and mtimes identical"

echo "== Case 6: concurrent slot -> the existing flock still blocks it"
setup "$NEW_SCRIPT"
flock /tmp/oracle_daily_pull.lock sleep 4 & HOLDER=$!; sleep 0.5
B4="$(snap "$T/boxA")"; run "$T/boxA"; wait $HOLDER
chk '[ $RUN_RC -eq 0 ] && [ -z "$RUN_OUT" ] && [ "$B4" = "$(snap "$T/boxA")" ]' "blocked slot exits 0 silently, no fetch/read/commit"
run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && [ "$(today_rows "$T/boxA")" -eq 1 ]' "after the lock frees, the next slot reads"

echo "== Case 7 (extra): another session's rebase already stopped in this checkout -> skip, NOT aborted"
setup "$NEW_SCRIPT"
(cd "$T/boxA" && sed -i 's/line one/line one LOCAL/' AGENTS/OTHER/x.md && git commit -qam "A local")
(cd "$T/boxB" && sed -i 's/line one/line one REMOTE/' AGENTS/OTHER/x.md && git commit -qam "B remote" && git push -q origin master)
(cd "$T/boxA" && git pull --rebase -q >/dev/null 2>&1); B4="$(snap "$T/boxA")"; run "$T/boxA"
chk '[ $RUN_RC -eq 3 ] && [ -d "$(git -C "$T/boxA" rev-parse --absolute-git-dir)/rebase-merge" ] && [ "$B4" = "$(snap "$T/boxA")" ]' "skip; the foreign rebase is left in place untouched"

echo "== Case 8 (extra): behind with only an UNTRACKED file -> pulls and reads; untracked file kept"
setup "$NEW_SCRIPT"; commit_on_B "upstream"; O4="$(origin_tip)"; echo scratch > "$T/boxA/AGENTS/OTHER/untracked.txt"
run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && [ "$(git -C "$T/boxA" rev-parse HEAD~1)" = "$O4" ] && [ "$(origin_tip)" = "$(git -C "$T/boxA" rev-parse HEAD)" ] && [ -f "$T/boxA/AGENTS/OTHER/untracked.txt" ]' "read committed on top of the pre-run origin tip and pushed, untracked file intact  [REVISED check; the 11/09 form fails by design]"

echo "== Case 9 (extra): this checkout already holds today's read, origin newer -> silent exit, NO fetch/pull"
setup "$NEW_SCRIPT"; run "$T/boxA"; commit_on_B "later upstream"
REF4="$(git -C "$T/boxA" rev-parse origin/master)"; B4="$(snap "$T/boxA")"; run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && [ -z "$RUN_OUT" ] && [ "$B4" = "$(snap "$T/boxA")" ] && [ "$REF4" = "$(git -C "$T/boxA" rev-parse origin/master)" ]' "silent exit; HEAD and origin/master ref unchanged (no fetch, no rebase of unpushed commits)"


# ---------------- WQ-859 A (Will 2026-12-07 23:23 ET, "A"; PROME/proposals/2026-12-07_wq859-RULED.md) ----------------
log_has() { grep -qF -- "$2" "$1"; }
hdr_once() { local f; for f in ODDS_LOG KALSHI_ODDS_LOG DISRUPTION_SUPPLY_SPREAD ROUTINE_RUNS; do
  [ "$(tr -d '\r' < "$1/AGENTS/ORACLE/workbook/$f.tsv" | awk 'NR==1{h=$0} $0==h{n++} END{print n}')" -eq 1 ] || return 1; done; }
no_markers() { ! grep -qE '^(<<<<<<<|=======|>>>>>>>)' "$1"/AGENTS/ORACLE/workbook/*.tsv; }
append_all() {  # $1 box, $2 tag: append one distinct row to each of the four logs and commit
  (cd "$T/$1/AGENTS/ORACLE/workbook" && for f in ODDS_LOG KALSHI_ODDS_LOG DISRUPTION_SUPPLY_SPREAD ROUTINE_RUNS; do
     printf '2026-12-08T15:15Z\trow-%s-%s\t0.5\n' "$2" "$f" >> "$f.tsv"; done
   git -C "$T/$1" commit -qam "$2 rows")
}

echo "== Case 10 (AC3): up to date, its own commit is the single one ahead -> pushes it; origin == HEAD"
setup "$NEW_SCRIPT"; O4="$(origin_tip)"; run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && printf "%s" "$RUN_OUT" | grep -q "PUSHED $(git -C "$T/boxA" rev-parse HEAD)"' "exit 0 with a PUSHED line naming its commit"
chk '[ "$(origin_tip)" = "$(git -C "$T/boxA" rev-parse HEAD)" ] && [ "$(git -C "$T/origin.git" rev-list --count "$O4"..master)" -eq 1 ]' "origin/master equals HEAD; exactly one commit went up"
chk '[ "$(git -C "$T/boxA" log -1 --format=%s origin/master | cut -c1-30)" = "ORACLE routine: daily pulls 20" ] && [ -z "$(git -C "$T/boxA" status --porcelain)" ]' "the pushed commit is the routine's; tree clean"

echo "== Case 11 (AC3): another desk's unpushed commit also ahead (2 ahead) -> no push, exits as today"
setup "$NEW_SCRIPT"; (cd "$T/boxA" && echo "desk work" >> AGENTS/OTHER/x.md && git commit -qam "OTHER desk local unpushed")
O4="$(origin_tip)"; run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && printf "%s" "$RUN_OUT" | grep -q "NO PUSH: ahead 2, behind 0"' "exit 0 with NO PUSH: ahead 2"
chk '[ "$(origin_tip)" = "$O4" ] && [ "$(git -C "$T/boxA" rev-list --count origin/master..HEAD)" -eq 2 ] && [ "$(today_rows "$T/boxA")" -eq 1 ]' "origin unchanged; both commits still local; read taken"

echo "== Case 12 (AC3): origin moves during the read (behind at push time) -> no push"
setup "$NEW_SCRIPT"
RACE="cd '$T/boxB' && echo race >> AGENTS/OTHER/x.md && git commit -qam 'B during A read' && git push -q origin master" run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && printf "%s" "$RUN_OUT" | grep -q "NO PUSH: ahead 1, behind 1"' "exit 0 with NO PUSH: ahead 1, behind 1"
chk '[ "$(origin_tip)" = "$(git -C "$T/boxB" rev-parse HEAD)" ] && [ "$(git -C "$T/boxA" log -1 --format=%s | cut -c1-15)" = "ORACLE routine:" ]' "origin holds only B's commit; A's read stays local"

echo "== Case 13 (neighbour): push refused as non-fast-forward after a clean fetch -> logged, left, never forced"
setup "$NEW_SCRIPT"; git clone -q --bare "$T/origin.git" "$T/origin2.git"
(git clone -q "$T/origin2.git" "$T/o2w" && cd "$T/o2w" && echo x >> AGENTS/OTHER/x.md && git commit -qam "moved on push side" && git push -q origin master)
O2="$(git -C "$T/origin2.git" rev-parse master)"; git -C "$T/boxA" remote set-url --push origin "$T/origin2.git"
run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && printf "%s" "$RUN_OUT" | grep -q "PUSH REFUSED"' "exit 0 with a PUSH REFUSED line"
chk '[ "$(git -C "$T/origin2.git" rev-parse master)" = "$O2" ] && [ "$(git -C "$T/boxA" log -1 --format=%s | cut -c1-15)" = "ORACLE routine:" ] && [ -z "$(git -C "$T/boxA" status --porcelain)" ]' "push-side ref unchanged (not forced); read commit local; tree clean"

echo "== Case 14 (neighbour): another session's rebase appears in the checkout during the read -> no push"
setup "$NEW_SCRIPT"; GD="$(git -C "$T/boxA" rev-parse --absolute-git-dir)"; O4="$(origin_tip)"
RACE="mkdir -p '$GD/rebase-merge'" run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && printf "%s" "$RUN_OUT" | grep -q "NO PUSH: a rebase or merge is in progress" && [ "$(origin_tip)" = "$O4" ] && [ -d "$GD/rebase-merge" ]' "no push; origin unchanged; the rebase marker left in place"
rmdir "$GD/rebase-merge"

echo "== Case 15 (AC4): first box reads and pushes; the box whose slot is 30 min later exits without reading"
setup "$NEW_SCRIPT"; run "$T/boxB"
chk 'printf "%s" "$RUN_OUT" | grep -q "PUSHED"' "box B (slot :15) pushed its read"
run "$T/boxA"
chk '[ $RUN_RC -eq 0 ] && [ -z "$RUN_OUT" ] && [ "$(git -C "$T/boxA" rev-parse HEAD)" = "$(origin_tip)" ]' "box A (slot :45): silent exit 0, now at origin, no commit of its own"
chk '[ "$(today_rows "$T/boxA")" -eq 1 ] && [ "$(grep -c stub-polymarket "$T/boxA/AGENTS/ORACLE/workbook/ODDS_LOG.tsv")" -eq 3 ]' "one receipt row and one read's rows only (B's)"

echo "== Case 16 (AC1, AC2): two clones append different rows to all four logs; second pull --rebase completes"
setup "$NEW_SCRIPT" union; append_all boxA A; append_all boxB B; git -C "$T/boxA" push -q origin master
PR="$(cd "$T/boxB" && git pull --rebase -q 2>&1)"; PRC=$?
chk '[ $PRC -eq 0 ] && [ ! -d "$(git -C "$T/boxB" rev-parse --absolute-git-dir)/rebase-merge" ]' "pull --rebase rc 0, no rebase left in progress  ${PR:+[$PR]}"
OKROWS=1; for f in ODDS_LOG KALSHI_ODDS_LOG DISRUPTION_SUPPLY_SPREAD ROUTINE_RUNS; do for t in A B; do
  log_has "$T/boxB/AGENTS/ORACLE/workbook/$f.tsv" "row-$t-$f" || OKROWS=0; done; done
chk '[ $OKROWS -eq 1 ]' "both row sets present in all four logs"
chk 'hdr_once "$T/boxB" && no_markers "$T/boxB"' "each header line appears once; no conflict markers"
chk 'log_has "$T/boxB/AGENTS/ORACLE/workbook/DISRUPTION_SUPPLY_SPREAD.tsv" "2026-11-06	+90.0" && [ "$(grep -c $'"'"'\r'"'"' "$T/boxB/AGENTS/ORACLE/workbook/DISRUPTION_SUPPLY_SPREAD.tsv")" -eq 2 ]' "CRLF seed rows of the mixed-ending log survive unchanged"
echo "   (16c control: same appends WITHOUT the attribute -> the rebase stops, so the test can tell the two apart)"
setup "$NEW_SCRIPT"; append_all boxA A; append_all boxB B; git -C "$T/boxA" push -q origin master
(cd "$T/boxB" && git pull --rebase -q >/dev/null 2>&1); PRC=$?
chk '[ $PRC -ne 0 ] && [ -d "$(git -C "$T/boxB" rev-parse --absolute-git-dir)/rebase-merge" ]' "control: rebase stops on conflict without merge=union"
git -C "$T/boxB" rebase --abort 2>/dev/null

echo "== Case 17 (AC1 end-to-end, 12/03 replay): both boxes take the read at one slot with the real routine"
setup "$NEW_SCRIPT" union
git -C "$T/boxB" remote set-url --push origin "$T/nowhere.git"; run "$T/boxB"     # B reads, push fails: commit local (as on 12/03)
chk 'printf "%s" "$RUN_OUT" | grep -q "PUSH REFUSED"' "box B read, its push failed, commit stays local"
run "$T/boxA"                                                                       # A cannot see B's read; reads, pushes
chk 'printf "%s" "$RUN_OUT" | grep -q "PUSHED"' "box A read and pushed"
PR="$(cd "$T/boxB" && git pull --rebase -q 2>&1)"; PRC=$?
chk '[ $PRC -eq 0 ] && hdr_once "$T/boxB" && no_markers "$T/boxB" && [ "$(grep -c "stub-polymarket.*boxA" "$T/boxB/AGENTS/ORACLE/workbook/ODDS_LOG.tsv")" -eq 3 ] && [ "$(grep -c "stub-polymarket.*boxB" "$T/boxB/AGENTS/ORACLE/workbook/ODDS_LOG.tsv")" -eq 3 ]' "B's next pull --rebase completes: both reads kept (6 stub rows, 3 per box; receipts here are byte-identical, see 17b), headers once  ${PR:+[$PR]}"

echo "   (17b BEHAVIOUR: a row both sides added byte-identically is kept ONCE; in this scratch both receipts share host and minute)"
chk '[ "$(today_rows "$T/boxB")" -eq 1 ]' "identical receipt rows collapsed to one copy (live receipts differ by host, so both are kept there)"

echo "== Case 18 (neighbour, BEHAVIOUR): same row EDITED differently on both sides of a union file"
setup "$NEW_SCRIPT" union
(cd "$T/boxA" && sed -i 's/seed\t0.4/seed\t0.41/' AGENTS/ORACLE/workbook/ODDS_LOG.tsv && git commit -qam "A edits row" && git push -q origin master)
(cd "$T/boxB" && sed -i 's/seed\t0.4/seed\t0.42/' AGENTS/ORACLE/workbook/ODDS_LOG.tsv && git commit -qam "B edits row"); (cd "$T/boxB" && git pull --rebase -q >/dev/null 2>&1); PRC=$?
chk '[ $PRC -eq 0 ] && log_has "$T/boxB/AGENTS/ORACLE/workbook/ODDS_LOG.tsv" "seed	0.41" && log_has "$T/boxB/AGENTS/ORACLE/workbook/ODDS_LOG.tsv" "seed	0.42"' "completes SILENTLY and keeps BOTH versions (a duplicated row; union cannot tell an edit from an append)"

echo "== Case 19 (neighbour, BEHAVIOUR): last line lacks a newline, both sides append after it"
setup "$NEW_SCRIPT" union
(cd "$T/boxA" && printf 'tail-no-nl' >> AGENTS/OTHER/x.md && printf '2026-11-07T15:15Z\tnonl\t0.3' >> AGENTS/ORACLE/workbook/ODDS_LOG.tsv && git commit -qam "unterminated last row" && git push -q origin master)
git -C "$T/boxB" pull --rebase -q; append_all boxA A2; git -C "$T/boxA" push -q origin master; append_all boxB B2
(cd "$T/boxB" && git pull --rebase -q >/dev/null 2>&1); PRC=$?
F="$T/boxB/AGENTS/ORACLE/workbook/ODDS_LOG.tsv"
chk '[ $PRC -eq 0 ] && [ "$(grep -c "nonl" "$F")" -eq 2 ] && grep -q "0.32026-12-08T15:15Z	row-A2" "$F" && grep -q "0.32026-12-08T15:15Z	row-B2" "$F"' "completes; each side's first row is GLUED to the unterminated line and that line is duplicated (writer-side defect; live logs end in a newline, checked 12/08)"

echo; echo "RESULT: $PASS passed, $FAIL failed"; [ $FAIL -eq 0 ]
