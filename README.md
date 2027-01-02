<div align="center">

<img src="assets/readme/lang-zh-on.svg" alt="中文（当前）" height="36" />&nbsp;&nbsp;<a href="README.en.md"><img src="assets/readme/lang-en-off.svg" alt="English" height="36" /></a>

</div>

# zhouxing-ppt-skill

**v1.5.0** · 六套精心打磨的演示主题，让 AI Agent 做出可编辑、可离线播放、可下载 PDF 的中英文 HTML 演示。

<picture>
  <source type="image/heic" srcset="assets/readme/zh-CN/motion.webp">
  <source type="image/avif" srcset="assets/readme/zh-CN/motion.avif">
  <img src="assets/readme/zh-CN/motion.webp" alt="翻页时的进场动画：银钢红漆、深蓝布纹、暖调水彩里的八页" width="100%">
</picture>

## 功能

- **适用于各种常见 Agent**：标准 Skill 格式（`SKILL.md`），能读取 Skill、能运行 Python 的 Agent 都能用，例如：
  - 国外：Claude Code、Codex、Antigravity、Cursor（现名 Grok Build）、GitHub Copilot、OpenClaw、Manus
  - 国内：豆包工作、WorkBuddy、DeepSeek Harness、Trae、Kimi、智谱 AutoClaw、MiniMax Code、Qoder、CodeBuddy
- **六套主题**：深蓝布纹、银钢红漆、暖调水彩、叠印、红蓝木作、共创
- **一套就有 100 页样稿**：深蓝布纹、银钢红漆、暖调水彩、红蓝木作已经做满 100 页；叠印、共创现在各 30 页，会继续加到 100 页。封面、观点页、流程、对比、各种数据图（柱、线、环、桑基、漏斗、瀑布、雷达、箱线、热力……），Agent 按每页内容挑版式
- **三套各带 30 幅原创配图**（SVG），播放时可一键替换（暖调水彩由 Agent 按内容配好，没有这个按钮）；深蓝布纹、银钢红漆、红蓝木作不用配图，布、钢件和木件就是画面，按你的数字画好
- **深蓝布纹、银钢红漆、暖调水彩、红蓝木作能下载 PPTX**：深蓝布纹有 30 种原生图表和 6 种原生表格，银钢红漆有 30 种原生图表，暖调水彩有 6 种，红蓝木作有 10 种，改了数字图会跟着变；四套放映时都带进场动画；字体内嵌；都在 Mac 版 WPS 里核对过
- **能放 Agent 自己画的图**（深蓝布纹、银钢红漆、暖调水彩、红蓝木作）：说明里有现成的画图提示词，画好写上文件名就行，白底会自动去掉
- **中英文两份模板**，字号、字距分别调过；字体全部内嵌，断网也能打开
- 成品是**一个 HTML 文件**：浏览器里可编辑文字、替换配图、开关动效、下载 HTML 和 PDF
- 每套都有自己的**鼠标指针**和**进场动效**
- 打包脚本只用 Python 3 标准库，**不需要安装任何依赖**

## 安装

鼠标移到下面的框上，点右上角的复制按钮，把这段话发给你常用的 Agent，它会自己装好：

```text
请帮我安装 zhouxing-ppt-skill 这个 Skill：
https://github.com/ZhouXing-AI/zhouxing-ppt-skill

1. 把仓库克隆到你读取 Skill 的目录，文件夹名用 zhouxing-ppt-skill；
   已经装过的话，就更新到最新版。
2. 检查本机有没有 Python 3.9 或更新版本，没有的话告诉我怎么装。
3. 装好后告诉我装在了哪里，以及要不要重启你才能用上。
```

<details>
<summary>想自己动手装</summary>

把整个仓库放进 Agent 读取 Skill 的目录，例如：

```sh
# Claude Code
git clone https://github.com/ZhouXing-AI/zhouxing-ppt-skill.git ~/.claude/skills/zhouxing-ppt-skill
# Codex
git clone https://github.com/ZhouXing-AI/zhouxing-ppt-skill.git ~/.codex/skills/zhouxing-ppt-skill
```

其他支持 Skill（`SKILL.md`）的 Agent 同理。需要 Python 3.9 或更新版本。

</details>

觉得好用，点一下右上角的 <a href="https://github.com/ZhouXing-AI/zhouxing-ppt-skill#repo-title-component"><img src="assets/readme/star.svg" alt="Star" height="30" align="absmiddle" /></a>，我会继续做新的主题。

