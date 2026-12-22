# Style: Indian Spiritual

A reusable style profile for new episodes in the "Indian mythology, cinematic AI
paintings + sentence captions" grammar, via HyperFrames' "from a reference" workflow
(`/hyperframes` -> `references/look.md` -> "From a reference"). Project-local, not a
registered `style-sampling` template.

Reference: `Why Mahadev Became Mahakal.mp4` (YouTube `klF_OzJMXWk`, "Why Mahadev Became
Mahakal | The Ujjain Story"). Only this film's **grammar** is reused: pacing, caption
treatment, colour, framing. Never reuse its footage, voice, art, or the "Sanatan Legends AI"
watermark/identity.

**Content care:** this is devotional/mythological material. New episodes must follow the same
respectful tone and carry the same kind of disclaimer card (see Opening). Do not depict deities
mockingly.

## Measured facts (`npx hyperframes measure probe|cuts|look`)

- Canvas: **1920x1080, 16:9 landscape**, 24 fps, duration 1073.9 s (17 min 54 s), AV1 + Opus
- **273 hard cuts, 274 shots**. Mean shot 3.9 s, median 4.65 s, min 0.06 s, max 10.1 s
- Cut density by section (avg seconds per shot):

  | Section | Cuts | Avg shot |
  |---|---|---|
  | 0-60 s (opening) | 23 | 2.6 s |
  | 60-300 s | 53 | 4.5 s |
  | 300-600 s | 72 | 4.2 s |
  | 600-900 s (battle/climax) | 88 | 3.4 s |
  | 900-1074 s (resolution) | 37 | 4.7 s |

- Longest holds: 10.1 s (at 231 s, 689 s, 968 s), 8.2 s (at 32 s), 7.7 s (at 742 s)
- Rhythm: opening is the fastest (~2.6 s/shot), a hard-cut every ~4-5 s through the telling,
  speeding to ~3.4 s/shot for the battle, then relaxing for the closing blessing. One new
  AI-painted image per sentence of narration, so cuts follow the sentence boundaries.
- Look: mean luma 63/255 (dark), contrast 46, saturation 0.46 (moderate-rich), B&W share
  1% (essentially all colour), warmth +12.7 (warm-leaning overall)

## Structure (from the 45 s overview sheet)

1. **0-1 s: disclaimer card.** Pure black, centred white serif text block (AI-generated,
   devotional/educational, respect for religious sentiment, feedback welcome).
2. **~1-8 s: establishing shot with a location title** burned in large (e.g. "AVANTIKA (UJJAIN)")
   over a wide temple-city painting.
3. **Body: one cinematic painting per sentence**, hard cuts, character close-ups and
   wide battle/temple scenes alternating.
4. **Close:** sages praying, then the deity's blessing portrait.

## Visual grammar (estimated from sampled frames, not yet measured with ROI tools)

- **Palette:** deep midnight navy / teal-blue shadows, with **gold and amber light** as the
  warm accent (rim light, sparks, temple gold, divine glow). Villain accent: **violet/purple
  glowing eyes and aura**; demons have blue-grey skin with ornate gold armour. Deity: blue skin,
  white ash stripes (tripundra), rudraksha beads, matted hair.
- **Lighting:** high contrast, volumetric light shafts, fog/smoke, embers and floating sparks;
  moonlit or firelit night scenes dominate. Backgrounds are dark so subjects glow.
- **Framing:** heroic low-angle or tight close-ups of the face/torso, centred or
  rule-of-thirds subject, wide establishing shots of temples and mountains. Shallow depth
  of field with blurred crowds/armies behind.
- **Rendering:** photoreal fantasy AI painting (dense detail, ornate jewellery/armour),
  not flat illustration.
- **Motion within a shot:** slow push-ins / drifts on the stills, with particle/ember overlays.
  (Not yet measured; verify with `measure curve|energy` before copying numbers.)

## Captions (estimated; measure with `measure ink` before relying on exact sizes)

- **Sentence-level subtitles, not word-by-word.** 1-2 lines, centred, near the bottom
  (baseline about 87% down the frame).
- Font: classical **humanist serif** (Garamond/Cormorant-like), white, regular weight,
  roughly 4% of frame height, thin dark shadow for legibility, no box.
- **Key words highlighted in yellow/gold** (names, places and concepts such as *Avantika*,
  *Mahakal*, *adharma*, *penance*, *wind*, *sun*, *rain*). Roughly 1 in 6-8 words.
- Caption changes with each cut/sentence and persists for the whole shot.

## Overlays

- **Channel watermark** ("Om" symbol + wordmark) semi-transparent, repeated in the left-centre
  and upper-right of the frame. For our own episodes use our own mark, never the original's.
- Location/title cards at scene introductions, large serif, white with slight glow.

## Audio (not measured)

Narration, music and sfx were not analysed. Before building: run `measure events --map`
and `transcribe`, then fill in voice pace (words/min), music bed level vs voice, and
whether ambience/impacts accompany battle cuts.

## Not yet measured (fill in before using this for a new episode)

- Exact caption font size, y-position and highlight colour (`measure ink`, `measure look` on ROI)
- Transition types other than hard cut (any dissolves/flashes: see `not_cuts` in the cuts JSON)
- In-shot camera moves (zoom speed and easing via `measure curve`)
- Narration pace, music/sfx design

## How to use this for a new episode

1. Point `/hyperframes` at this folder's reference video and `STYLE.md`.
2. Follow "From a reference" in `references/look.md`; fill the "not yet measured" list first.
3. Our toolchain has no image generator. Options for visuals: (a) HyperFrames Pro
   `media-use generate` for images; (b) supply your own painted/AI stills per sentence;
   (c) the local `tools/style-transfer` is for restyling video, not generating these paintings.
   Be explicit about which route when starting; vector drawings will not match this photoreal look.
4. Plan 1 image per narration sentence, hard cuts on sentence boundaries, ~2.6 s/shot in the
   first minute, ~4 s/shot after, ~3.4 s/shot at the climax.
5. Keep captions sentence-level at the bottom with gold-highlighted key terms, add the
   disclaimer card as frame 0, and use our own watermark.
