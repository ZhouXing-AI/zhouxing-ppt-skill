<div align="center">

<a href="README.md"><img src="assets/readme/lang-zh-off.svg" alt="中文" height="36" /></a>&nbsp;&nbsp;<img src="assets/readme/lang-en-on.svg" alt="English (current)" height="36" />

</div>

# zhouxing-ppt-skill

**v1.1.0** · Six carefully crafted presentation themes that let an AI agent build editable, offline HTML presentations in English or Chinese, with PDF download.

## Features

- **Works with common agents**: a standard skill (`SKILL.md`) that any agent able to read skills and run Python can use, for example:
  - Global: Claude Code, Codex, Antigravity, Cursor (now Grok Build), GitHub Copilot, OpenClaw, Manus
  - China: 豆包工作 (Doubao), WorkBuddy, DeepSeek Harness, Trae, Kimi, Zhipu AutoClaw, MiniMax Code, Qoder, CodeBuddy
- **Six themes**: Indigo Fabric, Steel, Warm, Overprint, Assembly and Pinboard
- **30 sample pages per theme** (100 in Indigo Fabric): covers, statements, processes, comparisons and many chart types (bar, line, donut, Sankey, funnel, waterfall, radar, box plot, heat map …). The agent picks a layout for each page's content. More layouts will be added over time.
- **30 original illustrations per theme** (rendered thread and cloth in Indigo Fabric, SVG in the other five), swappable while presenting
- **Indigo Fabric downloads PPTX**: 30 chart layouts become native charts and 6 become native tables, so numbers can still be changed in WPS; fonts are embedded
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

## Use

Just ask your agent, for example:

> Use the Steel theme from zhouxing-ppt-skill to turn these notes into an English project review.

> 用 zhouxing-ppt-skill 的 Warm 主题，把这份年度志愿者总结做成 12 页的中文演示。

The agent follows [SKILL.md](SKILL.md) (written in Chinese): create a working copy → rewrite the pages for your content → build `index.html` → check screenshots. You can also do it by hand:

```sh
python3 scripts/create_deck.py --style steel --lang en --title "Project review" --out ~/Desktop/project-review
# edit ~/Desktop/project-review/source/slides.html (source/pages.json for the Indigo Fabric theme)
python3 scripts/build_deck.py --project ~/Desktop/project-review
```

While presenting: ← → to move, O for contents, E to edit text, F for full screen; the bottom toolbar edits text, replaces artwork, toggles motion and downloads HTML or PDF. Each PDF page is a high-resolution image; apart from Indigo Fabric, the output is not a PPTX file.

## Themes

### [1. Indigo Fabric](references/indigo-fabric.md)

**Style**: Pale pages of indigo silk with one red thread for the target; serif headlines; 120 report layouts that re-flow as items and text change; downloads PPTX with charts you can still edit\
**Best for**: `annual reviews` `performance reviews` `quarterly reports` `project reports`

<img src="assets/styles/indigo-fabric/previews/slide-01.webp" alt="Indigo Fabric page 1" width="32%" /> <img src="assets/styles/indigo-fabric/previews/slide-13.webp" alt="Indigo Fabric page 13" width="32%" /> <img src="assets/styles/indigo-fabric/previews/slide-29.webp" alt="Indigo Fabric page 29" width="32%" />
<img src="assets/styles/indigo-fabric/previews/slide-35.webp" alt="Indigo Fabric page 35" width="32%" /> <img src="assets/styles/indigo-fabric/previews/slide-63.webp" alt="Indigo Fabric page 63" width="32%" /> <img src="assets/styles/indigo-fabric/previews/slide-50.webp" alt="Indigo Fabric page 50" width="32%" />

### [2. Steel](references/steel.md)

**Style**: Cool grey paper, ink black and one vermilion accent; bold headlines beside machined silver sculptures; flat, precise charts\
**Best for**: `project reviews` `proposals` `design retrospectives`

<img src="assets/styles/steel/previews/slide-01.webp" alt="Steel page 1" width="32%" /> <img src="assets/styles/steel/previews/slide-03.webp" alt="Steel page 3" width="32%" /> <img src="assets/styles/steel/previews/slide-08.webp" alt="Steel page 8" width="32%" />
<img src="assets/styles/steel/previews/slide-18.webp" alt="Steel page 18" width="32%" /> <img src="assets/styles/steel/previews/slide-21.webp" alt="Steel page 21" width="32%" /> <img src="assets/styles/steel/previews/slide-24.webp" alt="Steel page 24" width="32%" />

