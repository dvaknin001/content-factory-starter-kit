# Content Factory Onboarding Questionnaire

Answer these questions (or run `python scripts/setup_interview.py`) before building or researching anything. Every answer directly configures your research targets, database schemas, filming assistant, and automated video editor.

---

## 1. Niche & Positioning
1. **What is your broad niche?**  
   *Example: AI & building with AI, fitness for busy founders, real estate investing, personal finance, SaaS design.*
2. **What is your personal interest, superpower, or sharp "wedge" inside that niche?**  
   *Why this matters: Broad accounts struggle to convert profile visits into follows. A sharp front-door niche ("how I build X using Y") earns follows while your community/offer can still cover the broader ecosystem.*
3. **Who is your ideal viewer (and ideal buyer/member)?**  
   *Skill level, pain points, desires.*

---

## 2. Conversion Funnel & Account Status
4. **What is the #1 business goal of this content factory?**  
   *Example: Grow a Skool community, newsletter signups, digital product sales, agency leads, SaaS users.*
5. **What does someone actually get when they join/buy?**  
   *1–2 sentences describing your offer.*
6. **Account status:** Are you starting a brand-new account or optimizing an existing one? (If existing, share handle & current follower count.)
7. **Primary platform & viral benchmark:**  
   *Default: Instagram Reels, analyzing 500–1,000+ videos with 1M+ views (validated on a 30–50 video pilot first). Adjust if targeting TikTok, YouTube Shorts, or a smaller niche threshold (e.g., 250k+ or 500k+ views).*

---

## 3. Compute, AI Models & Data Budget
8. **Do you have cloud API keys or prefer a $0 local-first stack?**
   - **Local-first ($0):** Local Whisper/WhisperX + FFmpeg/PySceneDetect + local Ollama vision/text models (best with 12GB+ NVIDIA GPU or 24GB+ Apple Silicon) + curated browser/throttled `yt-dlp` downloads.
   - **Hybrid / Cloud:** Apify (has a free $5/mo tier for clean IG metadata) + Gemini/OpenAI API for fast multimodal video understanding.
9. **Are there specific AI tools you already use in your creative workflow?**  
   *Example: Claude Code, Ollama, ComfyUI, Higgsfield, ElevenLabs, Runway, Midjourney.*

---

## 4. Filming Gear, Audio & Color
10. **What camera(s) / phone(s) will you shoot on, and how many angles?**  
    *Example: 2 angles — iPhone 17 Pro Max (A-cam) + iPad Pro (B-cam), or 1 angle — Sony A7IV.*
11. **What microphone / audio setup will you use?**  
    *Example: Shure MV7+, Rode Wireless Pro, DJI Mic 2.*
12. **Color profile:** Standard Rec.709, or RAW/Log (Apple Log, Sony S-Log3, Canon C-Log)?  
    *If shooting Log (or planning to test it), we will build a reusable `.cube` LUT matched to your camera.*

---

## 5. Brand Style & Voice
13. **Do you already have a brand style, or want help creating one?**
    - Colors / dark vs. light aesthetic
    - Caption typography vibe (clean minimal, bold kinetic, editorial, tech/HUD)
    - Reference creators whose pacing & visual style you admire
14. **Voice & tone rules:** How do you want to sound on camera and in captions? (e.g., direct builder, hype/high-energy, calm expert, contrarian, humorous). What phrases/clichés are strictly banned (e.g., *"Hey guys"*, *"In this video"*, generic AI hype)?

---

## 6. Interface Preference
15. **How do you want to operate the Content Factory daily?**
    - Local web dashboard (visual Kanban pipeline: Ideas → Hooks → Scripts → Filming QA → Auto-Edit → Captions)
    - CLI / folder-driven workflow
    - Both (shared local backend + web UI + CLI scripts)
