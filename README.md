# Cam Group site

The website of the Cam apps ([CamLid](https://github.com/vdqvinh2004/cam-lid),
[CamNotch](https://github.com/vdqvinh2004/cam-notch), [cam-face](https://github.com/vdqvinh2004/cam-face)), in English
and Tiếng Việt, served by GitHub Pages: https://vdqvinh2004.github.io/cam-site/

- `build.py` holds all text and writes the pages (`index.html`, `<app>/index.html`, and the same under `vi/`).
  Edit it, run `python3 build.py`, and commit the generated files with it.
- `assets/release.js` points each Download button at the newest release's zip; without it the button opens the
  release page.
- `assets/img/` holds the icons and screenshots from each app's `docs/assets`.

Preview: `python3 -m http.server` and open http://localhost:8000/.