## 使用

直接对 Agent 说，例如：

> 用 zhouxing-ppt-skill 的暖调水彩主题，把这份年度志愿者总结做成 12 页的演示。

> 用 zhouxing-ppt-skill 的深蓝布纹主题，把这份年度工作总结做成 20 页的演示，我要下载 PPTX。

Agent 会按 [SKILL.md](SKILL.md) 的步骤：建工作副本 → 按内容改写页面 → 打包成 `index.html` → 截图检查。也可以手动操作：

```sh
python3 scripts/create_deck.py --style warm --lang zh-CN --title "年度总结" --out ~/Desktop/annual-review
# 编辑 ~/Desktop/annual-review/source/pages.json（深蓝布纹、银钢红漆、暖调水彩、红蓝木作；其他主题编辑 source/slides.html）
python3 scripts/build_deck.py --project ~/Desktop/annual-review
```

播放时：← → 翻页，O 目录，E 编辑文字，F 全屏；底部工具栏可以编辑文字、替换配图（深蓝布纹、银钢红漆、暖调水彩、红蓝木作除外）、开关动效、下载 HTML 和 PDF。PDF 每页是高清图片；除深蓝布纹、银钢红漆、暖调水彩、红蓝木作外，成品不是 PPTX 文件。

## 主题

### [1、深蓝布纹 · 100 页](references/indigo-fabric.md)

**特点**：100 页模板；可导出 HTML、PDF、PPTX；放映带动画，改数字，图表跟着变\
**适合**：`年度总结` `述职` `季度汇报` `项目汇报`

<img src="assets/readme/zh-CN/indigo-fabric-01.webp" alt="深蓝布纹 第 1 页" width="32%" /> <img src="assets/readme/zh-CN/indigo-fabric-13.webp" alt="深蓝布纹 第 13 页" width="32%" /> <img src="assets/readme/zh-CN/indigo-fabric-29.webp" alt="深蓝布纹 第 29 页" width="32%" />
<img src="assets/readme/zh-CN/indigo-fabric-35.webp" alt="深蓝布纹 第 35 页" width="32%" /> <img src="assets/readme/zh-CN/indigo-fabric-63.webp" alt="深蓝布纹 第 63 页" width="32%" /> <img src="assets/readme/zh-CN/indigo-fabric-50.webp" alt="深蓝布纹 第 50 页" width="32%" />

<details>
<summary><b>展开看全部 100 页</b></summary>
<br>

<img src="assets/readme/zh-CN/indigo-fabric-100.webp" alt="深蓝布纹全部 100 页" width="97%" />

</details>

### [2、银钢红漆 · 100 页](references/steel.md)

**特点**：100 页模板；可导出 HTML、PDF、PPTX；放映带动画，改数字，图表跟着变\
**适合**：`经营分析` `项目汇报` `年度复盘` `方案评审` `产品发布`

<img src="assets/readme/zh-CN/steel-01.webp" alt="银钢红漆 第 1 页" width="32%" /> <img src="assets/readme/zh-CN/steel-07.webp" alt="银钢红漆 第 7 页" width="32%" /> <img src="assets/readme/zh-CN/steel-16.webp" alt="银钢红漆 第 16 页" width="32%" />
<img src="assets/readme/zh-CN/steel-19.webp" alt="银钢红漆 第 19 页" width="32%" /> <img src="assets/readme/zh-CN/steel-42.webp" alt="银钢红漆 第 42 页" width="32%" /> <img src="assets/readme/zh-CN/steel-49.webp" alt="银钢红漆 第 49 页" width="32%" />

<details>
<summary><b>展开看全部 100 页</b></summary>
<br>

<img src="assets/readme/zh-CN/steel-100.webp" alt="银钢红漆全部 100 页" width="97%" />

</details>

### [3、暖调水彩 · 100 页](references/warm.md)

**特点**：100 页模板；可导出 HTML、PDF、PPTX；放映带动画，改数字，图表跟着变\
**适合**：`教学课件` `活动策划` `团队分享` `社区公益` `品牌故事`

<img src="assets/readme/zh-CN/warm-89.webp" alt="暖调水彩 第 89 页" width="32%" /> <img src="assets/readme/zh-CN/warm-85.webp" alt="暖调水彩 第 85 页" width="32%" /> <img src="assets/readme/zh-CN/warm-72.webp" alt="暖调水彩 第 72 页" width="32%" />
<img src="assets/readme/zh-CN/warm-84.webp" alt="暖调水彩 第 84 页" width="32%" /> <img src="assets/readme/zh-CN/warm-94.webp" alt="暖调水彩 第 94 页" width="32%" /> <img src="assets/readme/zh-CN/warm-82.webp" alt="暖调水彩 第 82 页" width="32%" />

