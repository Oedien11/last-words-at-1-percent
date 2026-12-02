"""Last Words at 1 Percent — make.fun bounty entry.

Writes the phone's own last words as its battery hits 1% to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = "Forty minutes at 1%. I wasn't dying — I was just waiting for you to finally put me down. Goodbye."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
