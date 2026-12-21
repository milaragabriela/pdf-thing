# pdf-thing

A static page with one button that opens a PDF (stored in Google Drive), with a soundtrack playing in the background. Built for GitHub Pages; there's no build step.

## Swap out the placeholders

| What | File | Notes |
| --- | --- | --- |
| PDF | Google Drive link on `#open-pdf` in `index.html` | Keep the Drive file's sharing set to **Restricted**: this page is public, so anyone can see the link, and Drive's sharing is what keeps the file private. |
| Music | `assets/original-soundtrack.mp3` | An original piece synthesized by `tools/compose-soundtrack.py` (no copyrighted material). The `<audio id="song">` tag tries `assets/soundtrack.mp3` first: that path is git-ignored, so a file there plays only on your machine and never gets published. Starts at 0:09 (`#t=9` and `START_AT` in `script.js`) and loops back there; browsers only allow sound after the visitor's first click or key press, so it starts then. |
| Gollum | `assets/gollum.png` | A cut-out (transparent background) of the painting. The button and the fingertip overlay are positioned in `styles.css` in image-pixel percentages (`x / 534`, `y / 682`); a different image needs new numbers. |
| Background scene | the `<svg class="scene">` in `index.html` | Drawn in code. To use a picture instead, delete the SVG and set a `background-image` on `body`. |
| Page UI | `index.html` (inside `<main>`), `styles.css` | Keep the element with `id="open-pdf"`. |

## Publish

1. Push to `main` on GitHub.
2. Under **Settings → Pages**, set **Source** to **GitHub Actions**. The workflow in `.github/workflows/pages.yml` deploys on every push to `main`.

## Preview locally

```sh
python3 -m http.server 8000
```

Then open http://localhost:8000.
