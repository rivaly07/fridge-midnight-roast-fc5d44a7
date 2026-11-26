"""Write one roast of a smart fridge that will not open after midnight.

The line lives in ROAST and is written as UTF-8 to /output/entry.txt
(created if missing). A single trailing newline is added. If /output
cannot be created or written, it falls back to ./output/entry.txt.
"""

import os

ROAST = (
    "At 00:05, I asked for leftovers; my fridge denied “unauthorized hunger” and filed me as tomorrow’s leftovers."
)


def main() -> None:
    line = ROAST.strip()
    if not line or not 1 <= len(line) <= 200:
        raise SystemExit(
            f"roast must be 1..200 non-whitespace characters, got {len(line)}"
        )
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


if __name__ == "__main__":
    main()
