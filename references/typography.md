# 字体与中英文排版

## 选哪个语言版本

- 用户输入有汉字（包括中英混排）用中文模板 `--lang zh-CN`，纯英文用英文模板 `--lang en`；用户明确指定时以用户为准。
- 两个版本的字号、字距、行宽、有时连字体都是分别调过的（中文模板的 `theme.css` 是另一份）。换语言要重新用 `create_deck.py` 建副本，不能只改 `deck.json` 的 `lang`，也不能把中文页的字直接换成英文。
- 英文稿里要出现少量中文（人名、引语）时：Steel、Overprint、Pinboard、Assembly、Indigo Fabric 的英文版也内嵌了中文字库，可以直接写；Warm 的英文版只有西文字体，打包会报缺字——改用中文模板，或把中文改成英文。

## 各主题字体

字体都是完整字库（没有按样稿用字裁剪；只有 Indigo Fabric 的宋体截取了常用的 8,230 个汉字），可免费商用、可嵌入 HTML／PDF、可随开源项目再分发。许可在各主题的 `licenses/`。`deck.json` 的 `fonts` 列出每个字体文件和它在 CSS 里的名字。

| 主题 | 英文 | 中文 |
|---|---|---|
| Steel | Instrument Sans（`SteelSans`，400–700，标题 500）；DM Mono（`SteelMono`，页脚短语、序号、刻度） | Noto Sans SC（`SteelCJK`，标题 500、正文 400），中英文版都内嵌 |
| Warm | Caveat 手写体（`WarmHand`，标题与手写注记）；Instrument Sans（`WarmSans`，正文）；Special Elite 打字机体（`WarmType`，少量标签）；DM Mono（`WarmMono`） | 霞鹜文楷 GB（`WarmCJK`，标题与正文），只在中文版内嵌 |
| Overprint | Barlow Condensed ExtraBold（`BarlowPoster`，海报式大标题和数字）；Fraunces（`PressSerif`，衬线数字与刊名） | 未来荧黑 Glow Sans SC Condensed Heavy（`PosterHan`，标题）；Glow Sans SC Normal Regular（`BodyHan`，正文），中英文版都内嵌 |
| Assembly | Noto Serif SC（`AssemblySerif`，衬线标题和大数字）；Noto Sans SC（`AssemblySans`，正文、图表标签） | 同左，中英文版都内嵌 |
| Pinboard | Glow Sans SC Compressed ExtraBold（`PinboardDisplay`，标题）；Noto Sans SC（`PinboardSans`，正文、标签）；DM Mono（`PinboardMono`） | 同左（`PinboardDisplay` 标题、`PinboardSans` 正文），中英文版都内嵌 |
| Indigo Fabric | Bodoni Moda（`Indigo Bodoni 2`，大标题和大数字；`Indigo Bodoni Text 2`，小字和图表数字） | Noto Serif SC 宋体（`Indigo Song Title 2`，标题；`Indigo Song Text 2`，正文），常用的 8,230 个汉字，中英文版都内嵌 |

## 规则

- **不合成粗体、斜体，不压扁字形**：所有主题都写了 `font-synthesis:none`。要强调就换字重（字库里真实存在的字重）、换颜色或换层级，不用 `font-weight:bold` 去让浏览器伪造。
- **不引入新字体**：不加网络字体、系统专有字体或许可不明的字体。确实要加字体属于维护工作，见 [maintaining.md](maintaining.md)。
- **缺字检查**：中文字体都附有字符覆盖记录（`fonts/*-coverage.json`），`build_deck.py` 会检查内容里的每个汉字都在内嵌字库里，否则报错并列出缺的字。不要绕过；改写措辞即可（缺的一般是极生僻的字）。
- **中英混排**：中文里的英文、数字用半角；中文标点用全角（，。：；“”），英文句子里用英文标点。不要在中文和英文之间手动加空格来“对齐”——字体本身的间距就够了；样稿里有的空格照留。
- **大标题断行**：中文大标题按意群断行（样稿常用「把想法，锻造成价值」这种逗号分句），不要让一个字单独掉到下一行；英文标题避免只剩一个词的末行。
- **字号下限**：见 SKILL.md。中文笔画密，同样字号看起来比英文小，正文宁可略大。
