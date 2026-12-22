# Vector library (drop your files here)

Put your own SVG artwork in these folders. I will use them in the videos instead of
(or alongside) the characters I draw in code.

```
vectors/
├── characters/    one SVG per character (and per pose/expression if you have them)
├── props/         trishul, damaru, lotus, Vedas, moon, Ganga stream, Nandi ...
└── backgrounds/   Kailash, cosmos, temple, forest, fire pillar ...
```

## File naming (so I can find and reuse them)

`<character>_<pose-or-expression>.svg`, all lowercase, underscores, no spaces:

- `shiva_seated.svg`, `shiva_bust.svg`, `shiva_standing.svg`
- `brahma_lotus.svg`, `rudra_child_crying.svg`, `parvati_bust.svg`, `sati_standing.svg`
- props: `trishul.svg`, `damaru.svg`, `crescent_moon.svg`
- backgrounds: `kailash_night.svg`, `cosmos.svg`

## Tips for files that animate well

- **SVG only** (also fine: transparent PNG). Export with a transparent background.
- Same canvas size for the same character's poses (e.g. 1000x1000), so they swap cleanly.
- If you want parts to move (blinking, tears, hand), keep them as **separate named groups/layers**
  (e.g. `eyes`, `mouth`, `tears`, `jata`) and keep the names when you export.
- Plain shapes and gradients are best. Avoid embedded fonts and live text (convert text to outlines).
- Keep each file under about 2 MB.

Tell me when files are in and I will check them, list what I found, and wire them into the
next episode.
