"""One Line: The Fridge at Midnight entry (v1 draft).

Draft candidate: leftovers labelled for lunch as a trap set by past self.
Kept for revision; v2 will pick the sharper twist.
"""

import os

TEXT = (
    "At midnight, I opened the fridge and found the leftovers labeled "
    "\"for lunch\"; my past self has started setting traps."
)

LIMIT = 280


def check(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
