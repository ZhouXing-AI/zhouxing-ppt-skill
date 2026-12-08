# Steel · 精钢（`steel`）

第一套。冷灰底、墨黑和一处朱红，粗重的大标题旁边是银色切削金属雕塑；图表平整清晰。适合项目汇报、方案评审、产品与设计复盘这类要显得利落、有分量的场合。

样稿标题「把想法，锻造成价值」／`Shape ideas into impact`，内容是一次从洞察到交付的项目汇报。预览：`assets/styles/steel/previews/`。

## 视觉

- **颜色**：浅灰底 `#E8E8E8`、墨黑 `#131313`、朱红 `#E82323`；深色页 `#17191B` 配 `#F3F4F4` 文字；全红页 `#E82323` 配 `#FFF9F7` 文字。次要文字 `#575757`–`#666666`，深色页用 `#A9AFB4` 一带的冷灰。**朱红一页只给一处**：结论数字、推荐的那一列、当前阶段，或金属件上的一个面。
- **字体**：英文 Instrument Sans（`SteelSans`，标题 500）与 DM Mono（`SteelMono`，页脚短语、序号、刻度）；中文 Noto Sans SC（`SteelCJK`，标题 500、正文 400）。中英文版都内嵌完整中文字库。
- **页面结构**：左上一行大标题加一行说明，下面是内容；底部一条细线，左下一句收束的话（`.content-footer`），右下一句等宽大写短语加朱红箭头（`.footer-word`，如 `CHOOSE WITH INTENT ↗`）。深色页和全红页用来换节奏，各只放一个观点或一组关系。
- **图表**：平面的银灰渐变柱和条、朱红重点项、细刻度线。金属质感只留给雕塑，数据图形不加透视、侧面或投影。

## 页面写法

```html
<section class="slide steel steel-compare" data-title="Give every choice a clear basis" data-layout-id="comparison" data-tone="light">
  <header class="content-header"><h2 class="reveal" data-edit="true">…</h2><p class="reveal" data-edit="true">…</p></header>
  …
  <div class="footline draw-line" aria-hidden="true"></div>
  <div class="content-footer reveal" data-edit="true">…</div><div class="footer-word reveal" data-edit="true">CHOOSE WITH INTENT <em>↗</em></div>
</section>
```

- 每页：`class="slide steel steel-<版式>"`、`data-layout-id`、`data-tone`（`light`／`dark`／`red`）、`data-title`。全红页另有 `data-nav-tone`。
- 可编辑文字都带 `data-edit="true"`。
- 动效：`.reveal` 文字上移淡入；`.draw-line` 细线从左画出；`.art-entrance` 金属件从右下斜向移入并回正约 3°。图表容器带 `data-chart-container`，竖柱带类名 `steel-bar` 自下而上生长，横向图形带 `data-steel-reveal="horizontal"` 自左向右展开，`data-chart-step` 控制先后。都是一次性的。
- 英文专用的字号和字距在 `source/parts/steel-english-layout.css`；中文模板用自己那份 `theme.css`。

## 30 页版式

| 页 | `data-layout-id` | 底色 | 适合 |
|---|---|---|---|
| 1 | `cover` | 深 | 两行主张、一句说明、右侧一件横向的金属梁 |
| 2 | `editorial` | 浅 | 左侧雕塑，右侧三条带编号的要点 |
| 3 | `results-chart` | 浅 | 六期柱形图加右侧结论数字与变化量 |
| 4 | `comparison` | 浅 | 三个方案按若干条件逐行比较，推荐列朱红 |
| 5 | `decision-flow` | 浅 | 带判断节点和返回路径的流程 |
| 6 | `statement` | 深 | 一句观点、一件雕塑 |
| 7 | `timeline` | 浅 | 按周排开的阶段条（甘特式），关键阶段朱红 |
| 8 | `three-pillars` | 浅 | 三张并列卡片，各带一件小雕塑 |
| 9 | `before-after-chart` | 浅 | 改进前后的成对点线图加平均分 |
| 10 | `priority-matrix` | 浅 | 价值与投入的四象限散点 |
| 11 | `resource-allocation` | 浅 | 环形占比加三项说明 |
| 12 | `team-collaboration` | 深 | 三个角色各一段说明，下方一件横向雕塑把三者连起来 |
| 13 | `response-trend` | 浅 | 折线加面积的下降趋势与结论数字 |
| 14 | `reusable-method` | 浅 | 左侧三条方法，右侧雕塑 |
| 15 | `touchpoint-heatmap` | 深 | 行为环节 × 周次的热力表 |
| 16 | `demand-ranking` | 浅 | 排序的横向条形，首项朱红 |
| 17 | `risk-register` | 深 | 风险、信号、对策、负责人四列清单 |
| 18 | `capability-hierarchy` | 浅 | 四层金字塔加逐层说明 |
| 19 | `cohort-funnel` | 浅 | 同一批对象的逐步留存漏斗 |
| 20 | `improvement-waterfall` | 浅 | 起点、各项增量、最终值的瀑布 |
| 21 | `decision-system` | 深 | 三路输入汇到一个判断，再分出两项输出 |
| 22 | `capability-radar` | 浅 | 五维雷达加数值对照表 |
| 23 | `resource-sankey` | 浅 | 两个来源流向三个去处的桑基 |
| 24 | `red-statement` | 红 | 全红底的一句行动号召加一件雕塑 |
| 25 | `feedback-distribution` | 浅 | 百分比堆叠条，每行合计 100% |
| 26 | `learning-loop` | 深 | 四步循环加每轮要留下的三件事 |
| 27 | `handover-criteria` | 浅 | 左侧雕塑，右侧三条交付标准 |
| 28 | `outcome-summary` | 浅 | 三个结果指标并排，各带前后对比的小条 |
| 29 | `next-action-roadmap` | 深 | 现在、接下来、持续推进三段路线 |
| 30 | `closing` | 浅 | 两行收束的话加一件雕塑 |

## 配图（30 幅）

同一种画法：银灰色切削金属件，约 10px 倒角，顶边白色高光，朱红只落在一个面或一个零件上，底下一片柔和的落地阴影；900×900 画布，纯矢量。全部归在一组「金属雕塑」。中英文名称见 `graphics/catalog.json`，一览见 `previews/artwork.webp`。

| 页 | 配图位 | 默认配图 |
|---|---|---|
| 1 | `hero` | `steel-beam` 支撑之梁 |
| 2 | `process` | `steel-process` 塑形模块 |
| 6 | `statement` | `steel-open-frame` 开放之框 |
| 8 | `pillar-focus`、`pillar-connect`、`pillar-refine` | `steel-focus`、`steel-connect`、`steel-refine` |
| 12 | `collaboration` | `steel-collaboration` 协作连接梁 |
| 14 | `method` | `steel-method` 方法装配 |
| 24 | `momentum` | `steel-momentum` 行动之翼 |
| 27 | `handover` | `steel-handover` 交接链环 |
| 30 | `closing` | `steel-closing` 前行折角 |

其余 19 幅（齿轮、拱石、沙漏、钥匙、盾、金字塔、闪电、旗、星、罗盘、环、灯泡、磁铁、宝石、新芽、奖杯、铁砧、火箭、拼块）只在素材库里，供新内容挑用。金属件保持原色和比例，不改色、不拉伸。

## 鼠标

一枚朱红的切削碎片，左上尖端是热点，移动时带两粒很快消退的菱形尾迹；红底页上换成银白色。
