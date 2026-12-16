# Sign repair of `scripts/panel_10d.py`, 2026-12-16 (s065, PROME DOCKET line 1677)

Conditions, result and limits: `../2026-12-15_santander-loss-reader/ACCEPTANCE_3.md`. Everything here runs offline except `fetch_exhibits.py`.

| File | Use |
|---|---|
| `run_acceptance.py` | the whole acceptance run, from the repository root: `python3 AGENTS/OTTO/research/2026-12-16_sign-repair/run_acceptance.py`; output of this session in `acceptance_out.txt` |
| `replay_offline.py` | re-reads the 168 exhibits and compares every ledger cell; takes another version of the script as its argument |
| `scan_negatives.py` | the direct text scan for printed negatives; does not import the panel script; output in `scan_out.txt` |
| `exhibits_168.tar.xz` | the 168 exhibits behind the ledger as filed at the SEC (public), fetched 15:19 to 15:20 ET 12/16, with addresses and SHA-256 in `ex/INDEX.tsv`; the 14 control exhibits are among them |
| `fetch_exhibits.py` | how the archive was fetched |

**Do not archive this folder:** `panel_10d.py --selftest` reads `exhibits_168.tar.xz`.
