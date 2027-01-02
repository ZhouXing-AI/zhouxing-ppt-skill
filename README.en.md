<div align="center">

<a href="README.md"><img src="assets/readme/lang-zh-off.svg" alt="中文" height="36" /></a>&nbsp;&nbsp;<img src="assets/readme/lang-en-on.svg" alt="English (current)" height="36" />

</div>

# zhouxing-ppt-skill

**v1.5.0** · Six carefully crafted presentation themes that let an AI agent build editable, offline HTML presentations in English or Chinese, with PDF download.

<picture>
  <source type="image/heic" srcset="assets/readme/en/motion.webp">
  <source type="image/avif" srcset="assets/readme/en/motion.avif">
  <img src="assets/readme/en/motion.webp" alt="Entrance animations on eight pages of Steel, Indigo and Warm" width="100%">
</picture>

## Features

- **Works with common agents**: a standard skill (`SKILL.md`) that any agent able to read skills and run Python can use, for example:
  - Global: Claude Code, Codex, Antigravity, Cursor (now Grok Build), GitHub Copilot, OpenClaw, Manus
  - China: 豆包工作 (Doubao), WorkBuddy, DeepSeek Harness, Trae, Kimi, Zhipu AutoClaw, MiniMax Code, Qoder, CodeBuddy
- **Six themes**: Indigo, Steel, Warm, Overprint, Joinery and Pinboard
- **100 sample pages in one theme**: Indigo, Steel, Warm and Joinery already have all 100; Overprint and Pinboard have 30 each for now and will grow to 100. Covers, statements, processes, comparisons and many chart types (bar, line, donut, Sankey, funnel, waterfall, radar, box plot, heat map …). The agent picks a layout for each page's content.
- **30 original illustrations in each of three themes** (SVG), swappable while presenting (in Warm the agent picks them to fit your content, so there is no swap button); Indigo, Steel and Joinery need none: cloth, steel and wood are the picture, drawn from your numbers
- **Indigo, Steel, Warm and Joinery download PPTX**: Indigo has 30 native charts and 6 native tables, Steel has 30 native charts, Warm has 6 and Joinery has 10, and they follow when you change a number; all four keep their entrance animations; fonts are embedded; all checked in WPS for Mac
- **Takes pictures your agent draws** (Indigo, Steel, Warm and Joinery): the guides have prompts ready to copy; write the file name and the white background is removed for you
- **English and Chinese templates**, each tuned separately for type size and spacing; every font is embedded, so decks open offline
- The result is **a single HTML file**: edit text in the browser, replace artwork, toggle motion, download HTML or PDF
- Each theme has its own **cursor** and **entrance motion**
- Build scripts use only the Python 3 standard library — **nothing to install**

## Install

Hover over the box below, click the copy button in its top-right corner, and send the text to the agent you use. It will install the skill for you:

```text
Please install the zhouxing-ppt-skill skill:
https://github.com/ZhouXing-AI/zhouxing-ppt-skill

1. Clone the repository into the folder where you load skills,
   naming the folder zhouxing-ppt-skill. If it is already
   installed, update it to the latest version.
2. Check that Python 3.9 or newer is installed. If it is not,
   tell me how to install it.
3. When you are done, tell me where it is installed and whether
   I need to restart you before I can use it.
```

<details>
<summary>Install it yourself</summary>

Put the repository where your agent loads skills, for example:

```sh
# Claude Code
git clone https://github.com/ZhouXing-AI/zhouxing-ppt-skill.git ~/.claude/skills/zhouxing-ppt-skill
# Codex
git clone https://github.com/ZhouXing-AI/zhouxing-ppt-skill.git ~/.codex/skills/zhouxing-ppt-skill
```

Any other agent that reads `SKILL.md` skills works the same way. Requires Python 3.9 or newer.

</details>

If you find it useful, please <a href="https://github.com/ZhouXing-AI/zhouxing-ppt-skill#repo-title-component"><img src="assets/readme/star.svg" alt="Star" height="30" align="absmiddle" /></a> the repository. I will keep adding new themes.

## Use

