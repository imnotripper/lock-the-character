[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/imnotripper/lock-the-character/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/imnotripper/lock-the-character/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

# Lock the Character, Lock the Look

One reusable AI-video formula (990 characters, limit 1000) that keeps an
original character — Pip, a fox courier — identical from shot to shot.
Built for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

## The formula

> LOCKED LOOK — Pip, fox courier. Anchors in every prompt, verbatim: "Pip, round face, amber bob, teal scarf, cream satchel, 3-head proportions, flat 2D, palette E88B3A/146B66/FFF3E0".
> 1) Reference sheet: front/side/back, 6 expressions, 4 poses, style frame = REF.
> 2) Shot: [anchors]+[one action]+[locked wide/medium/close, slow push]+[soft noon, warm rim]. Negative: "outfit/face change, extra limbs, text, morphing".
> 3) Continuity: same seed per scene; REF as image reference (LoRA 0.7 if supported); wardrobe/satchel/props/background fixed; one variable per shot; cut on action, match eyeline.
> 4) Sound: one voice (pitch +2, 150wpm); dialogue first, animate to it; lip-sync check p/b/m; ambience -28LUFS, music -18, SFX on beats.
> 5) QC: reject scarf/satchel/palette drift; denoise, interpolate 24fps, upscale 2x last; 1080x1920 H.264 CRF16, -14LUFS.
> 6) Fix: face drift=raise REF weight; outfit change=restate anchors, lower motion; sync off=re-time audio; flicker=lock seed, calmer camera.

## Why it works

- **Anchors, verbatim, every prompt** — identity is restated, never assumed;
  the palette hex codes pin colour drift before it starts.
- **All six blocks the brief asks for** — reference sheet, shot template,
  continuity, sound/lip-sync, QC/export, troubleshooting — each one line,
  each with checkable defaults (seed, LoRA 0.7, 150wpm, CRF16, -14LUFS).
- **Reject rules, not vibes** — scarf/satchel/palette drift is a hard reject
  at QC, and every common failure has a one-line fix in block 6.
- **Reusable** — swap Pip's anchors for any original character; the pipeline
  (REF → shot → continuity → sound → QC → fix) stays identical.

## Run it

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt, validates length + blocks
```

MIT licensed.
