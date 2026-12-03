#!/usr/bin/env python3
"""Drama Queen Houseplant — one short line in the voice of a neglected houseplant.

Writes the line deterministically to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, no network, no secrets.

The line (80 characters, inside the 1-140 gate):
    You have never watered me, but you water the plastic plant beside me every week.

Why this line: the neglect is stated outright ("never watered me"), the
stakes are betrayal — the owner waters a plastic plant, a thing that
cannot even drink — and the laugh comes from that absurd precision
("every week") landing as an open accusation. One clear voice throughout:
a living plant with a genuine grievance, pointing at the fake plant
beside it. Fresh angle: the rival is not another plant, it is plastic.

Candidates considered and rejected in this session:
- "Day 47 without water: I have begun photosynthesizing out of spite."
  Strong deadpan and absurd precision, but the plastic-plant angle is
  fresher and hits betrayal (criterion 2) harder.
- "I was promised a jungle; I got a windowsill and a landlord who forgets
  I exist." Neglect clear, but the voice drifts and there is no sharp turn.
- "My soil is so dry it has filed for desert status, and you still walk
  past me every morning." Absurd precision, but the accusation is weaker
  and it is wordy.
- "If you wanted a cactus, you should have bought a cactus — I am a fern,
  and I am dying on principle." Wounded dignity, but the species detail
  narrows it and "dying on principle" is a familiar trope shape.
"""

import os
import sys

LINE = "You have never watered me, but you water the plastic plant beside me every week."

# Gate self-check: the entry must be UTF-8 text of 1 to 140 characters,
# a single line, not only white space — refuse to write anything else.
assert 1 <= len(LINE) <= 140, "line outside the 1-140 character gate"
assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
assert LINE.strip(), "line must not be only white space"
LINE.encode("utf-8")


def _clear_contents(path):
    """Remove only the contents of path, never path itself."""
    import shutil

    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or not os.path.isfile(target):
            if os.path.isdir(target) and not os.path.islink(target):
                shutil.rmtree(target)
            else:
                os.unlink(target)
        else:
            os.unlink(target)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    _clear_contents(out_dir)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
