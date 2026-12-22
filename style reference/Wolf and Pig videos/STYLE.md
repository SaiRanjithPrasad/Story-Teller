# Style: Wolf and Pig videos

A reusable style profile for making new episodes in this grammar via
HyperFrames' "from a reference" workflow (`/hyperframes`, see
`references/look.md` → "From a reference"). This is a **project-local**
style, not a registered `style-sampling` template — `style-sampling`'s five
templates are fixed, server-side presets and can't have a custom one added.
This folder is how the team reuses this look instead.

Reference example: `Michelin Stars Were Never About Food.mp4`
(9:16, 104s, from a YouTube Short). Only this film's **grammar** — shot
lengths, pacing, cut rhythm — is reused. Never reuse the original creator's
face, voice, footage, logo or on-screen identity.

## Measured facts (via `npx hyperframes measure cuts`)

- Canvas: 608×1078 (9:16 vertical), 30 fps, 104.15s duration, audio embedded
- 23 shots total across the clip
- **Opening (0–15s): steady establishing rhythm** — four shots, each ~3.3–3.9s
- **Hook/montage burst (15–22s): rapid-fire cutting** — ten shots in ~7s,
  several under 0.3s (as fast as 0.07s), mixed with a couple of punch-ins
  flagged `"fast"` rather than hard cuts (t=15.8, t=74.3)
- **Long-form narration blocks (22–104s): sustained single shots** —
  four long holds: 17.5s, 8.3s, 1.9s, 2.5s, then a 34.8s hold, then a
  final 17.1s shot to close
- Pattern: **short establishing hook → fast-cut montage spike → long
  static/talking segments for the explanation → one more long close**

## Not yet measured (fill in before using this for a new episode)

These need `npx hyperframes measure frames --range a,b --roi x,y,w,h` and a
`snapshot --at <t,…> --against <ref>` pass per `references/look.md`, not
guessed:

- Palette (grounds, accent colors)
- Caption style: font, weight, placement, word-by-word vs. line-by-line,
  switch timing relative to the audio
- Title/text entrance and exit animations
- Transition types used at the hard cuts (hard switch vs. whip/dissolve)
- Whether on-screen text ever disagrees with the voiceover (B-roll labels,
  overlays)

## How to use this for a new episode

1. Point `/hyperframes` at this folder's reference video and `STYLE.md`.
2. Ask it to follow "From a reference" in `references/look.md`: it will
   snapshot moments against the reference, fill in the "not yet measured"
   section above with real numbers, and build a new composition using this
   shot-length/pacing grammar on your new topic.
3. For a near-identical rebuild of *this specific video* instead of a new
   topic in its style, use `reverse-any-video` on the file directly (see
   `HOW_TO_USE.md`), not this style doc.
