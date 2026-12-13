import argparse
import os

from workflow.graph import start_workflow


def main():
    parser = argparse.ArgumentParser(
        description="Generate a narrated short video from a topic."
    )
    parser.add_argument("topic", nargs="?", help="Topic for the short video")
    args = parser.parse_args()

    topic = (args.topic or input("Enter topic: ")).strip()
    if not topic:
        parser.error("A non-empty topic is required.")

    os.makedirs("output", exist_ok=True)
    print("=" * 56)
    print("Agentic RAG Short Video Generator")
    print("=" * 56)

    results = start_workflow(topic)
    for name in ("plan", "research", "script", "seo"):
        with open(f"output/{name}.txt", "w", encoding="utf-8") as file:
            file.write(results[name] or "")

    print("\nWorkflow finished. Review the output/ folder.")
    print("Video:", results.get("video") or "Not generated")


if __name__ == "__main__":
    main()
