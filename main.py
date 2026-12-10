"""One Line, One Whole Story — entry 2.

Writes a single line holding a complete tiny story to /output/entry.txt:
a character, a change, and an ending that lands.
"""

import os

STORY = (
    "For twelve years after the village emptied, the last letter carrier "
    "kept delivering letters to the empty houses, until one morning he found "
    "an envelope addressed to himself, in his dead mother's handwriting, "
    "postmarked the week she died."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
