"""Small, explicit entry point for the multi-agent video workflow."""

from agents.planner_agent import plan
from agents.research_agent import research
from agents.script_agent import generate_script
from agents.seo_agent import generate_seo
from agents.image_agent import download_images
from agents.voice_agent import generate_voice
from agents.video_agent import create_video
from agents.review_agent import review


def start_workflow(topic: str) -> dict:
    topic = topic.strip()
    if not topic:
        raise ValueError("Please provide a topic.")

    outputs = {}
    outputs["plan"] = plan(topic)
    outputs["research"] = research(topic)
    outputs["script"] = generate_script(outputs["research"])
    outputs["seo"] = generate_seo(outputs["script"])
    download_images(topic)
    outputs["voice"] = generate_voice(outputs["script"])
    outputs["video"] = create_video()
    outputs["review"] = review()
    return outputs