Just ask your agent, for example:

> Use the Steel theme from zhouxing-ppt-skill to turn these notes into an English project review.

> Use the Warm theme from zhouxing-ppt-skill to make a 12-page deck from this volunteer report, and I would like to download it as PPTX.

The agent follows [SKILL.md](SKILL.md) (written in Chinese): create a working copy → rewrite the pages for your content → build `index.html` → check screenshots. You can also do it by hand:

```sh
python3 scripts/create_deck.py --style steel --lang en --title "Project review" --out ~/Desktop/project-review
# edit ~/Desktop/project-review/source/pages.json (Indigo, Steel, Warm and Joinery; source/slides.html in the other themes)
python3 scripts/build_deck.py --project ~/Desktop/project-review
```

While presenting: ← → to move, O for contents, E to edit text, F for full screen; the bottom toolbar edits text, replaces artwork (except in Indigo, Steel, Warm and Joinery), toggles motion and downloads HTML or PDF. Each PDF page is a high-resolution image; apart from Indigo, Steel, Warm and Joinery, the output is not a PPTX file.

## Themes

### [1. Indigo · 100 pages](references/indigo-fabric.md)

**Highlights**: 100 templates; HTML, PDF and animated PPTX; charts follow your numbers\
**Best for**: `annual reviews` `performance reviews` `quarterly reports` `project reports`

<img src="assets/styles/indigo-fabric/previews/slide-01.webp" alt="Indigo page 1" width="32%" /> <img src="assets/styles/indigo-fabric/previews/slide-13.webp" alt="Indigo page 13" width="32%" /> <img src="assets/styles/indigo-fabric/previews/slide-29.webp" alt="Indigo page 29" width="32%" />
<img src="assets/styles/indigo-fabric/previews/slide-35.webp" alt="Indigo page 35" width="32%" /> <img src="assets/styles/indigo-fabric/previews/slide-63.webp" alt="Indigo page 63" width="32%" /> <img src="assets/styles/indigo-fabric/previews/slide-50.webp" alt="Indigo page 50" width="32%" />

<details>
<summary><b>See all 100 pages</b></summary>
<br>

<img src="assets/readme/en/indigo-fabric-100.webp" alt="All 100 pages of Indigo" width="97%" />

</details>

### [2. Steel · 100 pages](references/steel.md)

**Highlights**: 100 templates; HTML, PDF and animated PPTX; charts follow your numbers\
**Best for**: `business reviews` `project updates` `annual recaps` `proposals` `product launches`

<img src="assets/styles/steel/previews/slide-01.webp" alt="Steel page 1" width="32%" /> <img src="assets/styles/steel/previews/slide-07.webp" alt="Steel page 7" width="32%" /> <img src="assets/styles/steel/previews/slide-16.webp" alt="Steel page 16" width="32%" />
<img src="assets/styles/steel/previews/slide-19.webp" alt="Steel page 19" width="32%" /> <img src="assets/styles/steel/previews/slide-42.webp" alt="Steel page 42" width="32%" /> <img src="assets/styles/steel/previews/slide-49.webp" alt="Steel page 49" width="32%" />

<details>
<summary><b>See all 100 pages</b></summary>
<br>

<img src="assets/readme/en/steel-100.webp" alt="All 100 pages of Steel" width="97%" />

</details>

### [3. Warm · 100 pages](references/warm.md)

**Highlights**: 100 templates; HTML, PDF and animated PPTX; charts follow your numbers\
**Best for**: `lessons` `event planning` `team sharing` `community projects` `brand stories`

<img src="assets/styles/warm/previews/slide-89.webp" alt="Warm page 89" width="32%" /> <img src="assets/styles/warm/previews/slide-85.webp" alt="Warm page 85" width="32%" /> <img src="assets/styles/warm/previews/slide-72.webp" alt="Warm page 72" width="32%" />
<img src="assets/styles/warm/previews/slide-84.webp" alt="Warm page 84" width="32%" /> <img src="assets/styles/warm/previews/slide-94.webp" alt="Warm page 94" width="32%" /> <img src="assets/styles/warm/previews/slide-82.webp" alt="Warm page 82" width="32%" />

