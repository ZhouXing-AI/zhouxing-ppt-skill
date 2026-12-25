# Changelog

## 1.1.0 — 2026-12-25

- New theme **Indigo Fabric · 深蓝布纹** for reports and annual reviews: 100 sample pages in English and Chinese, one layout per page, plus 20 spare layouts (120 in all). Indigo silk on pale pages with one red thread for the target, serif fonts, 30 rendered artworks of thread, cloth and tailoring tools, and its own cursor: a steel needle trailing a red thread.
- Indigo Fabric decks can also be downloaded as **PPTX**: 30 chart layouts become native charts and 6 become native tables, so numbers can still be changed in WPS or PowerPoint; text stays text and the fonts are embedded. The 200 sample pages were checked in WPS for Mac.
- Indigo Fabric pages are written as content in `source/pages.json`; `source/layouts.py` works out positions, sizes and chart geometry. Item counts, columns and text length re-flow by themselves, long headlines shrink and fold, and a paragraph never ends on a lone word. A wrong count, a misspelt field, a number written as text or totals that do not add up stop the build with the page and the fix.
- Indigo Fabric takes your own pictures by file name in `source/media/` (portraits, screenshots, photos, QR codes); four layouts take an `artwork` name, and the picture can be replaced while presenting.
- `scripts/build_deck.py`, `create_deck.py` and `check_skill.py` support themes written in `pages.json`; `capture_previews.py` also accepts WebP artwork.
- Indigo Fabric is listed first, so the themes are renumbered: 第一套 is now Indigo Fabric, and Steel, Warm, Overprint, Assembly and Pinboard are 第二套 to 第六套. Theme IDs (`steel`, `warm`, …) are unchanged.

## 1.0.0 — 2026-12-08

First release, with five themes: Steel, Warm, Overprint, Assembly and Pinboard.

- Every theme ships 30 sample pages in English and in Chinese, 30 original SVG illustrations, its own fonts, cursor and entrance motion.
- Themes are stored as editable source (`source/`, `fonts/`, `graphics/`, `licenses/`, `locales/zh-CN/`) and built into a single offline HTML file by `scripts/build_deck.py`; the build checks that every Chinese character is covered by the embedded fonts and that artwork SVGs are safe.
- Presentations can edit text, replace artwork, toggle motion and download HTML or PDF in the browser.
- `scripts/capture_previews.py` renders the preview images; `scripts/check_skill.py` checks the whole Skill before a release.
