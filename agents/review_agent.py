from pathlib import Path


def review() -> dict:
    expected = [
        Path("output/plan.txt"),
        Path("output/research.txt"),
        Path("output/script.txt"),
        Path("output/seo.txt"),
        Path("output/voice.mp3"),
        Path("output/final_video.mp4"),
    ]

    status = {str(path): path.is_file() and path.stat().st_size > 0 for path in expected}
    for path, exists in status.items():
        print(f"{'OK' if exists else 'MISSING'}: {path}")

    return {
        "success": all(status.values()),
        "files": status,
    }
