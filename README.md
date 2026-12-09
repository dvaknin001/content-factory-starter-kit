# Content Factory Starter Kit

A portable, AI-ready blueprint and onboarding kit to build your own research-backed, end-to-end **Short-Form Content Factory** on your local machine — tailored to **your niche, your funnel, your camera gear, and your compute stack**.

---

## What This Builds

A two-layer system engineered to turn viral short-form attention into followers and conversions (Skool community, newsletter, product, agency, SaaS, etc.):

1. **Intelligence Layer (Reverse-Engineering Engine)**
   - Sharp niche positioning & vetted creator roster
   - **500–1,000+ viral videos (1M+ views)** broken down by:
     - **Visual + Spoken Hook** (exact words, exact timestamps, and exact on-screen visuals simultaneously)
     - **Script & Retention Mechanics** (why viewers keep watching after stopping the swipe)
     - **Pacing & Visual Rhythm** (cut frequency, angle switches, motion graphics, B-roll, cards, screenshot overlays)
   - **Bio Reverse-Engineering** → build your "follow farmer" profile bio
   - **Caption Reverse-Engineering** → hook-driven, conversion-focused post captions (zero filler)
   - **Brand Style & Optional LUT** → consistent visual identity and color grading

2. **Production Pipeline (The Content Factory)**
   1. **Daily Niche Research & Topic Gatekeeper** (AI pitches daily high-value topics, or scores your idea with override support)
   2. **Hook Generator** (creates visual + spoken hooks from proven templates, or rewrites your draft hook)
   3. **Research-Backed Script Writer** (short Q&A → full script with research rationale behind every beat)
   4. **AI Filming Assistant** (shot-by-shot filming guide + automated clip review with Pass/Retake feedback)
   5. **Automated Content Editor** (multi-cam sync, dead-air removal keeping intentional pauses, LUT/color match, beat-synced cuts, captions, B-roll, motion graphics, card & screenshot overlays)
   6. **Caption Generator** (3 voice-matched options per post based on niche research)

---

## Quick Start (2 Minutes)

### Option A: Use With an AI Coding Assistant (Recommended)
Works with **Antigravity**, **Claude Code**, **Cursor**, **Windsurf**, or **Codex**:

1. Unzip or copy this entire folder into a new project folder on your machine (e.g., `Content-Factory/`).
2. Open that folder in your AI assistant.
3. Send this exact first message:

> Read `START_HERE_AGENT_PROMPT.md` and `PHASES_PLAYBOOK.md`, check my local machine environment, and walk me through the onboarding setup before building or researching anything.

Your AI will inspect your hardware/tools, ask you the onboarding alignment questions, save your personalized config, and propose your tailored 6-phase plan before starting Phase 1.

### Option B: Run the Standalone Setup Wizard First
If you prefer to fill out your profile before opening an AI assistant:

1. Check what tools & GPU you already have:
   - **Windows (PowerShell):** `powershell -ExecutionPolicy Bypass -File .\scripts\check_environment.ps1`
   - **macOS / Linux:** `bash ./scripts/check_environment.sh`
2. Run the interactive onboarding interview (Python 3.9+, no dependencies required):
   - `python scripts/setup_interview.py`
3. This creates `config/factory_profile.json` and prints a ready-to-paste kickoff prompt for your AI assistant.

---

## Included Files

| File | Purpose |
|---|---|
| `START_HERE_AGENT_PROMPT.md` | Master instructions for your AI assistant (enforces interview-first, pilot-gated execution) |
| `ONBOARDING_QUESTIONNAIRE.md` | Human-readable version of every discovery question and why it matters |
| `PHASES_PLAYBOOK.md` | Complete 6-phase architecture, database schemas, and pipeline specifications |
| `templates/factory_profile.template.json` | JSON schema storing your niche, funnel, hardware, stack, and brand config |
| `scripts/check_environment.ps1` | Windows hardware & tool audit (GPU, Python, Node, FFmpeg, yt-dlp, Whisper, Ollama) |
| `scripts/check_environment.sh` | macOS/Linux hardware & tool audit |
| `scripts/setup_interview.py` | Interactive CLI onboarding wizard that generates your `config/factory_profile.json` |
