from config import LLM_MODEL
from utils.openrouter_client import client


def generate_seo(script: str) -> str:
    if not script.strip():
        raise ValueError("Script cannot be empty.")

    prompt = f"""Create YouTube Shorts metadata for this script.

Return:
1. One concise, accurate SEO-friendly title
2. A short description
3. 10-15 relevant search keywords
4. 10-15 relevant hashtags

Do not claim a hashtag is trending unless verified.

SCRIPT:
{script}
"""
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=700,
    )
    return response.choices[0].message.content or ""
