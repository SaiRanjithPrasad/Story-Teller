# Style: Tech Explainer (talking-head listicle)

Project-local style profile for fast "how to get started with X" explainers: a presenter on camera,
numbered steps, and picture cards popping up over them. Reference: `reference.mp4` (Instagram Reel
`DZN1w2Aukqt`, "learn electronics / microcontrollers" roadmap, saved by screen recording).
Only the **grammar** (structure, pacing, text, colour, cards) is reused. Never reuse the original
creator's face, voice, footage, product shots or channel identity.

**The presenter in OUR videos is `sai_avatar`** (the user's avatar, file to be placed in
`characters/Tech Explainer/`). See "Presenter" below.

## Measured facts (`npx hyperframes measure probe|cuts|look`, Whisper)

- Canvas: **720x1280, 9:16** (screen recording of the reel), 30 fps, **44.8 s**, H.264 + AAC
- **21 cuts, mean shot 2.0 s, median 1.6 s, range 0.3-6.1 s.** Most "cuts" are overlay/card
  changes over one continuous background shot of the presenter at a desk, not new camera setups.
- Look: dark, moody low-key room, mean luma 64.8/255, contrast 51, **low saturation 0.27**, warmth +9
  (slightly warm); only the text and cards carry colour
- **Speech: 165 words in 44 s = ~223 words/min (very fast)**, English, one continuous voiceover from
  the presenter. Music/sfx not analysed (a screen recording; audio levels not trustworthy)

## Structure (from the 2 s overview sheet)

| Time | What is on screen | Text |
|---|---|---|
| 0-2 s | presenter looking at camera, no text (cold open) | none |
| 2-5 s | picture card of finished circuits | title: "ELECTRONICS is easier than you think" (ELECTRONICS in green) |
| 5-14 s | **#1** starter kit: product photo card, then two cards stacked | "#1", "Arduino" / "ESP32", "4x faster" in red |
| 14-24 s | **#2/#3**: tutorials (YouTube screenshot card), then circuit diagram | "Paul McWhorter" + "FREE 32hours" (green), "Simple LED" |
| 24-31 s | **#4** browser simulator: three screenshot frames in a row | "WokWi" |
| 31-40 s | books: cover card, then the actual book photo | "Hands-on ESP32 with Arduino IDE" |
| 40-44 s | **#5** first projects: 3 cards in turn | "#5", "Distance sensor with buzzer", "ESP with WebServer" |
| 44 s | call to action | `comment "INFO" and I will send you a guide` ("INFO" in green) |

Pattern: **cold open -> bold promise title -> numbered items (#1..#5), each = label + picture
card + one spoken line -> CTA keyword ("comment INFO") for a lead magnet.**

## Text grammar (estimated from frames; verify sizes with `measure ink`)

- **Two layers of text:**
  1. **Label** (top third, ~12-18% down): clean bold sans-serif (Inter/Montserrat-like), white,
     centred, 1-2 lines, ~5% of frame height. Key word in **bright green** (`~#22e05a`),
     numbers "#1 ... #5" in **red italic bold**, small emphasis like "4x faster" in red.
  2. **Subtitle** (lower third, ~75-80% down): white, medium-bold sans, 2 lines centred,
     thin black outline/shadow, changes every ~2 s with the speech (phrase-level, not word-by-word).
- Colour code: **green = key term / free / action**, red = numbering or "wow" stat, white = rest.
- Text pops in with a quick scale/fade; holds with its card, then swaps.

## Picture cards

- **Rectangular image cards** centred at 20-60% of frame height, ~65-80% of frame width, over the
  presenter. Product photos on white, screenshots with their own UI, diagrams.
- Two cards can stack (Arduino above ESP32); a big card can fill the frame for a beat
  (book photo, full-bleed) before returning to the presenter.
- Cards cut in on the phrase they illustrate and leave with the next phrase.

## Presenter

- Reference: real person, handheld/desk camera, mid-shot, looking at the work; cuts between
  glancing to camera and working with hands. **We do not copy this person.**
- **Ours = `sai_avatar`.** Until the avatar format is known, the plan is:
  - **Image avatar (PNG/JPG):** cut out and placed on a dark desk-room background, with slow
    breathing/zoom, subtle head sway, blink, and a mouth-flap layer driven by the voice loudness
    (cartoon-style lip movement, not realistic lip-sync).
  - **Video avatar (MP4 of the avatar talking):** use it as the base layer, trimmed to the voice.
  - Realistic lip-sync needs an open-source model such as Wav2Lip/SadTalker (heavy on CPU, some
    licenses are research/non-commercial). Only if you want it.
- Tell me which: image or video, and whether the face should move.

## What we can and cannot reproduce

- Fully reproducible: structure, pacing, label + subtitle text system, green/red/white colour
  code, picture-card timing, CTA, dark moody background, vertical safe area.
- Needs your input: the **picture cards** (product photos, screenshots, diagrams for each topic) and
  the **avatar**. Without them I can draw simple vector icons/diagrams.
- Voice: our Kokoro voice reads ~150-170 wpm at normal speed; the reference is ~223 wpm, so use
  `speed` 1.2 or more and a shorter script (~130-150 words for a 45 s video).
- Safe area for Shorts/Reels: our version must keep subtitles at y 1215-1375 (of 1920), i.e.
  about 65% down, higher than the reference's ~77%.

## Not yet measured

- Exact fonts, sizes, colours and positions (`measure ink` on a few frames)
- Audio: music bed, loudness, sound effects on card pops (screen recording had no reliable audio)
- Transition easing of the cards (`measure curve`)

## How to use this for a new episode

1. Pick a topic with 4-5 numbered items (a roadmap, tools list, steps).
2. Script (~140 words): hook line, "#1 ... #5" lines each with one concrete recommendation, CTA keyword.
3. Gather one picture card per item (photo/screenshot/diagram) into `vectors/` or `assets/`.
4. Build with the shared pipeline (`shiva-katha/ep01-the-naming/` is the template), using green/red/
   white text and the card timing above, with `sai_avatar` as the presenter.
5. Fact-check recommendations and name third-party products/people accurately; the CTA must only
   promise what we actually deliver.
