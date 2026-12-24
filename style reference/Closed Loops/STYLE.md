# Style: Closed Loops (two-voice skit that demonstrates its own point)

A question-and-answer skit where every line answers something and raises the next question, with
hand-drawn diagrams building under the speakers. Reference: `reference.mp4` (Instagram Reel, saved
by the user). Only the **grammar** is reused. Never reuse the creators' faces, voices, footage,
handle, follow card or their example story.

## The technique (what the reel teaches)

Open a loop (make the viewer think "wait, what?"), answer it, and make the answer open the next
loop. Repeat until the end.

## Measured facts (ffprobe, ffmpeg, Whisper `small`)

- 720x1280 (9:16), 30 fps, **56.3 s**
- **23 picture switches, mean shot ~2.3 s.** Switches follow who is speaking.
- **185 words, ~200 words/min**, two speakers, English, almost no pauses
- Loudness -14.2 LUFS integrated, true peak -0.6 dBFS

## Structure

| Time | Job | Layout |
|---|---|---|
| 0-3 s | Hook question: "How do you make a video that's scientifically impossible to scroll past?" | full screen |
| 3-5 s | Name the answer: "Open and close loops." (closed circle vs open circle) | explainer |
| 5-21 s | Explain it, with the doubter asking "What does that mean?" | explainer |
| 21-24 s | Doubter: "Can you give me an example?" | full screen, red "?" over head |
| 24-46 s | Example story, one clue per line, each followed by the listener's question | explainer |
| 46-52 s | Reveal the trick: "Every line answered something and gave you something to wonder about." | explainer, phone checklist |
| 52-56 s | "If you stay to the end, it worked on you too." + follow CTA | full screen, follow card |

## Layout (at 720x1280; multiply by 1.5 for 1080x1920)

- **Explainer layout:** off-white radial background (`~#e8e9e4`, lighter centre).
  - Speaker video in a rounded card: x 80-640, y 127-634, radius ~18, soft shadow.
  - Caption below the card, centred at y ~708.
  - Drawing zone below: y ~800-1200.
- **Full-screen layout:** speaker fills the frame, caption at mid-frame. Used for the hook, the
  turn to the example and the ending.

## Text and colour

- Bold grotesque sans (Helvetica/Inter-like), ~56 px at 720 wide, 1-4 words per caption.
- Black `#111` on the off-white layout; white with shadow on full screen.
- **One accent, crimson `~#c01030`**, on the loaded word ("loops", "curious", "Vegas", "scroll").
- Drawing labels: tiny, grey, widely spaced capitals ("CLOSED", "OPEN", "2 DAYS", "AIRPORT").

## Drawings

- Thick rough-edged black marker shapes, flat, with crimson for whatever is unresolved.
- Vocabulary: stick-figure silhouettes on a ground line, speech bubble, "?" and "!", open ring
  (the loop, stays spinning at the edge during the example), one object per clue (car, plane,
  ring), phone with "LINE 1 ... QUESTION" rows as the recap.
- Each drawing appears on the word it illustrates. In the example the ground line stays and the
  objects slide across it.

## Script recipe

1. Hook question with a big claim.
2. Two-or-three-word answer.
3. Doubter asks what it means; explain in short lines.
4. Doubter asks for an example; tell a story one clue at a time, each clue raising a question.
5. Show that it just worked on the viewer; CTA.

## Adapting it for our videos

- Safe area: at 1080x1920 keep captions and key drawings within y 270-1440. The reference's
  drawing zone goes down to ~y 1800, so shrink the card and move everything up.
- Presenters: we need two speakers. Use our own avatars/characters and two Kokoro voices.
- Voice: run Kokoro at about speed 1.2 to approach the reference pace.
- Keep claims honest: "scientifically impossible to scroll past" is the reel's hype, not a fact.

## Not yet measured

Exact font, drawing animation easing, sound effects and music bed.
