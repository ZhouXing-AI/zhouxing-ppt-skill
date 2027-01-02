# Pinboard · 共创（`pinboard`）

第五套。暖纸与苔绿：印刷纹理、文具拼贴（便签、纸胶带、回形针、邮票边），30 页里有二十多种图表。适合工作坊、共创讨论、项目复盘、研究发现这类“把东西摊在桌上一起看”的内容。

样稿标题「把想法摊开来谈」／`Make space for ideas`，内容是一次团队共创从提出问题到落实下一步的过程。预览：`assets/styles/pinboard/previews/`。

## 视觉

- **颜色**：暖灰纸 `#E6E2D8`、苔绿 `#344B3D`（深色页底与主数据色）、可可棕 `#625348`（另一种深色页底）、稻草黄 `#D7C68F`（强调）；浅苔绿和浅灰做次要系列。深色页在苔绿和可可棕之间轮换。
- **字体**：标题用 Glow Sans SC Compressed ExtraBold（`PinboardDisplay`，中英文都用它），正文、标签、图表文字用 Noto Sans SC（`PinboardSans`），少量等宽用 DM Mono（`PinboardMono`）。中英文版都内嵌完整中文字库。
- **页面结构**：左上窄高的大标题加一行说明，右上常放一个关键数字（如 `260 comments`）；内容放在一张带纸纹的纸面上，用纸胶带、回形针、便签、邮票齿边点缀，但不压到数据和文字。
- **纹理**：纸面纹理是 SVG 滤镜（`feTurbulence`），强度很轻；文字和数据永远在纹理之上清晰可读。

## 页面写法

```html
<section class="slide s03" data-page="3" data-title="Make progress visible" data-tone="dark" data-nav-tone="dark">
  <h1>Make progress visible</h1><p class="sub">Compare before and after on the same scale.</p>
  …
</section>
```

- 每页：`class="slide sNN"`、`data-page`、`data-title`、`data-tone`、`data-nav-tone`。**`sNN` 和 `data-page` 是版式编号**（样稿里恰好等于页码）：`theme.css` 用 `.sNN` 套版式，动效脚本按 `data-page` 选这一页的动画。复用版式时两者都保留原编号，不要改成新的页码。
- 页内 SVG 的 `id` 都带 `pbNN-` 前缀（如 `pb02-stock`）。同一版式用两次时，把第二份的前缀改掉（如 `pb02b-`），`url(#…)` 一起改。
- 可编辑文字：标题、段落、各种标签和数值会自动变成可编辑，SVG 图表里的文字也能改；新写的文字用样稿里同样的元素和类名。
- 动效：图形按语义顺序出现（柱子生长、线条描出、点依次落下、数字滚动），标签跟着数据出现；由 `chart-motion.js` 按版式编号执行，沿用样稿的结构即可。

## 30 页版式

| 页 | 样稿标题 | 底色 | 适合 |
|---|---|---|---|
| 1 | Make space for ideas | 浅 | 大标题加右侧纸张拼贴配图（封面） |
| 2 | Find the shared question | 浅 | 三张纸：不同观点 → 已知事实 → 共同问题 |
| 3 | Make progress visible | 苔绿 | 前后对比的分组柱形加邮票式关键数 |
| 4 | Choose what matters | 浅 | 价值 × 投入的四象限散点 |
| 5 | Give the next step a date | 浅 | 按周的甘特图 |
| 6 | Make time for what matters | 可可 | 环形占比加三张便签数字 |
| 7 | Learn from every round | 浅 | 折线加目标线和标注 |
| 8 | See what adds up | 浅 | 瀑布图加净增数字 |
| 9 | Make trade-offs clear | 苔绿 | 方案 × 标准的评分矩阵 |
| 10 | Remove the biggest barriers | 浅 | 排序横条加总数 |
| 11 | Find where people drop off | 可可 | 漏斗加逐级转化率 |
| 12 | Give content its space | 浅 | 矩形树图 |
| 13 | See the whole capability | 苔绿 | 前后对比的雷达图 |
| 14 | Turn decisions into action | 浅 | 两个问题分出三种做法的决策树 |
| 15 | Look beyond the average | 浅 | 四组箱线图 |
| 16 | Follow every clue | 浅 | 来源 → 去向的桑基图 |
| 17 | Start with one small test | 可可 | 一张大卡片上的声明页 |
| 18 | See outcomes and reach | 浅 | 气泡散点（三个维度） |
| 19 | Four teams, four ways to invest | 苔绿 | 每行合计 100% 的堆叠条加区间大数字 |
| 20 | More work, still on time | 浅 | 柱线组合（双轴） |
| 21 | Check progress, line by line | 浅 | 指标表：当前值、目标、迷你趋势线、状态 |
| 22 | How long per task? | 可可 | 直方图加关键比例 |
| 23 | Make every wait shorter | 浅 | 前后对比的哑铃图加右侧节省量 |
| 24 | Bring feedback full circle | 浅 | 四步循环 |
| 25 | Where does growth come from? | 苔绿 | 堆叠面积图 |
| 26 | Find the shared opportunity | 浅 | 三圆维恩图 |
| 27 | Put milestones in place | 可可 | 带里程碑卡片的时间轴 |
| 28 | What shifts the schedule? | 浅 | 左右发散条形（龙卷风图） |
| 29 | Write down the next step | 浅 | 行动卡：做什么、谁负责、何时回顾 |
| 30 | Make the next move together | 苔绿 | 收尾大字加纸张拼贴配图 |

## 配图（30 幅）

纸张与印刷物：纸档、透明文件袋、票根、便签、校样卡、雕刻花结、同心拱、波纹叠印、套准圆、回形针、编织纸条、汇聚的线、拼图、色卡、索引页、制图工具、纸山、印章、剪刀、纸胶带……分四组：纸张（paper）、印纹（print）、组合（compose）、连接（connect）。名称见 `graphics/catalog.json`，一览见 `previews/artwork.webp`。

配图位在第 1 页（`cover`）和第 30 页（`closing`），默认画面是页面自带的拼贴，「替换素材」里可以换成库里的任一幅。

## 鼠标

一枚约 23px 的金属质感楔形指针，移动时带两粒很快消退的拖尾；深色页自动换色。
