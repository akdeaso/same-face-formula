#!/usr/bin/env python3
"""TRIPLE-LOCK PORTRAIT — reusable AI image formula for the make.fun bounty.

One named system locks face, style and light at once: Nadia's checkable
features (32% eye gap, left-cheek mole, widow's-peak hairline), a matte
gouache palette of four hex colours, and a 3200K key / 5600K rim at 3:1.
Slots for pose, wardrobe, camera and scene swap freely; the locks never do.
"""

import os
import sys

ENTRY = (
    'TRIPLE-LOCK PORTRAIT: seed 7319, --cref face.png --cw 92 --sref style.png --sw 140 --ar 4:5\n'
    "FACE (never edit, verbatim): Nadia, 34, oval face, eyes 32% face-width apart, straight black brows, narrow nose, full lower lip, mole left cheek 8mm under eye, widow's-peak hairline, pores.\n"
    'STYLE+LIGHT (never edit): matte gouache, paper grain, palette #173F35 #E9A13B #FAF3E3 #8C4A2F only; key 3200K left 45°, rim 5600K behind-right, 3:1 contrast.\n'
    'TEMPLATE: [FACE]+[STYLE+LIGHT]+[POSE=3/4 level]+[WARDROBE=rust coat]+[CAMERA=85mm]+[SCENE=tram stop].\n'
    '3 SCENES, Nadia: 1 rainy tram stop, ticket, 85mm; 2 night market, laughing in steam, 35mm; 3 dawn rooftop, watering tomatoes, low angle. Mole/hairline/palette/key-left hold in all.\n'
    'CHECK pass/fail: eye gap 30-34%, left mole present, nose shadow right, only 4 hex colours, 5 fingers/hand, grain not plastic — any miss=fail: redo scene, never locks.\n'
    'REUSE: swap only POSE/WARDROBE/CAMERA/SCENE; new face: swap FACE+face.png, keep style/light/seed/checks.\n'
)


def main() -> int:
    text = ENTRY.rstrip("\n")
    if not text.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print(f"entry is {len(text)} characters, over the 1000 limit",
              file=sys.stderr)
        return 1
    for marker in ("FACE", "STYLE+LIGHT", "TEMPLATE", "3 SCENES",
                   "CHECK pass/fail", "REUSE"):
        if marker not in text:
            print(f"entry missing {marker}", file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
