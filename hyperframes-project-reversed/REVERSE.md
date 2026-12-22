# Reverse build notes — "Michelin Stars Were Never About Food"

Source: `raw videos/Michelin Stars Were Never About Food.mp4` (608x1078, 30fps, 104.133s,
fully hand-illustrated/animated "Wolf and Pig" noir-style short).

This was built **without HyperFrames Pro** (no HeyGen credits), per the user's request to
find a free path. That constrains what could be faithfully rebuilt — documented below.

## What's real, editable code

- **Shot timing** — all 23 cuts measured with `npx hyperframes measure cuts` (free, plain
  ffmpeg scene detection under the hood). Each shot is its own `<video>` clip with
  `data-start`/`data-duration`/`data-media-start` matching the measured cut list exactly.
- **Captions** — fully rebuilt as HTML/CSS, word-by-word, timed from a real
  `faster-whisper` (`small.en`) transcription of the audio with word-level timestamps
  (`transcript_words.json`, 233 words). This is NOT guessed timing — every caption's
  `data-start`/`data-duration` comes from the transcript. Editable: change the `<span>`
  text or the caption CSS (`.caption`, `.caption span`) and it updates everywhere.
- **Original narration audio** — kept intact as a single `<audio>` spanning the whole
  104.133s, not re-encoded or re-cut (per the reverse-any-video contract: never a
  per-shot re-extracted track).
- **Safe-zone compliance** — captions positioned per the vertical/horizontal safe-zone
  spec for TikTok/Reels/Shorts (`references/types/vertical.md`), fixed in px (not %,
  which is a CSS gotcha — percentage padding-top/bottom is computed against the
  container's *width*, not height).

## The known tradeoff: character art is original footage, not regenerated

This film is **hand-painted/animated** (`references/animated.md`'s rules apply): "the
character, the world and the camera are one picture, so the layers do not come apart."
The correct Pro workflow regenerates each shot's acting via
`npx hyperframes media-use generate --type video ...`, which costs HeyGen credits.

Since we're avoiding Pro entirely, each shot's visual background is the **original
footage itself**, cropped to its measured time range and muted (not regenerated, not
redrawn). This means:

- The character animation/art is NOT independently editable — it's the source clip.
- Only the caption layer and audio are true, swappable "code" layers.
- This is a deliberate scope tradeoff for a $0 rebuild, not a bug.

## Original burned-in captions

The source video has its own burned-in word captions in roughly the same screen band as
where our new captions needed to sit, which doubled the text when both were visible.
Fixed with `#original-caption-mask` — a `backdrop-filter: blur(22px) brightness(0.6)`
band (top:755px, height:150px) layered above the shot clips and below the new captions,
hiding the original text without touching the footage itself. This is why render uses
the slower full-screenshot capture path (`backdrop-filter` isn't supported by the fast
draw-image capture).

## Check status

`npx hyperframes check` — **0 errors**. Remaining non-blocking warnings:
- 1 lint: `composition_file_too_large` (256 timed elements in one file — cosmetic)
- 1 layout: `outside_safe_zone` for "COUNTRIES" at 75.2s (right edge, one long word,
  one moment — left as-is after two rounds of margin/font tuning)
- 130 craft: `line_unread` (captions on screen under the 2s "readable" floor) — this
  matches the original's own rapid-fire pacing in its fast-cut montage section
  (15–22s); per the reverse-any-video contract, keep what the original itself does
  even when `check` flags it.

## Output

`out.mp4` — 608x1078, 30fps, 104.133s, h264/aac, rendered locally (no cloud/Pro render).
