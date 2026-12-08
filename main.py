"""One line of advice for a fresh start."""

from pathlib import Path

LINE = (
    "Start smaller than your pride wants: one kept promise today "
    "is how a new life learns to trust you."
)


def validate(line: str) -> str:
    """Guard the gate: 1-120 UTF-8 characters, one sentence, real text."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # One sentence: a single terminal period, at the end.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    text = validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
