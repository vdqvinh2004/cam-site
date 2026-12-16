# Cam Group site

The website of the Cam apps, [CamLid](https://github.com/vdqvinh2004/cam-lid),
[CamNotch](https://github.com/vdqvinh2004/cam-notch) and [CamFace](https://github.com/vdqvinh2004/cam-face), in English
and Tiếng Việt, served by GitHub Pages: https://vdqvinh2004.github.io/cam-site/

The site is for everyday users: plain language, no API names. Each app's README is the technical reference.

## Layout

- `build.py` holds all text and writes the pages: `index.html`, `<app>/index.html`, and the same under `vi/`. It uses
  only the Python standard library. Edit it, run `python3 build.py`, and commit the generated files with it.
- `assets/style.css`: Light and Dark themes from `prefers-color-scheme`, or the Auto / Light / Dark switch.
- `assets/theme.js` runs the switch and keeps the choice in `localStorage`; a one-line script in each page's `<head>`
  applies it before the stylesheet loads, so the page never flashes the other theme.
- `assets/playground.js`: the *Try it* demo on each app page (the CamNotch island, the CamLid Mac and Dashboard, the
  CamFace Lock Screen). Its text comes from `PLAYGROUND` in `build.py`, as JSON in the page.
- `assets/release.js` points each Download button at the newest release's zip and shows its version, cached for an
  hour. Without it, or when GitHub's API is rate-limited, the button opens the release page.
- `assets/img/`: icons, favicons and screenshots from each app's `docs/assets`, as WebP. A screenshot with an
  `-light` twin swaps with the theme.

## Preview

```sh
python3 build.py
python3 -m http.server
```

Then open http://localhost:8000/. Check both themes, at desktop and phone widths.
