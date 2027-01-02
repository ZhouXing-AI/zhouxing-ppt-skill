# Changelog

## 1.6.0 — 2027-01-02

- **Overprint · 叠印** has been removed. Decks already made with it are complete files and keep working; the theme itself is still in version 1.5.0 in the Git history.
- The themes after it move up: **Joinery · 红蓝木作** is now 第四套 and **Pinboard · 共创** is 第五套. Theme IDs are unchanged.

## 1.5.0 — 2027-01-01

- **Assembly · 构合** is now **Joinery · 红蓝木作** (ID `joinery`), rebuilt from the first page to the last: 100 sample pages in English and Chinese, 100 layouts, and every page is a small wooden object (a bent red batten, a round table, a railway, a folding ruler, a toy house, a marble run, an hourglass …) that is built from the numbers on the page. Asking for Assembly or 构合 still finds it. Decks already made with the old theme are not affected.
- Joinery is written in `source/pages.json`. The program measures the text, picks sizes and line breaks, works out totals, averages and drops, and paints the most important entry red; a wrong field, a wrong count, shares that do not add up or text that cannot fit stops the build and lists every page that needs a change. `joinery_make.py --show <layout>` prints the fields, how many characters fit and an example.
- In a finished Joinery deck the figures can be edited in the browser and the wood follows: totals and percentages change with it. The pictures are drawn after opening, the current page first; the PDF waits for them.
- The Joinery pointer is one still picture, half vermilion and half dusty blue with a bare wood edge. There is no trail and no script, so the system arrow can no longer show next to it.
- Joinery has no artwork library and no replace-artwork panel. `cover`, `steps-up`, `closing`, `line-up` and `plinths` take pictures of your own in `art`: the plain background is removed and a soft shadow is put under each one. `easel`, `photo-shelf` and `sliding-door` show photos and screenshots as they are, and `stamp` draws a QR code from a link. `joinery.md` has the prompts.
- Joinery can download **PPTX**: text stays text, every piece of wood (a table top, a drawer, a bead, a length of track) is its own picture, ten layouts (`beams`, `pencils`, `staircase`, `xylophone`, `yarn-board`, `hundred`, `kitchen-scale`, `spools`, `shuttles`, `marble-run`) become native charts (change a number in the data sheet and the wood moves with it), and the fonts are embedded. Entrance motion comes along as native PowerPoint animation that plays by itself when a page opens.
- `capture_previews.py` waits until the picture of the page has been drawn.

## 1.4.0 — 2027-01-01

- Every page of Indigo now has its own entrance, in both languages and for all 120 layouts: thread is woven into cloth, a red rope runs along its route, columns are dyed up to their height, and figures count up with them. Each one plays once and comes to rest on the still page within about five seconds. They follow the number of entries and the values you write, and need WebGL 2; without it a page simply fades in.
- In Indigo, text could stay hidden when you left a page and came straight back. Fixed.
- Indigo no longer has an artwork library or the replace-artwork panel. `prose`, `big-number`, `qa` and `questions` keep the picture they came with, or take one of your own in `art`: the plain background is removed. `indigo-fabric.md` has the prompt. `artwork` is no longer a field.
- In Indigo the dye in the glasses of `gauges` is clearer, and the cloth discs of `ring-layers` have softer shadows.
- The PPTX of Indigo now plays: every entrance comes along as native PowerPoint animation that starts by itself, rests within five seconds and can be changed in the animation pane, and pages fade into one another. Charts open as a whole, so a changed number still animates correctly.
- In the PPTX of Indigo, `revenue-chart`, `bar-line`, `multi-line` and `stair-numbers` now rescale when you type a much larger number; before, the bar could run off the top and lose its label.
- In Indigo the old page now fades out while the new one starts, so turning a page no longer shows an empty one in between. With motion switched off, and while editing, pages still change at once.

## 1.3.0 — 2027-01-01

