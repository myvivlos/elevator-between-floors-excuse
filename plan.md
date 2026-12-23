# Plan: make.fun Entry — Elevator One-Line Excuse

## 1. Objective, Judge Criteria & Gate

- **Bounty**: *The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors*
- **Slug**: `u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83` (`program/v1`)
- **Objective**: Build a deterministic, Python 3 stdlib-only entrypoint (`main.py`) that validates and writes the locked final one-line excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), along with a compliant `README.md` carrying make.fun's live badges.
- **Blind rounds & scoring**: 3 blind rounds at cutoffs `2026-12-23T08:05:00Z`, `2026-12-23T16:05:00Z`, and final `2026-12-24T00:05:00Z`. No dev score/rank is displayed during blind rounds; only the single latest submission (or an explicitly selected final submission) counts.

### Locked Final Output Line (Do Not Modify)

```text
I am not broken. I stopped between 3 and 4 until the man in the beige coat admits he pressed 12 while my doors were already closing.
```

- **Length**: `132` characters / `132` UTF-8 bytes (pure ASCII, no trailing newline)
- **SHA-256**: `2ccd0924bf630ce8f0b3a573ebf386757842587a33961780e403df01634fdc33`

### Gate Requirements

- Grader executes `python3 -P -s /bot/main.py` (twice for determinism verification).
- Output file `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) must be valid UTF-8, `1..160` characters, and not whitespace-only.
- Format: one clean line of English in the elevator's first-person voice, no title, no quotation marks wrapping the whole line, no trailing explanation, and no trailing newline (`\n`).

### Judge Criteria (Pairwise, Deadpan Comedy Club Booker — Ordered)

1. **First-person elevator excuse**: *"Have the elevator itself speaking in the first person, as a one-line excuse for stopping between floors."*
2. **Concrete petty grudge**: *"Be concrete and image-rich about this elevator's own petty grudge"* (specific floor, hated button, or passenger).
3. **Machine voice**: *"Sound like a real, specific machine talking"* (elevator cadence/complaints rather than a human comedian's gag).
4. **Late punchline**: *"Land its punchline in the back half of the line."*
5. **Clean single line**: *"Stay one clean line as asked"* (`<= 160` characters; no title, wrapping quotes, or explanation).

---

## 2. File Scope

### Files to Create / Touch
- `plan.md` *(created in PLAN phase)* — this execution plan.
- `main.py` *(new)* — Python 3 stdlib-only generator writing `entry.txt`.
- `README.md` *(new)* — populated from make.fun's official `how_to_submit.readme_template` for `u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83`, preserving all three live SVG badges:
  - `https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg`
  - `https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/{owner}/{repo}/rank.svg`
  - `https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/{owner}/{repo}/reward.svg`
  - Replace `{owner}`, `{repo}`, `{description}`, `{run}`, and `{referral_code}` before committing (never substitute static `img.shields.io` badges; confirm `{owner}`/`{repo}` against the target GitHub remote—likely `myvivlos/entry-elevator`).

### Protected Files (Do Not Touch)
- `LICENSE`
- `.makefun/` (including `.makefun/owner.json`)
- `.gitignore` (already ignores `out/`)

---

## 3. Design of `main.py`

- **Dependencies**: Python 3 standard library only (`hashlib`, `os`, `pathlib`). Compatible with `python3 -P -s /bot/main.py` (no `sys.path` CWD injection, no user site-packages, no external packages, no network/randomness).
- **Constants**:
  - `ENTRY`: exact 132-character locked line above.
  - `MIN_LEN = 1`, `MAX_LEN = 160`
  - `DEFAULT_OUTPUT_DIR = "/output"`
  - `OUTPUT_FILENAME = "entry.txt"`
- **Validation (`validate_entry(text: str) -> bytes`)**:
  - Enforce `MIN_LEN <= len(text) <= MAX_LEN` (Unicode character count).
  - Enforce single line with no line breaks (`"\n"`, `"\r"`, `"\u0085"`, `"\u2028"`, `"\u2029"` forbidden; `len(text.splitlines()) == 1`).
  - Enforce non-whitespace content (`text.strip() != ""`) and no accidental outer wrapping quotes (`not (text.startswith('"') and text.endswith('"'))`).
  - Encode strictly to UTF-8 (`payload = text.encode("utf-8")`) and return `payload`. Raise `ValueError` on any violation.
- **Output writing**:
  - Resolve target directory from `os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR`.
  - Ensure directory exists via `Path(out_dir).mkdir(parents=True, exist_ok=True)`.
  - Write exact UTF-8 bytes without a trailing newline via `(Path(out_dir) / OUTPUT_FILENAME).write_bytes(payload)`.
- **Verbose logging (`MAKEFUN_VERBOSE`)**:
  - Silent by default so standard runs emit no noise.
  - When `os.environ.get("MAKEFUN_VERBOSE", "").strip().lower() in {"1", "true", "yes", "on"}`, print output path, character/byte length, and SHA-256 hex digest to stdout (e.g., `out/entry.txt: chars=132 bytes=132 sha256=2ccd0924bf630ce8f0b3a573ebf386757842587a33961780e403df01634fdc33`).

---

## 4. Sequential Execution Steps

1. **Implement `main.py`** at `/home/mika/workspace/vivlos/misc/makefun/entry-elevator/main.py` per Section 3 using the exact locked `ENTRY` constant.
2. **Create `README.md`** at repo root using make.fun's official `readme_template` for `u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83`, filling `{owner}`, `{repo}`, `{description}`, `{run}` (`MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py`), and `{referral_code}`.
3. **Run local verification commands**:
   ```bash
   # Clean run with grader flags
   rm -rf out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py

   # Byte count, newline count, and SHA-256 verification
   wc -c out/entry.txt
   wc -l out/entry.txt
   sha256sum out/entry.txt

   # Strict UTF-8 / length / no-newline / exact-content assertion
   python3 -P -s -c '
   import hashlib
   from pathlib import Path
   expected = "I am not broken. I stopped between 3 and 4 until the man in the beige coat admits he pressed 12 while my doors were already closing."
   raw = Path("out/entry.txt").read_bytes()
   text = raw.decode("utf-8")
   assert text == expected
   assert 1 <= len(text) <= 160 and len(raw) == 132
   assert b"\n" not in raw and b"\r" not in raw
   assert text.strip() != ""
   assert hashlib.sha256(raw).hexdigest() == "2ccd0924bf630ce8f0b3a573ebf386757842587a33961780e403df01634fdc33"
   print("GATE_OK")
   '

   # Verbose mode + determinism check (second run must match byte-for-byte)
   MAKEFUN_VERBOSE=1 MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
   sha256sum out/entry.txt
   ```
4. **Audit repo hygiene & protected files**:
   ```bash
   git status --short
   git diff -- LICENSE .makefun .gitignore
   ```
   Confirm only `plan.md`, `main.py`, and `README.md` are new/modified, `out/` is ignored, and no `__pycache__/` remains.
5. **Pre-submit check (when publishing)**: verify GitHub remote & `repo_about` metadata, run make.fun kit `check` if present, commit and push ahead of the target blind-round cutoff (`2026-12-23T08:05Z`, `16:05Z`, or final `2026-12-24T00:05Z`).

---

## 5. Definition of Done

All conditions below must hold quantitatively:

- `MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py` exits `0` and produces `out/entry.txt`.
- `wc -c out/entry.txt` equals `132` (`1 <= chars <= 160`, UTF-8 bytes == `132`).
- `wc -l out/entry.txt` equals `0` (zero `\n` / `0x0a` bytes and zero `\r` / `0x0d` bytes in `out/entry.txt`).
- `sha256sum out/entry.txt` equals `2ccd0924bf630ce8f0b3a573ebf386757842587a33961780e403df01634fdc33`.
- `MAKEFUN_VERBOSE=1 MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py` prints length (`132`) and SHA-256 (`2ccd0924bf630ce8f0b3a573ebf386757842587a33961780e403df01634fdc33`) while leaving `out/entry.txt` byte-identical.
- Repeated runs produce identical SHA-256 output.
- `README.md` includes all three live make.fun SVG badge URLs for `u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83` with zero unreplaced `{owner}` or `{repo}` placeholders.
- `git diff -- LICENSE .makefun .gitignore` is empty and no build artifacts (`out/`, `__pycache__/`) are tracked.

---

## 6. Failure Risks & Rollback

### Risks & Mitigations
| Risk | Impact | Mitigation |
| --- | --- | --- |
| Trailing `\n` or `\r\n` written to `entry.txt` | Alters byte count/hash; violates no-newline requirement | Write raw bytes via `Path.write_bytes()` and assert `b"\n" not in raw and b"\r" not in raw`. |
| Runtime error under `python3 -P -s /bot/main.py` | Gate fails (`Valid = 0`) | Use stdlib only (`hashlib`, `os`, `pathlib`); verify locally with `-P -s`. |
| Unset/empty `MAKEFUN_OUTPUT_DIR` or missing target dir | `FileNotFoundError` in sandbox | Fallback to `/output` when unset/empty; always run `mkdir(parents=True, exist_ok=True)`. |
| `repo_readme` check failure (unfilled `{owner}`/`{repo}` or static shields.io badge) | Submission rejected at intake (422) or snapshot check | Use official `readme_template` live badge URLs and confirm actual GitHub `{owner}/{repo}` before commit. |
| Accidental edits to `LICENSE`, `.makefun/`, `.gitignore` | Ownership/license check failure | Explicitly verify `git diff -- LICENSE .makefun .gitignore` is empty before committing. |
| Submitting too close to blind-round cutoff | Grade finishes after cutoff; entry skipped for that round | Push and submit with buffer before `2026-12-23T08:05Z`, `16:05Z`, or final `2026-12-24T00:05Z`. |

### Rollback Procedure
- **Uncommitted changes**: remove generated files (`rm -rf main.py README.md out __pycache__`) and restore any accidental edits with `git checkout -- LICENSE .makefun .gitignore`.
- **Committed locally (pre-push)**: reset cleanly to the initial baseline commit (`git reset --hard fa35966`).
- **Already pushed / submitted**: revert with `git revert HEAD` or submit a fixed commit (within the 5/UTC-day quota); if an earlier graded submission should stand as final, pin it via `node cli/makefun.mjs final u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83 <submission_id>` before `2026-12-24T00:05:00Z`.
