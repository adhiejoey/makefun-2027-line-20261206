# Session — Builder Notes (One Line, 2027)

Bounty: `u-coral-puffin-64-5894-one-line-2027-20187d89` — "One Line, 2027",
$2, deadline 2026-12-06 21:00 WIB (2026-12-06T14:00:00Z). Free, open.
Local repo: `~/workspace/make-fun/batch-1206-morning/makefun-2027-line-20261206`
GitHub repo (coordinator creates): `adhiejoey/makefun-2027-line-20261206`.

## Steps taken

1. Downloaded the kit from
   `https://make.fun/c/u-coral-puffin-64-5894-one-line-2027-20187d89/kit`
   → `kit.tar.gz`, extracted to `kit/`.
2. Read `kit/RULES.txt` in full. Gates that decide everything:
   - `/output/entry.txt` must be UTF-8 text, 1–200 characters, not only
     whitespace. Only a valid entry goes before the judge.
   - One sentence predicting Bitcoin, gold or AI in 2027; judge compares
     pairs on boldness first, then wit, then punchiness, then memorability.
   - Program runs in a sandbox with no network; everything it runs must be
     in the repo. Stdlib-only Python (no PIL/numpy/requests).
3. Wrote `entry.txt` (v1, 123 chars), `main.py` (stdlib copier + fail-fast
   gate guard: ≤200 chars, one line, exactly one sentence, no hedge words),
   `STRATEGY.md`, `README.md`, `LICENSE` (MIT), `.gitignore`.
4. `git init`, commit 1 = initial build.
5. One real revision of `entry.txt` (v2, 134 chars — see STRATEGY.md),
   commit 2 = revision (needed for the `thinking_revised` check).
6. Rehearsal from a fresh copy: `python3 -P -s main.py` with an empty
   `MAKEFUN_OUTPUT_DIR`, CWD repo root → exit 0, output byte-identical
   with `entry.txt`. (Results in the handoff report.)
7. Curl-checked all three make.fun badge URLs in the README (HTTP 200).

## Handoff to coordinator

- DO NOT push / submit from this session — coordinator's job.
- Repo is git-initialised with 2 commits; HEAD sha in the report.
- `main.py` writes to `$MAKEFUN_OUTPUT_DIR` or `/output` when unset.
- `entry.txt` has no trailing newline; `main.py` reproduces it byte-identical.
- `kit/` and `kit.tar.gz` are git-ignored (reference material, not entry code).
