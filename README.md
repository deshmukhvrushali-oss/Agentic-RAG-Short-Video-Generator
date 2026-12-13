# Agentic RAG Short Video Generator

A Python multi-agent workflow that turns a topic into a short narrated vertical video. It uses an LLM through OpenRouter for planning, research, script writing, and SEO metadata; ChromaDB for research caching; gTTS for narration; and MoviePy for video assembly.

> **Status:** The workflow code and setup documentation have been repaired, but a full end-to-end run still requires API credentials, network access, FFmpeg/MoviePy compatibility, and a real local execution test. Do not treat this README as proof that a video has already been generated successfully.

## Workflow

1. Planner agent creates a scene plan.
2. Research agent generates a report and caches it in ChromaDB.
3. Script agent drafts a short-form narration.
4. SEO agent generates a title, description, keywords, and hashtags.
5. Image agent downloads portrait placeholder images from Picsum.
6. Voice agent creates an MP3 narration with gTTS.
7. Video agent assembles a vertical 9:16 MP4.
8. Review agent checks the generated output files.

**Image note:** Picsum images are random placeholders, not topic-specific search results. Use images you own or have permission to use, or integrate a licensed image provider before publishing videos.

## Requirements

- Python 3.10+
- OpenRouter API key
- Internet connection for OpenRouter, Picsum, and gTTS
- FFmpeg available to MoviePy for video encoding

## Setup

### Windows (PowerShell)

```powershell
py -3.10 -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and add your key:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

Never commit your real `.env` file or expose API keys in screenshots or source code.

## Run

```bash
python main.py "How artificial intelligence helps in healthcare"
```

Or run interactively:

```bash
python main.py
```

Generated files are written to `output/`:

- `plan.txt`
- `research.txt`
- `script.txt`
- `seo.txt`
- `voice.mp3`
- `final_video.mp4`

## Project Structure

```text
agents/       # Planner, research, script, SEO, image, voice, video, review agents
rag/          # Retrieval modules (reserved for future modular RAG implementation)
utils/        # OpenRouter client and ChromaDB helpers
workflow/     # Agent orchestration
assets/       # Image and media assets
data/chroma/  # Local ChromaDB cache (generated at runtime)
output/       # Generated text, audio, and video files
main.py       # CLI entry point
config.py     # Model and path configuration
```

## Troubleshooting

- If the app reports a missing API key, add `OPENROUTER_API_KEY` to `.env`.
- If model requests fail, check the key, account limits, model availability, and internet connection.
- If video encoding fails, install FFmpeg and verify that MoviePy can access it.
- If text-to-speech fails, check internet connectivity; gTTS uses an online service.

## Limitations and Responsible Use

- LLM-generated research can be inaccurate. Verify claims and sources before publishing.
- Similarity/cache retrieval is not a substitute for fact-checking.
- Placeholder images may not depict the requested topic.
- Check image, music, and voice licensing before commercial publication.
- The project currently creates one narrated video, not a fully autonomous publishing pipeline.

## Author

Vrushali Tushar Deshmukh — BE, Artificial Intelligence & Machine Learning.
