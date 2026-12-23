import os
from pathlib import Path

EXCUSE = (
    'The movers on 10 said "just one more couch" for the fourth time, '
    "so I am staying between 8 and 9 until that lie expires."
)


def main() -> None:
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= 160:
        raise ValueError("excuse must be 1 to 160 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
