# Warm · 暖意（`warm`）

第二套。暖纸与淡水彩、手写体标题、温柔的日常静物，图表安静易读。适合关怀、服务、社区、教育、用户体验、团队文化这类需要温度的内容。

样稿标题「把心意，慢慢暖开」／`Let kindness unfold.`，内容是关于日常关怀的一组观察。预览：`assets/styles/warm/previews/`。

## 视觉

- **颜色**：暖纸 `#EEE7D6`／`#F3EDDF`、深棕墨 `#4D382C`、鼠尾草绿 `#A2AF8A`、陶土粉 `#C7A18A`；深色页用深棕或墨绿底。水彩色块边缘柔和、有纸纹，透明度低，只做底衬。
- **字体**：英文标题和手写注记用 Caveat（`WarmHand`），正文 Instrument Sans（`WarmSans`），少量标签用打字机体 Special Elite（`WarmType`）；中文标题、正文都用霞鹜文楷（`WarmCJK`，只在中文版内嵌）。
- **页面结构**：左上手写大标题加一行说明，内容区留白充足；常在角落放一句小号手写注记（如 `A little goes a long way`）。深色页（第 9、21、27、30 页）用来放安静的一句话或关系图。
- **图表**：柔和的水彩填色柱、条、环，细线刻度，数字用手写体放大；不加立体效果。

## 页面写法

- 每页：`class="slide warm warm-<名称>-page"`、`data-layout-id`、`data-tone`、`data-title`。页内元素用版式自己的前缀类名（第 2 页是 `w2-…`；前缀是版式编号，不一定等于页码，例如第 15 页用 `w30-…`、第 30 页用 `w15-…`），复用版式时保留这些类名。
- 可编辑文字都带 `data-edit="true"`。
- 动效：`.reveal` 文字淡入，`.art-entrance` 插画进场，`.draw-line` 线条画出；图表容器带 `data-chart-container`，柱从零基线长出、关系线依次描出，都是一次性的。
- 有的页开头有一层水彩和纸纹背景（`<svg class="w2-background">` 之类），页内 SVG 的滤镜、渐变 `id` 带版式前缀（如 `w2-grain`）；复制页面时改掉重复的 `id`。

## 30 页版式

| 页 | `data-layout-id` | 底色 | 适合 |
|---|---|---|---|
| 1 | `cover` | 浅 | 手写大标题、两行说明、右侧一幅水彩静物 |
| 2 | `editorial-letter` | 浅 | 左边一封短信（带信封插画），右边三条编号要点 |
| 3 | `weekly-watercolor-chart` | 浅 | 六周柱形图加右侧总数与增量 |
| 4 | `editorial-horizontal-bars` | 浅 | 标题在左，右侧排序横条 |
| 5 | `watercolor-four-step-journey` | 浅 | 四步流程，每步一幅小插画 |
| 6 | `watercolor-expanding-arcs` | 浅 | 由内向外的三层弧（为什么／怎么做／做什么） |
| 7 | `handwritten-language-comparison` | 浅 | 两栏对照：常说的话 → 更好的说法 |
| 8 | `watercolor-unit-grid` | 浅 | 100 格单位图加三个比例 |
| 9 | `watercolor-quiet-kindness` | 深 | 一句安静的话加一束花 |
| 10 | `open-notebook-companionship` | 浅 | 摊开的笔记本：左页一个问题，右页三个选项 |
| 11 | `paired-watercolor-scores` | 浅 | 前后两次评分的哑铃图 |
| 12 | `watercolor-care-convergence` | 浅 | 多个来源经中心汇聚、再分出多个结果 |
| 13 | `open-weekly-appointments` | 浅 | 一周日程表，标出三个约定 |
| 14 | `two-series-watercolor-line-chart` | 浅 | 两条折线的八周趋势 |
| 15 | `watercolor-swot-matrix` | 浅 | SWOT 四格 |
| 16 | `open-companionship-matrix` | 浅 | 两个维度的 2×2 选项，每格一幅小插画 |
| 17 | `watercolor-annular-composition` | 浅 | 环形占比加四项说明 |
| 18 | `open-watercolor-care-cycle` | 浅 | 四步循环，每步一幅小插画 |
| 19 | `watercolor-bookmark-fan` | 浅 | 展开的三张书签加三条编号说明 |
| 20 | `watercolor-percentage-stacks` | 浅 | 百分比堆叠条，每行合计 100% |
| 21 | `botanical-converging-branches` | 深 | 枝条汇向一个结果（鱼骨式的原因／要素图） |
| 22 | `four-open-daypart-panels` | 浅 | 四个时段并排的卡片 |
| 23 | `watercolor-three-unit-meters` | 浅 | 三个单位刻度条加百分比 |
| 24 | `watercolor-self-care-funnel` | 浅 | 四层漏斗，每层配一个问题 |
| 25 | `watercolor-garden-path` | 浅 | 一条蜿蜒小路上的几个阶段 |
| 26 | `watercolor-keepsake-waterfall` | 浅 | 每周增量累计到总数的瀑布图 |
| 27 | `watercolor-three-leaf-relationship` | 深 | 三片叶子交叠的关系图加一句话 |
| 28 | `asymmetric-watercolor-note-mosaic` | 浅 | 大小不一的四张便签拼贴 |
| 29 | `watercolor-paired-greetings` | 浅 | 两个系列的分组柱形图加左侧两个总数 |
| 30 | `watercolor-lamplight-interlude` | 深 | 收尾的一句话加一盏台灯 |

第 5、16、18、22、25、28 页里的小插画是版式的一部分，不在素材替换里。

## 配图（30 幅）

暖纸上的水彩静物：茶杯、信件、花束、台灯、窗边、读书、烛光、小花园、早餐、毛线、日记、野餐、收音机、闹钟、烘焙、水果、包裹、雨天、猫……颜色都落在本主题的暖棕、鼠尾草绿、陶土粉里。全部归在一组「物件」。名称见 `graphics/catalog.json`，一览见 `previews/artwork.webp`。

| 页 | 配图位 | 默认配图 |
|---|---|---|
| 1 | `hero` | `warm-tea` 暖茶与心意 |
| 2 | `letter` | `warm-letter` 一封暖意 |
| 9 | `bouquet` | `warm-bouquet` 安静的心意 |
| 30 | `lamplight` | `warm-lamplight` 灯下小憩 |

## 鼠标

一支暖色墨水笔刷形状的指针，深色页上自动换浅色。
