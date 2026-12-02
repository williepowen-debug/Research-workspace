#!/usr/bin/env bash
# Run-local: install one checked profile draft. Usage: install_profile.sh DESK   (from anywhere)
# Refuses unless the citation check passes. Preserves the prior body under profiles/_prior/.
set -euo pipefail
DESK="$1"; ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; cd "$ROOT"
P=AGENTS/DAEDALUS/profiles; D="$P/_drafts/${DESK}_2026-12-02"
python3 AGENTS/DAEDALUS/runs/2026-12-02_PR11/profile_draft_check.py "$DESK" | tail -1
sed -i 's/· day clock 60 days\./· day clock: 60 days./' "$D.md"
if [ -f "$P/$DESK.md" ]; then git mv "$P/$DESK.md" "$P/_prior/${DESK}_replaced-2026-12-02.md"; fi
mv "$D.md" "$P/$DESK.md"; mv "$D.evidence.tsv" "$P/_evidence/${DESK}_2026-12-02.evidence.tsv"
{ python3 AGENTS/DAEDALUS/scripts/profile_clock_check.py 2>&1 || true; } | grep -E "^\s+(OK )?$DESK:" || echo "CLOCK LINE NOT FOUND for $DESK"
echo "INSTALLED $DESK: commit $P/$DESK.md $P/_prior/${DESK}_replaced-2026-12-02.md $P/_evidence/${DESK}_2026-12-02.evidence.tsv"
