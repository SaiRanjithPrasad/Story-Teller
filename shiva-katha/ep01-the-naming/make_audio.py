"""Voice (Kokoro) + word timings (faster-whisper) for this episode -> assets/voice.wav, assets/timing.json"""
import json, os, re, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + "/../..")
OFFSET, GAP, TAIL = 1.4, 0.5, 1.8
lines = json.load(open(HERE + "/script.json"))
k = Kokoro(f"{ROOT}/models/kokoro/kokoro-v1.0.onnx", f"{ROOT}/models/kokoro/voices-v1.0.bin")
sr = 24000; out = [np.zeros(int(sr * OFFSET))]; t = OFFSET; marks = []
for i, l in enumerate(lines):
    s, sr = k.create(l["say"], voice="bm_george", speed=0.88, lang="en-gb")
    marks.append({"start": round(t, 3), "end": round(t + len(s) / sr, 3)})
    out += [s, np.zeros(int(sr * GAP))]; t += len(s) / sr + GAP
out.append(np.zeros(int(sr * TAIL))); total = t + TAIL
sf.write(HERE + "/assets/voice_raw.wav", np.concatenate(out), sr)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", HERE + "/assets/voice_raw.wav", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", HERE + "/assets/voice.wav"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", HERE + "/assets/voice_raw.wav", "-ar", "16000", "-ac", "1", HERE + "/assets/v16.wav"], check=True)
a, _ = sf.read(HERE + "/assets/v16.wav", dtype="float32")
seg, _ = WhisperModel("small.en", compute_type="int8").transcribe(a, word_timestamps=True)
ww = [(w.word.strip(), w.start, w.end) for s in seg for w in s.words]
import difflib
norm = lambda x: re.sub(r"[^a-z]", "", x.lower())
canon = [(li, tok) for li, l in enumerate(lines) for tok in l["show"].split()]
n, m_ = len(canon), len(ww)
sim = lambda a, b: difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()
# Needleman-Wunsch: maximise similarity, gaps cost 0.25
S = np.zeros((n + 1, m_ + 1)); G = -0.25
S[:, 0] = np.arange(n + 1) * G; S[0, :] = np.arange(m_ + 1) * G
for i in range(1, n + 1):
    for j in range(1, m_ + 1):
        sc = sim(canon[i-1][1], ww[j-1][0]); sc = sc if sc >= 0.45 else -1
        S[i, j] = max(S[i-1, j-1] + sc, S[i-1, j] + G, S[i, j-1] + G)
i, j, match = n, m_, {}
while i > 0 and j > 0:
    sc = sim(canon[i-1][1], ww[j-1][0]); sc = sc if sc >= 0.45 else -1
    if abs(S[i, j] - (S[i-1, j-1] + sc)) < 1e-9 and sc > 0: match[i-1] = j-1; i -= 1; j -= 1
    elif abs(S[i, j] - (S[i-1, j] + G)) < 1e-9: i -= 1
    else: j -= 1
st = [None] * n; en = [None] * n
for a, b in match.items(): st[a], en[a] = ww[b][1], ww[b][2]
print("matched", len(match), "of", n)
for a in range(n):          # interpolate unmatched between neighbours
    if st[a] is None:
        l = max([k for k in range(a) if st[k] is not None], default=None); r = min([k for k in range(a + 1, n) if st[k] is not None], default=None)
        t0 = en[l] if l is not None else marks[canon[a][0]]["start"]; t1 = st[r] if r is not None else marks[canon[a][0]]["end"]
        gap = [k for k in range(n) if st[k] is None and (l is None or k > l) and (r is None or k < r)]
        idx = gap.index(a); d = (t1 - t0) / len(gap); st[a], en[a] = t0 + d * idx, t0 + d * (idx + 1)
res = []; c = 0
for li, (l, mk) in enumerate(zip(lines, marks)):
    words = []
    for tok in l["show"].split():
        s0 = max(st[c], mk["start"] if not words else 0); words.append({"w": tok, "s": round(s0, 2), "e": round(max(en[c], s0 + .1), 2)}); c += 1
    res.append({"show": l["show"], "start": mk["start"], "end": mk["end"], "words": words})
json.dump({"offset": OFFSET, "total": round(total, 2), "lines": res}, open(HERE + "/assets/timing.json", "w"), indent=1)
print("total", round(total, 2))
for r in res[3:4]: print([(w["w"], w["s"]) for w in r["words"]])
