# 维护：扩充版式、新增主题、发布

这份给维护本 Skill 的人看。普通的演示制作不需要读，也不要回写模板。

## 主题文件夹的结构

```
assets/styles/<id>/
  deck.json                 英文样稿的元数据（title、subtitle、download_name、style、lang、fonts）
  source/shell.html         页面外壳（带 @@zx:…@@ 记号）
  source/slides.html        英文样稿的全部页面（Indigo、Steel、Warm、Joinery 没有，见下面“Steel 的版式”“Warm 的版式”“Indigo 的版式”）
  source/parts/*.css|*.js   样式、播放器、配图面板、鼠标、动效、PDF 导出、两个第三方库
  source/ui.json            界面文字
  source/media/             页面内嵌的少量图片
  fonts/                    字体文件 + 中文字体的覆盖记录 *-coverage.json
  graphics/                 catalog.json + 配图（SVG；Indigo、Steel、Joinery 没有，登记表里 `artwork` 写 0）
  licenses/                 字体与第三方库的许可（打包进成品）
  locales/zh-CN/            中文模板：和上面同样的相对路径，只放与英文不同的文件；
                            deck.json 只写与英文不同的键
  previews/                 英文样稿截图 slide-NN.webp 和配图一览 artwork.webp
```

`create_deck.py` 先复制主题根目录，再把 `locales/<语言>/` 叠上去，`deck.json` 合并；`build_deck.py` 按记号拼成单个 HTML。

## 给一套主题加版式（30 → 50 → 80 → 100 页）

1. **英文页面**：在 `source/slides.html` 里加新的 `<section>`。沿用这套主题的页面写法（见 `references/<id>.md`）：新版式用新的编号或类名（Pinboard 是下一个 `sNN`，Overprint 是新的 `data-slide` 和 `enNN-`／`zhNN-` 前缀）。SVG 的 `id` 都要带本页前缀。
2. **中文页面**：在 `locales/zh-CN/source/slides.html` 的同一位置加对应的中文页。两份的页数和顺序要一致。
3. **样式**：新版式的规则写进 `source/parts/theme.css`，**中文模板有自己的一份 `locales/zh-CN/source/parts/theme.css`（Overprint 除外），要同样加进去**，再按中文调字号和字距。英文专用的微调放在英文那份里。
4. **动效**：Pinboard 的图表动效在 `source/parts/chart-motion.js` 里按版式编号写；新版式要动效就在那里加一段（不加则没有图表动效，但页面照常显示）。其他主题沿用已有的类名和属性即可。
5. **配图位**：新版式需要配图时照样稿写配图位；配图库本身不用动。
6. **检查和截图**：
   ```sh
   python3 scripts/check_skill.py                       # 结构、登记、两种语言都能打包
   python3 scripts/capture_previews.py --style <id>     # 重拍英文预览（需要 Chrome；有 Pillow 时存 WebP）
   ```
   逐页看新截图，再看中文版（`create_deck.py --lang zh-CN` 建一份、`capture_previews.py --deck` 截图）。
7. **登记**：`styles.json` 里改 `pages`；`references/<id>.md` 的版式表加上新页（页码、名称、底色、适合什么）；README 里要换展示页时一起换（英文 README 直接用 `previews/`，中文 README 的截图在 `assets/readme/zh-CN/`，1280×720 的 WebP）。

### Steel 的版式

页面由 `source/layouts/` 里的程序排，钢件是渲染好的图片和短片，图表在浏览器里跟着页面上的数动：

