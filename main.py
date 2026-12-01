"""Sell Ice to a Penguin in One Line — V2 entry.

Writes a single pitch line (1-199 characters) to entry.txt in the
output directory the grader provides. The pitch attacks the sale from
the warranty angle: a money-back guarantee that refunds in ice, which
turns into a pension plan at a penguin's address. No snow, cold, or
fish jokes; the humour comes from the guarantee itself.
"""

import os
import stat

PITCH = (
    "This ice comes with a money-back guarantee: if it ever melts, "
    "I refund you in full \u2014 in ice. Same cube, same price, "
    "forever. Sir, at your address, that is not a warranty, "
    "it is a pension plan."
)


def main() -> None:
    text = PITCH.strip()
    if not text or len(text) > 199:
        raise SystemExit("pitch must be 1-199 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("pitch must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
