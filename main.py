"""Write the one-line entry to the output file and print it."""

import os
from pathlib import Path

LINE = (
    "I hardcoded the exchange rate as a placeholder in March; "
    "Finance closed three quarters against it, so correcting it now "
    "would restate nine months of revenue."
)


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        path = Path(configured)
        if configured.endswith(".txt"):
            return path
        return path / "entry.txt"
    return Path("/output/entry.txt")


def main():
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
