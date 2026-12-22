# Style: Health (3D anatomy explainer, vertical)

Project-local style profile for short health/anatomy explainers. Reference: `Health reference.mp4`
(Instagram Reel `Dg_96BgyEQA`, account "dailyhealthdoseo", topic: how one rice grain can cause
choking). Only the **grammar** (pacing, text, colour, structure) is reused. Never reuse the
original footage, account identity or watermark.

**Content care:** health claims must be checked against a reliable medical source before publishing.
Every episode needs a "general information, not medical advice" line in the description (and a
disclaimer card if the topic is about treatment, emergencies or medication).

## Measured facts (`npx hyperframes measure probe|cuts|look`)

- Canvas: **1080x1920, 9:16**, 30 fps, **40.13 s**, VP9, audio present
- **Only 3 hard cuts, at 10.0 s, 20.1 s and 30.1 s**: four continuous ~10 s shots. Cuts land on exact
  10 s boundaries, which suggests the picture is four ~10 s AI-generated video clips joined end to end.
  Inside each clip the 3D camera moves continuously (push-in, pull-back, morphing between views).
- Look: mean luma 90.6/255 (mid-bright), contrast 49, saturation 0.51, no B&W, **warmth +31.5**
  (warm flesh tones against a cool teal ground)
- Audio: no intelligible narration. A Whisper pass returned only filler, so treat the audio as
  **music + sound effects** (not measured further)

## Structure (from the 2 s overview sheet)

| Time | Shot | On-screen text |
|---|---|---|
| 0-4 s | Hook: macro view down the throat, a rice grain falling | "1 RICE GRAIN = DANGER!" (DANGER in yellow) |
| 4-10 s | Pull back to a transparent torso, airway glowing cyan | "WINDPIPE \| FOOD PIPE" with leader line |
| 10-20 s | Zoom to the epiglottis, food passing | "EPIGLOTTIS", then "SAFE SWALLOWING" |
| 20-30 s | The flap stays open, grain enters the airway, red alarm | "FLAP STAYS OPEN", then red tag "CHOKING HAZARD" |
| 30-40 s | Brain lights up, lungs glow, back to full body | "BRAIN ALERT", "COUGH REFLEX", "DON'T TALK WHILE EATING" |

Pattern: **danger hook -> where it happens -> the mechanism -> what goes wrong -> the body's
response -> one takeaway rule.** About 11 text states in 40 s (a new one every 3-5 s).

## Visual grammar (estimated from sampled frames)

- **Render style:** photoreal 3D medical visualization. Translucent glass-like body shell, cutaway
  anatomy (sagittal sections), glossy pink-red tissue, pale grey-blue cartilage.
- **Palette:** dark teal / petrol-blue ground (`~#0a3a4a`), warm pink-red anatomy, **cyan** for
  airflow and "safe" signals, **red** (+ red vignette and particles) for danger, **gold/yellow
  glow** for brain/neural activity.
- **Camera:** slow continuous moves, macro-to-wide pull-backs, one subject per shot, subject
  centred in the upper two thirds; empty lower third for text.
- **Effects:** glowing paths (cyan airflow), red pulse and sparkling particles at the hazard
  moment, golden neural lines, soft vignette.

## Text grammar (estimated; verify with `measure ink` before copying sizes)

- **Heavy condensed/semi-condensed sans-serif, ALL CAPS**, roughly 4-6% of frame height.
- **White text with the key word in yellow** (~`#f6d70a`), thick dark outline/shadow.
- **Two kinds of text:** (1) *title/state text*, 1-3 words, centred high (~15-25% down) or low
  (~75-80% down); (2) *labels* with a thin white leader line pointing at the organ, e.g.
  "WINDPIPE | FOOD PIPE".
- **Alarm tag:** white caps on a solid **red rounded box** ("CHOKING HAZARD").
- **Entrance:** word-by-word highlight sweep (yellow fills across the word as it is spoken/shown),
  then holds 3-5 s; the next state replaces it with a quick fade.
- Safe area: text stays inside roughly x 60-960, y 270-1440.

## Watermark note

A small four-point **sparkle** sits at the lower-right of many frames, the kind of mark added by
some AI video generators. We never copy it; use our own mark, or none.

## What we can and cannot make with the current toolchain

The signature look (photoreal 3D anatomy with a moving camera) needs a **video generator**
(HyperFrames Pro `media-use generate`, Veo/Runway-type tools) or a **3D pipeline** (e.g. Blender
with licensed anatomy models). Neither is installed, so locally we can build the same *grammar*
(structure, pacing, text, colours, glow/alarm effects) around **2D illustrated anatomy**:

1. **Supplied images** (you add anatomy art or generated stills to `vectors/`; I animate them with
   push-ins, glows, labels and the red-alarm treatment).
2. **Vector anatomy diagrams** drawn in code: simplified but clean (throat, lungs, brain).
3. **Image/video generation** through a paid or Pro route (needs your decision and credits).

## Not yet measured

- Exact font, size, colours and positions of the text (`measure ink`)
- Music and sound-effect design (loudness curve, hits at the hazard moment)
- Camera move speeds/easings (`measure curve`)
- Whether the 10 s joins use any transition (the cuts report no flashes or whips)

## How to use this for a new episode

1. Pick the topic and verify the facts from a medical source; write a ~40 s script in the
   structure above (danger hook -> where -> mechanism -> failure -> body response -> rule).
2. Break it into four ~10 s beats and 10-12 short text states (1-3 words each).
3. Decide the visual route (supplied art, drawn vector, or generated).
4. Build with the shared pipeline (`shiva-katha/ep01-the-naming/` is the template), using this
   palette: teal ground, cyan/red/gold effects, white + yellow caps text.
