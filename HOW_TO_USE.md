# Story Teller — Setup & Usage Guide

This project turns reference videos (e.g. YouTube Shorts) into editable,
re-animatable HyperFrames projects — with automated captions and voiceover.

Read `Requirement.txt` for the tool list and per-OS install commands.
This file covers project layout and the day-to-day workflow.

---

## 1. One-time setup (per machine)

Run the commands in `Requirement.txt` for your OS. In short:

| Tool | Purpose |
|---|---|
| Node.js 22+ | Runs HyperFrames |
| FFmpeg | Cutting/encoding video and audio |
| faster-whisper | Generating captions from audio |
| edge-tts | Text-to-speech voiceover |
| yt-dlp | Downloading reference videos from YouTube |
| kokoro-onnx | Free local voiceover (no HeyGen Pro needed) |
| transformers + torch (MusicGen) | Free local background music |

Verify everything installed correctly (Mac and Windows-with-Git-Bash):

```bash
bash scripts/check_setup.sh
```

It prints OK/FAIL per tool plus the fix command for any FAIL.

### Claude Code skills (one-time per machine)

The first time `npx hyperframes init` runs in this repo, it installs
HyperFrames' companion Claude Code skills globally to `~/.claude/skills`
(not just into this repo): `hyperframes`, `hyperframes-cli`,
`hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`.

Each teammate needs to run this once on their own machine so Claude Code
picks the skills up (restart Claude Code / start a new session afterward):

```bash
cd hyperframes-project
npx hyperframes init .
```

If the `hyperframes-project` folder already exists (cloned from this repo),
just run `npx hyperframes auth status` inside it to confirm the CLI works,
then open a **new** Claude Code session so the skills load.

> Note: the installer flags a couple of these skills as High/Critical risk
> per Snyk's static scan (they shell out to ffmpeg and call external APIs
> with your credentials). That's expected for a video pipeline — just don't
> run them with production API keys in your shell env unless you trust the
> skill source.

---

## 2. Project layout

```
story teller/
├── Requirement.txt        # tool list + install commands (Mac/Windows)
├── HOW_TO_USE.md           # this file
├── scripts/check_setup.sh  # verifies all tools are installed
├── raw videos/             # downloaded reference videos (yt-dlp output)
├── style reference/        # project-local reusable styles (STYLE.md each)
├── characters/             # character art, one subfolder per style (see characters/README.md)
├── tools/style-transfer/   # free local SD1.5+ControlNet video style transfer
├── export/                 # final rendered outputs (git-ignored)
├── hyperframes-project/    # blank HyperFrames project for new episodes
└── hyperframes-project-reversed/  # example: a reversed reference video
```

---

## 3. Workflow

### Step 1 — Pull a reference video

Download a YouTube video you have the right to use into `raw videos/`:

```bash
yt-dlp -f "bv*[height<=1080]+ba/best[height<=1080]" \
  -o "raw videos/%(title)s.%(ext)s" \
  "<youtube-url>"
```

