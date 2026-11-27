# Gaussian Elimination – Solving Three Equations Step by Step

Starter project for an M3 Linear Algebra and Calculus internal assessment video.

## Current setup

- Project output is configured for landscape 1920 × 1080 at 30 FPS.
- The introduction scene uses a dark navy background, white title text, cyan, orange, and blue variable colors, and yellow highlights.
- Python detected in this workspace: 3.14.6.
- Manim Community Edition and FFmpeg were not installed / found when this project was checked.
- The introduction is in `scenes/introduction.py`. The later lesson scenes have not been created.

## Install on macOS

Manim needs system libraries as well as its Python package. In Terminal, from this folder:

```bash
brew install cairo pango ffmpeg
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

For mathematical typesetting with `MathTex` in later scenes, install a LaTeX distribution such as MacTeX. Manim Community 0.19.2 and newer support Python 3.14.

## Render the starter scene

Activate the virtual environment first, then run:

```bash
manim -pqh main.py Introduction --format mp4
```

The project sets 1920 × 1080 and 30 FPS in `main.py`. Manim saves rendered videos under `media/videos/`; the `output/` folder is reserved for the final deliverable.

For a faster, lower-resolution preview, use:

```bash
manim -pql main.py Introduction
```

## Project folders

- `scenes/` — one Python file per animation scene
- `assets/` — images, diagrams, or other supporting assets
- `narration/` — narration scripts and audio files
- `output/` — final video exports
