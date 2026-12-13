import os
from pathlib import Path

import requests


def download_images(topic: str, count: int = 5) -> list[str]:
    """Download placeholder portrait images for scenes.

    Picsum supplies random stock-style placeholders; it does not search for
    topic-specific images. Replace this provider with a licensed image API
    when topic-relevant visuals are required.
    """
    if not topic.strip():
        raise ValueError("Topic cannot be empty.")

    image_dir = Path("assets/images")
    image_dir.mkdir(parents=True, exist_ok=True)

    # Remove only previously generated numbered images, preserving user assets.
    for old_image in image_dir.glob("generated_*.jpg"):
        old_image.unlink()

    saved = []
    for index in range(1, count + 1):
        url = f"https://picsum.photos/seed/{index}-{requests.utils.quote(topic)}/1080/1920"
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        # Check that the response is actually an image before saving it.
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            raise RuntimeError(f"Image provider returned non-image content for scene {index}.")

        destination = image_dir / f"generated_{index}.jpg"
        destination.write_bytes(response.content)
        saved.append(str(destination))

    print(f"Downloaded {len(saved)} placeholder images.")
    return saved