- **Steel** is now Steel · 银钢红漆 (it was 精钢), rebuilt from the first page to the last: 100 sample pages in English and Chinese, 100 layouts. Every page has one large piece of real steel with a single part in red lacquer, and the charts are machines: springs carry the trend, a cut ingot shows the shares, a telescope narrows with every step, dominoes stop at the red one. Asking for 精钢 still finds it. Decks already made with the old theme are not affected.
- Steel is written in `source/pages.json`. The program measures the text, picks sizes and line breaks, draws the charts to scale and works out totals, averages and changes; a wrong field, a wrong count, shares that do not add up or text that cannot fit stops the build and lists every page that needs a change. `steel_make.py --show <layout>` prints the fields, how many characters fit and an example; running it without options also prints the figures it worked out.
- In a finished Steel deck a figure edited in the browser moves the steel with it, and totals, averages and percentages follow.
- Steel has no artwork library and no replace-artwork panel. Sixteen layouts take a picture of your own: `art` for one object on a plain background, which is cut out, or `image` for a photo or a screenshot, which is framed whole; `screenshot` puts it on a laptop, `logo-wall` puts each logo on a steel plate, `profile` puts a portrait on a badge. `steel.md` has the prompts.
- Steel can download **PPTX**: text stays text, large steel parts are pictures or short films, and thirty layouts (`results-chart`, `line-chart`, `monthly-chart`, `goal-progress`, `timeline`, `before-after-chart`, `resource-allocation`, `response-trend`, `touchpoint-heatmap`, `demand-ranking`, `cohort-funnel`, `improvement-waterfall`, `capability-radar`, `feedback-distribution`, `share-chart`, `dumbbell-chart`, `x-out-of-y`, `paired-bars`, `stacked-columns`, `big-percent`, `mirror-bars`, `scatter-plot`, `multi-line`, `star-rating`, `kpi-gauges`, `histogram`, `target-bars`, `pareto-chart`, `mix-bars`, `gantt`) become native charts: change a number in the data sheet and the steel moves with it. The fonts are embedded and entrance motion comes along as native PowerPoint animation. The 200 sample pages and the thirty charts were checked in WPS for Mac.
- Steel has new fonts, Glow Sans SC Extended for Chinese and D-DIN for Latin letters and figures, and its pointer is one still picture, a small red arrow with a silver edge.
- **Indigo Fabric · 深蓝布纹** is now called **Indigo · 深蓝布纹**. Only the English name changed: the ID is still `indigo-fabric`, and asking for Indigo Fabric still finds it.

## 1.2.0 — 2026-12-30

- **Warm** is now Warm · 暖调水彩 (it was 暖意), with 100 sample pages in English and Chinese, 99 layouts and a brighter palette. Pages are written as content in `source/pages.json`; `source/layouts/warm_*.py` works out sizes, line breaks, chart geometry, pictures and motion. A wrong field, a wrong count or text that cannot fit stops the build and lists every page that needs a change. `warm_make.py --show <layout>` prints the fields of one layout. Decks made with the old 30 pages keep working, because a deck carries its own templates.
- Warm can download **PPTX**: text stays text, lines and cards become shapes, every painting is its own picture, and six layouts (`columns`, `bars`, `ring`, `stacked-bars`, `grouped-columns`, `waterfall`) become native charts whose numbers can still be changed; the fonts are embedded. Entrance motion comes along as native PowerPoint animation that plays by itself when a page opens.
- Warm takes pictures you draw yourself: write a path in `art` and the plain background and the pale shadow under the object are removed, then it stands on the page like the theme's own pictures. `warm.md` has the prompts to copy, the layouts that take pictures and their sizes, and what to do when there is no picture at all.
- Warm no longer has the replace-artwork panel: pictures are chosen in `source/pages.json`, and a deck is about 6.7 MB smaller. Its pointer is now one still picture, a small coral arrow, instead of a brush with a trail.
- The Chinese README now shows Chinese theme names and Chinese screenshots, the English one English names and English screenshots.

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
