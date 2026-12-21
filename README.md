# pdf-thing

A static page with one button that opens a PDF in the browser, with a song looping in the background. Built for GitHub Pages; there's no build step.

## Swap out the placeholders

| What | File | Notes |
| --- | --- | --- |
| PDF | `assets/document.pdf` | Overwrite with your file, or change the `href` of `#open-pdf` in `index.html`. |
| Song | `assets/song.wav` | Use any browser format (`.mp3` is smallest). If the name changes, update the `src` of `#song` in `index.html`. |
| Page UI | `index.html` (inside `<main>`), `styles.css` | Keep an element with `id="open-pdf"` and the `<audio id="song">` tag, or update `script.js`. |

Browsers block autoplay with sound, so the song starts on the visitor's first click or key press. The ♪ button in the corner plays and pauses it.

## Publish

1. Push to `main` on GitHub.
2. Under **Settings → Pages**, set **Source** to **GitHub Actions**. The workflow in `.github/workflows/pages.yml` deploys on every push to `main`.

## Preview locally

```sh
python3 -m http.server 8000
```

Then open http://localhost:8000.
