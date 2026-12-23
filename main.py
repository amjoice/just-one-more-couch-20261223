import os
from pathlib import Path

EXCUSE = (
    'The movers on 10 swore "just one more couch" for the fourth time, '
    "so I am parked between 8 and 9 until that lie expires."
)


def render() -> str:
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= 160 or '"' == line[0]:
        raise ValueError("excuse must be one unquoted line of 1 to 160 characters")
    return line + "\n"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
