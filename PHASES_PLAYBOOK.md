# Content Factory — 6-Phase Engineering Playbook

This playbook defines the exact phased architecture, data schemas, and quality gates for building a research-backed Content Factory.

---

## Directory Architecture

```text
factory/
├── config/
│   └── factory_profile.json      # Niche, funnel, hardware, stack, brand rules
├── database/
│   └── content_factory.db        # SQLite database (creators, videos, hooks, scripts, beats, captions)
├── research/
│   ├── creators/                 # Creator roster + profile/bio audits
│   ├── raw_videos/               # Downloaded pilot & scaled viral Reels (gitignored)
│   ├── transcripts/              # Word-level timestamped JSON transcripts
│   ├── frames/                   # Extracted hook & scene-change keyframes
│   └── analyses/                 # Structured per-video JSON deconstructions
├── playbooks/
│   ├── 01_niche_and_bio.md       # Positioning + "Follow Farmer" bio blueprint
│   ├── 02_hook_templates.json    # Visual + spoken hook template bank
│   ├── 03_script_blueprints.json # Proven retention structures & beat maps
│   ├── 04_pacing_specs.json      # Quantified cut/overlay/angle rhythm rules
│   └── 05_caption_patterns.json  # High-converting caption formulas & triggers
├── brand/
│   ├── brand_guide.json          # Colors, typography, caption styling, graphic tokens
│   ├── luts/                     # Custom .cube LUTs (Rec.709 look & optional Log-to-Rec.709)
│   └── assets/                   # Fonts, SFX, music beds, brand overlays
├── pipeline/
│   ├── ingest/                   # Metadata import, throttled yt-dlp downloader, WhisperX, cut detection, VLM analyzer
│   ├── research_agent/           # Daily niche trend scanner & Topic Gatekeeper
│   ├── generators/               # Hook Generator, Script Writer, Caption Generator
│   ├── filming_assistant/        # Shot List Generator + Clip QA reviewer
│   └── editor/                   # Multi-cam sync, silence trim, beat detect, LUT grade, Remotion/FFmpeg renderer
├── web/                          # Local dashboard UI (optional / recommended)
└── projects/                     # One folder per video moving through the factory
    └── YYYY-MM-DD_slug/
        ├── 01_idea.json
        ├── 02_hooks.json
        ├── 03_script.json
        ├── 04_shot_list.json
        ├── 05_raw_clips/
        ├── 06_qa_report.json
        ├── 07_edit_spec.json
        ├── 08_final_render.mp4
        └── 09_captions.json
```

---

## Phase 1 — Niche Definition, Creator Roster, Bio Audit & Brand Setup

### Objectives
1. Lock in the **Front-Door Wedge** (clear reason to follow on Instagram) vs. **Umbrella Ecosystem** (what your community/offer delivers).
2. Assemble a vetted roster of **30–60+ creators** in the niche:
   - Tier A: Viral reach leaders (frequent 1M+ view Reels)
   - Tier B: Funnel masters (actively converting Instagram viewers into Skool/communities/newsletters/offers)
   - Tier C: Visual/pacing innovators (standout hooks, editing, or demo styles)
3. **Bio "Follow Farmer" Audit:** Capture every creator's bio, link funnel, pinned videos, and positioning proof points. Synthesize why profile visitors hit Follow and click the link → draft and finalize **your bio**.
4. **Brand Theme & LUT Spec:** Lock in typography, color palette, caption styling, graphic aesthetic, and color pipeline (Rec.709 multi-cam matching + optional Log `.cube` LUT).

### Exit Gate
- Approved niche positioning & finalized "Follow Farmer" bio.
- `creators` table populated with 30–60+ target handles.
- Approved `brand/brand_guide.json`.

---

## Phase 2 — The 500–1,000+ Viral Video Deconstruction Engine

