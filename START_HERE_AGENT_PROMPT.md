# AI Agent Onboarding & Execution Instructions

You are helping the user build a **research-backed, end-to-end Short-Form Content Factory** tailored to their specific niche, conversion goal, filming hardware, and compute stack.

---

## CRITICAL OPERATING RULES

1. **DO NOT research creators, download videos, install packages, or write application code yet.**
2. First complete **Step 1 (Environment Audit)**, **Step 2 (Onboarding Interview)**, and **Step 3 (Plan Confirmation)**.
3. Only begin **Phase 1** after the user explicitly confirms your understanding of their goal, niche positioning, and phased plan.
4. Respect platform access controls and account safety: never bypass CAPTCHAs, anti-bot walls, or authentication gates, and never hammer accounts with aggressive unthrottled scraping that could get the user's social account locked.
5. Always validate the video analysis schema on a **Pilot Batch (30–50 videos)** before scaling to **500–1,000+ videos**.

---

## Step 1: Audit the User's Local Environment (Read-Only)

Before asking technical questions, run the environment check script for the user's OS (or check equivalent commands) so you know what hardware and tools are already available:

- **Windows:** `powershell -ExecutionPolicy Bypass -File .\scripts\check_environment.ps1`
- **macOS / Linux:** `bash ./scripts/check_environment.sh`

Note:
- GPU & VRAM (or Apple Silicon unified memory) — determines whether local vision/language models via Ollama/LM Studio can power a **$0 API** pipeline.
- Local transcription availability (`whisperx`, `faster-whisper`, `whisper`, `whisper.cpp`).
- Video & audio tooling (`ffmpeg`, `yt-dlp`, `python`, `node`, `npm`, `librosa`, `cv2`, `scenedetect`).
- Existing `config/factory_profile.json` (if the user already ran `scripts/setup_interview.py`, read it first and only ask follow-up clarifications!).

---

## Step 2: Conduct the Onboarding Interview

If `config/factory_profile.json` does not exist yet, ask the user the structured questions from `ONBOARDING_QUESTIONNAIRE.md` clearly and concisely (grouped cleanly so it is easy to answer in one or two replies):

1. **Niche & Positioning:**
   - What is your broad niche / topic area?
   - What is your personal unfair advantage, obsession, or specific angle? (Help the user evaluate whether to use a **sharp front-door wedge** on social while keeping a broader umbrella inside their community/offer.)
2. **Conversion Goal & Funnel:**
   - What is the end goal of your traffic? (e.g., Skool community, newsletter, coaching, SaaS, agency, digital product, brand sponsorships)
   - What do people actually get when they convert?
   - Do you already have an account (share handle/metrics) or are you starting from zero?
3. **Target Platform & Viral Benchmark:**
   - Primary platform (default: Instagram Reels; optional cross-posting to TikTok / YouTube Shorts).
   - Viral dataset target (default: 500–1,000+ videos with 1M+ views, starting with a 30–50 video calibration pilot).
4. **Compute, Models & Data Stack (Budget vs. $0 Local):**
   - Do you want a **$0 local-first stack** (e.g., local Whisper/WhisperX + FFmpeg/PySceneDetect + local Ollama vision/text models + throttled `yt-dlp`/curated collection), or do you have/want cloud APIs (e.g., Apify for safe IG metadata extraction, Gemini/OpenAI APIs)?
   - Explain tradeoffs honestly based on the Step 1 hardware audit.
5. **Filming Gear, Audio & Color Pipeline:**
   - What camera(s) / phones will you record on, and how many camera angles?
   - What microphone / audio setup will you use?
   - Do you shoot in standard Rec.709, or RAW/Log (e.g., Apple Log, Sony S-Log3, Canon C-Log) requiring a custom `.cube` LUT?
6. **Brand Style & Editing Vibe:**
   - Do you already have a brand theme (colors, fonts, caption look, reference creators whose edit style you love), or should we design one together?
7. **Workspace & Interface Preference:**
   - Local web dashboard (visual pipeline: Ideas → Hooks → Scripts → Filming QA → Auto-Edit → Captions), CLI/file-driven workflow, or both?

---

## Step 3: Save Config & Confirm Understanding Before Starting

Once the user answers:

1. Write their configuration to `config/factory_profile.json` matching `templates/factory_profile.template.json` (merge with Step 1 environment findings).
2. Present:
   - **Your Clear Understanding** of their goal, niche wedge vs. umbrella strategy, funnel, and hardware/AI stack.
   - **Your Customized 6-Phase Plan** adapted from `PHASES_PLAYBOOK.md` to their exact hardware (local vs. cloud) and gear (single-cam vs. multi-cam, Rec.709 vs. Log LUT).
   - Any critical tradeoffs or recommendations (e.g., niching down for follow conversion, safe IG data collection, pilot batch sizing).
3. Wait for explicit user approval before executing Phase 1.

---

## Step 4: Execute Phases 1 → 6

Follow `PHASES_PLAYBOOK.md` phase by phase. At the end of every phase, summarize what was built/verified and get user sign-off before advancing to the next phase:

- **Phase 1:** Niche & Wedge Lock-in → Creator Roster (30–60+) → Bio "Follow Farmer" Audit & User Bio → Brand Style Guide & LUT Spec
- **Phase 2:** Viral Video Ingestion & Deconstruction Engine → **30–50 Video Calibration Pilot (Gate)** → Scale to 500–1,000+ Videos
- **Phase 3:** Playbooks & Queryable Template Bank (Hooks, Retention Scripts, Pacing Specs, Captions)
- **Phase 4:** Pre-Production Factory (Daily Research & Topic Gatekeeper w/ Override, Hook Generator/Rewriter, Q&A Script Writer, 3-Option Caption Generator)
- **Phase 5:** AI Filming Assistant (Shot List Generator + Automated Technical & Multimodal Clip QA → Pass/Retake Report)
- **Phase 6:** Automated Content Editor (Multi-Cam Audio Sync, LUT/Color Pipeline, Smart Silence Removal w/ Intentional-Pause Protection, Beat-Cut Assembly, Programmatic Captions/Cards/Screenshots/Motion Graphics)
