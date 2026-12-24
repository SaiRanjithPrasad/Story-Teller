# Shiva Katha: characters, series plan, workflow

Style: Indian Spiritual (see `../style reference/Indian Spiritual/STYLE.md`). Vertical 1080x1920, <60 s each.
Palette: midnight navy cosmos `#04050d -> #1b1140`, gold `#e8b04a`, orange `#e8913a`,
deity skin blue `#5b86d6 -> #1f3580`. Captions: sentence-level white serif, key terms gold `#f6d34a`.
Tone: respectful retelling; every episode opens with a 1.4 s disclaimer card. Say "the scriptures
differ" / "devotees say" where sources disagree.

## Character library (`lib/spiritual.py`, or your files in `vectors/`)

| Character | Status | Design notes (keep identical across episodes) |
|---|---|---|
| Shiva | **Reference portrait** `characters/Indian Spiritual/shiva_clam.jpeg` used as a framed band (hook + closing). A vector `shiva_seated()` exists but is not good enough yet; do not use until redrawn | Blue skin, 3 orange-gold forehead stripes + red third eye, long dark braided hair with orange bands, gold hoop earrings, crescent moon, closed calm eyes |
| Brahma | Done (`brahma()`) | Four faces (three shown), gold crowns, white beard, warm gold skin, on pink lotus, holds red Veda book |
| Rudra (child) | Done (`rudra_child()`) | Small blue child, topknot with crescent, orange stripes, big eyes, tears (`.tearL/.tearR`) |
| Vishnu | planned | Deep blue, four arms (conch, discus, mace, lotus), gold crown, yellow dhoti |
| Sati / Parvati | planned | Same face family, different dress; Sati in red, Parvati in green/gold |
| Daksha | planned | Elder king, ornate crown, stern |
| Nandi, Virabhadra, Kama | planned | as needed |

Send better art (transparent PNG/SVG, portrait orientation, 1000 px+ wide) into `characters/Indian Spiritual/`
and the video will use it instead of the drawn version.

## Series plan (each under 60 s)

1. **The Naming**: Rudra's birth/names in the Vishnu Purana; the "never born" view (DONE)
2. **The Pillar of Fire**: Brahma and Vishnu vs the endless jyotirlinga (Shiva Purana, Vidyesvara Samhita 6-9; the Linga Purana version has no lie or ketaki) (DONE)
3. **Sati and Daksha** (DONE)
4. Virabhadra and the Yajna: Shiva's wrath, Daksha's fall and goat head (art ready: Rudra wrath images; script and sources in `ep04-virabhadra/`)
5. Parvati's Tapasya (and Kama)
6. The Wedding and Kailash
(Ganga/Bhagiratha not yet researched.)

## Verifying stories
Check each script before building: first the `visvarupa` MCP server, then the Purana chapters online
(visvarupa has no Shiva, Vishnu, Linga or Bhagavata Purana). Record sources in `epNN/SOURCES.md`.

## Episode workflow (`ep01-the-naming/` is the template)

1. `script.json`: `show` (captions) and `say` (respelled for TTS, same word count)
2. `python3 make_audio.py`: Kokoro voice + Whisper alignment -> `assets/timing.json`
3. `python3 ../lib/make_music.py "<prompt>" assets/music_raw` -> mix with ffmpeg acrossfade
4. `python3 build_episode.py` -> `index.html`; `npx hyperframes check`; `snapshot`; `render`
5. `../../scripts/finalize_vertical.sh <render.mp4> "../../export/<name>.mp4"`

Sources used for Ep 1: Vishnu Purana (Rudra's names; wisdomlib/sacred-texts), Brahmanda Purana,
Puranic Encyclopaedia, Shiva/Rudra concept study (wisdomlib). The "never born / Swayambhu" view
came from secondary sources only; keep it attributed to devotees.

## Art workflow (new since Ep 3)
- Character art lives in `../characters/<style>/` (this series: `characters/Indian Spiritual/`).
- Episode 3+ composes each supplied image into a full 1080x1920 background with
  `epNN/prep_assets.py` (blurred fill + sharp feathered centre, optional crop), so landscape and
  small images fit the vertical frame. Use HTML `<img>` backgrounds, not SVG `<image>` with masks.
- Not used (rights/branding): `sati_portrait` (artist signature), `daksha_yajna_hall` (social-media graphic).
