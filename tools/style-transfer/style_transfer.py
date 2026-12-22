"""
Free, local, diffusion-based visual style transfer for video.

SD1.5 + ControlNet (canny, for structure) + LCM-LoRA (cuts ~25 steps down to
~4-8), so it runs at usable speed on CPU-only machines. No HyperFrames Pro,
no API keys, no cloud calls.

Usage:
  python style_transfer.py --input in.mp4 --output out.mp4 \
      --style "oil painting, impressionist, thick brushstrokes" \
      --fps 8 --width 512 --steps 6 --max-frames 40

First run downloads ~5-6GB of model weights from Hugging Face (cached under
~/.cache/huggingface after that).
"""
import argparse
import os
import subprocess
import sys
import time

import cv2
import numpy as np
from PIL import Image

MODEL_ID = "stable-diffusion-v1-5/stable-diffusion-v1-5"
CONTROLNET_ID = "lllyasviel/sd-controlnet-canny"
LCM_LORA_ID = "latent-consistency/lcm-lora-sdv1-5"


def load_pipeline():
    import torch
    from diffusers import ControlNetModel, LCMScheduler, StableDiffusionControlNetImg2ImgPipeline

    print(f"Loading {CONTROLNET_ID} ...", file=sys.stderr)
    controlnet = ControlNetModel.from_pretrained(CONTROLNET_ID, torch_dtype=torch.float32)

    print(f"Loading {MODEL_ID} ...", file=sys.stderr)
    pipe = StableDiffusionControlNetImg2ImgPipeline.from_pretrained(
        MODEL_ID, controlnet=controlnet, torch_dtype=torch.float32, safety_checker=None
    )
    pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)

    print(f"Loading LCM-LoRA {LCM_LORA_ID} ...", file=sys.stderr)
    pipe.load_lora_weights(LCM_LORA_ID)
    pipe.fuse_lora()

    pipe.set_progress_bar_config(disable=True)
    return pipe


def to_canny(frame_bgr, low=100, high=200):
    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, low, high)
    edges_rgb = cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)
    return Image.fromarray(edges_rgb)


def extract_frames(video_path, work_dir, fps, width, max_frames):
    frames_dir = os.path.join(work_dir, "frames_in")
    os.makedirs(frames_dir, exist_ok=True)
    vf = f"fps={fps},scale={width}:-2"
    cmd = [
        "ffmpeg", "-y", "-i", video_path, "-vf", vf,
        os.path.join(frames_dir, "f_%05d.png"),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    files = sorted(os.listdir(frames_dir))
    if max_frames:
        files = files[:max_frames]
    return frames_dir, files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--style", required=True, help="style prompt, e.g. 'oil painting, impressionist'")
    ap.add_argument("--negative", default="blurry, low quality, distorted, watermark")
    ap.add_argument("--fps", type=float, default=8.0, help="frames/sec to process (lower = fewer frames = faster)")
    ap.add_argument("--width", type=int, default=512, help="resize width before styling (height auto, /2-safe)")
    ap.add_argument("--steps", type=int, default=6, help="inference steps (LCM: 4-8 is the sweet spot)")
    ap.add_argument("--guidance-scale", type=float, default=1.5)
    ap.add_argument("--strength", type=float, default=0.6, help="how much to deviate from the source frame (0-1)")
    ap.add_argument("--controlnet-scale", type=float, default=0.8)
    ap.add_argument("--max-frames", type=int, default=0, help="0 = all frames (can be slow); set for a quick preview")
    ap.add_argument("--seed", type=int, default=None, help="fix the seed for reproducible side-by-side comparisons")
    ap.add_argument("--work-dir", default=None)
    ap.add_argument("--keep-audio", action="store_true", help="mux the original audio back into the output")
    args = ap.parse_args()

    work_dir = args.work_dir or (os.path.splitext(args.output)[0] + "_work")
    os.makedirs(work_dir, exist_ok=True)

    print("Extracting frames...", file=sys.stderr)
    frames_dir, files = extract_frames(args.input, work_dir, args.fps, args.width, args.max_frames)
    print(f"{len(files)} frames to style at {args.fps}fps / width={args.width}", file=sys.stderr)

    pipe = load_pipeline()

    out_dir = os.path.join(work_dir, "frames_out")
    os.makedirs(out_dir, exist_ok=True)

    t_start = time.time()
    for i, fname in enumerate(files):
        in_path = os.path.join(frames_dir, fname)
        frame_bgr = cv2.imread(in_path)
        init_image = Image.fromarray(cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB))
        control_image = to_canny(frame_bgr)

        generator = None
        if args.seed is not None:
            import torch
            generator = torch.Generator().manual_seed(args.seed)

        t0 = time.time()
        result = pipe(
            prompt=args.style,
            negative_prompt=args.negative,
            image=init_image,
            control_image=control_image,
            num_inference_steps=args.steps,
            guidance_scale=args.guidance_scale,
            strength=args.strength,
            controlnet_conditioning_scale=args.controlnet_scale,
            generator=generator,
        ).images[0]
        dt = time.time() - t0

        result.save(os.path.join(out_dir, fname))
        elapsed = time.time() - t_start
        remaining = (len(files) - i - 1) * (elapsed / (i + 1))
        print(
            f"[{i+1}/{len(files)}] {dt:.1f}s/frame | elapsed {elapsed/60:.1f}min | "
            f"ETA {remaining/60:.1f}min",
            file=sys.stderr,
        )

    print("Assembling output video...", file=sys.stderr)
    styled_silent = os.path.join(work_dir, "styled_silent.mp4")
    subprocess.run(
        [
            "ffmpeg", "-y", "-framerate", str(args.fps),
            "-i", os.path.join(out_dir, "f_%05d.png"),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", styled_silent,
        ],
        check=True, capture_output=True,
    )

    if args.keep_audio:
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", styled_silent, "-i", args.input,
                "-map", "0:v:0", "-map", "1:a:0?", "-c:v", "copy", "-c:a", "aac",
                "-shortest", args.output,
            ],
            check=True, capture_output=True,
        )
    else:
        subprocess.run(["ffmpeg", "-y", "-i", styled_silent, "-c", "copy", args.output], check=True, capture_output=True)

    print(f"Done: {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
