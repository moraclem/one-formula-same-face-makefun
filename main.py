#!/usr/bin/env python3
"""Write one reusable face/style/light image formula to /output/entry.txt."""
import os
import sys

ENTRY = """ONE FORMULA,SAME FACE—Mara Venn,34
FACE LOCK:oval,wide cheekbones,narrow jaw;deep-set grey-green eyes 1-eye apart;thick brows,left+2mm,scar in right;straight nose;full lower lip;olive porous skin,3mm mole L jaw;black centre-part,widow's peak.
STYLE+LIGHT:gouache,grain,no gloss;only ink#17202A,ochre#C98A2D,teal#146B66,bone#EFE3CC;3200K amber key 45° left 2:1,teal rim right;soft shadows,lifted blacks,high contrast.
TEMPLATE:[FACE+STYLE+LIGHT]+{POSE=3/4,chin level}+{WARDROBE=ochre coat}+{CAMERA=50mm eye-level waist-up}+{SCENE=bone wall};braces only;new person=swap FACE.
SCENES:1 Mara Venn,same face/mole/scar,gouache,amber L 2:1,teal rim R:dawn market.
2 Mara Venn,same face/mole/scar,gouache,amber L 2:1,teal rim R:night tram,teal scarf.
3 Mara Venn,same face/mole/scar,gouache,amber L 2:1,teal rim R:rooftop,laughing.
CHECK fail:eye spacing/colour,brow asymmetry off;mole/scar missing=drift;shadow not right,no teal rim;5th colour/gloss/noise;hands≠5 fingers.Rerun {POSE}/{SCENE} only."""


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 1000:
        print(f"entry length {len(text)} outside 1..1000", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(len(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
