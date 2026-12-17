import os
from pathlib import Path

ENTRY = (
    "Formula: [Name]—noticed [verified detail on their page/process]; "
    "could [specific fix] add [number]% [metric] in a [minutes]-minute look? "
    "Example: Maya—noticed Northwind checkout hides guest pay below login; "
    "could moving it up add 8% completed orders in a 10-minute look?"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
