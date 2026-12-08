<div align="center">

中文 &nbsp;|&nbsp; [English](README.en.md)

</div>

# zhouxing-ppt-skill

**v1.0.0** · 五套精心打磨的演示主题，让 AI Agent 做出可编辑、可离线播放、可下载 PDF 的中英文 HTML 演示。

## 功能

- **五套主题**：Steel 精钢、Warm 暖意、Overprint 叠印、Pinboard 共创、Assembly 构合
- **每套 30 页样稿**：封面、观点页、流程、对比、各种数据图（柱、线、环、桑基、漏斗、瀑布、雷达、箱线、热力……），Agent 按每页内容挑版式；样稿会持续扩充
- **每套 30 幅原创 SVG 配图**，播放时可一键替换
- **中英文两份模板**，字号、字距分别调过；字体全部内嵌，断网也能打开
- 成品是**一个 HTML 文件**：浏览器里可编辑文字、替换配图、开关动效、下载 HTML 和 PDF
- 每套都有自己的**鼠标指针**和**进场动效**
- 打包脚本只用 Python 3 标准库，**不需要安装任何依赖**

## 安装

把整个仓库放进 Agent 读取 Skill 的目录，例如：

```sh
# Claude Code
git clone https://github.com/ZhouXing-AI/zhouxing-ppt-skill.git ~/.claude/skills/zhouxing-ppt-skill
# Codex
git clone https://github.com/ZhouXing-AI/zhouxing-ppt-skill.git ~/.codex/skills/zhouxing-ppt-skill
```

其他支持 Skill（`SKILL.md`）的 Agent 同理。需要 Python 3.9 或更新版本。

## 使用

直接对 Agent 说，例如：

> 用 zhouxing-ppt-skill 的 Warm 主题，把这份年度志愿者总结做成 12 页的中文演示。

> Use the Steel theme from zhouxing-ppt-skill to turn these notes into an English project review.

Agent 会按 [SKILL.md](SKILL.md) 的步骤：建工作副本 → 按内容改写页面 → 打包成 `index.html` → 截图检查。也可以手动操作：

```sh
python3 scripts/create_deck.py --style warm --lang zh-CN --title "年度总结" --out ~/Desktop/annual-review
# 编辑 ~/Desktop/annual-review/source/slides.html
python3 scripts/build_deck.py --project ~/Desktop/annual-review
```

播放时：← → 翻页，O 目录，E 编辑文字，F 全屏；底部工具栏可以编辑文字、替换配图、开关动效、下载 HTML 和 PDF。PDF 每页是高清图片；成品不是 PPTX 文件。

## 主题

### 1. [Steel · 精钢](references/steel.md)

冷灰底、墨黑与一处朱红；粗重的大标题配银色切削金属雕塑；图表平整清晰。适合项目汇报、方案评审、产品与设计复盘。

<img src="assets/styles/steel/previews/slide-01.webp" alt="Steel page 1" width="32%" /> <img src="assets/styles/steel/previews/slide-03.webp" alt="Steel page 3" width="32%" /> <img src="assets/styles/steel/previews/slide-08.webp" alt="Steel page 8" width="32%" />
<img src="assets/styles/steel/previews/slide-15.webp" alt="Steel page 15" width="32%" /> <img src="assets/styles/steel/previews/slide-24.webp" alt="Steel page 24" width="32%" /> <img src="assets/styles/steel/previews/slide-30.webp" alt="Steel page 30" width="32%" />

### 2. [Warm · 暖意](references/warm.md)

暖纸与淡水彩、手写体标题、温柔的日常静物，图表安静易读。适合关怀、服务、社区、教育、团队文化。

<img src="assets/styles/warm/previews/slide-01.webp" alt="Warm page 1" width="32%" /> <img src="assets/styles/warm/previews/slide-02.webp" alt="Warm page 2" width="32%" /> <img src="assets/styles/warm/previews/slide-09.webp" alt="Warm page 9" width="32%" />
<img src="assets/styles/warm/previews/slide-12.webp" alt="Warm page 12" width="32%" /> <img src="assets/styles/warm/previews/slide-17.webp" alt="Warm page 17" width="32%" /> <img src="assets/styles/warm/previews/slide-30.webp" alt="Warm page 30" width="32%" />

### 3. [Overprint · 叠印](references/overprint.md)

米白纸上的双色叠印：窄体海报大标题、纸张肌理、小刊编排、细线雕刻圆纹。适合出版、内容策划、活动、品牌、调研发布。

<img src="assets/styles/overprint/previews/slide-01.webp" alt="Overprint page 1" width="32%" /> <img src="assets/styles/overprint/previews/slide-02.webp" alt="Overprint page 2" width="32%" /> <img src="assets/styles/overprint/previews/slide-07.webp" alt="Overprint page 7" width="32%" />
<img src="assets/styles/overprint/previews/slide-14.webp" alt="Overprint page 14" width="32%" /> <img src="assets/styles/overprint/previews/slide-19.webp" alt="Overprint page 19" width="32%" /> <img src="assets/styles/overprint/previews/slide-30.webp" alt="Overprint page 30" width="32%" />

### 4. [Pinboard · 共创](references/pinboard.md)

暖纸与苔绿：印刷纹理、便签和纸胶带拼贴，图表种类最多。适合工作坊、共创讨论、项目复盘、研究发现。

<img src="assets/styles/pinboard/previews/slide-01.webp" alt="Pinboard page 1" width="32%" /> <img src="assets/styles/pinboard/previews/slide-03.webp" alt="Pinboard page 3" width="32%" /> <img src="assets/styles/pinboard/previews/slide-06.webp" alt="Pinboard page 6" width="32%" />
<img src="assets/styles/pinboard/previews/slide-12.webp" alt="Pinboard page 12" width="32%" /> <img src="assets/styles/pinboard/previews/slide-16.webp" alt="Pinboard page 16" width="32%" /> <img src="assets/styles/pinboard/previews/slide-30.webp" alt="Pinboard page 30" width="32%" />

### 5. [Assembly · 构合](references/assembly.md)

暖纸与朱红：技术结构插画、衬线标题、多维图表。适合方法论、系统设计、流程改进、研究分析。

<img src="assets/styles/assembly/previews/slide-01.webp" alt="Assembly page 1" width="32%" /> <img src="assets/styles/assembly/previews/slide-03.webp" alt="Assembly page 3" width="32%" /> <img src="assets/styles/assembly/previews/slide-11.webp" alt="Assembly page 11" width="32%" />
<img src="assets/styles/assembly/previews/slide-18.webp" alt="Assembly page 18" width="32%" /> <img src="assets/styles/assembly/previews/slide-28.webp" alt="Assembly page 28" width="32%" /> <img src="assets/styles/assembly/previews/slide-30.webp" alt="Assembly page 30" width="32%" />

截图是英文样稿；每套也有同样 30 页的中文样稿。

## 仓库结构

```
SKILL.md                 Agent 读取的说明
styles.json              主题登记表
references/              各主题说明、写作与图表规则、维护说明
scripts/                 create_deck.py · build_deck.py · capture_previews.py · check_skill.py
assets/styles/<主题>/     模板、字体、配图、许可、预览图
```

扩充样稿或新增主题见 [references/maintaining.md](references/maintaining.md)；发布前运行 `python3 scripts/check_skill.py`。

## 许可

代码、文档、模板和全部 SVG 配图以 [MIT](LICENSE) 许可开源，可免费商用。随附的字体（SIL OFL 1.1 / Apache 2.0）和两个 JavaScript 库（MIT）保留各自的许可，见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
