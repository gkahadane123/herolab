# HeroLens

A studio for browsing a library of **AI-generated background visuals** and dropping any of them into a **landing-page hero mockup** — with live typography, device framing, texture/effects, and stock-photo search.

**Live:** https://gkahadane123.github.io/herolab/

Curated AI visuals by [@uihssn](https://x.com/uihssn).

## What it does

- **Mockup mode** — each visual becomes a full landing-page hero (nav, headline, subhead, CTAs, trust line) with **two independent shuffles**:
  - **Background** — a new random visual + marketing copy matched to its category.
  - **Fonts** — a new Google Fonts pairing + layout, applied to the same copy.
- **Auto light/dark** — the hero automatically detects whether the image is light or dark and switches to dark or light text for legibility (override with Auto / Light / Dark in the effects panel).
- **Auto-shuffle** — a play button keeps shuffling backgrounds on a timer.
- **Device / ratio frames** — Desktop, Mobile (9:16), Square (1:1), Ultrawide (21:9); hero text re-scales to the frame.
- **Grain & Texture panel** (HeroKit-style) — grain, vignette and overlay-opacity sliders; pattern overlays (Grid, Dots, Iso, Hex, Waves, Scan, Plus, ASCII) with a size control; blend-mode and tone (mono/warm/cool) selectors.
- **Upload your own** — drop in any image to mock it up.
- **Library** — search/filter all 131 curated visuals, plus **Pexels** and **Unsplash** tabs with live search and photographer attribution.

## Keyboard

| Key | Action | Key | Action |
|-----|--------|-----|--------|
| `Space` / `→` | Shuffle background | `R` | Cycle device frame |
| `←` | Previous background | `X` | Open grain & texture panel |
| `F` | Shuffle fonts | `P` | Auto-shuffle on/off |
| `C` | Cycle category | `U` | Upload your own |
| `H` | Hide / show UI | `S` | Save background |
| `G` | Toggle Library | | |

## Stock image API keys

Pexels and Unsplash read their keys from `config.js` (client-side):

```js
window.HEROLAB_CONFIG = { PEXELS_KEY: "…", UNSPLASH_KEY: "…" };
```

- Pexels — https://www.pexels.com/api/
- Unsplash — https://unsplash.com/developers (use the **Access Key** only; never the Secret Key)

These keys ship in the site's JS and are publicly visible (the chosen client-side setup). Both services' photographer attribution is shown automatically.

## Credits

- Curated AI background visuals: **[@uihssn](https://x.com/uihssn)**
- Stock photos: Pexels & Unsplash contributors (credited per image)

## Contents

| File | Purpose |
|------|---------|
| `index.html` | The app |
| `metadata.js` | The 131 visuals with titles, tags, palettes |
| `config.js` | Your Pexels / Unsplash API keys |
| `fonts.js` | Google Font pairings |
| `copy.js` | Sample landing copy per category |
| `images/` | The background renders (compressed JPGs) |
| `TAGS.csv` | Human-readable tag sheet |
| `_build/` | Regeneration sources |

Run locally: open `index.html`, or serve with `npx serve .`. Fonts and stock search need internet.