**Windows note:** if you see `HTTP Error 403: Forbidden` or a
"No supported JavaScript runtime" warning, pass Node as the JS runtime
(Node ships with this project's prerequisites):

```bash
yt-dlp --js-runtimes "node:<path-to-node-exe>" -f "bv*[height<=1080]+ba/best[height<=1080]" \
  -o "raw videos/%(title)s.%(ext)s" "<youtube-url>"
```

If the download lands as `.webm`, convert to `.mp4` for best compatibility:

```bash
ffmpeg -i "raw videos/<name>.webm" -c copy "raw videos/<name>.mp4"
```

#### Instagram Reels

Same tool, same pattern — yt-dlp has a built-in Instagram extractor:

```bash
yt-dlp -o "raw videos/%(title)s.%(ext)s" "<instagram-reel-url>"
```

Notes:
- Reels sometimes need a logged-in session (private accounts, or Instagram
  rate-limiting anonymous requests). If you get an auth/rate-limit error, add:
  `--cookies-from-browser chrome` (or `edge`/`firefox`) to reuse your
  browser's logged-in Instagram session.
- **Corporate network caveat:** on a corporate network/VPN, Instagram's
  domain may be intercepted by a TLS-inspecting proxy, which breaks
  certificate validation and fails with an error like
  `SSL: CERTIFICATE_VERIFY_FAILED` or `SEC_E_UNTRUSTED_ROOT`. YouTube
  typically isn't affected the same way. If you hit this:
  - Try it on a non-corporate network (e.g. home Wi-Fi) — usually works.
  - Or ask IT whether `instagram.com` is deliberately blocked, or get the
    corporate root CA trusted by Python/curl on your machine.
  - This is a network/IT issue, not a yt-dlp or project configuration bug.

### Step 2 — Reverse, style-sample, or capture a custom style

Inside Claude Code, with the video file path ready, pick one:

- **Recreate it exactly** (frame-for-frame, editable):
  ask Claude to use the `reverse-any-video` skill on the file in `raw videos/`.
  This needs a HyperFrames Pro sign-in (HeyGen account) — it re-shoots any
  people on screen so they move/speak like the original.
- **Make a new episode in one of HyperFrames' 5 built-in styles**
  (Collage Explainer, Finance Explainer, Animated Science Explainer,
  3D Brand Explainer, 3D True Crime): ask Claude to use the `style-sampling`
  skill and name the template. These are fixed, server-managed templates —
  you can't register a new custom one into `style-sampling` itself.
- **Capture a custom style from your own reference video** (not one of the
  5 above): build a project-local style folder under `style reference/`
  instead. See `style reference/Wolf and Pig videos/STYLE.md` for the
  pattern — it holds the reference clip plus a measured grammar (shot
  lengths, cut rhythm, canvas facts) that `/hyperframes` can reuse via its
  "From a reference" workflow to make a new episode on a different topic in
  that same pacing/look. Current styles: `Wolf and Pig videos` (9:16 noir cartoon) and
  `Indian Spiritual` (16:9 cinematic mythology paintings, sentence captions),
  `Health` (9:16 3D-anatomy explainer, white/yellow caps text, 4 continuous 10 s shots),
  `Tech Explainer` (9:16 talking-head listicle, #1-#5 steps, picture cards, green/red/white text; presenter = `sai_avatar`),
  `Closed Loops` (9:16 two-voice question-and-answer skit, video card + crimson captions + marker drawings),
  `Spiritual Rap` (9:16 mythology lyric video, fast painted stills, serif capitals at the top).
  Add a new folder the same way for each style your team wants to reuse.

These build into the `hyperframes-project/` folder.

### Step 3 — Add captions / voiceover (if needed)

- Captions: faster-whisper transcribes audio, which HyperFrames turns into
  timed caption components (handled by the `media-use` skill).
- Voiceover: edge-tts (or HeyGen/ElevenLabs if you add their API keys)
  generates narration audio (also via `media-use`).
  Free local alternative: kokoro-onnx. Model files live in
  `models/kokoro/` (`kokoro-v1.0.onnx`, `voices-v1.0.bin`, git-ignored; re-download
  from the kokoro-onnx GitHub release `model-files-v1.0` on a new machine).
  Example: `Kokoro("models/kokoro/kokoro-v1.0.onnx","models/kokoro/voices-v1.0.bin")`
  then `.create(text, voice="af_heart", lang="en-us")`.
- Background music: MusicGen via `transformers` (free, local; CPU generation
  is slow, so keep clips short). Model is in `models/musicgen-small/` (2.2GB,
  git-ignored). Load with
  `MusicgenForConditionalGeneration.from_pretrained("models/musicgen-small")`
  and `AutoProcessor.from_pretrained("models/musicgen-small")`. On a new
  machine re-download with `huggingface_hub.snapshot_download("facebook/musicgen-small", local_dir=...)`.
- Optional visual restyle: `python3 tools/style-transfer/style_transfer.py
  --input in.mp4 --output out.mp4 --style "oil painting" --fps 8 --width 512`
  (first run downloads ~5-6GB of weights).

### Step 4 — Preview and render

```bash
cd hyperframes-project
npm run dev       # live preview in browser
npm run check     # validate the composition
npm run render    # render to MP4
../scripts/finalize_vertical.sh renders/<file>.mp4 "../export/<Title>.mp4"   # delivery encode
```

**Shorts/Reels rule:** the render must be exactly 1080x1920 (9:16). Keep captions and key
content inside the safe area: x 60-960, y 270-1440 (top ~14% and bottom ~25% are covered by
the YouTube/Instagram interface). In compositions put caption blocks at `top: 1215px`.
`finalize_vertical.sh` fits any source aspect (never crops; 16:9 sits on a blurred copy of itself)
and encodes H.264 High / 30fps / AAC 48k stereo with faststart for upload.

---

## 4. Running this on a new machine / with the team

1. Clone/copy this project folder (including `hyperframes-project/`).
2. Install the tools per `Requirement.txt` for your OS.
3. `cd hyperframes-project && npm install` (installs HyperFrames' local deps).
4. Run `npx hyperframes init .` once if skills haven't been installed on that
   machine yet (see §1), then start a new Claude Code session.
5. Follow the Workflow steps above.

Only `raw videos/` and large rendered files in `export/` are heavy —
consider `.gitignore`-ing them if this project goes into version control,
and sharing reference videos separately (e.g. a shared drive) instead of
committing them to git.
