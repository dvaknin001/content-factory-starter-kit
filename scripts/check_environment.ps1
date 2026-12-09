# Content Factory — Windows Environment Audit Script
# Checks local hardware, GPU, transcription tools, video tools, and local AI runtimes.

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Content Factory — Environment Audit" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

Write-Host "`n[1/5] System & Disk" -ForegroundColor Yellow
$os = (Get-CimInstance Win32_OperatingSystem).Caption
Write-Host "OS: $os"
$drive = (Get-Location).Drive
if ($drive) {
    $freeGB = [math]::Round($drive.Free / 1GB, 1)
    Write-Host "Workspace Drive ($($drive.Name):): $freeGB GB free"
}

Write-Host "`n[2/5] GPU / Local AI Hardware" -ForegroundColor Yellow
$nvidia = Get-Command nvidia-smi -ErrorAction SilentlyContinue
if ($nvidia) {
    $gpuInfo = & nvidia-smi --query-gpu=name,memory.total --format=csv,noheader 2>$null
    if ($gpuInfo) {
        Write-Host "NVIDIA GPU: $gpuInfo" -ForegroundColor Green
    } else {
        Write-Host "nvidia-smi found, but no active NVIDIA GPU reported."
    }
} else {
    Write-Host "No NVIDIA GPU detected (nvidia-smi not found). Cloud API or smaller CPU models recommended."
}

Write-Host "`n[3/5] Core CLI Tools" -ForegroundColor Yellow
$tools = @("python", "node", "npm", "ffmpeg", "yt-dlp", "whisper", "whisperx", "ollama", "git")
foreach ($tool in $tools) {
    $cmd = Get-Command $tool -ErrorAction SilentlyContinue
    if ($cmd) {
        Write-Host ("  [OK]   {0,-10} -> {1}" -f $tool, $cmd.Source) -ForegroundColor Green
    } else {
        Write-Host ("  [MISS] {0,-10}" -f $tool) -ForegroundColor DarkGray
    }
}

Write-Host "`n[4/5] Python Video/Audio Libraries" -ForegroundColor Yellow
$pyCmd = Get-Command python -ErrorAction SilentlyContinue
if ($pyCmd) {
    $pyCheck = "import importlib.util; mods=['whisper','faster_whisper','whisperx','torch','cv2','scenedetect','librosa','sqlite3']; print('\n'.join(('  [OK]   ' if importlib.util.find_spec(m) else '  [MISS] ') + m for m in mods))"
    & python -c $pyCheck
} else {
    Write-Host "  Python not installed; skipping package check."
}

Write-Host "`n[5/5] Ollama Local Models" -ForegroundColor Yellow
$ollamaCmd = Get-Command ollama -ErrorAction SilentlyContinue
if ($ollamaCmd) {
    $models = & ollama list 2>$null
    if ($models) {
        $models | ForEach-Object { Write-Host "  $_" }
    } else {
        Write-Host "  Ollama installed (no models pulled yet or Ollama service not started)."
    }
} else {
    Write-Host "  Ollama not installed."
}

Write-Host "`nAudit complete." -ForegroundColor Cyan
