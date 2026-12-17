"""make.fun entry: Works on My Machine — The Funniest One-Line AI Excuse."""

import os

LINE = (
    "My machine and I have a deal: it runs the code, "
    "I don't ask how, and the README is the only thing either of us "
    "will sign under oath."
)

assert len(LINE) <= 280, "entry exceeds the 280-character limit"
assert len(LINE.encode("utf-8")) <= 140, "entry exceeds 140 bytes"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
