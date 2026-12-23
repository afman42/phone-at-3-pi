"""Write the 3%-battery one-liner to entry.txt under MAKEFUN_OUTPUT_DIR."""

import os

ENTRY_TEXT = (
    "I'm at 3%, so pick one: I can show your boarding pass or your ex's "
    "last text, but I can't emotionally survive both."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
