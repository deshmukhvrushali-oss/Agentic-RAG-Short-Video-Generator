"""Explicit orchestration for the multi-agent short-video workflow."""

from pathlib import Path

from agents.planner_agent import plan
from agents.research_agent import research
from agents.script_agent import generate_script
from agents.seo_agent import generate_seo
from agents.image_agent import download_images
from agents.voice_agent import generate_voice
from agents.video_agent import create_video
from agents.review_agent import review


def _save_text(name: str, content: str) -> None:
    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / f"{name}.txt").write_text(content or "", encoding="utf-8")


def start_workflow(topic: str) -> dict:
    topic = topic.strip()
    if not topic:
        raise ValueError("Please provide a topic.")

    results = {}
    results["plan"] = plan(topic)
    _save_text("plan", results["plan"])

    results["research"] = research(topic)
    _save_text("research", results["research"])

    results["script"] = generate_script(results["research"])
    _save_text("script", results["script"])

    results["seo"] = generate_seo(results["script"])
    _save_text("seo", results["seo"])

    results["images"] = download_images(topic)
    results["voice"] = generate_voice(results["script"])
    results["video"] = create_video()
    results["review"] = review()
    return results
