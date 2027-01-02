# 怎么写页面

所有主题共用这一套做法；每套自己的页面结构、类名和动效写法见 `references/<id>.md`。

**Indigo、Steel、Warm、Joinery 的页面不写 HTML**：内容写在 `source/pages.json`，排版由 `source/layouts.py` 算好。下面讲 `slides.html`、SVG `id`、图表几何的部分对它们不适用，按 [indigo-fabric.md](indigo-fabric.md)、[steel.md](steel.md)、[warm.md](warm.md)、[joinery.md](joinery.md) 写；文字、配图、交付检查的要求一样。

## 工作副本里有什么

`create_deck.py` 建出的文件夹：

| 路径 | 是什么 | 要不要改 |
|---|---|---|
| `deck.json` | 标题、副标题、下载文件名、语言、主题 ID、字体清单 | 改 `title`、`subtitle`、`download_name` |
| `source/slides.html` | 全部幻灯片，一页一个 `<section>` | **主要改这里**（Indigo、Steel、Warm、Joinery 除外，它们由 `pages.json` 生成） |
| `source/pages.json` | 只有 Indigo、Steel、Warm、Joinery 有：每页的版式名和内容 | **这四套主要改这里** |
| `source/layouts.py`、`source/layouts/` | 只有 Indigo、Steel、Warm、Joinery 有：版式程序 | 新增版式时才改 |
| `source/shell.html` | 幻灯片外面的页面：样式、播放器、工具栏、编辑器 | 一般不改 |
| `source/parts/` | 外壳引用的样式和脚本：`theme.css`（版式与排版）、`player.js`、`artwork.js`、`cursor.js`、`chart-motion.js`、`pdf-export.js`，以及两个第三方库 | 新增版式时才改 `theme.css` |
| `source/ui.json` | 工具栏、目录、提示等界面文字（中英文） | 一般不改 |
| `source/media/` | 少数页面内嵌的图片 | 一般不改（Indigo、Steel、Warm、Joinery 换照片、截图、自己画的图就放这里，见各自的参考） |
| `fonts/` | 字体文件和中文字体的字符覆盖记录（`*-coverage.json`） | 不改 |
| `graphics/` | 配图库：`catalog.json` 加 30 幅配图（SVG；Indigo、Steel、Joinery 没有这个文件夹） | 不改 |
| `licenses/` | 字体和第三方库的许可，会一起打包进成品 | 不改 |

`build_deck.py` 把这些拼成一个 `index.html`。拼的时候会替换这些记号（写页面时只会用到第一个）：

- `@@zx:b64:graphics/<文件名>.svg@@`：把配图库里的这个 SVG 以 base64 嵌进去，放在 `data:image/svg+xml;base64,` 后面。
- `@@zx:slides@@`、`@@zx:include:…@@`、`@@zx:json:…@@`、`@@zx:lang@@`、`@@zx:title@@` 等：外壳用的，不要写进 `slides.html`。

## 一页幻灯片的基本写法

- 每页是 `slides.html` 里一个最外层的 `<section>`，顺序就是放映顺序。页数按内容定，可以少于或多于 30 页。
- 画布固定 16:9：Steel、Warm、Joinery、Indigo 按 1920×1080 排版，Pinboard 按 1600×900，Overprint 每页是一张 `viewBox="0 0 1600 900"` 的 SVG。播放器整体缩放，不要写随窗口变化的布局。
- **页标题**：除 Overprint 外，`<section>` 必须有非空的 `data-title`（目录、浏览器标题、无障碍朗读都用它），打包时会检查。Overprint 用每页 SVG 里的 `<desc>`。
- **深浅**：`data-tone`（`light`／`dark`，Steel 还有 `red`）和 `data-nav-tone` 告诉播放器这一页是深底还是浅底，工具栏、鼠标的颜色跟着变。换了底色就同步改。
- **版式类名**：样稿每页靠自己的类名（如 Pinboard 的 `sNN`）套用 `theme.css` 里的版式规则。复用某个版式时**保留它的类名**，只换内容。
- **复制一页时改掉重复的 id**：很多页里的 SVG 带 `id`（滤镜、遮罩、渐变、裁切，如 `pb02-stock`、`w2-grain`、`s03-paper-hatch`），用 `url(#…)` 引用。同一个版式用两次时，把第二份里这些 `id` 和对应的 `url(#…)`、`href="#…"` 一起加个后缀（如 `pb02b-stock`），否则两页会互相引用，隐藏页上的滤镜可能失效。
- **不要写脚本和外部资源**：`slides.html` 里不放 `<script>`，不引用网络图片、网络字体或本机文件路径。图片只用配图库（或 `source/media/` 里已有的文件）。

