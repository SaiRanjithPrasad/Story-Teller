#!/usr/bin/env python3
"""Garbled-vocal check: transcribe each take and compare it with the lyrics, line by line.
Usage: python3 tools/verify_vocal.py lyrics.txt take1.mp3 [take2.mp3 ...] --lang sa|en|te
Exit 0 only if at least one take passes. A pass is a filter, not proof: still listen to it."""
import argparse, difflib, re, subprocess, sys, unicodedata
import numpy as np
from faster_whisper import WhisperModel

def norm(s):
    s = unicodedata.normalize("NFC", s).lower()
    s = re.sub(r"[ङञणनम]्(?=[क-भ])", "ं", s)          # nasal spellings that sound alike
    s = s.replace("ः", "ह")
    return "".join(c for c in s if unicodedata.category(c)[0] in "LMN")

def decode_audio(f):   # ffmpeg, because faster-whisper's own decoder breaks with av 19
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)

def best(line, heard):
    """Share of the line found, in order, in the closest stretch of the transcript."""
    n, top = len(line), 0.0
    for size in (n - 2, n, n + 3):
        for i in range(max(1, len(heard) - size + 1)):
            m = difflib.SequenceMatcher(None, line, heard[i:i + max(1, size)], autojunk=False)
            top = max(top, m.ratio())
    return top

p = argparse.ArgumentParser(); p.add_argument("lyrics"); p.add_argument("audio", nargs="+")
p.add_argument("--lang", required=True); p.add_argument("--model", default="large-v3-turbo")
p.add_argument("--pass-mean", type=float, default=0.75); p.add_argument("--pass-line", type=float, default=0.55)
a = p.parse_args()
lines = []
for raw in open(a.lyrics, encoding="utf-8"):
    raw = raw.strip()
    if raw and not raw.startswith("[") and norm(raw) not in [norm(x) for x in lines]:
        lines.append(raw)
model = WhisperModel(a.model, compute_type="int8")
asr_lang = "hi" if a.lang == "sa" else a.lang      # Whisper is far stronger in Hindi, same script
ok = []
for f in a.audio:
    segs, _ = model.transcribe(decode_audio(f), language=asr_lang, beam_size=5, condition_on_previous_text=False)
    text = " ".join(s.text for s in segs); heard = norm(text)
    scores = [best(norm(l), heard) for l in lines]
    mean = sum(scores) / len(scores)
    bad = [(l, s) for l, s in zip(lines, scores) if s < a.pass_line]
    # the reverse direction: sounds in the take that are not in the lyrics (mumbled intros, mangled chorus)
    words, whole = text.split(), "".join(norm(l) for l in lines) * 2
    groups = [" ".join(words[i:i + 3]) for i in range(0, len(words), 3)]
    stray = [g for g in groups if norm(g) and best(norm(g), whole) < 0.7]
    share = sum(len(norm(g)) for g in stray) / max(1, len(heard))
    passed = mean >= a.pass_mean and not bad and share <= 0.10
    ok.append(passed)
    print(f"\n{'PASS' if passed else 'FAIL'}  {f}  match {mean:.0%}, {len(bad)} of {len(lines)} lines unclear, {share:.0%} not in lyrics")
    print("  heard:", text.strip()[:400])
    for l, s in bad:
        print(f"  unclear ({s:.0%}): {l}")
    for g in stray:
        print(f"  not in lyrics: {g}")
sys.exit(0 if any(ok) else 1)
