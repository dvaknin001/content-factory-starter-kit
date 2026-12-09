#!/usr/bin/env python3
"""
Content Factory — Interactive Onboarding Wizard (Zero External Dependencies)
Collects your niche, funnel, gear, brand, and local compute profile,
then saves config/factory_profile.json and prints a kickoff prompt for your AI assistant.
"""

import argparse
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def ask(prompt: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    try:
        answer = input(f"{prompt}{suffix}: ").strip()
    except EOFError:
        answer = ""
    return answer if answer else default


def ask_bool(prompt: str, default: bool = False) -> bool:
    hint = "Y/n" if default else "y/N"
    ans = ask(f"{prompt} ({hint})", "y" if default else "n").lower()
    return ans in ("y", "yes", "true", "1")


def ask_list(prompt: str, default: str = "") -> list[str]:
    raw = ask(f"{prompt} (comma-separated)", default)
    return [item.strip() for item in raw.split(",") if item.strip()]


def detect_environment() -> dict:
    info = {
        "os": f"{platform.system()} {platform.release()}",
        "gpu": "Unknown / CPU",
        "vram_gb": 0,
        "installed_cli": {},
        "python_libs": {},
    }

    for tool in ["python", "python3", "node", "npm", "ffmpeg", "yt-dlp", "whisper", "whisperx", "ollama", "git"]:
        info["installed_cli"][tool] = bool(shutil.which(tool))

    for lib in ["whisper", "faster_whisper", "whisperx", "torch", "cv2", "scenedetect", "librosa"]:
        info["python_libs"][lib] = bool(importlib.util.find_spec(lib))

    if shutil.which("nvidia-smi"):
        try:
            out = subprocess.check_output(
                ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
                stderr=subprocess.DEVNULL,
                text=True,
            ).strip()
            if out:
                first_line = out.splitlines()[0]
                parts = [p.strip() for p in first_line.split(",")]
                info["gpu"] = parts[0]
                if len(parts) > 1 and "MiB" in parts[1]:
                    mib = int(parts[1].replace("MiB", "").strip())
                    info["vram_gb"] = round(mib / 1024, 1)
        except Exception:
            pass
    elif platform.system() == "Darwin":
        try:
            brand = subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
            mem = int(subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True).strip())
            info["gpu"] = f"Apple Silicon / Mac ({brand})"
            info["vram_gb"] = round(mem / (1024**3), 1)
        except Exception:
            pass

    return info


