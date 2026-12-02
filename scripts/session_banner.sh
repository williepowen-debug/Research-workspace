#!/usr/bin/env bash
# session_banner.sh — SessionStart hook: FLAG-NOT-FORCE boot banner.
# Prints repo sync state + env flags into session context. NEVER pulls,
# stashes, or modifies the working tree (root CLAUDE.md dirty-tree rule).
# Fired by .claude/settings.json SessionStart hook; cwd-proof (rev-parse).
set -u

cd "$(git rev-parse --show-toplevel 2>/dev/null)" || exit 0

HOOKS_RC=0
bash scripts/install-git-hooks.sh >&2 || HOOKS_RC=$?

# Repair shallow history only; checkout state and environment remain owner work.
UNSHALLOW_RC=0
SHALLOW=$(git rev-parse --is-shallow-repository 2>/dev/null) || SHALLOW=unknown
if [ "$SHALLOW" = true ]; then
    timeout 120 git fetch --unshallow origin --quiet 2>/dev/null
    UNSHALLOW_RC=$?
fi
# Fetch = read-only vs working tree; timeout so a dead network never blocks boot.
timeout 10 git fetch origin --quiet 2>/dev/null
FETCH_RC=$?
SHALLOW=$(git rev-parse --is-shallow-repository 2>/dev/null) || SHALLOW=unknown

# set -f (2026-12-01, PROME banner read): the "? ?" fallback is word-split unquoted, and with
# globbing on a one-character filename at the repo root turned "?" into that name, printed
# "BEHIND by <name>" and dropped the SYNC STATE UNVERIFIED flag.
set -f
set -- $(git rev-list --left-right --count HEAD...origin/master 2>/dev/null || echo "? ?")
set +f
AHEAD="${1:-?}"; BEHIND="${2:-?}"
if [ "$UNSHALLOW_RC" -ne 0 ] || [ "$SHALLOW" != false ]; then
    AHEAD=?; BEHIND=?
fi

# ⚠️ THE RC MUST NOT GO THROUGH A PIPE. Until 2026-09-12 this line read
#   DIRTY=$(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')
# and `$?` after a pipeline is the LAST command's status — `tr`'s, never git's. A failing
# `git status` therefore produced DIRTY=0 and this script printed the ALL-CLEAR line
# ("tree clean") over a dirty tree, in the SessionStart hook of every session in the fleet.
# Found by the DOCKET L294 origin-proof sweep (behavioural drill: `GIT_SHIM_FAIL=status` against
# a repo with 5 dirty paths → "tree clean"). Note the asymmetry that made it survive: the ORIGIN
# legs of this same script were already correct (FETCH_RC captured on its own line; the "? ?"
# sentinel for rev-list) — only the leg whose rc travelled through a pipe was wrong.
# Same mechanism as the pipeline-`$?` class this sweep was chartered on.
STATUS_OUT=$(git status --porcelain 2>/dev/null); STATUS_RC=$?
DIRTY=$(printf '%s' "$STATUS_OUT" | grep -c . || true)

ENV_FLAG=""
if [ -f scripts/env_doctor.py ]; then
    python3 scripts/env_doctor.py --quiet >/dev/null 2>&1 || ENV_FLAG="FAIL"
fi

FLAGS=""
[ "$HOOKS_RC" -ne 0 ] && FLAGS="$FLAGS [NATIVE HOOKS UNVERIFIED — installer failed rc=$HOOKS_RC; resolve existing hook configuration]"
[ "$UNSHALLOW_RC" -ne 0 ] && FLAGS="$FLAGS [UNSHALLOW FAILED rc=$UNSHALLOW_RC — ancestry UNVERIFIED]"
[ "$SHALLOW" != false ] && FLAGS="$FLAGS [SHALLOW STATE $SHALLOW — ancestry UNVERIFIED]"
[ "$FETCH_RC" -ne 0 ] && FLAGS="$FLAGS [FETCH FAILED — sync state UNVERIFIED; do not trust 0/0]"
# "?" = rev-list couldn't resolve HEAD...origin/master (renamed branch/ref, unborn
# HEAD): sync state is UNKNOWN, never let it fall through to the all-clear line.
{ [ "$AHEAD" = "?" ] || [ "$BEHIND" = "?" ]; } && FLAGS="$FLAGS [SYNC STATE UNVERIFIED — ahead/behind vs origin/master unresolvable; do not trust clean]"
[ "$BEHIND" != "0" ] && [ "$BEHIND" != "?" ] && FLAGS="$FLAGS [BEHIND origin/master by $BEHIND — local state stale; apply the before-pulling protocol, do NOT auto-pull]"
[ "$AHEAD" != "0" ] && [ "$AHEAD" != "?" ] && FLAGS="$FLAGS [AHEAD by $AHEAD unpushed commit(s)]"
[ "$STATUS_RC" -ne 0 ] && FLAGS="$FLAGS [git status FAILED — dirty-tree state UNVERIFIED; do NOT trust 'tree clean', check ownership manually before ANY git op]"
# STAGED count (2026-12-01, OTTO fresh-context audit via PROME): porcelain column 1 is the
# INDEX state; anything there but a space or "?" is staged in the SHARED index, and a commit
# with no pathspec sweeps it in whoever staged it. Same flag, one more clause; no new gate.
STAGED=$(printf '%s\n' "$STATUS_OUT" | grep -c '^[^ ?]' || true)
STAGED=${STAGED:-?}   # blank = grep itself failed: keep the warning ("? STAGED"), never read as 0
STAGED_NOTE=""
[ "$STAGED" != "0" ] && STAGED_NOTE="; $STAGED STAGED in the shared index: a commit without a pathspec would sweep them in"
[ "$DIRTY" != "0" ] && FLAGS="$FLAGS [DIRTY TREE: $DIRTY path(s)$STAGED_NOTE — may be another agent's live work; check ownership before ANY git op]"
[ -n "$ENV_FLAG" ] && FLAGS="$FLAGS [env_doctor FAIL — fix/flag before citing FRED-dependent levels]"

if [ -z "$FLAGS" ]; then
    echo "[boot-banner] repo ${AHEAD}/${BEHIND} vs origin/master, tree clean, env_doctor OK (flag-not-force: nothing pulled/modified)"
else
    echo "[boot-banner FLAGS]$FLAGS (flag-not-force: nothing pulled/modified — resolve per root CLAUDE.md Git Protocol)"
fi
exit 0
