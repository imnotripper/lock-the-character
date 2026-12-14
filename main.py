#!/usr/bin/env python3
"""Lock the Character, Lock the Look — entry emitter.

The deliverable is one reusable AI-video formula (<= 1000 characters) that
keeps an original character identical across shots: anchors, reference
sheet, shot template, continuity, sound, QC/export, troubleshooting.

Running this file writes the formula verbatim to entry.txt inside
MAKEFUN_OUTPUT_DIR (fallback /output) after validating the two hard
rules: total length <= 1000 characters, and all six numbered blocks
present.
"""

import os
import sys
from pathlib import Path

FORMULA = """LOCKED LOOK — Pip, fox courier. Anchors in every prompt, verbatim: "Pip, round face, amber bob, teal scarf, cream satchel, 3-head proportions, flat 2D, palette E88B3A/146B66/FFF3E0".
1) Reference sheet: front/side/back, 6 expressions, 4 poses, style frame = REF.
2) Shot: [anchors]+[one action]+[locked wide/medium/close, slow push]+[soft noon, warm rim]. Negative: "outfit/face change, extra limbs, text, morphing".
3) Continuity: same seed per scene; REF as image reference (LoRA 0.7 if supported); wardrobe/satchel/props/background fixed; one variable per shot; cut on action, match eyeline.
4) Sound: one voice (pitch +2, 150wpm); dialogue first, animate to it; lip-sync check p/b/m; ambience -28LUFS, music -18, SFX on beats.
5) QC: reject scarf/satchel/palette drift; denoise, interpolate 24fps, upscale 2x last; 1080x1920 H.264 CRF16, -14LUFS.
6) Fix: face drift=raise REF weight; outfit change=restate anchors, lower motion; sync off=re-time audio; flicker=lock seed, calmer camera."""

MAX_CHARS = 1000
BLOCK_MARKERS = ("1)", "2)", "3)", "4)", "5)", "6)")


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("formula is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"formula is {len(text)} chars, limit is {MAX_CHARS}")
    # Blocks must appear in order 1..6, not just exist somewhere.
    pos = -1
    for marker in BLOCK_MARKERS:
        found = text.find(marker, pos + 1)
        if found == -1:
            raise ValueError(f"formula is missing block {marker} (or out of order)")
        pos = found


def main() -> int:
    validate(FORMULA)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(FORMULA + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(FORMULA)} chars, 6/6 blocks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
