# TRIPLE-LOCK PORTRAIT

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/akdeaso/same-face-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/akdeaso/same-face-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

Entry for the [make.fun](https://make.fun) bounty
[One Formula, Same Face: A Reusable AI Image Recipe](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631):
one reusable AI image formula of at most 1000 characters that locks a
face, a style and a light across three scenes.

## The formula

```
TRIPLE-LOCK PORTRAIT: seed 7319, --cref face.png --cw 92 --sref style.png --sw 140 --ar 4:5
FACE (never edit, verbatim): Nadia, 34, oval face, eyes 32% face-width apart, straight black brows, narrow nose, full lower lip, mole left cheek 8mm under eye, widow's-peak hairline, pores.
STYLE+LIGHT (never edit): matte gouache, paper grain, palette #173F35 #E9A13B #FAF3E3 #8C4A2F only; key 3200K left 45°, rim 5600K behind-right, 3:1 contrast.
TEMPLATE: [FACE]+[STYLE+LIGHT]+[POSE=3/4 level]+[WARDROBE=rust coat]+[CAMERA=85mm]+[SCENE=tram stop].
3 SCENES, Nadia: 1 rainy tram stop, ticket, 85mm; 2 night market, laughing in steam, 35mm; 3 dawn rooftop, watering tomatoes, low angle. Mole/hairline/palette/key-left hold in all.
CHECK pass/fail: eye gap 30-34%, left mole present, nose shadow right, only 4 hex colours, 5 fingers/hand, grain not plastic — any miss=fail: redo scene, never locks.
REUSE: swap only POSE/WARDROBE/CAMERA/SCENE; new face: swap FACE+face.png, keep style/light/seed/checks.
```

994 characters. Nadia's face is pinned by checkable anchors
(eyes 32% of face-width apart, a mole 8mm under her left eye, a
widow's-peak hairline); style and light by four hex colours, a 3200K
key from the left and a 5600K rim behind-right at 3:1 contrast. Pose,
wardrobe, camera and scene are named slots with defaults, and the
checklist fails any render whose eye gap, mole, nose shadow, palette,
hands or grain drift.

## How it works

`main.py` (Python standard library only) validates the formula —
non-empty, at most 1000 characters, all six blocks present, exactly
four distinct palette hex colours, every reproducibility parameter
and face/light anchor intact, all four template slots named — then
writes it atomically to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(or `/output`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
