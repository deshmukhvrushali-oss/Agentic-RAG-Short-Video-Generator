import time

from config import LLM_MODEL
from utils.openrouter_client import client
from utils.chroma_db import retrieve, store_documents


def research(topic: str) -> str:
    """Return cached research for a topic or generate and persist a new report."""
    topic = topic.strip()
    if not topic:
        raise ValueError("Topic cannot be empty.")

    try:
        cached = retrieve(topic)
    except Exception as exc:
        print(f"Research cache unavailable; generating fresh research ({exc}).")
        cached = ""

    if cached.strip():
        print("Research found in ChromaDB.")
        return cached

    prompt = f"""Research the following topic and write a clear, factual report.

Topic: {topic}

Include:
1. Introduction and key concepts
2. Current developments (state the date/context; do not invent recent facts)
3. Practical applications
4. Advantages and limitations
5. Future directions
6. Conclusion

Use clear Markdown. Distinguish established facts from projections and avoid unsupported claims.
"""
    start = time.time()
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1800,
    )
    report = response.choices[0].message.content or ""
    if not report.strip():
        raise RuntimeError("The research model returned an empty response.")

    try:
        store_documents(topic, report)
    except Exception as exc:
        print(f"Could not save research cache: {exc}")

    print(f"Research generation time: {time.time() - start:.2f} seconds")
    return report
