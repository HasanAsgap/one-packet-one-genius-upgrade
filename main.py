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


def validate_entry(raw: bytes) -> str:
    """Validate the bytes just written to entry.txt.

    Returns the decoded sentence. Raises SystemExit with a clear message
    on the first failed check: the file must be valid UTF-8, at most 180
    characters, and must not end with a trailing newline.
    """
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"entry.txt is not valid UTF-8: {exc}") from exc
    if len(text) > 180:
        raise SystemExit(
            f"entry.txt is {len(text)} characters, over the 180 limit"
        )
    if text.endswith("\n"):
        raise SystemExit("entry.txt must not end with a trailing newline")
    if not text.strip():
        raise SystemExit("entry.txt is blank")
    return text


def main() -> None:
    text = SENTENCE
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"sentence is {len(text)} chars, must be 1-180")
    if text != text.strip() or not text.strip():
        raise SystemExit("sentence must not be blank or padded")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(text.encode("utf-8"))
    # Post-write verification: read the file back and fail hard if what
    # landed on disk is not byte-identical to the expected sentence.
    # A silent partial write or stray byte must never pass as success.
    with open(out_path, "rb") as f:
        written = f.read()
    expected = text.encode("utf-8")
    if written != expected:
        raise SystemExit(
            "verification failed: entry.txt does not match the expected "
            f"sentence byte-for-byte ({len(written)} bytes on disk, "
            f"{len(expected)} expected)"
        )
    # Validate the on-disk entry itself: valid UTF-8, <=180 chars,
    # no trailing newline.
    validate_entry(written)


if __name__ == "__main__":
    main()