## 文字

- 文字写成真正的文本（HTML 文字或 SVG `<text>`），不做成图片，这样能编辑、能被搜索、PDF 里清晰。
- 成品里点「编辑文字」后，观众可以直接改字。可编辑的范围：Steel、Warm、Joinery 是带 `data-edit="true"` 的元素（每段文字一个，不要嵌套）；Pinboard 自动包括标题、段落和带 `data-edit` 的元素，SVG 图表里的文字也能改；Overprint 每页的 SVG 文字都能改。新写的文字照样稿的写法标好。
- 中文排版和字体见 [typography.md](typography.md)。字号下限见 SKILL.md。英文和中文样稿的字号、字距是分别调过的；换语言要用对应语言的模板，不要把中文页的字直接换成英文。

## 配图位

- 有配图的版式里，配图放在一个带 `data-artwork-slot` 的元素里。写法照该主题样稿，各主题略有不同，常见属性：
  - `data-artwork-slot`：本页唯一的位置名（如 `hero`、`closing`）；
  - `data-artwork-id`、`data-artwork-default`：当前和默认的配图 ID（`graphics/catalog.json` 里的 `id`）；
  - `data-artwork-label`：这个位置在「替换素材」面板里显示的名字，用这一稿的语言写；
  - 里面的 `<img src="data:image/svg+xml;base64,@@zx:b64:graphics/<文件>.svg@@" alt="…">` 或 SVG `<image href="…">` 就是默认显示的图。
- 换默认配图：同时改 `data-artwork-id`／`data-artwork-default`（有的话）、记号里的文件名和 `alt`。文件名和 ID 的对应关系在 `graphics/catalog.json`。
- 某页不需要配图：删掉整个配图位元素，并把版式调整到不留空洞（加宽文字栏、调整对齐）。
- 成品工具栏的「替换素材」只在当前页有配图位时可用；观众可以在 30 幅里挑别的图，下载 HTML 时一起保存。Indigo、Steel、Warm、Joinery 没有这个按钮，图在 `pages.json` 里写。

## 数据图

- 样稿里的图表都是直接写在页面里的 SVG 或 HTML，几何是按数据算好的。换数据时**按新数据重新计算**柱高、条长、点位、角度、路径，同时改刻度、标签、单位和旁边的结论数字；只改文字不改几何是错的。
- 很多图形元素带 `data-value`、`data-series`、`data-start` 之类的属性，动效脚本读它们来决定生长方向和顺序，也方便核对。改几何时同步改这些属性。
- 怎么选图表、一页放几个、口径怎么写，见 [chart-composition.md](chart-composition.md)。

## 动效

每套都有一次性的进场动效（文字上移淡入、图形生长、数字滚动），由播放器根据类名或属性自动执行；观众可以关掉，系统设置了“减少动态”时也不播。写页面只要沿用样稿里的类名或属性（各主题的写法见主题参考），不要自己写动画；动效只改变出现过程，不能改变最终画面。

## 打包和常见报错

```sh
python3 scripts/build_deck.py --project /absolute/path/to/new-deck
```

- `The bundled Chinese fonts lack these characters…`：内容里有字库没有的汉字（一般是很生僻的字）。改写措辞；英文模板里出现了中文时，改用这个主题的中文模板。
- `Each slide needs a non-empty data-title`：补上页标题。
- `SVG must not load outside files` 等：配图 SVG 不能含脚本、外部链接或事件属性。
- `page 23 (funnel): "items" has 6 entries; this layout takes 3–5…`：只有 Indigo、Steel、Warm、Joinery 会出现。按提示改 `pages.json` 里那一页：减少条数、让占比合计 100、改正字段名，或换一个版式。
- `Missing file` / `Path leaves the project`：`@@zx:b64:` 记号里的路径写错了，或指向了工作副本以外。

## 交付前

按 [player.md](player.md) 的清单检查。可以用下面的命令把成品逐页截成 PNG 来看（需要装有 Google Chrome）：

```sh
python3 scripts/capture_previews.py --deck /absolute/path/to/new-deck/index.html --out /absolute/path/to/shots
```

