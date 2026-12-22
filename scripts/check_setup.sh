#!/usr/bin/env bash
# Verifies every tool in Requirement.txt is installed. Run: bash scripts/check_setup.sh
ok=1
chk(){ if eval "$2" >/dev/null 2>&1; then printf "  OK   %s\n" "$1"; else printf "  FAIL %s  -> %s\n" "$1" "$3"; ok=0; fi; }
echo "Story Teller setup check"
chk "Node 22+"        'node -e "process.exit(+process.versions.node.split(\".\")[0]>=22?0:1)"' "install Node 22+ (brew install node)"
chk "HyperFrames CLI" '(cd hyperframes-project && npx --yes hyperframes@0.10.60 --version)' "needs network on first run"
chk "FFmpeg"          'ffmpeg -version'            "brew install ffmpeg"
chk "yt-dlp"          'yt-dlp --version'           "brew install yt-dlp"
chk "faster-whisper"  'python3 -c "import faster_whisper"' "pip3 install faster-whisper"
chk "edge-tts"        'python3 -c "import edge_tts"'       "pip3 install edge-tts"
chk "kokoro-onnx"     'python3 -c "import kokoro_onnx,soundfile"' "pip3 install kokoro-onnx soundfile"
chk "MusicGen deps"   'python3 -c "import transformers,torch,soundfile,numpy"' "pip3 install transformers torch soundfile numpy"
[ $ok = 1 ] && echo "All good." || { echo "Fix the FAIL lines above."; exit 1; }