def main() -> int:
    parser = argparse.ArgumentParser(description="Interactive setup wizard for Content Factory.")
    parser.add_argument(
        "--output",
        default="config/factory_profile.json",
        help="Output path for the generated profile JSON (default: config/factory_profile.json)",
    )
    parser.add_argument(
        "--detect-only",
        action="store_true",
        help="Only print detected local environment JSON and exit.",
    )
    args = parser.parse_args()

    env = detect_environment()
    if args.detect_only:
        print(json.dumps(env, indent=2))
        return 0

    print("\n====================================================")
    print("   CONTENT FACTORY — INTERACTIVE ONBOARDING WIZARD")
    print("====================================================\n")
    print(f"Detected OS : {env['os']}")
    print(f"Detected GPU: {env['gpu']} ({env['vram_gb']} GB)\n")

    owner = ask("Your name / creator alias", "Creator")
    project_name = ask("Project name", f"{owner}'s Content Factory")

    print("\n--- 1. Niche & Positioning ---")
    broad_umbrella = ask("Broad niche / umbrella topic (e.g., AI & building with AI)")
    front_door_wedge = ask(
        "Your personal focus / sharp front-door wedge (leave blank to refine with AI)",
        broad_umbrella,
    )
    content_pillars = ask_list("Core content pillars", broad_umbrella)
    target_audience = ask("Who is your ideal viewer / future member?")

    print("\n--- 2. Conversion Funnel & Account ---")
    primary_goal = ask("Primary conversion goal (e.g., Skool community, newsletter, SaaS, agency)", "Skool community")
    offer_summary = ask("What do people get when they join/buy?")
    primary_platform = ask("Primary platform", "instagram_reels")
    secondary_platforms = ask_list("Secondary platforms (optional)", "")
    starting_fresh = ask_bool("Are you starting a brand-new account?", True)
    existing_handle = "" if starting_fresh else ask("Existing account handle (e.g., @yourhandle)")

    print("\n--- 3. Viral Research Targets ---")
    min_views = int(ask("Minimum view threshold for viral videos", "1000000"))
    pilot_count = int(ask("Calibration pilot batch size (recommended: 30-50)", "40"))
    target_videos = int(ask("Full-scale viral dataset target (500-1000)", "500"))
    target_creators = int(ask("Target creator roster size", "40"))

    print("\n--- 4. Compute, AI Models & Data Stack ---")
    local_first = ask_bool("Prefer $0 local-first AI stack (local Whisper + Ollama + yt-dlp)?", True)
    cloud_apis = [] if local_first else ask_list("Which cloud APIs do you have/want (e.g., gemini, openai, apify)?", "")
    creative_tools = ask_list("AI/creative tools in your workflow (e.g., Claude Code, Higgsfield, ComfyUI)", "")

    tx_engine = "whisperx" if env["installed_cli"].get("whisperx") else (
        "faster_whisper" if env["python_libs"].get("faster_whisper") else (
            "whisper" if env["installed_cli"].get("whisper") or env["python_libs"].get("whisper") else "to_be_installed"
        )
    )

    print("\n--- 5. Filming Gear, Audio & Color ---")
    cameras = ask_list("Camera(s) / phone(s) you film with (e.g., iPhone 17 Pro Max, iPad Pro)", "")
    camera_angles = int(ask("Number of camera angles", str(max(1, len(cameras)))))
    microphone = ask("Microphone / audio setup", "")
    needs_log_lut = ask_bool("Do you plan to film in RAW/Log and need a custom .cube LUT right away?", False)
    test_log_later = False if needs_log_lut else ask_bool("Want to keep an optional Log LUT slot to test later?", True)

    print("\n--- 6. Brand Style & Interface ---")
    has_brand = ask_bool("Do you already have an established brand style guide?", False)
    aesthetic_vibe = ask("Desired visual/editing vibe (e.g., clean dark tech, bold kinetic, minimal editorial)", "clean modern builder")
    voice_tone = ask("Desired on-camera & caption voice/tone", "direct, practical, zero fluff")
    reference_creators = ask_list("Reference creators whose style you admire (optional)", "")
    interface_pref = ask("Preferred interface (web_dashboard / cli / web_dashboard_and_cli)", "web_dashboard_and_cli")

    profile = {
        "schema_version": "1.0",
        "project_name": project_name,
        "owner": owner,
        "niche": {
            "broad_umbrella": broad_umbrella,
            "front_door_wedge": front_door_wedge,
            "content_pillars": content_pillars,
            "target_audience": target_audience,
        },
        "funnel": {
            "primary_goal": primary_goal,
            "offer_summary": offer_summary,
            "primary_platform": primary_platform,
            "secondary_platforms": secondary_platforms,
            "existing_handle": existing_handle,
            "starting_fresh": starting_fresh,
        },
        "research_targets": {
            "min_views_threshold": min_views,
            "pilot_video_count": pilot_count,
            "target_video_count": target_videos,
            "target_creator_count": target_creators,
        },
        "compute_and_ai_stack": {
            "mode": "local_first" if local_first else "hybrid_cloud",
            "os": env["os"],
            "gpu": env["gpu"],
            "vram_gb": env["vram_gb"],
            "transcription_engine": tx_engine,
            "local_vision_model": "qwen2.5vl:7b" if env["vram_gb"] >= 10 else "recommended_after_audit",
            "local_text_model": "qwen2.5:14b" if env["vram_gb"] >= 14 else "qwen2.5:7b",
            "cloud_apis": cloud_apis,
            "creative_tools": creative_tools,
            "ig_collection_method": "curated_yt_dlp" if local_first else "apify_metadata_plus_local_yt_dlp",
            "detected_tools": env["installed_cli"],
            "detected_python_libs": env["python_libs"],
        },
        "filming_gear": {
            "cameras": cameras,
            "camera_angles": camera_angles,
            "microphone": microphone,
            "recording_color_profile": "log" if needs_log_lut else "rec709",
            "needs_log_lut": needs_log_lut,
            "test_log_later": test_log_later,
        },
        "brand": {
            "has_existing_brand": has_brand,
            "aesthetic_vibe": aesthetic_vibe,
            "colors": {
                "primary": "",
                "secondary": "",
                "accent": "",
                "background": "",
                "text": "",
            },
            "caption_style": "",
            "voice_tone": voice_tone,
            "banned_phrases": ["hey guys", "what's up guys", "in this video"],
            "reference_creators": reference_creators,
        },
        "interface_preference": interface_pref,
    }

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(profile, indent=2) + "\n", encoding="utf-8")

    print(f"\nSaved profile to: {out_path.resolve()}")
    print("\n================ NEXT STEP (PASTE TO YOUR AI) ================\n")
    print(
        "Read START_HERE_AGENT_PROMPT.md, PHASES_PLAYBOOK.md, and config/factory_profile.json. "
        "Confirm your understanding of my goal, give me your honest strategic feedback on my niche positioning and stack, "
        "and present our tailored 6-phase plan before starting Phase 1."
    )
    print("\n==============================================================\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
