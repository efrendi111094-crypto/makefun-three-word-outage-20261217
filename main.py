"""Database Is Crying: a three-word production outage alert."""
import os
from pathlib import Path

ALERT_WORDS = ["Database", "Is", "Crying"]
REASON = "someone deleted prod, then asked if backups were 'a vibe'"
MAX_CHARS = 140


def build_line() -> str:
    if len(ALERT_WORDS) != 3:
        raise ValueError("alert must be exactly three words before the parenthesis")
    line = f"{' '.join(ALERT_WORDS)} ({REASON})"
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    before_paren = line.split("(", 1)[0].strip()
    if len(before_paren.split()) != 3:
        raise ValueError("exactly three words must precede the parenthesis")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if line != line.strip() or "  " in line or "\t" in line:
        raise ValueError("line must not contain stray whitespace")
    return line


def main() -> None:
    line = build_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != line:
        raise RuntimeError("read-back verification failed")
    print(written)
    print(f"chars={len(written)} words={len(written.split())}")


if __name__ == "__main__":
    main()
