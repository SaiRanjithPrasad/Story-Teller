#!/usr/bin/env python3
"""Rap track (vocal + beat) from your own lyrics with ACE-Step 1.5 (MIT), run locally.
Usage, from models/ACE-Step-1.5:  uv run python ../../tools/rap_vocal.py lyrics.txt out_dir [--seconds 30] [--bpm 90] [--seed 1] [--takes 2]"""
import argparse, os
from acestep.handler import AceStepHandler
from acestep.llm_inference import LLMHandler
from acestep.inference import GenerationParams, GenerationConfig, generate_music

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "models", "ACE-Step-1.5")
p = argparse.ArgumentParser(); p.add_argument("lyrics"); p.add_argument("out")
p.add_argument("--seconds", type=float, default=30); p.add_argument("--bpm", type=int, default=90)
p.add_argument("--seed", type=int, default=1); p.add_argument("--takes", type=int, default=2)
p.add_argument("--lang", default="en", help="vocal language, e.g. en, sa (Sanskrit), hi")
p.add_argument("--hq", action="store_true", help="slower: sft model, 50 steps, lyric-planning LM (clearer words)")
p.add_argument("--caption", default="hard-hitting devotional hip hop, male rapper, clear confident English rap flow, deep 808 bass, "
               "trap drums, dhol and damaru percussion, temple bells, dark cinematic strings")
a = p.parse_args()
dit = AceStepHandler()
print(dit.initialize_service(project_root=ROOT, config_path="acestep-v15-sft" if a.hq else "acestep-v15-turbo", device="mps")[0])
llm = LLMHandler()
if a.hq:
    print(llm.initialize(checkpoint_dir=os.path.join(ROOT, "checkpoints"), lm_model_path="acestep-5Hz-lm-1.7B", backend="mlx", device="mps")[0])
out = generate_music(dit, llm,
    GenerationParams(caption=a.caption, lyrics=open(a.lyrics).read(), vocal_language=a.lang, bpm=a.bpm, duration=a.seconds, thinking=a.hq, **(dict(inference_steps=50, guidance_scale=7.0) if a.hq else {})),
    GenerationConfig(batch_size=a.takes, audio_format="wav", use_random_seed=False, seeds=[a.seed + i for i in range(a.takes)]),
    save_dir=a.out)
if not out.success:
    raise SystemExit(out.error)
for x in out.audios:
    print("wrote", x["path"])
