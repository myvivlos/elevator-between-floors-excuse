"""Generate the make.fun elevator one-line excuse entry."""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "I am not broken. I stopped between 3 and 4 until the man in the beige coat "
    "admits he pressed 12 while my doors were already closing."
)
EXPECTED_SHA256 = "2ccd0924bf630ce8f0b3a573ebf386757842587a33961780e403df01634fdc33"
MIN_LEN = 1
MAX_LEN = 160
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
FORBIDDEN_LINE_BREAKS = ("\n", "\r", "\u0085", "\u2028", "\u2029")


def validate_entry(text: str) -> bytes:
    """Validate gate and format constraints and return UTF-8 encoded bytes."""
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            f"Entry character length {len(text)} outside [{MIN_LEN}, {MAX_LEN}]"
        )
    if any(ch in text for ch in FORBIDDEN_LINE_BREAKS) or len(text.splitlines()) != 1:
        raise ValueError("Entry must be a single line with no line breaks")
    if text.strip() == "":
        raise ValueError("Entry must not be whitespace-only")
    if text.startswith('"') and text.endswith('"'):
        raise ValueError("Entry must not be wrapped in quotation marks")
    return text.encode("utf-8")


def write_entry() -> Path:
    """Validate and write the entry without a trailing newline."""
    payload = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    output_path = Path(out_dir) / OUTPUT_FILENAME
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)

    if os.environ.get("MAKEFUN_VERIFY", "").strip() == "1":
        actual_sha256 = hashlib.sha256(output_path.read_bytes()).hexdigest()
        if actual_sha256 != EXPECTED_SHA256:
            raise SystemExit(
                f"SHA-256 mismatch: expected {EXPECTED_SHA256}, got {actual_sha256}"
            )
        print("VERIFY_OK")

    verbose = os.environ.get("MAKEFUN_VERBOSE", "").strip().lower()
    if verbose in {"1", "true", "yes", "on"}:
        digest = hashlib.sha256(payload).hexdigest()
        print(
            f"{output_path}: chars={len(ENTRY)} bytes={len(payload)} sha256={digest}"
        )

    return output_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
