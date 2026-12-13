from pathlib import Path

from moviepy import AudioFileClip, ImageClip, concatenate_videoclips


def create_video() -> str:
    image_dir = Path("assets/images")
    audio_path = Path("output/voice.mp3")
    output_path = Path("output/final_video.mp4")

    if not audio_path.is_file():
        raise FileNotFoundError("Voice audio is missing. Run the voice agent first.")

    images = sorted(image_dir.glob("generated_*.jpg"))
    if not images:
        images = sorted(image_dir.glob("*.jpg"))
    if not images:
        raise FileNotFoundError("No .jpg scene images found in assets/images.")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    audio = AudioFileClip(str(audio_path))
    clips = []

    try:
        scene_duration = audio.duration / len(images)
        for image_path in images:
            clip = ImageClip(str(image_path)).with_duration(scene_duration)
            # Fit each image to a vertical 9:16 frame without stretching it.
            clip = clip.resized(height=1920)
            if clip.w < 1080:
                clip = clip.resized(width=1080)
            clip = clip.cropped(
                x_center=clip.w / 2,
                y_center=clip.h / 2,
                width=1080,
                height=1920,
            )
            clips.append(clip)

        video = concatenate_videoclips(clips, method="compose")
        video = video.with_audio(audio)
        video.write_videofile(
            str(output_path),
            fps=24,
            codec="libx264",
            audio_codec="aac",
        )
        video.close()
    finally:
        audio.close()
        for clip in clips:
            clip.close()

    print(f"Video generated: {output_path}")
    return str(output_path)
