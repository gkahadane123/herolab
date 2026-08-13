# Hero Lab

A browser for a library of **AI-generated background visuals**, and a playground for dropping them straight into a **landing-page hero mockup**.

**Live:** https://gkahadane123.github.io/herolab/

## What it does

- **Mockup mode** — each visual becomes a full landing-page hero (nav, headline, subhead, CTAs, trust line) with **two independent shuffles**:
  - **Background** — a new random visual + marketing copy matched to its category.
  - **Fonts** — a new Google Fonts pairing + layout, applied to the same copy.
- **Device / ratio frames** — preview the hero as Desktop, Mobile (9:16), Square (1:1) or Ultrawide (21:9). Hero text re-scales to the frame via CSS container queries.
- **Texture & tone** — grain, vignette, grid, scanlines, mono and warm treatments.
- **Upload your own** — drop in any image to mock it up with copy + fonts.
- **Library** — search/filter all 131 visuals by name, tag, mood or colour; open any in a lightbox or send it straight to the mockup.

## Keyboard

| Key | Action |
|-----|--------|
| `Space` / `→` | Shuffle background |
| `←` | Previous background |
| `F` | Shuffle fonts |
| `R` | Cycle device frame |
| `X` | Cycle texture / tone |
| `U` | Upload your own image |
| `C` | Cycle category filter |
| `H` | Hide / show the UI |
| `S` | Save current background |
| `G` | Toggle Library |

## Running

It's a static site — open `index.html` directly, or serve the folder:

```bash
npx serve .
```

Fonts load from Google Fonts, so typography needs an internet connection; everything else is local.

## Contents

| File | Purpose |
|------|---------|
| `index.html` | The app |
| `metadata.js` | The 131 visuals with titles, descriptions, categories, tags, palettes |
| `fonts.js` | Google Font pairings |
| `copy.js` | Sample landing copy per category |
| `images/` | The background renders (compressed JPGs) |
| `TAGS.csv` | Human-readable tag sheet (maps to the source Figma frames) |
| `_build/` | Regeneration sources (manifest, assembler) |

Backgrounds originate from the "Super Visuals — Backgrounds Library" Figma file; each was tagged by visual inspection.
