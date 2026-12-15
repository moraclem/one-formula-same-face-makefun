[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/moraclem/one-formula-same-face-makefun/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/moraclem/one-formula-same-face-makefun/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

# One Formula, Same Face

A tiny standard-library Python program that writes a single reusable AI
image formula: a named character whose facial features, gouache palette and
two-source lighting stay fixed while pose, wardrobe, camera and scene slots
change around her. The formula shows her in three settings and ends with a
pass/fail checklist for catching drift in a render.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program creates `/output` when needed, checks the entry length against
the 1–1000 character gate, and prints the character count.
