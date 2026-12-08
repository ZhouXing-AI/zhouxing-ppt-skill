# Assembly · 构合（`assembly`）

第五套。暖纸与朱红：技术结构插画（分解图、装配体）、衬线标题、多维图表。适合方法论、系统设计、流程改进、研究分析这类讲“结构”和“因果”的内容。

样稿标题「进化，始于重新组合」／`Evolution begins with reassembly`，内容是把零散做法重新组织成一套可运转系统的过程。预览：`assets/styles/assembly/previews/`。

## 视觉

- **颜色**：暖纸 `#F4EDE6`、炭灰 `#3A3A3A`、朱红 `#DF4125`、蓝灰 `#B9C4CD`，另有浅驼色作次要色。深色页用炭灰底（第 7、13、18、23 页），有的页用蓝灰、浅驼或整页朱红做底来换节奏。朱红用在重点数据、标题里的关键词和被选中的一项。
- **字体**：标题和大数字用 Noto Serif SC（`AssemblySerif`）；正文、图表标签用 Noto Sans SC（`AssemblySans`）。中英文版都内嵌完整中文字库。
- **标题的写法**：标题后半句是朱红的关键词，写成 `<h2 class="s03-heading">Less friction, <em>more progress</em></h2>`。新标题照这个写法挑出最关键的几个字放进 `<em>`，一句标题只放一处。
- **页面结构**：左上标题加一行说明，右上常放一个关键数字；图表占主体，留白宽松；结构插画是浅色线描加朱红零件。

## 页面写法

```html
<section class="slide s03" data-page="3" data-title="Less friction, more progress" data-tone="light" data-nav-tone="light">
  <h2 class="s03-heading">Less friction, <em>more progress</em></h2>
  <p class="s03-intro">Compare the same tasks before and after reorganization.</p>
  <aside class="s03-result">…</aside>
  <svg class="s03-chart chart" viewBox="0 0 1260 690" role="img" aria-label="…">…</svg>
</section>
```

- 每页：`class="slide sNN"`、`data-page`、`data-title`、`data-tone`、`data-nav-tone`；页内元素的类名都带 `sNN-` 前缀。**`sNN` 和 `data-page` 是版式编号**（样稿里等于页码）：样式按它套版式，动效脚本按它选动画。复用版式时保留原编号。
- 页内 SVG 的 `id` 带 `sNN-` 前缀（如 `s03-paper-hatch`），同一版式用两次时把第二份改成新前缀。
- 图表 SVG 写好 `role="img"` 和一句完整的 `aria-label`（把关键数字读出来），图形元素上的 `data-series`、`data-value` 等属性随数据同步改。
- 可编辑文字：标题、段落和带 `data-edit` 的元素自动可编辑，SVG 图表里的文字也能改。
- 动效：文字淡入、线条画出、插画进场、图表按语义顺序生长，由 `player.js` 和 `chart-motion.js` 按版式编号执行。

## 30 页版式

| 页 | 样稿标题 | 底色 | 适合 |
|---|---|---|---|
| 1 | Evolution begins with reassembly | 浅 | 标题、分解结构插画、右侧三步要点（封面） |
| 2 | Turn fragments into a clear structure | 浅 | 三幅插画表现三个阶段 |
| 3 | Less friction, more progress | 浅 | 前后对比的横向条形加朱红结论块 |
| 4 | Make progress visible | 浅 | 折线加目标线和大数字 |
| 5 | Let priorities shape investment | 浅 | 环形占比加三项说明 |
| 6 | Start with what is worth doing | 浅 | 价值 × 投入的四象限 |
| 7 | Give the plan a workable rhythm | 深 | 甘特图 |
| 8 | Every change shortens the path | 浅 | 瀑布图加节省量 |
| 9 | See strengths. Spot the gaps. | 浅 | 前后对比的雷达图 |
| 10 | Find the problems that repeat | 浅 | 热力表（项目 × 环节） |
| 11 | Trace every signal to its destination | 浅 | 三段桑基图 |
| 12 | Beyond averages, seek consistency | 蓝灰 | 三组横向箱线图 |
| 13 | Put progress beside the target | 深 | 子弹图：当前进度与目标 |
| 14 | Tackle the biggest causes first | 浅 | 帕累托图（柱加累计折线） |
| 15 | Make more time for creation | 浅驼 | 百分比堆叠柱（几轮对比） |
| 16 | Compare effort with outcomes | 浅 | 气泡散点 |
| 17 | See each step. Keep people moving. | 浅 | 漏斗加逐级留存 |
| 18 | Where resources go, priorities follow | 深 | 矩形树图 |
| 19 | Gains and losses point the way | 浅 | 正负发散条形 |
| 20 | Beyond the average, see the spread | 蓝灰 | 直方图加关键比例 |
| 21 | Measure change on the same scale | 浅 | 前后点对比（哑铃图） |
| 22 | Every decision leads to action | 浅驼 | 带判断节点的流程图 |
| 23 | Shared contributions build results | 深 | 堆叠面积图 |
| 24 | Priorities keep evolving | 浅 | 排名变化图（几轮的名次） |
| 25 | Give every choice a common standard | 浅 | 加权评分表，选中的一列朱红 |
| 26 | Break the goal into workable steps | 浅 | 目标 → 模块 → 交付物的树状拆解 |
| 27 | Start with the outcome. Find the causes. | 浅 | 鱼骨图（原因分析） |
| 28 | Make one thing work. Then let the system grow. | 朱红 | 整页朱红的声明页 |
| 29 | Four moves turn ideas into action | 蓝灰 | 四步，每步一幅小插画 |
| 30 | Make the next step happen | 浅 | 收尾的话加装配完成的结构插画 |

## 配图（30 幅）

技术结构插画：分解图、装配体、叠层、拱、折壳、桁架、链环、铰链、桥、三通接头、齿轮、塔、漏斗、水平仪、铅垂线、圆规……浅色线描与浅灰面，朱红点在一个零件上。分四组：结构（structure）、连接（connect）、流程（flow）、工具（tools）。名称见 `graphics/catalog.json`，一览见 `previews/artwork.webp`。

配图位在第 1 页（`cover`，分解结构）、第 2 页（`evolution`）和第 30 页（`closing`，装配完成），默认画面是页面自带的插画，「替换素材」里可以换成库里的任一幅。第 29 页的四幅小插画是版式的一部分。

## 鼠标

一枚约 23px 的金属质感楔形指针，移动时带两粒很快消退的拖尾；深色页自动换色。