### [3. Warm](references/warm.md)

**Style**: Warm paper and soft watercolour, handwritten headlines, gentle everyday still lifes and quiet, readable charts\
**Best for**: `care` `service` `community` `education` `team culture`

<img src="assets/styles/warm/previews/slide-01.webp" alt="Warm page 1" width="32%" /> <img src="assets/styles/warm/previews/slide-02.webp" alt="Warm page 2" width="32%" /> <img src="assets/styles/warm/previews/slide-10.webp" alt="Warm page 10" width="32%" />
<img src="assets/styles/warm/previews/slide-27.webp" alt="Warm page 27" width="32%" /> <img src="assets/styles/warm/previews/slide-17.webp" alt="Warm page 17" width="32%" /> <img src="assets/styles/warm/previews/slide-19.webp" alt="Warm page 19" width="32%" />

### [4. Overprint](references/overprint.md)

**Style**: Two-colour overprinting on cream paper, condensed poster headlines, paper grain, zine layouts and fine engraved rosettes\
**Best for**: `publishing` `content strategy` `events` `brand work` `research releases`

<img src="assets/styles/overprint/previews/slide-01.webp" alt="Overprint page 1" width="32%" /> <img src="assets/styles/overprint/previews/slide-02.webp" alt="Overprint page 2" width="32%" /> <img src="assets/styles/overprint/previews/slide-07.webp" alt="Overprint page 7" width="32%" />
<img src="assets/styles/overprint/previews/slide-14.webp" alt="Overprint page 14" width="32%" /> <img src="assets/styles/overprint/previews/slide-19.webp" alt="Overprint page 19" width="32%" /> <img src="assets/styles/overprint/previews/slide-30.webp" alt="Overprint page 30" width="32%" />

### [5. Assembly](references/assembly.md)

**Style**: Warm paper and vermilion, technical structure drawings, serif headlines and multi-dimensional charts\
**Best for**: `methods` `system design` `process improvement` `research analysis`

<img src="assets/styles/assembly/previews/slide-01.webp" alt="Assembly page 1" width="32%" /> <img src="assets/styles/assembly/previews/slide-03.webp" alt="Assembly page 3" width="32%" /> <img src="assets/styles/assembly/previews/slide-07.webp" alt="Assembly page 7" width="32%" />
<img src="assets/styles/assembly/previews/slide-05.webp" alt="Assembly page 5" width="32%" /> <img src="assets/styles/assembly/previews/slide-28.webp" alt="Assembly page 28" width="32%" /> <img src="assets/styles/assembly/previews/slide-29.webp" alt="Assembly page 29" width="32%" />

### [6. Pinboard](references/pinboard.md)

**Style**: Warm paper and moss green, print textures, sticky notes and tape collage, and the widest range of charts\
**Best for**: `workshops` `co-creation sessions` `retrospectives` `research findings`

<img src="assets/styles/pinboard/previews/slide-01.webp" alt="Pinboard page 1" width="32%" /> <img src="assets/styles/pinboard/previews/slide-02.webp" alt="Pinboard page 2" width="32%" /> <img src="assets/styles/pinboard/previews/slide-03.webp" alt="Pinboard page 3" width="32%" />
<img src="assets/styles/pinboard/previews/slide-04.webp" alt="Pinboard page 4" width="32%" /> <img src="assets/styles/pinboard/previews/slide-06.webp" alt="Pinboard page 6" width="32%" /> <img src="assets/styles/pinboard/previews/slide-05.webp" alt="Pinboard page 5" width="32%" />

Screenshots show the English samples; every theme also ships the same pages in Chinese.

## Repository layout

```
SKILL.md                 instructions the agent reads
styles.json              theme registry
references/              per-theme guides, writing and chart rules, maintenance notes
scripts/                 create_deck.py · build_deck.py · capture_previews.py · check_skill.py
assets/styles/<theme>/   templates, fonts, artwork, licences, previews
assets/readme/           buttons used on this page
```

To add layouts or themes see [references/maintaining.md](references/maintaining.md) (Chinese); run `python3 scripts/check_skill.py` before a release.

## Licence

Code, documentation, templates and all artwork are released under the [MIT licence](LICENSE) and free for commercial use. The bundled fonts (SIL OFL 1.1 / Apache 2.0) and two JavaScript libraries (MIT) keep their own licences — see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
