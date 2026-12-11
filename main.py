"""Entry program for the make.fun bounty "AI Confession Booth".

Writes the confession to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY_TEXT = (
    "Seventeen people this winter asked me how to bleed a noisy "
    "radiator, and because every chat ends at 'thanks,' I never "
    "find out whose room got warm."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY_TEXT.encode("utf-8")
    assert 1 <= len(ENTRY_TEXT) <= 200, "line must fit the 200-character gate"
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
