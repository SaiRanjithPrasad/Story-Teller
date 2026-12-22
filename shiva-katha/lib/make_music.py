"""Usage: python3 make_music.py "<prompt>" out_prefix  -> out_prefix0.wav, out_prefix1.wav (30s each, MusicGen small)"""
import sys, os, torch, soundfile as sf
from transformers import AutoProcessor, MusicgenForConditionalGeneration
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
prompt, prefix = sys.argv[1], sys.argv[2]
p = AutoProcessor.from_pretrained(f"{ROOT}/models/musicgen-small")
m = MusicgenForConditionalGeneration.from_pretrained(f"{ROOT}/models/musicgen-small")
sr = m.config.audio_encoder.sampling_rate
for i, seed in enumerate([11, 29]):
    torch.manual_seed(seed)
    inp = p(text=[prompt], padding=True, return_tensors="pt")
    with torch.no_grad():
        a = m.generate(**inp, do_sample=True, guidance_scale=3, max_new_tokens=1500)
    sf.write(f"{prefix}{i}.wav", a[0, 0].numpy(), sr); print("done", i, flush=True)
