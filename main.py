#!/usr/bin/env python3
"""TRIPLE-LOCK PORTRAIT — reusable AI image formula for the make.fun bounty.

One named system locks face, style and light at once: Nadia's checkable
features (32% eye gap, left-cheek mole, widow's-peak hairline), a matte
gouache palette of four hex colours, and a 3200K key / 5600K rim at 3:1.
Slots for pose, wardrobe, camera and scene swap freely; the locks never do.
"""

import os
import re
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


def validate(text: str) -> list[str]:
    """Check the locks the formula promises, not just its block names."""
    errors = []
    if not text.strip():
        errors.append("entry is empty")
    if len(text) > 1000:
        errors.append(f"entry is {len(text)} characters, over the 1000 limit")
    for marker in ("FACE", "STYLE+LIGHT", "TEMPLATE", "3 SCENES",
                   "CHECK pass/fail", "REUSE"):
        if marker not in text:
            errors.append(f"entry missing {marker}")
    # The style lock is exactly four hex colours, each named once.
    palette = re.findall(r"#[0-9A-Fa-f]{6}\b", text)
    if len(palette) != 4 or len({c.upper() for c in palette}) != 4:
        errors.append(f"palette must hold 4 distinct hex colours, "
                      f"found {palette}")
    # Reproducibility parameters and the face/light anchors must survive
    # any edit, or the same face is no longer guaranteed.
    for anchor in ("seed 7319", "--cref face.png", "--cw 92",
                   "--sref style.png", "--sw 140", "--ar 4:5",
                   "eyes 32%", "mole left cheek 8mm", "widow's-peak",
                   "key 3200K", "rim 5600K", "3:1"):
        if anchor not in text:
            errors.append(f"entry missing lock anchor {anchor!r}")
    for slot in ("[POSE=", "[WARDROBE=", "[CAMERA=", "[SCENE="):
        if slot not in text:
            errors.append(f"template missing slot {slot}")
    return errors


def main() -> int:
    errors = validate(ENTRY.rstrip("\n"))
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write beside the target and rename, so a grader never reads a
    # half-written entry.txt if the process dies mid-write.
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
