"""One Line: The Fridge at Midnight entry.

Final (v2): swapped the lunch-trap draft for the milk-note twist — the
expiry-date pun lands faster, stays in the exact midnight scene, and
avoids the stock sad-light / snack-raid / diet-vow moves. 104 of 280
characters, one sentence.
"""

import os

TEXT = (
    "At midnight, I opened the fridge and found a note on the milk: "
    "\"You're not the only one past your date.\""
)

LIMIT = 280


def check(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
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
