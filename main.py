"""The Midnight Toast Recipe Contest — make.fun entry program.

Writes a single short toast recipe (one slice of bread, at most four
ordinary pantry ingredients) to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The recipe: crunchy peanut butter, honey, chilli flakes and lemon on one
thick slice of white bread — a salty-sweet-warm toast with a slow chilli
tingle, ready in three minutes with no pan and no special equipment.
"""

import os
import sys

ENTRY = (
    "One thick slice of white bread, toasted until the edges crisp. "
    "Spread on a spoonful of crunchy peanut butter, drizzle a teaspoon "
    "of honey, scatter a pinch of chilli flakes, and finish with a "
    "squeeze of lemon. Salty, sweet and warm, with a slow tingle at "
    "the end \u2014 three minutes, no pan, eaten standing at the counter."
)


def main() -> int:
    """Write ENTRY to $MAKEFUN_OUTPUT_DIR/entry.txt, verifying the gate."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 600 or not ENTRY.strip():
        print("entry fails the 1-600 character gate", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            print("read-back mismatch", file=sys.stderr)
            return 1
    if os.path.getsize(path) != len(ENTRY.encode("utf-8")):
        print("read-back byte size mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
