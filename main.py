import os
from pathlib import Path

ENTRY = (
    "In 200 metres, turn left. I've told everyone you're avoiding "
    "exactly where you are."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
