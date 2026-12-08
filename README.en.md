<div align="center">

[中文](README.md) &nbsp;|&nbsp; English

</div>

# zhouxing-ppt-skill

**v1.0.0** · Five carefully crafted presentation themes that let an AI agent build editable, offline HTML presentations in English or Chinese, with PDF download.

## Features

- **Five themes**: Steel, Warm, Overprint, Pinboard and Assembly
- **30 sample pages per theme**: covers, statements, processes, comparisons and many chart types (bar, line, donut, Sankey, funnel, waterfall, radar, box plot, heat map …). The agent picks a layout for each page's content. More layouts will be added over time.
- **30 original SVG illustrations per theme**, swappable while presenting
- **English and Chinese templates**, each tuned separately for type size and spacing; every font is embedded, so decks open offline
- The result is **a single HTML file**: edit text in the browser, replace artwork, toggle motion, download HTML or PDF
- Each theme has its own **cursor** and **entrance motion**
- Build scripts use only the Python 3 standard library — **nothing to install**

## Install

Put the repository where your agent loads skills, for example:

```sh
# Claude Code
git clone https://github.com/ZhouXing-AI/zhouxing-ppt-skill.git ~/.claude/skills/zhouxing-ppt-skill
# Codex
git clone https://github.com/ZhouXing-AI/zhouxing-ppt-skill.git ~/.codex/skills/zhouxing-ppt-skill
```

Any other agent that reads `SKILL.md` skills works the same way. Requires Python 3.9 or newer.

## Use

Just ask your agent, for example:

> Use the Steel theme from zhouxing-ppt-skill to turn these notes into an English project review.

> 用 zhouxing-ppt-skill 的 Warm 主题，把这份年度志愿者总结做成 12 页的中文演示。

The agent follows [SKILL.md](SKILL.md) (written in Chinese): create a working copy → rewrite the pages for your content → build `index.html` → check screenshots. You can also do it by hand:

```sh
python3 scripts/create_deck.py --style steel --lang en --title "Project review" --out ~/Desktop/project-review
# edit ~/Desktop/project-review/source/slides.html
python3 scripts/build_deck.py --project ~/Desktop/project-review
```

While presenting: ← → to move, O for contents, E to edit text, F for full screen; the bottom toolbar edits text, replaces artwork, toggles motion and downloads HTML or PDF. Each PDF page is a high-resolution image; the output is not a PPTX file.

## Themes

### [1. Steel](references/steel.md)

Cool grey paper, ink black and one vermilion accent; bold headlines beside machined silver sculptures; flat, precise charts. For project reviews, proposals and design retrospectives.

<img src="assets/styles/steel/previews/slide-01.webp" alt="Steel page 1" width="32%" /> <img src="assets/styles/steel/previews/slide-03.webp" alt="Steel page 3" width="32%" /> <img src="assets/styles/steel/previews/slide-08.webp" alt="Steel page 8" width="32%" />
<img src="assets/styles/steel/previews/slide-18.webp" alt="Steel page 18" width="32%" /> <img src="assets/styles/steel/previews/slide-21.webp" alt="Steel page 21" width="32%" /> <img src="assets/styles/steel/previews/slide-24.webp" alt="Steel page 24" width="32%" />

### [2. Warm](references/warm.md)

Warm paper and soft watercolour, handwritten headlines, gentle everyday still lifes and quiet, readable charts. For care, service, community, education and team culture.

<img src="assets/styles/warm/previews/slide-01.webp" alt="Warm page 1" width="32%" /> <img src="assets/styles/warm/previews/slide-02.webp" alt="Warm page 2" width="32%" /> <img src="assets/styles/warm/previews/slide-10.webp" alt="Warm page 10" width="32%" />
<img src="assets/styles/warm/previews/slide-27.webp" alt="Warm page 27" width="32%" /> <img src="assets/styles/warm/previews/slide-17.webp" alt="Warm page 17" width="32%" /> <img src="assets/styles/warm/previews/slide-19.webp" alt="Warm page 19" width="32%" />

### [3. Overprint](references/overprint.md)

Two-colour overprinting on cream paper: condensed poster headlines, paper grain, zine layouts and fine engraved rosettes. For publishing, content strategy, events, brand work and research releases.

<img src="assets/styles/overprint/previews/slide-01.webp" alt="Overprint page 1" width="32%" /> <img src="assets/styles/overprint/previews/slide-02.webp" alt="Overprint page 2" width="32%" /> <img src="assets/styles/overprint/previews/slide-07.webp" alt="Overprint page 7" width="32%" />
<img src="assets/styles/overprint/previews/slide-14.webp" alt="Overprint page 14" width="32%" /> <img src="assets/styles/overprint/previews/slide-19.webp" alt="Overprint page 19" width="32%" /> <img src="assets/styles/overprint/previews/slide-30.webp" alt="Overprint page 30" width="32%" />

### [4. Pinboard](references/pinboard.md)

Warm paper and moss green: print textures, sticky notes and tape collage, and the widest range of charts. For workshops, co-creation sessions, retrospectives and research findings.

<img src="assets/styles/pinboard/previews/slide-01.webp" alt="Pinboard page 1" width="32%" /> <img src="assets/styles/pinboard/previews/slide-03.webp" alt="Pinboard page 3" width="32%" /> <img src="assets/styles/pinboard/previews/slide-06.webp" alt="Pinboard page 6" width="32%" />
<img src="assets/styles/pinboard/previews/slide-12.webp" alt="Pinboard page 12" width="32%" /> <img src="assets/styles/pinboard/previews/slide-16.webp" alt="Pinboard page 16" width="32%" /> <img src="assets/styles/pinboard/previews/slide-30.webp" alt="Pinboard page 30" width="32%" />

### [5. Assembly](references/assembly.md)

Warm paper and vermilion: technical structure drawings, serif headlines and multi-dimensional charts. For methods, system design, process improvement and research analysis.

<img src="assets/styles/assembly/previews/slide-01.webp" alt="Assembly page 1" width="32%" /> <img src="assets/styles/assembly/previews/slide-03.webp" alt="Assembly page 3" width="32%" /> <img src="assets/styles/assembly/previews/slide-11.webp" alt="Assembly page 11" width="32%" />
<img src="assets/styles/assembly/previews/slide-18.webp" alt="Assembly page 18" width="32%" /> <img src="assets/styles/assembly/previews/slide-28.webp" alt="Assembly page 28" width="32%" /> <img src="assets/styles/assembly/previews/slide-30.webp" alt="Assembly page 30" width="32%" />

Screenshots show the English samples; every theme also ships the same 30 pages in Chinese.

## Repository layout

```
SKILL.md                 instructions the agent reads
styles.json              theme registry
references/              per-theme guides, writing and chart rules, maintenance notes
scripts/                 create_deck.py · build_deck.py · capture_previews.py · check_skill.py
assets/styles/<theme>/   templates, fonts, artwork, licences, previews
```

To add layouts or themes see [references/maintaining.md](references/maintaining.md) (Chinese); run `python3 scripts/check_skill.py` before a release.

## Licence

Code, documentation, templates and all SVG artwork are released under the [MIT licence](LICENSE) and free for commercial use. The bundled fonts (SIL OFL 1.1 / Apache 2.0) and two JavaScript libraries (MIT) keep their own licences — see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
