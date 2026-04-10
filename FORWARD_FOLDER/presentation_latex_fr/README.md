# AER6611 Beamer Presentation

This folder contains a first-pass LaTeX Beamer version of the AER6611 wingbox presentation.

## Structure

- `main.tex`: top-level Beamer document
- `preamble.tex`: theme, colors, helper macros
- `slides/`: slide content split into logical sections
- `scripts/check_assets.py`: verifies that referenced figures exist in the FEM folder

## Slide format

The main deck now uses a paired structure for the core presentation:

- one normal presentation slide
- one `Speaker Guide` slide immediately after it

The speaker-guide pages are intended to hold:

- what to say
- the critical message
- what not to forget
- how to transition to the next slide

This makes the PDF usable both as a presentation draft and as a speaking script.

## Intended final location

The deck is written to live inside:

`C:\Users\nadir\Desktop\FEM\presentation_latex`

The image paths assume that location and reference the existing FEM package folders with relative paths like:

`../square_with_moments_package/...`

## Compile instructions

Recommended once a TeX distribution is installed:

```powershell
cd C:\Users\nadir\Desktop\FEM\presentation_latex
python scripts/check_assets.py
pdflatex main.tex
pdflatex main.tex
```

If `latexmk` is available:

```powershell
latexmk -pdf main.tex
```

On this machine, MiKTeX was installed and a helper script is available:

```powershell
cd C:\Users\nadir\Desktop\FEM\presentation_latex
powershell -ExecutionPolicy Bypass -File .\build_presentation.ps1
```

## Current limitation

No TeX engine is installed on the machine where this draft was generated, so the deck was built and asset-checked but not compiled locally yet.

If you run the checker before moving the folder into `FEM`, pass the FEM root explicitly:

```powershell
python scripts/check_assets.py --fem-root C:\Users\nadir\Desktop\FEM
```
