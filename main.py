#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.

Writes one vivid sentence (1-180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl: toast the dry noodle block itself, in a bare pan,
before it ever touches water.

Why this one trick: toasting pasta is a real chef technique (fideo, orzo),
it costs nothing, needs nothing bought, and changes the whole bowl — the
noodles come out nutty and toasty instead of flat and instant. No egg, no
cheese, no chili oil, no second ingredient hiding behind the first.

Deterministic: the same bytes on every run. Stdlib only, no network, no
clock, no randomness.
"""

import os

SENTENCE = (
    "Toast the dry noodle block in a bare pan until its edges blister and "
    "smell like fresh bread, then boil it \u2014 the whole bowl turns nutty, "
    "toasty, almost baked."
)


def main() -> None:
    text = SENTENCE
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"sentence is {len(text)} chars, must be 1-180")
    if text != text.strip() or not text.strip():
        raise SystemExit("sentence must not be blank or padded")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(text.encode("utf-8"))


if __name__ == "__main__":
    main()
