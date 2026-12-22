import json

SHOTS = [
    {"start": 0, "end": 3.933},
    {"start": 3.933, "end": 7.867},
    {"start": 7.867, "end": 11.167},
    {"start": 11.167, "end": 15},
    {"start": 15, "end": 16},
    {"start": 16, "end": 17.2},
    {"start": 17.2, "end": 17.4},
    {"start": 17.4, "end": 18.1},
    {"start": 18.1, "end": 18.367},
    {"start": 18.367, "end": 18.533},
    {"start": 18.533, "end": 19.233},
    {"start": 19.233, "end": 19.5},
    {"start": 19.5, "end": 20.533},
    {"start": 20.533, "end": 21.7},
    {"start": 21.7, "end": 21.767},
    {"start": 21.767, "end": 21.867},
    {"start": 21.867, "end": 21.933},
    {"start": 21.933, "end": 39.467},
    {"start": 39.467, "end": 47.8},
    {"start": 47.8, "end": 49.7},
    {"start": 49.7, "end": 52.233},
    {"start": 52.233, "end": 87.067},
    {"start": 87.067, "end": 104.133},
]

VIDEO_SRC = "Michelin%20Stars%20Were%20Never%20About%20Food.mp4"

with open("transcript_words.json") as f:
    words = json.load(f)

shot_html = []
for i, s in enumerate(SHOTS):
    dur = round(s["end"] - s["start"], 3)
    shot_html.append(
        f'      <video class="clip shot" muted playsinline\n'
        f'        src="{VIDEO_SRC}"\n'
        f'        data-start="{s["start"]}" data-duration="{dur}"\n'
        f'        data-media-start="{s["start"]}"\n'
        f'        style="position:absolute; inset:0; width:100%; height:100%; object-fit:cover; z-index:1"></video>'
    )

caption_html = []
for i, w in enumerate(words):
    start = w["start"]
    # extend to the next word's start (or its own end if it's the last word / a gap follows)
    next_start = words[i + 1]["start"] if i + 1 < len(words) else w["end"]
    end = min(next_start, w["end"] + 0.35)
    dur = round(max(end - start, 0.08), 3)
    text = w["word"].strip().upper().replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    if not text:
        continue
    caption_html.append(
        f'      <div class="clip caption" data-start="{round(start,3)}" data-duration="{dur}">{text}</div>'
    )

body = "\n".join(shot_html) + "\n\n" + "\n".join(caption_html)

with open("index.html") as f:
    content = f.read()

marker_start = "      <!-- Shots rebuilt from the original, one at a time, per measure cuts.\n           Never the original's full frame -- each shot is its own HTML. -->"
# tolerate the curly apostrophe-free comment we wrote
import re
content = re.sub(
    r"      <!-- Shots rebuilt from the original.*?-->",
    body,
    content,
    flags=re.S,
)

with open("index.html", "w") as f:
    f.write(content)

print(f"Wrote {len(SHOTS)} shot clips and {len(caption_html)} caption words")