<details>
<summary><b>展开看全部 100 页</b></summary>
<br>

<img src="assets/readme/zh-CN/warm-100.webp" alt="暖调水彩全部 100 页" width="97%" />

</details>

### [4、叠印 · 30 页](references/overprint.md)

**特点**：米白纸上的双色叠印，窄体海报大标题、纸张肌理、小刊编排、细线雕刻圆纹\
**适合**：`出版` `内容策划` `活动` `品牌` `调研发布`

<img src="assets/readme/zh-CN/overprint-01.webp" alt="叠印 第 1 页" width="32%" /> <img src="assets/readme/zh-CN/overprint-02.webp" alt="叠印 第 2 页" width="32%" /> <img src="assets/readme/zh-CN/overprint-07.webp" alt="叠印 第 7 页" width="32%" />
<img src="assets/readme/zh-CN/overprint-14.webp" alt="叠印 第 14 页" width="32%" /> <img src="assets/readme/zh-CN/overprint-19.webp" alt="叠印 第 19 页" width="32%" /> <img src="assets/readme/zh-CN/overprint-30.webp" alt="叠印 第 30 页" width="32%" />

### [5、红蓝木作 · 100 页](references/joinery.md)

**特点**：100 页模板；可导出 HTML、PDF、PPTX；放映带动画，改数字，图表跟着变\
**适合**：`方法论` `流程改进` `经营复盘` `方案比较` `产品介绍`

<img src="assets/readme/zh-CN/joinery-01.webp" alt="红蓝木作 第 1 页" width="32%" /> <img src="assets/readme/zh-CN/joinery-05.webp" alt="红蓝木作 第 5 页" width="32%" /> <img src="assets/readme/zh-CN/joinery-12.webp" alt="红蓝木作 第 12 页" width="32%" />
<img src="assets/readme/zh-CN/joinery-42.webp" alt="红蓝木作 第 42 页" width="32%" /> <img src="assets/readme/zh-CN/joinery-40.webp" alt="红蓝木作 第 40 页" width="32%" /> <img src="assets/readme/zh-CN/joinery-09.webp" alt="红蓝木作 第 9 页" width="32%" />

<details>
<summary><b>展开看全部 100 页</b></summary>
<br>

<img src="assets/readme/zh-CN/joinery-100.webp" alt="红蓝木作全部 100 页" width="97%" />

</details>

### [6、共创 · 30 页](references/pinboard.md)

**特点**：暖纸与苔绿，印刷纹理、便签和纸胶带拼贴，图表种类最多\
**适合**：`工作坊` `共创讨论` `项目复盘` `研究发现`

<img src="assets/readme/zh-CN/pinboard-01.webp" alt="共创 第 1 页" width="32%" /> <img src="assets/readme/zh-CN/pinboard-02.webp" alt="共创 第 2 页" width="32%" /> <img src="assets/readme/zh-CN/pinboard-03.webp" alt="共创 第 3 页" width="32%" />
<img src="assets/readme/zh-CN/pinboard-04.webp" alt="共创 第 4 页" width="32%" /> <img src="assets/readme/zh-CN/pinboard-06.webp" alt="共创 第 6 页" width="32%" /> <img src="assets/readme/zh-CN/pinboard-05.webp" alt="共创 第 5 页" width="32%" />

截图是中文样稿；每套也有同样页数的英文样稿。

## 仓库结构

```
SKILL.md                 Agent 读取的说明
styles.json              主题登记表
references/              各主题说明、写作与图表规则、维护说明
scripts/                 create_deck.py · build_deck.py · capture_previews.py · check_skill.py
assets/styles/<主题>/     模板、字体、配图、许可、预览图
assets/readme/           本页用到的按钮图和中文截图
```

扩充样稿或新增主题见 [references/maintaining.md](references/maintaining.md)；发布前运行 `python3 scripts/check_skill.py`。

## 许可

代码、文档、模板和全部配图以 [MIT](LICENSE) 许可开源，可免费商用。随附的字体（SIL OFL 1.1 / Apache 2.0）和两个 JavaScript 库（MIT）保留各自的许可，见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