<details>
<summary><b>See all 100 pages</b></summary>
<br>

<img src="assets/readme/en/warm-100.webp" alt="All 100 pages of Warm" width="97%" />

</details>

### [4. Overprint · 30 pages](references/overprint.md)

**Highlights**: Two-colour overprinting on cream paper, condensed poster headlines, paper grain, zine layouts and fine engraved rosettes\
**Best for**: `publishing` `content strategy` `events` `brand work` `research releases`

<img src="assets/styles/overprint/previews/slide-01.webp" alt="Overprint page 1" width="32%" /> <img src="assets/styles/overprint/previews/slide-02.webp" alt="Overprint page 2" width="32%" /> <img src="assets/styles/overprint/previews/slide-07.webp" alt="Overprint page 7" width="32%" />
<img src="assets/styles/overprint/previews/slide-14.webp" alt="Overprint page 14" width="32%" /> <img src="assets/styles/overprint/previews/slide-19.webp" alt="Overprint page 19" width="32%" /> <img src="assets/styles/overprint/previews/slide-30.webp" alt="Overprint page 30" width="32%" />

### [5. Joinery · 100 pages](references/joinery.md)

**Highlights**: 100 templates; HTML, PDF and animated PPTX; charts follow your numbers\
**Best for**: `frameworks` `process improvement` `business reviews` `comparing options` `product stories`

<img src="assets/styles/joinery/previews/slide-01.webp" alt="Joinery page 1" width="32%" /> <img src="assets/styles/joinery/previews/slide-05.webp" alt="Joinery page 5" width="32%" /> <img src="assets/styles/joinery/previews/slide-12.webp" alt="Joinery page 12" width="32%" />
<img src="assets/styles/joinery/previews/slide-42.webp" alt="Joinery page 42" width="32%" /> <img src="assets/styles/joinery/previews/slide-40.webp" alt="Joinery page 40" width="32%" /> <img src="assets/styles/joinery/previews/slide-09.webp" alt="Joinery page 9" width="32%" />

<details>
<summary><b>See all 100 pages</b></summary>
<br>

<img src="assets/readme/en/joinery-100.webp" alt="All 100 pages of Joinery" width="97%" />

</details>

### [6. Pinboard · 30 pages](references/pinboard.md)

**Highlights**: Warm paper and moss green, print textures, sticky notes and tape collage, and the widest range of charts\
**Best for**: `workshops` `co-creation sessions` `retrospectives` `research findings`

<img src="assets/styles/pinboard/previews/slide-01.webp" alt="Pinboard page 1" width="32%" /> <img src="assets/styles/pinboard/previews/slide-02.webp" alt="Pinboard page 2" width="32%" /> <img src="assets/styles/pinboard/previews/slide-03.webp" alt="Pinboard page 3" width="32%" />
<img src="assets/styles/pinboard/previews/slide-04.webp" alt="Pinboard page 4" width="32%" /> <img src="assets/styles/pinboard/previews/slide-06.webp" alt="Pinboard page 6" width="32%" /> <img src="assets/styles/pinboard/previews/slide-05.webp" alt="Pinboard page 5" width="32%" />

Screenshots show the English samples; every theme also ships the same number of pages in Chinese.

## Repository layout

```
SKILL.md                 instructions the agent reads
styles.json              theme registry
references/              per-theme guides, writing and chart rules, maintenance notes
scripts/                 create_deck.py · build_deck.py · capture_previews.py · check_skill.py
assets/styles/<theme>/   templates, fonts, artwork, licences, previews
assets/readme/           buttons and Chinese screenshots for the two READMEs
```

To add layouts or themes see [references/maintaining.md](references/maintaining.md) (Chinese); run `python3 scripts/check_skill.py` before a release.

## Licence

Code, documentation, templates and all artwork are released under the [MIT licence](LICENSE) and free for commercial use. The bundled fonts (SIL OFL 1.1 / Apache 2.0) and two JavaScript libraries (MIT) keep their own licences — see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