- `steel_core.py`（量字、折行、报错）、`steel_a.py`／`steel_b.py`／`steel_c.py`／`steel_d.py`（100 种版式）、`steel_make.py`（检查、打包入口、`--list`、`--show`、打印算出来的数）、`steel_cutout.py`（去掉自己那张图的底色）、`steel_metrics.json`（字宽表，换字体要重新量）、`steel_rects.json`（每件大钢件放在哪）、`steel_fields.md`、`steel_english.json`（`--show` 的说明和英文例子）。
- `steel.css` 每种版式一段（`/* ==== 版式名 ==== */`），成品里只放用到的段落和图片；`IM(名)` 会换成 `source/media/` 里的图。中英文共用这一份，英文的字号写在 `html[lang=en]` 里。
- `source/parts/motion.js` 管进场、短片和改数以后的联动。短片每件两段：`x_in.mp4` 进场、`x_lp.mp4` 循环，成品里只放用到的；关掉动效时显示 `still_x.webp`。
- `source/parts/pptx-export.js` 是“下载 PPTX”：文字是文本框，大钢件是图片或短片，30 种版式是原生图表。每种版式怎么拆写在 `JOBS`（哪些由图表代替、哪些单独成图），图表的位置都由表格公式算，改数才会跟着动；`Chart` 是写图表的小工具。加版式先看它能不能照默认办法导（不写 `JOBS` 就是底图加文本框），再在 WPS 里放映一遍、改一个数看图跟不跟；数字往下掉、为 0、上百万都要试。
- `fonts/*.woff` 只给 PPTX 内嵌用，放在 `#pptx-fonts` 里，不参与网页显示。
- 加版式：在 `steel_*.py` 里用 `@layout` 登记字段和写法，在 `steel.css` 加一段样式，要动就在 `motion.js` 加一段，再补 `steel_fields.md`、`steel_english.json` 和 `references/steel.md` 的表。每种条数、长字、大小数都要在浏览器里看过，动效要开着看一遍、关掉再看一遍。

### Joinery 的版式

页面由 `source/layouts/` 里的程序排，画面由成品里的 `source/parts/wood.js` 在浏览器里按页面上的数画，两边用同一套几何：

- `joinery_core.py`（量字、折行、报错）、`joinery_pages_a.py` 到 `_f.py`（100 种版式，`_d` 以后是第 30–99 页那 70 种）、`joinery_fit.py` 和 `joinery_limits.json`（这 70 种每处最多写多少字）、`joinery_qr.py`（画二维码）、`joinery_make.py`（检查、打包入口、`--show`）、`joinery_cutout.py`（去掉自己那张图的白底）、`joinery_metrics.json`（字宽表，换字体要重新量）、`joinery_examples.json`（`--show` 的例子）、`joinery_pictures.json`（每种版式要带哪些木头零件和影片：成品里只放用到的）。
- `source/media/` 是渲染好的木头零件；`wood.css`、`wood.js` 中英文各一份，英文用的在根目录，中文用的在 `locales/zh-CN/`。
- 加版式：在 `joinery_pages_*.py` 里登记字段和写法，在 `wood.js` 里给它的画面类名加 `plan`（按数算位置）、`place`（放字）、`draw`（画木头）、`enter`（进场），再把用到的零件写进 `joinery_pictures.json`。每种条数、长字、大小数都要在浏览器里看过。前 30 页的字号和折行由 Python 算；后 70 种由 `wood.js` 的 `place` 在浏览器里排，Python 只查字数：上限是在浏览器里一点点加长、直到字太小、叠字、出界或写出木头为止量出来的，改了 `place` 或字体要重新量。
- 画图是打开以后一张张画的：没画完的 `img` 带着 `data-key=""`，截图脚本等它填上；导出 PDF 前会 `await joineryReady()`。
- `source/parts/pptx-export.js` 是“下载 PPTX”。木件怎么分块：`wood.js` 的 `draw` 里写着 `c.$?.('名字', 编号)`，平时不起作用，导出时从上一个到这一个之间画的东西存成一张透明图；所以它不能写在 `clip()` 还没 `restore()` 的地方。进场照着 `enter` 每一刻的画面量出来，量不准的按名字定（`HOW` 那张表）。加版式要补上这些记号，再导一次，把各块叠回去和网页比。
- `fonts/*.woff` 只给 PPTX 内嵌用，放在 `#pptx-fonts` 里，不参与网页显示；根目录是英文用的小字库，中文的在 `locales/zh-CN/fonts/`。中英文两套的字体名不能一样（中文的带 SC）：WPS 按名字记住打开过的内嵌字体，先开英文稿再开中文稿，汉字会全退成宋体。字体的上沿加下沿是 1.2 倍字号，超过了 WPS 会换一套算法，字会往下掉；文字框的高低按它算（`MID`、`FOOT`），换字体要在 WPS 里重新量。

