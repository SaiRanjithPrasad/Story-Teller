# Style: Spiritual Rap (mythology lyric video)

A rap about a deity, cut fast to painted stills, with big lyric captions. Reference: `reference.mp4`
(vertical reel supplied by the user). Only the **grammar** is reused. Never reuse its track, lyrics,
artwork, or the studio end card ("Super Good MiniMax Studios").

## Measured facts (ffprobe, ffmpeg, Whisper `small`)

- 720x1280 (9:16), 24 fps, **53.9 s**
- **86 picture changes, 87 shots, mean 0.62 s, median 0.54 s**
  (automatic detection; fast motion may count as a change, so treat these as upper figures)
- Tempo about **75 bpm** (rough estimate from the audio; may be half or double time)
- Rap vocal in English, about 185 words; lines are 1-2 s each and rhyme in pairs
- Loudness -14.2 LUFS, true peak -1.2 dBFS, loudness range 2.9 LU (dense and even)

## Structure

| Time | Job |
|---|---|
| 0-3 s | Call and answer hook: "Who's that? The man..." with a cut about every 0.8 s |
| 3-25 s | One legend per couplet: poison, the child who defies death, the river, the ten-headed king, three cities |
| 25-40 s | Who he is: "No birth, no grave, no throne, no slave" |
| 40-44 s | Questions back to the hook: "Who ends what began?" |
| 44-52 s | Chant "Har Har Mahadev" over a dancing silhouette |
| 52-54 s | Creator end card (ours: our own title or nothing) |

## Picture

- One painted, cinematic still per lyric image, filling the frame; slow push or drift.
- Mostly black or deep blue with **gold rim light** and embers. For a contrast hit, a short run of
  **white or cream backgrounds** (the river and ten-headed king lines, about 15-21 s).
- Subject in the lower two thirds, top third left empty for text.
- Ending: black dancing figure against a glowing ring, several poses on the beat.

## Text

- Classical serif capitals (Cinzel-like), bold, centred, **top of frame, about 15% down**.
- White on dark, black on light. 1-5 words, 1-2 lines, changes with the phrase.
- No captions during the closing chant.
- At 1080x1920 keep the text at y 270 or lower.

## How to use this for a new episode

1. Write rhyming couplets, one image per half line; check each legend (see `shiva-katha/CHARACTERS.md`).
2. **Make the vocal track first** with ACE-Step 1.5 (MIT, runs locally in `models/ACE-Step-1.5`), or supply
   one you have the right to use. Kokoro cannot rap. From `models/ACE-Step-1.5`:
   `uv run python ../../tools/rap_vocal.py lyrics.txt out_dir --seconds 30 --bpm 90`
   Listen to every take: names like "Shiva" and "Mahadev" can come out wrong (try respelling them).
3. Supply painted art in `characters/Spiritual Rap/` (one image per line, portrait, about 30-40).
4. Cut on the beat; end on the chant.

## Not yet measured

Exact font, text size, transition and zoom curves, beat grid.
