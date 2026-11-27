# Gaussian Elimination – Solving Three Equations Step by Step

An animated educational project explaining how to solve a system of three linear equations using the **Gaussian Elimination method**.

This project was created for the M3 Linear Algebra and Calculus internal assessment using Python and Manim Community Edition.

## Project Overview

The animation demonstrates the complete process of solving three simultaneous linear equations using Gaussian Elimination.

The system used in this project is:

\[
x+y+z=6
\]

\[
2x+y+3z=13
\]

\[
x+2y+z=8
\]

The final solution is:

\[
\boxed{x=1,\quad y=2,\quad z=3}
\]

## Video Details

- Resolution: 1920 × 1080 (Full HD)
- Orientation: Landscape (16:9)
- Frame Rate: 30 FPS
- Animation Tool: Manim Community Edition
- Programming Language: Python

## Project Structure

```text
M3_Gaussian_Elimination/
│
├── assets/                  # Supporting assets
├── narration/               # Video narration scripts
├── scenes/                  # Manim animation scenes
│   ├── introduction.py
│   ├── augmented_matrix.py
│   ├── row_operations.py
│   ├── forward_elimination.py
│   ├── back_substitution.py
│   └── verification.py
│
├── output/
│   └── GaussianElimination_Final.mp4
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Topics Covered

1. Introduction to Gaussian Elimination
2. Representing equations using an augmented matrix
3. Elementary row operations
4. Forward elimination and conversion to row-echelon form
5. Back substitution
6. Verification of the final solution

## Requirements

- Python
- Manim Community Edition
- FFmpeg
- LaTeX distribution for mathematical typesetting

## Installation

Clone the repository:

```bash
git clone https://github.com/Ashish2106B/M3_AnimationVideo.git
cd M3_AnimationVideo
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required packages:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Install the required system dependencies on macOS if they are not already available:

```bash
brew install cairo pango ffmpeg
```

A LaTeX distribution such as MacTeX is required for mathematical typesetting.

## Rendering

To render an individual scene, use:

```bash
manim -pqh scenes/introduction.py Introduction
```

Replace the file name and scene class with the scene you want to render.

## Final Video

The completed animation is available at:

```text
output/GaussianElimination_Final.mp4
```

## Learning Objective

The objective of this project is to make Gaussian Elimination easier to understand through step-by-step visual explanations, animated matrix transformations, and mathematical verification.