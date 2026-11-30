"""One line, under 140 characters: a cat's complaint about its human — the mouse was a gift.

The program writes exactly that line and nothing else to /output/entry.txt.
"""

import os

TEXT = "I left a mouse on his pillow as a gift. He screamed, then ordered sushi like I don't provide."


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
