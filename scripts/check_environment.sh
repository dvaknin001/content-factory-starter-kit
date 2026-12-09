#!/usr/bin/env bash
# Content Factory — macOS / Linux Environment Audit Script

echo "========================================"
echo " Content Factory — Environment Audit"
echo "========================================"

echo ""
echo "[1/5] System & Disk"
uname -srm
df -h . | tail -n 1 | awk '{print "Workspace free disk: " $4}'

echo ""
echo "[2/5] GPU / Local AI Hardware"
if command -v nvidia-smi >/dev/null 2>&1; then
    nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
elif [[ "$(uname -s)" == "Darwin" ]]; then
    sysctl -n machdep.cpu.brand_string 2>/dev/null
    mem_bytes=$(sysctl -n hw.memsize 2>/dev/null || echo 0)
    mem_gb=$((mem_bytes / 1024 / 1024 / 1024))
    echo "Apple Unified Memory: ${mem_gb} GB"
else
    echo "No NVIDIA GPU detected (nvidia-smi not found)."
fi

echo ""
echo "[3/5] Core CLI Tools"
for tool in python3 python node npm ffmpeg yt-dlp whisper whisperx ollama git; do
    if command -v "$tool" >/dev/null 2>&1; then
        printf "  [OK]   %-10s -> %s\n" "$tool" "$(command -v "$tool")"
    else
        printf "  [MISS] %-10s\n" "$tool"
    fi
done

echo ""
echo "[4/5] Python Video/Audio Libraries"
PY_BIN=""
if command -v python3 >/dev/null 2>&1; then PY_BIN="python3"; elif command -v python >/dev/null 2>&1; then PY_BIN="python"; fi
if [[ -n "$PY_BIN" ]]; then
    "$PY_BIN" -c "import importlib.util; mods=['whisper','faster_whisper','whisperx','torch','cv2','scenedetect','librosa','sqlite3']; print('\n'.join(('  [OK]   ' if importlib.util.find_spec(m) else '  [MISS] ') + m for m in mods))"
else
    echo "  Python not installed; skipping package check."
fi

echo ""
echo "[5/5] Ollama Local Models"
if command -v ollama >/dev/null 2>&1; then
    ollama list 2>/dev/null || echo "  Ollama installed (no models pulled yet or service stopped)."
else
    echo "  Ollama not installed."
fi

echo ""
echo "Audit complete."
