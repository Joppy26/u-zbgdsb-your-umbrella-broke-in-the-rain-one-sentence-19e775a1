import os
from pathlib import Path

ENTRY = "I did a hundred drizzles without complaint, but that sideways gust at the bus stop flipped me inside out and, honestly, retiring into that puddle beat your 9am meeting."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1
    assert "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