### Warm 的版式

没有 `slides.html`，页面由内容和程序合成：

```
source/pages.json              英文样稿 100 页的内容（中文在 locales/zh-CN/source/pages.json）
source/layouts.py              入口，调用 source/layouts/warm_make.py
source/layouts/warm_make.py    读 pages.json、按字段表检查、出页；--list 列出版式，--show <版式> 打印一种版式的字段和例子
source/layouts/warm_core.py    量字宽、折行、缩字号、放不下就停、纸和水彩底、配图位、小图；warm_metrics.json 是字宽表
source/layouts/warm_a … i.py   99 种版式，一种一个函数：@layout('<名字>', '<什么时候用>', <字段表>)
source/layouts/warm_tone.py    统一调色：代码里写安静的旧色，出页时换成现在的鲜艳颜色；写成 #!rrggbb 就不动
source/layouts/warm_fields.md  每种版式的字段、字数上限、例子（--show 从这里取）；warm_english.json 是英文例子
source/layouts/warm_qr.py      二维码；warm_cuts.json、warm_pics.json、warm_artbox.json 是大字切口、小图和配图的尺寸
source/media/n-*、v-*.webp     画好的零件（已经调好色）
previews/overview-*.webp       中英文总览图，每张 25 页，标着页码和版式名
source/parts/layouts.css、motion.js   新页面的公共样式、入场动效（data-m="动作 延时"）
source/parts/pptx-export.js    “下载 PPTX”：文字是文本框，简单的线和卡片是形状，画是透明底图片，六种图表是原生图表（版式里用 chart(…) 给出数据，用 data-n 标出由图表代替的部分）；data-m 的动效照 motion.js 里的 deckMoves 换成 PPT 动画，加了新动作只改 motion.js，导出会自己跟上
fonts/Warm*.woff               只给 PPTX 内嵌用，放在 #pptx-fonts 里，不参与网页显示
```

加一个版式：在某个 `warm_*.py` 里照现有的写法加一个 `@layout` 函数，位置和大小都从项数、字宽算出来；两种语言的 `pages.json` 各加一页；`warm_fields.md` 加一节，`references/warm.md` 的“按用途找”和版式表各加一处；最少、最多两种数量、字写长和写短各打包看一遍。改 `warm_core.py` 或 `warm_tone.py` 会影响全部版式，改完要把 100 页都看一遍。

### Indigo 的版式

Indigo 没有 `slides.html`，页面由内容和程序合成：

```
source/pages.json            英文样稿 100 页的内容（中文在 locales/zh-CN/source/pages.json）
source/spare-pages.json      样稿里没用到的 20 种版式，一种一页（中文同上）；预览图是 previews/layout-<layout>.webp
source/layouts.py            入口，调用 source/layouts/indigo_make.py
source/layouts/indigo_*.py   版式程序（只用标准库）：indigo_core、indigo_a … indigo_l 是各个版式（indigo_k 是 12 种排版设计的页，标题自己排），
                             indigo_threads 按数画流向图的丝线（打包时现画一张 PNG），
                             indigo_schema 是字段写法，indigo_custom 是要几项拼起来的版式，
                             indigo_rules 是数量、范围、可选值、名字引用和合计检查，
                             indigo_fit 是字长了先缩、放不下就停（标题行数表 indigo_fitplan.json），
                             indigo_widow 是末行别只剩一个词或一两个字（行数不变，只收窄或把最后两个词连起来；导出的 PPTX 文本框略宽，也算在内），
                             indigo_chart 写 PPTX 原生图表的 XML，indigo_metrics 是字宽表，
                             indigo_text 是两种语言的月份、数字格式和默认页名，indigo_navs 记着样稿每一页的名字和标题
                             （内容换了、nav 还是样稿的名字时，目录改用新标题），
                             indigo_art 是四种版式右边那幅图：自带的，或 `art` 写的自己画的图；indigo_cutout 去掉它的底色
                             indigo_motion（.py 和 .json）是每种版式播哪个进场动画、要哪些图；动作在 source/parts/motion.js，图在 source/motion/
source/parts/pptx-export.js  “下载 PPTX”：网页里的图表换成原生图表、表格换成原生表格，字体内嵌
source/media/                渲染好的丝线、布、照片（换数量时按数量挑对应的那一张）
```

