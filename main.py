#!/usr/bin/env python3
"""Best AI Video Formula for Animation — entry program.

Writes one formula text (995 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network access; writes only to MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

ENTRY = (
    "FORMULA: Milo the Orange Cat and the Rain Lantern.\n"
    "SHEET: Milo = small orange tabby, big green eyes, blue knitted scarf, round face, short tail. Seed 42, ref still milo.png.\n"
    "TEMPLATE: \"Pixar-style 3D, 9:16, 24fps, soft warm light. [SHEET] {action}, {camera}, motion {m}/10.\"\n"
    "CHAIN: Pika 2.2 image-to-video (seed 42, motion 3, 5s clips) > ElevenLabs voice Milo-warm > Suno piano 72 BPM > CapCut 1080x1920.\n"
    "STEPS: 1 lock sheet+seed 2 render still 3 animate 4 add voice/SFX/music 5 cut 6 drift-check vs milo.png; re-render on drift.\n"
    "SOUND: one voice per character; rain loop -18 dB under piano; Milo meows only as Milo-warm.\n"
    "S1: Milo walks through gentle rain, lantern unlit, slow dolly-in, motion 3.\n"
    "S2: lantern flares warm gold, rain turns to sparkles, static wide, motion 2.\n"
    "S3: Milo shares light with friends under one umbrella, slow push-in, motion 3.\n"
    "CARRY-OVER: end every scene on a still; start the next from that still with the same sheet, seed 42, voice and music stem; never retype Milo."
)


def validate_entry(text: str) -> None:
    """Fail loudly if the formula breaks the bounty gate (UTF-8 text of
    1 to 1000 characters, not only white space) instead of submitting
    a bad entry."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, must be 1-1000")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