### Safe Acquisition Strategy (Respecting Platform Limits)
Never hammer Instagram with unthrottled logged-in scraping that risks account locks or triggers anti-bot gates. Choose one of two clean paths:
- **Path A ($0 Curated + Throttled `yt-dlp`):** Collect public Reel URLs across the creator roster in controlled batches + download media via rate-limited `yt-dlp` (`--sleep-interval`, `--max-sleep-interval`) with local caching so no URL is ever fetched twice.
- **Path B (Fast Metadata + Local Processing):** Use an Instagram scraper API (e.g., Apify's free monthly credits or low-cost credits) strictly to export creator bios + 1M+ Reel metadata/URLs cleanly in minutes, then run **all transcription, cut detection, and visual analysis locally for $0**.

### 4-Stage Automated Per-Video Breakdown
For every 1M+ view video:
1. **Audio & Word-Level Transcription (`whisperx` or `faster-whisper`):**
   - Exact transcript with millisecond timestamps for every word (`[start, end, word]`).
   - Isolates the exact words spoken in `0.0s–3.0s` and `3.0s–6.0s`.
2. **Mathematical Pacing & Cut Detection (`PySceneDetect` / `OpenCV` + `librosa`):**
   - Exact timestamp of every visual cut / scene change.
   - Metrics: total cuts, average seconds per cut, cuts in first 5s, audio energy/beat alignment.
3. **Visual + Spoken Synchronization (Vision-Language Model — local Ollama VLM or cloud VLM):**
   - Extracts keyframes every `0.5s` during the hook (`0s–5s`) + 1 keyframe per detected scene cut afterward.
   - Pairs each keyframe with the exact words being spoken at that timestamp to classify:
     - **Visual Hook:** What is physically shown on screen while the opening line is delivered?
     - **Visual Devices Used:** Camera angle switches, motion graphics, B-roll, card overlays, screen recordings, screenshot snippets, zooms, props, text-on-screen.
4. **Deep Structural & Caption Deconstruction (LLM — local Ollama or cloud LLM):**
   - **Hook Breakdown:** Hook archetype, spoken hook, visual hook, curiosity gap/tension mechanic, why it stops the swipe.
   - **Script & Retention Breakdown:** Beat-by-beat map (Hook → Re-hook/Context → Escalation/Value Loops → Proof/Demo → Payoff → CTA), open loops used, *why viewers keep watching*.
   - **Caption Breakdown:** Opening line hook (above the fold), structure/purpose, CTA or keyword trigger (e.g., comment-to-DM automation), funnel connection.

### Required Pilot Gate (Mandatory!)
- Run the complete 4-stage pipeline on **30–50 top 1M+ Reels first**.
- Inspect the extracted hook pairings, cut metrics, retention breakdowns, and processing speed/cost.
- Refine prompts/schemas until accuracy is rock solid — **then** batch-scale to **500–1,000+ videos**.

### Core SQLite Schema Summary
- `creators (id, handle, platform, tier, followers, bio_text, bio_breakdown_json, funnel_type, link_url)`
- `videos (id, creator_id, url, views, likes, comments, duration_sec, posted_at, caption_text, local_path, status)`
- `video_analysis (video_id, transcript_json, hook_spoken, hook_visual, hook_sync_timeline_json, hook_archetype, script_beats_json, retention_mechanics_json, cut_count, avg_sec_per_cut, first_5s_cuts, visual_devices_json, caption_hook, caption_strategy, cta_type)`
- `templates (id, category, name, pattern_template, visual_cue_template, when_to_use, backing_video_ids_json, avg_views)`

---

## Phase 3 — Playbook & Template Bank Synthesis

Cluster and distill the 500–1,000+ analyzed videos into actionable, queryable playbooks:
1. **Hook Template Bank:** Top 25–50 proven **Visual + Spoken** hook templates (fill-in-the-blank spoken line + paired visual action + timing spec + example 1M+ videos).
2. **Retention Script Blueprints:** 8–15 repeatable script structures tailored to the niche (e.g., *Live Build Proof*, *Tool Showdown*, *Contrarian Breakdown*, *Workflow Reveal*, *Before/After Transformation*).
3. **Pacing & Visual Rhythm Specs:** Concrete numeric targets backed by dataset medians/percentiles (e.g., hook visual shift within `1.5s`, average cut every `2.2–3.5s`, new overlay/angle cadence).
4. **Caption Pattern Library:** Categorized formulas with banned clichés and conversion CTAs.

---

## Phase 4 — Pre-Production Content Factory

Build the interactive workflow (local web dashboard + API/CLI) powered directly by the Phase 3 playbooks & database:

1. **Daily Niche Research & Topic Gatekeeper:**
   - **Daily Scout Mode:** Pulls fresh niche news/trends/launches/discussions daily, cross-references against proven viral angles, and pitches ranked high-value video ideas.
   - **Topic Evaluator Mode:** User pitches any topic → AI scores it across *Viral Potential*, *Audience Pain/Curiosity*, *Visual Proof Potential*, and *Funnel Conversion Fit*, gives an honest Go/No-Go + angle improvement → **User can always override and proceed anyway**.
2. **Hook Generator & Rewriter:**
   - Input: Approved topic (or user's rough hook draft).
   - Output: 5–10 paired **Spoken + Visual** hooks mapped to named templates from the 1M+ dataset, specifying exact 0–3s words, on-screen action, and on-screen text.
3. **Interactive Research-Backed Script Writer:**
   - First asks **3–5 sharp user questions** (personal experience, real demo/proof, contrarian opinion, specific CTA) to eliminate generic AI writing.
   - Outputs a complete beat-by-beat script where **every single beat explains WHY it is there**, citing patterns from the analyzed 1M+ dataset, and explicitly marks `[INTENTIONAL PAUSE]` beats so the editor preserves them.
4. **Caption Generator (3 Versions Per Post):**
   - Produces 3 distinct, niche-backed captions (e.g., *Punchy Curiosity*, *Builder Story/Value*, *Direct Conversion/Trigger*) with zero filler openers.
   - Tracks which version the user selects/edits so future captions adapt to the user's voice.

---

## Phase 5 — AI Filming Assistant (Shot List + Clip QA)

### 5A. Shot-by-Shot Filming Guide
From any approved script + pacing blueprint, auto-generate a shoot checklist:
- Exact lines grouped by beat, tagged with **A-cam vs. B-cam**, framing, energy/delivery cue, physical visual-hook prop/action, required screen recordings/screenshots, and marked intentional pauses.

### 5B. Automated Clip Review (Pass / Retake Engine)
User drops raw footage into `projects/<video>/05_raw_clips/`. The assistant runs:
1. **Technical Audio & Video Audit (FFmpeg + WhisperX + librosa):**
   - Audio loudness, clipping/distortion, background noise floor.
   - Resolution, frame rate, orientation, color profile check.
   - Word-level alignment against the approved script (flags skipped lines, stumbles, repeated takes — picks the cleanest take automatically!).
2. **Visual & Delivery QA (Multimodal VLM on sampled frames/clips):**
   - Framing/headroom, focus, lighting consistency, eye contact.
   - Does the **visual hook** actually match the shot list at second 0–3?
   - Energy/pacing check.
3. **Actionable Output (`06_qa_report.json` + UI Scorecard):**
   - Every shot marked **PASS**, **USABLE (minor note)**, or **RETAKE** with exact timestamps and plain-English instructions on what to fix on the next take.

---

## Phase 6 — Automated Content Editor & LUT Pipeline

Modular, deterministic, code-driven video editing engineered for repeatable quality:

1. **Multi-Cam Audio Sync (`FFmpeg` + cross-correlation):**
   - Aligns A-cam, B-cam, and dedicated external mic (e.g., Shure MV7+) down to the millisecond using audio waveform cross-correlation.
2. **Smart Silence & Stumble Removal (Intentional-Pause Safe):**
   - Uses WhisperX word timestamps + audio VAD to cut dead air and retakes while **protecting `[INTENTIONAL PAUSE]` markers** from the script.
3. **Color Matching & Custom LUT Pipeline (`FFmpeg lut3d`):**
   - Standard Rec.709 mode: subtle consistent brand grade + A-cam/B-cam color match.
   - RAW/Log mode: interactively generate and iterate on a reusable `.cube` LUT matched to the user's camera Log profile.
4. **Beat-Synced Pacing & Multi-Cam Switching (`librosa`):**
   - Detects music track beats/downbeats and aligns A-cam/B-cam angle switches, zooms, and B-roll cuts to the researched pacing cadence + music rhythm.
5. **Programmatic Compositing & Motion Graphics (`Remotion` + `FFmpeg`):**
   - Renders crisp, branded dynamic captions (synced to WhisperX word timestamps), animated card overlays, screenshot snippet callouts (with zoom/highlight boxes), kinetic callouts, and B-roll overlays strictly adhering to `brand/brand_guide.json`.
   - Optional: Also exports an editable timeline (`.fcpxml` / `.edl`) for DaVinci Resolve / Premiere if the user ever wants manual fine-tuning.