样式在 `indigo_core.styles()` 里；页面在 `sec()` 里包成 `<section class="slide indigo">`。加一个版式：在某个 `indigo_*.py` 里写版式函数和页面函数（登记到 `PAGES`），在 `indigo_schema.py` 或 `indigo_custom.py` 写字段，在 `indigo_rules.py` 写数量范围和检查；两种语言的 `pages.json` 各加一页；`references/indigo-fabric.md` 的版式表加一行；再在主题文件夹里运行 `python3 source/layouts/indigo_fit.py`，重新量每个版式标题能占几行。每个版式最少、最多两种数量都要打包看过，字写长一半、写短一半也各看一遍；有图表的还要下载 PPTX 在 WPS 里看一遍、改一个数看图跟不跟。

字号、留白、配色、图表忠实性的要求和现有页面一样（见 SKILL.md）。新增版式要和已有版式拉开差别：同一种信息结构已经有了，就别再加一个只换了颜色的版本。

## 新增一套主题

1. 先在 Skill 之外把这套主题做完整、给用户确认（中英文各一份完整样稿、配图库、鼠标、动效）。
2. 按上面的结构放进 `assets/styles/<新ID>/`：外壳里用 `@@zx:slides@@`、`@@zx:include:source/parts/…@@`、`@@zx:b64:fonts/…@@`、`@@zx:json:deck-meta@@`、`@@zx:json:deck-ui@@`、`@@zx:json:artwork-library@@`、`@@zx:json:font-licenses@@`、`@@zx:lang@@`、`@@zx:title@@` 这些记号（完整列表见 `scripts/build_deck.py` 开头的说明），字体、配图、图片都放成文件，不要把 base64 直接写进源文件。
3. 中文字体要有覆盖记录 `fonts/<字体文件名去掉扩展名>-coverage.json`：`{"file": "<字体文件名>", "font_sha256": "…", "ranges": [[起, 止], …]}`，范围取字体 cmap 的全部码位。字体换了文件就要重新生成。
4. 字体只用许可明确允许商用、嵌入和再分发的（SIL OFL、Apache 2.0 等），许可全文放进 `licenses/`，修改过的字体（转格式、改内部名）写一份 NOTICE 说明来源和改动。
5. `styles.json` 加一项（`order` 接着排）；写 `references/<新ID>.md`；SKILL.md 的主题表、README 的主题介绍和截图各加一段；`agents/openai.yaml` 的简介里加上名字。
6. 主题名不印在幻灯片上；不要沿用其他主题的内部名字（类名、字体别名）。
7. 跑 `check_skill.py` 和 `capture_previews.py --style <新ID>`，逐页看截图。

## 发布

1. `styles.json` 的 `version` 和 SKILL.md 的 `metadata.version` 一起改（加版式、加主题升次版本号，比如 1.1.0；只修问题升修订号）。
2. `CHANGELOG.md` 写一段改了什么。
3. `python3 scripts/check_skill.py` 通过后再提交。

仓库体积主要来自字体（每套 10–25 MB）和渲染好的图片、短片（Indigo 约 95 MB，Steel 约 80 MB）。不同主题里内容完全相同的字体文件，git 只存一份，不必为了省空间合并目录。
