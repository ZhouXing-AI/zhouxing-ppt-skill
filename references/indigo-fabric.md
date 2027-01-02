# Indigo · 深蓝布纹（`indigo-fabric`）

第一套，汇报用（英文名以前叫 Indigo Fabric）。浅色底上的深蓝丝线，每页有一根红线：红线标出目标、重点或那一个最要紧的数。标题宋体，数字是窄长的衬线体。适合年度工作总结、述职、季度和项目汇报这类“数字多、要讲清楚”的内容。

样稿是一份市场运营部的《2026 年度工作总结》，中英文各 100 页（人名、公司、标志都是虚构的），一页一种版式；另有 20 种备用版式，样稿里没用到，一样能写进 `pages.json`。一共 120 种。预览：`assets/styles/indigo-fabric/previews/`。

**每一页都有自己的进场动画**：丝线织成布、红绳绕过去、柱子一根根染上来，数字跟着数到位。动画放一遍，四五秒内停成静止的一页；几项就播几项的，改了数也照新的数播，不用你写任何东西。能下载 HTML、PDF 和 **PPTX**。30 种图表导出后是 PPT 原生图表，在 WPS 或 PowerPoint 里右键“编辑数据”改数字，柱子、线、标签一起跟着变；6 种表格是原生表格；字体内嵌在文件里。

## 写法：只改 `source/pages.json`

每页写“用哪个版式 + 内容是什么”，位置、字号、间距、颜色、图表几何都由 `source/layouts.py` 按内容算好。打包时自动生成页面，不要去改生成出来的 HTML。

```json
[
  {"layout": "cover", "year": 2027, "title": "季度工作汇报", "subtitle": "一季度 · 华东区", "byline": "华东区销售部 · 王小明"},
  {"layout": "funnel", "title": "两百条线索，签下十九家", "rate": "留下 {}", "items": [
    {"name": "线索", "value": 200},
    {"name": "拜访", "value": 86},
    {"name": "报价", "value": 41},
    {"name": "签约", "value": 19}
  ]}
]
```

工作副本里的 `pages.json` 一开始就是样稿的 100 页，照着改最快：挑合适的页、换掉内容、删掉用不到的、按需要复制或调换顺序。同一个版式可以用很多次。

### 封面：年份单独写，标题里不要再写

`cover` 的左上角有一个大字年份，红线从它的 0 里穿过去。年份写在 `year` 里，标题只写名称：

```json
{"layout": "cover", "year": 2026, "title": "年度工作总结", "subtitle": "华东区销售部", "byline": "王小明 · 2026 年 12 月"}
```

- **`title` 写“年度工作总结”，不要写“2026 年度工作总结”**。封面已经有大字年份，标题里再写一遍，页面上年份就出现两次。用户给的题目带年份时，把年份拆出来放进 `year`，剩下的放进 `title`。
- `year` 写四位数的年份（2000–2099，写成数字或带引号都行）；不写就是 2026。汇报的是哪一年就写哪一年：2026 年的年度总结写 2026，哪怕是 2027 年 1 月才开会。
- 副标题和署名里的日期照常写（“2027 年工作计划”“2026 年 12 月”），它们和大字年份不冲突。
- 不想要大字年份（例如项目汇报、培训材料），用 `cover-dark` 或 `cover-split`，这两种封面没有年份，标题怎么写都行。

### 它会自动做的事

- **数量变了自动重排**：三张卡和六张卡、四个季度和十二个月、三层和五层都会重新分宽度、间距、字号。每个版式能放几项见下面的表。
- **字长了自动让位**：先缩小一点，再按词折行，名称栏变宽、图往旁边让；折线末端的名字会自己找不压线、不压字的位置。
- **标题有固定的行数**：每个版式的标题占几行和样稿一样（大多一行，个别两行），右上角的小字也一样。写长了先缩字（标题最多缩到约八成，小字最小 30px），还会避开右上角的小字；还放不下就停下，告诉你大约能写多少字。所以标题写成一句结论就好，细节放进页面里。
- **一行的字不会跑出页面**：月份旁的目标、左右两栏的问题和办法、横轴下的标签、日期卡上的字这类只排一行的字，放不下先缩，有地方就折成两行，再不行就停下。
- **末行不会只剩一个词**：一段字折行以后，最后一行如果只剩一个英文词（上一行还有好几个词），或只剩一两个汉字，会在行数不变的前提下把这段字收窄一点，让前面的词跟下来（居中的仍居中、靠右的仍靠右）；收窄不行就把最后两个词连在一起换行。行数不变，所以版面上下不会动。导出的 PPTX 在 WPS 里也一样（PPTX 的文本框比网页略宽，这一点也算进去了）；句号逗号不算字，“客户。”算只剩两个字。
- **数字放不下会自己挪**：`stair-numbers` 的数字本来写在块里；哪一块太矮（例如 4.6、2.8、1.9、0.7 里的 0.7），数字就写到那一块的上面，不会压到底线和下面的名称。数字比块还宽会自己缩小，上千的整数加千分位，带小数的照你写的显示；左边的总数太长也会自己缩小。网页和导出的 PPTX 一样。
- **很小的数、0、很大的数也画得清**：`revenue-chart` 里不够高的柱子，月份和数字写到柱子上面（深色），数字比柱子宽就整排缩小；`share-shift`、`likert` 里比字还窄的段不写数；`donut` 里窄的那段字会缩小（按名字有多长算，最小 30）；`cumulative-line` 上千加千分位，去年比今年高时末尾的大字挪进布里；`pins` 有数低于 65 时纵轴的底往下放；`gauges` 的数比量筒里的染液宽（`107.5%`）就整排缩小，完成率 190% 上下时那一支的数字写到液面下面，不压 100% 的红线。实在画不清的会停下来说怎么改：`donut` 有一段窄得写不下名字（大约 5% 以下），或名字比那一段扇面还宽（会说最多写几个字）、`bar-line` 的 `line[]` 放了不是百分数的大数、`stacked-band` 有一段窄到写不下名字（把最小的几项并成“其他”，或改用 `rank-bars`），`bubbles` 的 `x`、`y` 超出 0–8、0–60，`radar` 超出 0–10，`dot-matrix` 写了小数。
- **图按数字画**：柱高、线、环、点阵、气泡、甘特条都来自你写的数。纵轴的顶自动取一个整齐的数（`revenue-chart` 的 `max` 可以不写）。`rate-rings` 的四项按数值自动从大到小排，最小的落在最外面的红圈上。
- **写错会停下来**：数量超出范围、字段名写错、数字写成了带单位的文字、合计对不上，打包都会停下，说清楚第几页、哪个版式、哪里不对、怎么改。按提示改，不要绕过。例如：

  ```
  page 23 (funnel): "items" has 6 entries; this layout takes 3–5. Keep the most important ones, or split the page into two.
  page 1 (funnel): "items" entry 2, "value" is "186 条"; write a plain number without quotes or units (put the unit in the title or note)
  page 12 (revenue-chart): "months" has 12 entries but "values" has 6; they go in pairs, so give both the same number
  page 7 (events): the title is too long for this layout: about 11 characters fit on one line. Shorten it (move the detail into the page), or pick a layout with more room
  ```

  正文太长、怎么缩都放不下时也会停下（`prose`、`feature`、`image-story`、`grid`、`options`、`venn`），按提示删短或拆成两页。

### 名字代替序号

要指“哪一个”的地方，写它的名字，不写第几个：

| 版式 | 字段 | 写什么 |
|---|---|---|
| `share-shift` | `key` | `series` 里某一项的 `name`，它标红 |
| `products`、`hub`、`options`、`gantt` | `key` | `items` 里某一项的 `name`（`options` 是推荐的那个方案） |
| `multi-area`、`multi-line` | `key` | `series` 里那条红线的 `name` |
| `logo-wall` | `new` | `names` 里今年新签的那几个名字 |
| `versus` | `items[].best` | `players` 里这一行最好的那家（打红勾） |
| `sankey` | `key {source, outcome}` | `sources` 和 `outcomes` 里各一个名字，这条流向标红 |
| `risk-matrix` | `items[].likelihood`、`impact` | `rows`、`columns` 里的词（例如“高”“中”“低”） |
| `layers` | `path` | 每层挑一块（写那块的名字），红线从上往下穿过它们 |
| `rank-lines` | `key` | `items` 里那条红线的 `name`；不写就是名次升得最多的那一项 |
| `arch-steps` | `key` | `items` 里最花时间那一步的 `name`，换成大红扣 |
| `duty-matrix` | `items[].lead`、`support` | `people` 里的名字：`lead` 一个人（红扣子），`support` 是一串，可以是空的 `[]`（蓝扣子） |

`dashboard`、`stat-quilt` 的 `up`、`todo` 的 `done`、`board` 每一栏的 `done` 写 `true` / `false`（`board` 写 `true` 的那一栏打红勾）。月份（`plan`、`knots`、`route` 的 `month`，`gantt` 的 `start`）从 1 数，1 就是 1 月；`gantt` 的 `start + length − 1` 不能过 12。

### 要对得上的数

- 成组的数要一样多：`values` 和 `targets`、`months`，`categories` 和每条 `values`，`dashboard`、`stat-quilt` 每张卡的 `trend` 和 `months`……不一样多会停下。
- `bridge`：第一项减去中间各项等于最后一项，最后一项不小于 0。
- `sankey`：每个来源的 `value` 等于 `flows` 那一行的和，每个结果的 `value` 等于那一列的和。
- `share-shift` 每一年加起来 100；`likert` 每一项加起来 100；`funnel` 一层不比上一层多。
- `multi-area`、`multi-line`、`bar-line`：`categories` 的个数要能被 `groups` 的个数整除（例如 8 个季度分 2 年）。
- `multi-area`：几层布按各自的最高点从后往前叠，名字写在右头，所以数不能有负的，几层也不能穿插得太多：前面那层只能偶尔冒到后面那层上面，冒出来的点数到了一半、或者最后一个点冒出来，都会停下，提示改用 `multi-line`；两条线的右头贴得太近、名字没处写时也一样。
- `rank-bars` 的 `total`：`value`（全年总数）不能比这几项加起来还小。大数写在右下角空着的地方，最下面几根条太长、没地方写时会停下：把短的排在最后、把那句话写短，或者不写 `total`，改在 `note` 里说。
- `rank-lines`：同一期里，1 到最后一名每个名次正好用一次，不能并列。`branches`：每组的 `count` 等于它下面 `members` 加起来，小组一共最多 10 个。
- `gauges`：完成率写 10–200 之间的数，不到 10 的用 `kpi-bars`。`heatmap`：每行数的个数和 `columns` 一样，合计自动算；数字不能相加的（比率、名次）不要写 `total`。
- `stat-quilt` 只能放 4 或 6 张卡；3 张、5 张用 `dashboard`。`folded-corner` 正面 2–4 条、折角 1–2 条，适合一多一少的两组；条数差不多用 `strengths-gaps`。
- `strengths-gaps`：两组加起来最多 5 条。`bento`：`style` 的 `big` 只能给第一格，`red`、`photo` 各最多一格；9 格时最下面一排是窄格，照片上的小标签和数字下面那句都要写短。

### 所有版式通用

| 字段 | 说明 |
|---|---|
| `layout` | 版式名，见下表 |
| `title` | 标题。直接写结论，读者只看标题也能懂 |
| `note` | 右上角的小字：口径、单位、时间。下表里列了 `note` 的版式才有。`dot-matrix` 例外：它的 `note` 是大数字下面那行红字 |
| `nav` | 播放器目录里这一页的名字。**可以不写**：不写就用这一页自己的标题（没有标题的版式用最像标题的那行字）。要写就写这一页自己的内容，2–8 个字 |
| `chart_name` | 有图表的版式才有：这组数据的名字。**页面上不显示**，给读屏和导出的 PPTX 用（在 WPS 里“编辑数据”，它是表头那一格）。口径、单位这类要让人看见的话写进 `note` |

下表里没标“可不写”的字段都要写，少了会停下，说缺哪一个。

样稿每一页都带着 `nav`（“前五大客户”“阶梯数字”这类），那是样稿的名字。照着样稿的一页改内容时，把 `nav` 一起改掉，或者直接删掉这一行。忘了也不要紧：标题已经换了、`nav` 还是样稿原来的名字时，目录会改用新标题，不会出现“放的是产品排名，目录却写着前五大客户”。

文字里可以用 `<br>` 换行、`<small>` 把单位写小一号（`"1.28<small> 亿元</small>"`）。中文字体只带了常用的约 8,000 个汉字，用了生僻字打包时会提示，换个说法即可。图表的数写成数字（`186`，不写 `"186 条"`），千分位自动加。卡片、大数字这类写文字的地方（`"value": "1.28 亿"`）只有一个数时，写成 `"value": 10` 也行，照写的样子显示。带小数的数照你写的位数显示（写 `107.5` 就是 107.5，同一张图里统一成一样多的位数），网页和导出的 PPTX 一样；最多两位，写了三位以上会停下，请先自己取整，或换个单位（`0.078 亿` 写成 `780 万`）。样稿里的金额：中文按万元写整数，英文按百万（¥M）写一位小数；英文稿里上千的数也会加千分位。

### 排版设计的 12 种版式

`badge-columns`、`stat-quilt`、`accordion`、`pinned-notes`、`hanging-list`、`checker-swatches`、`photo-panes`、`arch-steps`、`folded-corner`、`screen-zoom`、`ring-layers`、`hoop-number` 不是图表，是整页的版面设计，标题比别的页大。连着几页图表之后插一页，节奏就活了；同一种在一份稿子里最多用两次。

- **标题**：自己会按宽度折行、定大小。想在哪断就写 `<br>`（中文没有标点时程序只能从中间断，写上更稳）。`checker-swatches` 的中文标题竖着排，里面有数字或英文字母时自动改成横排。
- **数字和单位**：中间空一格就行，`"1.28 亿元"`、`"87.5 %"`、`"¥26M"`，单位自动排小。
- **`hoop-number`**：末尾正好两个 0 的三四位数（`"2,600 万"`、`"300 万"`）会把两个 0 换成绣绷；别的数（`"1,280 万"`、`"¥26M"`）单独写，绣绷挂在右边。绷子里的两件事，数写成字最好看（`"六人"`、`"Six"`），免得和大数字混。
- **`hanging-list`**：几幅布长短不一时最好看，标题会自己找布短的地方；一样长也行，布会收短一点让出标题。没写 `when` 的那一幅用浅色布。
- **`accordion`、`photo-panes`、`checker-swatches`、`screen-zoom`** 用自己的图，见“换成自己的图片”。

**绣章**（`badge-columns` 的 `badge`，十二枚，都是斜切的平行四边形，斜度和页面上的斜缝一样；画法、大小、粗细都一样，每枚只有一处红）：

| 名字 | 图 | 适合说 | 名字 | 图 | 适合说 |
|---|---|---|---|---|---|
| `target` | 靶子 | 目标、指标 | `clock` | 钟 | 效率、排期 |
| `team` | 三个人 | 团队、带人 | `wallet` | 钱包 | 预算、成本 |
| `building` | 大楼 | 客户、机构 | `shield` | 盾牌 | 安全、合规、稳定 |
| `checklist` | 清单打勾 | 交付、验收 | `pin` | 定位针 | 区域、门店、覆盖 |
| `growth` | 上升的柱子 | 增长、业绩 | `search` | 放大镜 | 调研、检查、分析 |
| `idea` | 灯泡 | 创新、想法 | `talk` | 对话框 | 沟通、反馈、服务 |

一页里别重复用同一枚；名字写错会停下并列出全部名字。一览见 `previews/badges.webp`。

## 内容怎么写

- **标题说结论**：“3 月起，每月营收都超过目标”比“月度营收”好；“只有原料超了预算”比“预算执行情况”好。
- **单位写在 `note` 或标题里**，不要写进每个数。
- **名称短**：卡片、柱子、图例的名字 2–8 个字最好看；说明一行以内。
- **一页一个重点**：红色只给最要紧的那一项，不要每页都标好几个红。
- **用户没给照片时**：样稿里的照片拍的是布和染坊，放进别的行业会出戏。优先选不带照片的版式；`full-photo`、`feature`、`accordion`、`photo-panes`、`photos`、`products`、`photo-wall`、`personas`、`duty-matrix`、`cover-split`、`contents-list` 这些靠照片或头像撑画面的，等用户给了自己的图再用（换法见“换成自己的图片”）。`bento` 别写 `"style": "photo"`，`profile` 的 `photo` 不写。`case`、`image-story` 左边和章节页上的线、布是这套主题自己的装饰，可以照用。
- 连着几页图表之间，插一张 `statement`、`big-number`、`full-photo` 或章节过渡页，让人喘口气。
- 年度总结的常见顺序：封面 → 目录 → 个人或部门介绍 → 全年数字（营收、客户、指标）→ 重点成果和案例 → 团队 → 问题与改进 → 明年目标和计划 → 需要的支持 → 结束。样稿就是这个顺序，四个章节过渡页（`section-spool`、`section-sky`、`section-dark`、`section-cones`）的 `number` 写 1–4。章节多于四个时，这四种可以重复用：`section-spool` 的 `number` 只能写 1–4，另外三种可以写到 99。
- **每月一组数**（营收、销量、客流）用 `revenue-chart`：有每月目标就写 `targets`，图上多一根红线；没有就不写。只有一个全年目标时，写进 `text`（“全年目标 8,000 万元，完成 108%”），不要自己平摊到每个月，也不要为了凑图把 12 个月拆成两组。

## 版式

“页”是样稿里的页码，截图是 `previews/slide-NN.webp`。“数量”是能放的范围，超出就会停下提示。`[]` 表示一串值，`{…}` 表示每一项里的字段。

| 页 | `layout` | 画面 | 字段和数量 |
|---|---|---|---|
| 1 | `cover` | 一束白丝翻卷着染成靛蓝，红线穿过年份里的 0 | `title`；`subtitle`；`byline`；`year`；`year` 是左上角的大字年份，可不写（默认 2026），只能写 2000–2099；`title` 里不要再写年份 |
| 2 | `contents` | 一排丝筒，一章一个 | `title`；`items` 2–6 个 `{name, text}` |
| 3 | `profile` | 左边经历和几个数，右边一张挂着红带子的工牌，可以放头像 | `title`；`person {name, role, since}`；`paragraphs[]` 1–3 个；`facts` 2–4 个 `{value, text}`；`photo`；`photo` 写自己的照片文件名，或写 1–8 挑一张自带的示例头像；不写就不放头像；`name` 太长会自己缩小（中文约 12 个字、英文约 25 个字母以内） |
| 4 | `badge-columns` | 上面深布放大标题，下面浅布斜着裁成几片一样的斜条，每片压一枚斜切的绣章 | `title`；`items` 3–5 个 `{name, text, badge}`；`badge` 写绣章的名字，见“绣章” |
| 5 | `summary` | 几张数字卡：数字、名称、比去年 | `title`；`items` 2–5 个 `{value, name, text}` |
| 6 | `stat-quilt` | 左边一条标题布，右边几个大圆角格子贴在一起，每格一个数＋一年走势 | `title`；`note`；`cards` 4–6 个 `{name, value, change, trend[], up}`；`months[]` 3–12 个；`cards` 只能 4 或 6 张 |
| 7 | `prose` | 左边文字，右边一摞线装书，或你自己画的一件东西 | `title`；`lead`；`paragraphs[]` 1–4 个；`art`（可不写，见“自己画图”） |
| 8 | `history` | 时间线：一年一件事，沿一根由细到粗的绳子排 | `title`；`items` 8–16 个 `{year, text}` |
| 9 | `section-spool` | 章节过渡：丝筒（第几章就几个） | `number`；`title`；`text` |
| 10 | `revenue-chart` | 满幅柱子是染蓝的丝，高度＝每月的数（营收、销量）；有每月目标就加一根红线 | `title`；`value`；`text`；`note`；`series`；`target`；`values[]` 3–12 个；`targets[]`；`months[]`；`max`（可不写，自动算）；`targets[]`、`target`（红线的名字）可不写：没有每月目标就都不写，图上只有柱子；只有一个全年目标时写进 `text`，不要平摊到每个月；柱子太矮时月份和数字自动写到柱子上面；`value` 是左上角的大数字，`text` 是它下面的一句话；`note` 最多十来个字 |
| 11 | `heatmap` | 一整块布，一行一项、一列一期，越深数越大，最大的一格红线缝边 | `title`；`note`；`columns[]` 4–12 个；`rows` 3–6 个 `{name, values[]}`；`total`；`total` 可不写，就没有合计这一列 |
| 12 | `bar-line` | 柱子＋折线：柱是金额，线是百分数（例如营收和利润率） | `title`；`note`；`categories[]` 4–12 个；`groups[]` 2 个；`bars[]`；`line[]`；`series[]` 2 个；`chart_name`；`line[]` 是百分数（利润率、增长率，图上印成 `12.5%`），不是百分数的数别放进来：两组金额用 `quarter-columns`，一组每月的数用 `revenue-chart` |
| 13 | `spool-columns` | 线轴一个一个往上摞，几年走势 | `title`；`note`；`categories[]` 3–7 个；`values[]`；`step`；`chart_name`；`step` 是一个线轴代表多少（样稿是 2000），在 `note` 里写一句“一个线轴 = 2,000 万元” |
| 14 | `cumulative-line` | 斜纹布上每月一针，今年的累计走势和去年的比 | `title`；`note`；`categories[]` 3–12 个；`values[]`；`previous[]`；`chart_name`；`label`；`previous_label`；`previous_name`；`previous[]` 是去年的数，要写（没有去年的数就用 `revenue-chart`）；`label`、`previous_label` 里的 `{}` 会换成数；上千自动加千分位 |
| 15 | `stacked-band` | 一整幅布按织法分段，宽度＝占比 | `title`；`note`；`items` 2–6 个 `{name, value}`；`chart_name`；`text`；每一段要宽到写得下名称和数（大约占 4% 以上，名字越长要越宽），太小的并进“其他” |
| 16 | `share-shift` | 几年的份额堆积柱，重点那段标红 | `title`；`note`；`categories[]` 3–5 个；`series` 2–5 个 `{name, values[]}`；`key`；每年的几个数加起来 100，可以带小数；不到 5% 的细条上不写数 |
| 17 | `product-table` | 明细表：去年、今年、毛利，带合计 | `title`；`note`；`header[]` 6 个；`rows` 6–12 个 `{name, previous, current, margin}`；`total` |
| 18 | `accordion` | 照片铺满整页：最重要的一条拉开，其余收成窄条 | `title`；`main {name, value, text, picture}`；`items` 2–5 个 `{name, value, picture}`；每条的 `text` 可不写；`picture` 写自己的照片文件名 |
| 19 | `donut` | 丝线绕成的环形图＋旁边一两个数 | `title`；`note`；`categories[]` 2–6 个；`values[]`；`chart_name`；`center {value, text}`；`notes` 1–2 个 `{value, text}`；段上的名字要短，一般 2–4 个字（环只有五个字宽，窄的一段更少），写不下会停下并说能写几个字；每一段至少占合计的 5% 左右，更小的并进“其他”；段上的百分数是程序算的，各段加起来凑成 100%（和 WPS 里显示的一样，例如 80、60、40 是 45%、33%、22%），`notes` 里引用时照这个写 |
| 20 | `woven-table` | 织布表：去年和今年两列，涨得最快的一行标红 | `title`；`header[]` 5 个；`rows` 3–7 个 `{name, previous, current, reason}` |
| 21 | `multi-area` | 几层染好的斜纹布从后往前叠成远山，一层一条走势，重点那层的顶边是红线 | `title`；`note`；`categories[]` 4–8 个；`groups[]` 1–3 个；`series` 2–5 个 `{name, values[]}`；`key`；`chart_name`；`key` 写红线那层的名字；几层互相穿插得多会停下，改用 `multi-line` |
| 22 | `rank-bars` | 横向排名条，右下角可以写一个“合计占全年百分之几”的大数 | `title`；`note`；`categories[]` 3–8 个；`values[]`；`chart_name`；`total {value, text}`；`total` 可不写：`value` 是全年总数，`text` 是大数下面那句，里面的 `{s}` 会换成这几项的合计 |
| 23 | `funnel` | 一束丝穿过几个环，越来越细 | `title`；`items` 3–5 个 `{name, value}`；`rate`；`value` 一环比一环小；`rate` 是两环之间那句话的写法，`{}` 会换成留下的百分数（样稿是 `留下 {}`） |
| 24 | `stair-numbers` | 阶梯数字块：总数拆成几部分 | `title`；`note`；`total {value, unit, text}`；`items` 2–5 个 `{name, value}`；`value` 可以带小数；块太矮放不下数字时，数字自动写到块的上面 |
| 25 | `sankey` | 流向图：几束丝线分开再并拢，越粗数越大 | `title`；`note`；`sources` 2–5 个 `{name, value}`；`outcomes` 2–3 个 `{name, value}`；`flows`（每行一组数）；`key {source, outcome}`；`text` |
| 26 | `bridge` | 桥图：从起点一步一步扣到终点 | `title`；`note`；`categories[]` 3–8 个；`values[]`；`chart_name`；`formats {minus, base}`；`side {value, text}`；`values[]` 第一个是起点，中间是一项一项扣掉的，最后一个是剩下的（要等于起点减去中间各项，对不上会停）；`formats` 照抄样稿：`minus` 是扣减项数字的格式，`base` 是导出表格里垫底那一列的名字 |
| 27 | `budget` | 预算和实际对比表 | `title`；`note`；`header[]` 4 个；`items` 3–8 个 `{name, budget, actual}`；`legend[]` 3 个 |
| 28 | `gauges` | 一项指标一支玻璃量筒，染液没过红线就是超额 | `title`；`note`；`items` 3–6 个 `{name, value, text}`；`target {name, text}`；`value` 是百分数（10–200），可以带小数；数字比量筒宽会整排缩小 |
| 29 | `rate-rings` | 四个同心圆环，一个比率一个环 | `title`；`note`；`items` 4 个 `{name, value}`；`chart_name`；`text`；`key_note` |
| 30 | `dot-matrix` | 10×10 的编织布，一格 1%，染了多少就是多少 | `title`；`note`；`value`；`previous`；`hero {value, unit, text}`；`items` 3 个 `{name, value}`；`text`；`value`、`previous` 写 0–100 的整数 |
| 31 | `big-number` | 一个大数字，右边一把色卡扇，或你自己画的一件东西 | `kicker`；`value`；`unit`；`text`；`art`（可不写） |
| 32 | `section-sky` | 章节过渡：浅色天空布 | `number`；`title`；`text` |
| 33 | `rank-lines` | 几条线交叉升降，看谁超过了谁，涨得最多的是红线 | `title`；`note`；`periods[]` 4–8 个；`items` 3–6 个 `{name, ranks[], text, swatch}`；`swatch` 写 1–6，挑一块布样；`key`（可不写，自动选涨得最多的） |
| 34 | `bento` | 便当格：一大几小的亮点卡，可以有一格放照片 | `title`；`items` 5–9 个 `{value, text, style}`；`style` 写 `big`（只给第一格）、`red`、`photo`（照片格，`value` 留空，`text` 是照片上的小标签）或留空 |
| 35 | `pinned-notes` | 几块锯齿边的布歪着钉在一根红线上，一块一条 | `title`；`items` 3–6 个 `{name, text}` |
| 36 | `events` | 大事记：一条罗纹带从上到下，日期＋织唛标签＋事 | `title`；`items` 3–8 个 `{day, unit, tag, name, text}` |
| 37 | `hanging-list` | 几幅布从页顶垂下来，做了几件就垂多长，标题放在布短的地方 | `title`；`columns` 3–6 个 `{name, items[{when, name}] 1–5 个}`；`unit`；`when` 可不写；`unit` 是件数后面的字，可不写 |
| 38 | `checker-swatches` | 棋盘：一格图、一格字，上下错开铺满整页，标题竖排在最左边 | `title`；`items` 3–5 个 `{name, kind, value, swatch}`；`swatch` 写 1–4 挑一块布样，或写自己的照片文件名 |
| 39 | `case` | 左图右文的案例＋几个数 | `title`；`text`；`facts` 2–4 个 `{value, text}` |
| 40 | `feature` | 杂志式长文＋一句引语 | `kicker`；`title`；`lead`；`paragraphs[]` 2–6 个；`quote`；`who` |
| 41 | `quote` | 一句客户评价 | `title`；`quote`；`who`；`role` |
| 42 | `logo-wall` | 合作伙伴标志墙，新签的挂布标 | `title`；`tag {tag, note}`；`names[]` 6–24 个；`new[]` |
| 43 | `likert` | 满意度：每项一根分段横条 | `title`；`note`；`scale[]` 4 个；`items` 3–7 个 `{name, values[]}`；`chart_name`；每项四个数加起来 100，可以带小数；太窄的段上不写数 |
| 44 | `honors` | 荣誉：几块牌子 | `title`；`value`；`unit`；`items` 2–4 个 `{name, text}` |
| 45 | `photo-panes` | 左边大标题和几行事实，右边三张圆角大小不一的照片 | `title`；`items` 2–4 个 `{name, text}`；`pictures[]` 3 个；`pictures` 依次是左上、左下、右边竖长的 |
| 46 | `full-photo` | 满版照片＋一句话 | `title`；`caption` |
| 47 | `before-after` | 前后对比：以前 → 现在 | `title`；`labels[]` 2 个；`items` 2–5 个 `{before, after}`；标题只写在左半边：一行大约 14–17 个字，最多折两行 |
| 48 | `image-story` | 左图右文＋几个数 | `title`；`paragraphs[]` 1–3 个；`facts` 2–4 个 `{value, text}` |
| 49 | `arch-steps` | 几颗扣子沿一道红线拱排开，中间放总数，最花时间的一步是大红扣 | `value`；`title`；`items` 3–7 个 `{name, time}`；`key`；`key` 写最花时间的那一步的名字 |
| 50 | `cycle` | 循环：一圈几步，中间一句 | `title`；`note`；`items` 3–5 个 `{name, text}`；`center` |
| 51 | `hub` | 中心辐射：中间一个，四周几项 | `title`；`center`；`items` 4–8 个 `{name, text}`；`key` |
| 52 | `pins` | 别针走势：一组百分比 | `title`；`note`；`categories[]` 4–8 个；`chart_name`；`series`；`values[]`；`values[]` 是 0–100 的百分数，可以带小数；有数低于 65 时纵轴的底自动往下放；适合慢慢变的数，相邻两个差十几个点以上时线很陡、会压到数字，那种数据换一种图（如 `kpi-bars`） |
| 53 | `bubbles` | 气泡图：横、纵、大小三个数 | `title`；`note`；`items` 3–10 个 `{name, x, y, size}`；`chart_name`；`labels[]` 4 个；`x_label`；两根轴是固定的：`x` 只能 0–8（年数），`y` 只能 0–60（百分数）；`x_label` 是横轴刻度的写法，`{}` 会换成数（样稿是 `{} 年`）；`labels[]` 依次是横轴名、纵轴名、左上角和右下角的两句话 |
| 54 | `personas` | 人物画像：要什么、怕什么 | `title`；`labels[]` 2 个；`items` 2–3 个 `{name, meta, quote, wants[] 1–3 个, pains[] 1–3 个}` |
| 55 | `radar` | 雷达图：今年和去年 | `title`；`note`；`axes[]` 5–8 个；`current[]`；`previous[]`；`series[]` 2 个；`chart_name`；`notes` 1–2 个 `{value, text}`；每项 0–10 分；四周的名字太长会自动折成两行 |
| 56 | `rope-team` | 几股线拧成一根绳：团队各组 | `title`；`items` 3–6 个 `{name, text}` |
| 57 | `branches` | 一根粗绳分成几股、再分成细绳，谁带谁 | `title`；`lead {name, text}`；`teams` 2–5 个 `{name, lead, count, members[{name, count}] 1–3 个}` |
| 58 | `layers` | 分层架构，各层同一种浅色（有先后、没有轻重），红线穿过每层的一块 | `title`；`text`；`items` 3–5 个 `{name, parts[] 2–6 个}`；`path[]`；`side {value, text}` |
| 59 | `photo-wall` | 团队照片墙 | `title`；`note`；`people` 6–12 个 `{name, role}` |
| 60 | `statement` | 一句话 | `title`；`text` |
| 61 | `section-dark` | 章节过渡：深底 | `number`；`title`；`text` |
| 62 | `self-review` | 自我评价：一段话＋几个词 | `title`；`text`；`items` 2–4 个 `{name, text}` |
| 63 | `folded-corner` | 一整块深布写做到的，右上角翻过来的浅色背面写还差的 | `title`；`labels[]` 2 个；`strengths` 2–4 个 `{name, text}`；`gaps` 1–2 个 `{name, text}`；`strengths` 在正面，`gaps` 在折角上 |
| 64 | `tangle-fix` | 乱线到顺线：问题 → 办法 | `title`；`items` 2–4 个 `{problem, fix}` |
| 65 | `fishbone` | 鱼骨图：原因分析 | `title`；`head {value, text}`；`items` 3–6 个 `{name, text}` |
| 66 | `dumbbell` | 哑铃图：去年 → 今年 | `title`；`labels[]` 4 个；`items` 3–7 个 `{name, before, after}`；`chart_name`；`legend[]` 2 个；`before`、`after` 是百分数，可以带小数；横轴的范围跟着数自动定，今年比去年低的那几项两个数自动换边 |
| 67 | `screen-zoom` | 截图放大伸出页面，左边几条要点和图上带号的红珠针一一对应 | `title`；`image`；`items` 2–4 个 `{name, text, x, y}`；`x`、`y` 是要点在截图上的位置（从左、从上量起的百分比），不写就不放珠针 |
| 68 | `risks` | 绳子磨损处：风险＋应对 | `title`；`items` 2–4 个 `{name, cause, action}` |
| 69 | `risk-matrix` | 风险矩阵：可能性 × 影响 | `title`；`note`；`axes[]` 2 个；`rows[]` 3 个；`columns[]` 3 个；`items` 4–8 个 `{name, likelihood, impact, action}`；`action_label` |
| 70 | `versus` | 和同行比的表格，自己那一列是一幅垂下来的深蓝布，每行最好的打红勾 | `title`；`note`；`players[]` 2–4 个；`items` 3–7 个 `{name, values[], best}` |
| 71 | `swot` | SWOT 四格 | `title`；`items` 4 个 `{name, points[] 2–3 个}` |
| 72 | `venn` | 三圈韦恩图：圈里写名字，说明排在右上角 | `title`；`center`；`items` 3 个 `{name, text}`；`text` |
| 73 | `vertical-quote` | 竖排金句 | `first`；`second`；`who` |
| 74 | `section-cones` | 章节过渡：一排丝筒 | `number`；`title`；`text` |
| 75 | `two-columns` | 两栏对照（中间一条拉链） | `title`；`columns` 2 个 `{name, heading, paragraphs[] 1–3 个}` |
| 76 | `goal` | 明年目标：大数字＋拆分 | `title`；`value`；`items` 1–4 个 `{value, text}`；`value` 写成“数 单位”（`60 家`）；说明长了自动挪到数字下面 |
| 77 | `motto` | 几个字的方针 | `title`；`items` 3–5 个 `{word, name, text}` |
| 78 | `ring-layers` | 从中间的红圆一圈圈往外推，最外一圈冲出画面 | `title`；`core {value, text}`；`items` 3 个 `{name, text}` |
| 79 | `quarter-stack` | 目标拆到季度（堆积柱） | `title`；`categories[]` 2–4 个；`series[]` 3 个；`values`（每行一组数）；`total`；`chart_name` |
| 80 | `three-steps` | 台阶：分几步走 | `title`；`items` 3–5 个 `{when, name, text}` |
| 81 | `plan` | 计划：红线系在完成的月份 | `title`；`note`；`items` 2–6 个 `{name, goal, month}` |
| 82 | `options` | 方案对比卡，推荐的那张深色 | `title`；`note`；`items` 2–4 个 `{name, label, value, unit, points[] 3–5 个}`；`key`；`key_label` |
| 83 | `duty-matrix` | 横着是人、竖着是事，红扣子主要负责、蓝扣子配合 | `title`；`labels {lead, support}`；`people` 3–7 个 `{name, photo}`；`items` 3–6 个 `{name, text, lead, support[]}`；`photo` 可不写 |
| 84 | `gantt` | 甘特图 | `title`；`note`；`months[]` 12 个；`items` 4–10 个 `{name, start, length}`；`key`；`unit`；`quarters[]` 4 个；`start` 是第几个月开始（1–12），`length` 是做几个月；`key` 写最要紧那一项的名字（红色）；`unit` 是条上月数后面的字，写 `个月`；`quarters[]` 是表头的四个季度名 |
| 85 | `status-table` | 项目进度表：进度条＋状态 | `title`；`note`；`header[]` 5 个；`items` 3–8 个 `{name, owner, due, progress, state}`；`states {done, on, late}` |
| 86 | `route` | 一根红绳在深蓝布上绕过去，沿路几站 | `title`；`items` 3–6 个 `{month, name, text}`；`note`（可不写） |
| 87 | `board` | 几块布几个阶段，一件事一块布签，做完的打红勾 | `title`；`note`；`columns` 2–4 个 `{name, items[{name, text}] 0–5 个, done}` |
| 88 | `grid` | 多条做法网格；正好 8 条时是一整块织出来的深蓝布分成八格 | `title`；`items` 4–9 个 `{name, text}` |
| 89 | `hoop-number` | 一个顶天立地的大数字，末尾两个 0 是两只绣绷，另外两件事绣在绷子里 | `title`；`main {name, value, text}`；`items` 2 个 `{name, value, text}`；末尾正好两个 0 的三四位数（`2,600 万`、`300 万`）才会把 0 换成绣绷，别的数单独写 |
| 90 | `ribbon` | 整页大图＋一句话 | `title` |
| 91 | `qa` | 常见问题，右边一块织片，或你自己画的一件东西 | `title`；`items` 2–4 个 `{question, answer}`；`art`（可不写） |
| 92 | `questions` | 欢迎提问，右边一个红绳问号（深底），或你自己画的一件东西 | `title`；`text`；`art`（可不写，图上不能有影子） |
| 93 | `glossary` | 附录：名词和口径 | `title`；`items` 8–16 个 `{name, text}` |
| 94 | `closing` | 结束页 | `title`；`text`；`byline`；`size`（可不写，自动算） |
| 95 | `cover-dark` | 备选封面：深底 | `kicker`；`title`；`subtitle`；`byline` |
| 96 | `cover-split` | 备选封面：左右分屏＋照片 | `kicker`；`title`；`subtitle`；`byline` |
| 97 | `contents-cards` | 备选目录：竖卡片 | `title`；`items` 3–5 个 `{name, text}` |
| 98 | `contents-list` | 备选目录：列表＋竖幅照片 | `title`；`page_label`；`items` 3–8 个 `{name, text}`；`page_label` 是页码的写法，`{}` 会换成页码，照抄样稿即可 |
| 99 | `agenda` | 会议议程＋日期卡 | `title`；`place`；`header[]` 3 个；`items` 4–8 个 `{time, topic, who, kind}`；`date {month, day, weekday, hours}` |
| 100 | `contact` | 联系方式＋二维码 | `title`；`text`；`codes` 1–2 个 `{image, label}`；`line` |

样稿里没用到、一样能用的版式（内容在 `source/spare-pages.json`，中文在 `locales/zh-CN/source/spare-pages.json`；截图是 `previews/layout-<layout>.webp`）：

| 版式 | 画面 | 字段和数量 | 什么时候用 |
|---|---|---|---|
| `quarter-columns` | 去年、今年按季度并排的柱子 | `title`；`note`；`categories[]` 2–8 个；`series[]` 2 个；`previous[]`；`current[]`；`chart_name` | 只比去年和今年几个季度 |
| `kpi-bars` | 指标完成率横条，过了 100% 的标出 | `title`；`note`；`items` 3–7 个 `{name, value}`；`chart_name`；`labels[]` 1 个；`value` 是百分数，可以带小数 | 指标多到 7 项，或有的完成率不到 10% |
| `ring-wins` | 一个大圆环＋几条成果 | `title`；`value`；`text`；`items` 2–4 个 `{value, text}` | 一个最要紧的百分比，旁边带几条成果 |
| `org` | 组织架构：负责人＋几个组 | `title`；`head {name, text}`；`groups` 2–5 个 `{name, count, unit, members[] 1–4 个}` | 要写出每个组有哪些人，或分到 4 个小组 |
| `projects` | 吊牌：项目、负责人、月份 | `title`；`labels[]` 2 个；`unit`；`items` 2–5 个 `{name, owner, when}` | 只有项目、负责人、月份三样 |
| `knots` | 时间线上打结：项目节点 | `title`；`items` 3–7 个 `{month, name, text}` | 节点多到 7 个 |
| `todo` | 行动清单：可打勾 | `title`；`note`；`header[]` 5 个；`items` 3–7 个 `{name, cause, owner, when, done}` | 每件事要写清原因、负责人、时间 |
| `duties` | 横杆上挂着拧好的丝，一束一件事 | `title`；`items` 3–6 个 `{name, text}` | 事情有 6 件，或没有合适的绣章 |
| `dashboard` | 几张数字卡，每张下面一条小走势 | `title`；`note`；`cards` 3–6 个 `{name, value, change, trend[], up}`；`months[]` 3–12 个 | 卡片是 3 张或 5 张 |
| `products` | 一排照片，一张一条产品线，重点那条标红 | `title`；`text`；`items` 3–4 个 `{name, value}`；`key` | 3–4 条产品线一样重要，照片并排 |
| `points` | 要点清单 | `title`；`items` 3–8 个 `{name, text}` | 要点有 7–8 条 |
| `long-list` | 长清单：事情＋时间，两栏 | `title`；`note`；`items` 10–20 个 `{name, when}` | 事情多到 10 件以上，又没法按时段分组 |
| `swatches` | 布样卡：几种新品 | `title`；`items` 3–6 个 `{name, kind, value, swatch}` | 要放 6 种 |
| `photos` | 左边几行事实，右边三张照片拼满半页 | `title`；`items` 2–5 个 `{name, text}` | 事实有 5 条，或照片要方方正正铺满半页 |
| `flow` | 流程：几步＋每步用时 | `title`；`items` 3–6 个 `{name, time}` | 步骤名较长 |
| `strengths-gaps` | 成长与不足两组 | `title`；`labels[]` 2 个；`strengths` 1–4 个 `{name, text}`；`gaps` 1–4 个 `{name, text}` | 两组条数差不多，或不足有 3 条以上 |
| `screenshot` | 系统截图＋几条说明 | `title`；`items` 2–4 个 `{name, text}`；`image` | 截图要整张露出来，不能裁 |
| `pyramid` | 目标金字塔 | `title`；`items` 3–5 个 `{value, text}` | 分 4–5 层，或要写成由上到下 |
| `needs` | 需要的支持：几个数 | `title`；`items` 2–4 个 `{value, name, text}` | 事情有 3–4 件，都一样重要，没有一个大数 |
| `multi-line` | 几条折线，重点那条红 | `title`；`note`；`categories[]` 4–8 个；`groups[]` 1–3 个；`series` 2–5 个 `{name, values[]}`；`key`；`chart_name` | 几条线互相穿插得多（没有谁一直在上面），或数里有负数 |

## 右边的图：自带的，或你自己画的

`prose`、`big-number`、`qa`、`questions` 这四种版式右边有一幅图。**不写就用自带的**：一摞线装书、一把色卡扇、一块织片、一个红绳问号，都是这套主题的线和布，配什么内容都不突兀。没有素材库，成品里也没有“替换素材”按钮；换图写 `art` 重新打包。

**不放自己的图也是完整的**：120 种版式都有自己的画面和动画。不会画图、用户没给图，照样好看，不要留空框，也别写“此处放图”。

`prose` 和 `qa` 的字越少，图越大：引语两行、正文两段、每段两行以内，或者三问三答、每个答案一行，画面最稳；字多了图会自动收小、字栏放宽，再放不下就停下来提示要删多少。

### 自己画图

你有画图工具，而这一页说的是一件具体的东西（一辆货车、一栋房子、一副耳机），就自己画一件换上去。一份稿子画一两件就够。**提示词照抄，只换方括号里的字**，英文工具用英文那份：

```text
中文：一件用布缝成的软雕塑，形状是[小货车]，用鲜亮的宝蓝色织布缝成，填充得结实饱满。造型极度简化，只保留大轮廓和最有特征的部分，形体厚实干净，沿着接缝走一圈整齐的白色明线，看得见布纹。只有[后车门]是明亮的橙红色布，其余全部是宝蓝色和白色。从左前方略高处看，写实的产品抠图，光线明亮均匀。整件东西连成一体，完整居中，四周留白，纯白 #FFFFFF 平底，没有地面，没有影子，没有渐变，没有文字，没有标志，没有人。

English: A soft fabric sculpture in the shape of [a delivery van], sewn from vivid royal blue woven cloth, firmly stuffed, extremely simplified form that keeps only the big silhouette and its most recognisable features, thick clean shapes, neat white running stitches along the seams, visible weave. Only [the cargo door] is bright orange-red vermilion cloth, everything else is clear royal blue and white. Seen from the front left slightly above, photorealistic product cut-out, bright even light, one connected object, fully visible and centered with an empty margin, isolated on a flat pure white #FFFFFF background, no ground, no shadow, no gradient, no text, no logo, no people
```

用这份提示词画的几件东西、放进页面的样子见 `assets/styles/indigo-fabric/previews/own-picture.webp`，画出来的质感要像这张。

**放进去**：图存到工作副本的 `source/media/`，在 `pages.json` 里写文件名，再照常打包：

```json
{"layout": "prose", "title": "…", "lead": "…", "paragraphs": ["…"], "art": "van.png"}
```

- 画**纯白底**，或者透明底的 PNG；底色和空边由程序去掉，不用自己抠。底色不是纯色，或者主角顶到了画面边上，会停下来告诉你怎么改。
- `prose`、`big-number`、`qa` 是浅色页，图上画出了一点影子也没关系，程序会把它变成淡淡的深蓝软影；影子拖到图的边上，就在边上慢慢淡掉。影子里有反光、很黑，或者主角本身是灰的、黑的，可能留下一点碎边：看截图，不干净就按提示词重画一张没有影子的。`questions` 是深蓝页，影子去不掉，会留一圈白边（打包时有一条 `note:`）：用没有影子的图，或者透明底的图；做不到就用自带的问号。
- 一张图只画一件，能一眼认出来的东西；不要场景，不要一堆零散的小东西。抽象的词先换成东西：配送写“小货车”，客服写“耳机”，开店写“小房子”。
- **红的只有一处**，写清楚是哪个零件（车门、耳罩、大门）。
- 不要让它写字：画图工具写的字常常是乱的，字放在页面里。
- **放完一定看截图**：和旁边页的线、布摆在一起像不像一套；有没有冒出来的标志、乱字；不像就换个随机数重画，两三次里通常有一张能用，还不行就用自带的。

## 换成自己的图片

两种办法，都在用户的工作副本里做：

1. **直接写文件名**：把图片（PNG 或 JPG）复制到 `source/media/`，字段里写文件名，例如 `"image": "my-screen.png"`。能这样写的：

| 版式 | 字段 | 说明 |
|---|---|---|
| `screenshot` | `image` | 按 16:10 显示，整张露出来 |
| `screen-zoom` | `image` | 左上角对齐、放大伸出页面，右边和下边会裁掉一点。`x`、`y` 是要点在这张图上的位置（从左、从上量起的百分比，例如正中间是 50、50）；落在裁掉的地方会停下，告诉你能写的范围；不写就只在左边标号 |
| `accordion` | `main.picture`、`items[].picture` | 第一张竖一点或方的，其余会裁成窄竖条，主体放中间。自己的照片上会自动垫一层浅底或深蓝，字才看得清 |
| `photo-panes` | `pictures[]` 三张 | 左上、左下方图，右边竖图；在 WPS 里右键“更改图片”也行，圆角、大小、位置不变，照片自动居中裁切 |
| `checker-swatches` | `items[].swatch` | 写 1–4 是样图里的布，写文件名就是自己的照片（竖一点的方图） |
| `contact` | `codes[].image` | 二维码，正方形 |
| `duty-matrix` | `people[].photo` | 圆形头像，见下表 |
| `profile` | `photo` | 工牌上的头像：横一点的人像最合适（宽高约 1.5 : 1），竖图会裁掉下半截，头顶留一点空。写 1–8 是自带的示例头像（`b1-team1.jpg` … `b1-team8.jpg`）；不写或写 `false` 就不放，工牌上露出一块深蓝织布 |

2. **其他照片**：用同名文件覆盖 `source/media/` 里的样图，再打包：

| 版式 | 文件 | 说明 |
|---|---|---|
| `photo-wall` | `b1-team1.jpg` … `b1-team8.jpg` | 人像，宽高约 1.38 : 1；头一样大、眼睛在同一高度、头顶不切 |
| `duty-matrix` | `b1-team1.jpg` … `b1-team8.jpg`，或在 `people[].photo` 写自己的文件名 | 圆形头像。`photo` 写 1–8 是样图，写 `"wang.jpg"` 就用 `source/media/` 里的那张；不写就按顺序用样图 |
| `personas` | `c1-persona1.jpg` … `c1-persona3.jpg` | 圆形头像，方图；脸一样大、眼睛在同一高度、头顶不切 |
| `logo-wall` | `b1-logo1.png` … `b1-logo12.png`（英文 `b1-logoN-en.png`） | 透明底标志，程序按面积统一大小 |
| `products` | `b2-prod1.jpg` … `b2-prod4.jpg` | 竖图 |
| `photos` | `ph1.jpg` … `ph3.jpg` | |
| `full-photo` | `c1-loom.jpg` | 满版横图（16 : 9）；左下角压着字，那一块要暗一点、别太花 |
| `cover-split` | `c1-drying.jpg` | 封面右半边，竖图 |
| `feature` | `b2-drying.jpg` | |
| `contents-list` | `b1-menuph.jpg` | 竖幅 |
| `bento` | `c1-swatch.jpg` | 写了 `"style": "photo"` 的那一格。落在宽格里是横长条（宽高约 3.4 : 1），落在窄格里只露出中间一段，所以主体放中间 |

照片会原样显示：想和画面统一，先自己调成偏蓝的色调。样稿里的头像是示例，换成自己的内容时记得换掉或去掉，别把示例头像配上真人的名字。导出的 PPTX 里，每张图也都能右键“更改图片”。

## 动画

- 每种版式配好了自己的进场动画，打包时自动带上；播放时翻到哪页播哪页，放一遍就停成静止的一页，不循环。翻页时旧页很快淡掉，新页同时开始动。
- 工具栏里的“动效”可以整份关掉；看的人在系统里开了“减少动态效果”，也会直接显示静止的一页。
- 下载 PDF、编辑文字、目录里的缩略图，用的都是播完以后的画面。
- 动画用浏览器的 WebGL 2 画；浏览器没有它时，页面只做简单的淡入，内容不会少。
- **动画一起带进 PPTX**，换成 PPT 自带的擦除、淡入、移动、转圈：放映时翻到哪页就自动播，不用点，放一遍就停，五秒以内；翻页是很快的淡入。原生图表是整张一起展开，改了数动画照样对。编辑时看到的是完整的一页，在“动画”面板里能改能删。线绕着走、布慢慢染上色这类细动作，在 PPTX 里是近似的。
- **改了内容要看一遍动**：翻到那一页，看它从头播到停，最后一格和截图一样。截图命令拍的是播完的画面，看不到动画；能控制浏览器的 Agent 打开 `index.html`，执行 `deck.go(页号 - 1)` 就从头播，隔半秒截一张、截到第 5 秒。没条件看就在交付时说明没看过动画。

## 下载 PPTX

- 点播放器上的“下载 PPTX”。所有页都是可编辑的：文字是文本框，图表和表格是原生的，丝线、布、照片是图片。
- `sankey` 的丝线是打包时按你的数画出来的一张图，名字和数字是文字：在 PPTX 里只改数字，线不会跟着变，要回到 `pages.json` 改数、重新打包、重新下载。`history` 的绳子是固定底图，和年份个数无关。
- 原生图表的版式：`dashboard`、`revenue-chart`、`quarter-columns`、`bar-line`、`spool-columns`、`cumulative-line`、`stacked-band`、`share-shift`、`donut`、`multi-area`、`multi-line`、`rank-bars`、`stat-quilt`、`stair-numbers`、`bridge`、`budget`、`kpi-bars`、`rate-rings`、`dot-matrix`、`ring-wins`、`likert`、`pins`、`bubbles`、`radar`、`dumbbell`、`quarter-stack`、`gantt`、`status-table`、`gauges`、`rank-lines`。原生表格：`product-table`、`woven-table`、`status-table`、`agenda`、`heatmap`、`duty-matrix`。
- **改大数字时，图会自己留出高度**：大部分图表的刻度是自动的，数改大了整张图一起重新排，不会顶出去。例外：`pins`、`dumbbell`、`bubbles`、`radar` 的刻度两头是按打包时的数定的，`gauges`、`kpi-bars`、`budget` 的条最长画到 140% 左右，`dashboard`、`stat-quilt` 里小走势线的高低也是定好的。这几种在 PPTX 里改小改都行，差得很多时要么在图表的坐标轴设置里改最大最小值，要么回到 `pages.json` 改数、重新打包。
- **颜色不会自己换**：`budget` 超支的红条、`quarter-columns` 最高的红字，是打包时按数挑的；在 PPTX 里改了数，红的还是原来那一条，要自己换颜色。`rate-rings` 圈旁边的名字和百分比、`dot-matrix` 右边的家数是文本框，改了图表的数要自己跟着改。
- 图表上的数字标签都设成了不折行：在 PPTX 里把数字改大（例如 15 改成 12,800）不会断成两行。`stair-numbers` 写在块上面的数字用的是图表自带的“数据标签外”位置，改了数它会跟着块走。
- `radar` 四周的名字、`budget` 每一行的名称是图表外面的文本框（WPS 里图表自己排的名字位置对不准）：在 PPTX 里改名称，改的是这些文本框，不用进“编辑数据”。
- `multi-area` 是原生面积图，一层一个系列、各贴一块布，改数字布的轮廓跟着变。`rank-bars` 右下角那个“合计占百分之几”的大数是普通文字，在 PPTX 里改了条的数，要自己把它也改掉。
- `heatmap` 在 PPTX 里改了数字，那一格的深浅和右边的合计不会自动变：深浅用“底纹”自己调，或者回到 `pages.json` 改数、重新打包。`branches` 的绳子、`route` 的红绳、`duty-matrix` 的扣子、`board` 的布签都是图片，可以挪、可以复制，字是文本框。
- 12 种排版页里，照片、绣章、绣绷、折角、扣子、珠针都是单独的图片，可以挪、可以换；布片、垂布、斜格、大圆是底图。`accordion`、`checker-swatches` 的中文竖排字在 PPTX 里一列一个窄文本框（内嵌字体没有竖排信息，用竖排文本框字会横躺），改字时一行一个字。
- **在 PPTX 里少画一根柱子**：右键图表“编辑数据”，在表格里把那一行整行删掉（只清空格子会留下一个空位）。`revenue-chart`、`rank-bars`、`stair-numbers`、`spool-columns`、`quarter-stack`、`share-shift`、`donut`、`budget`、`likert`、`bar-line` 删掉一行后，剩下的会自己排开、标签跟着走。`gauges`、`radar`、`dumbbell`、`status-table`、`rate-rings`、`rank-lines`、`bridge` 里有按位置摆好的图片、文字或公式，少一项要回到 `pages.json` 改了重新打包；`cumulative-line`、`multi-area` 删掉最后一个月，末尾的大字标签会一起消失。
- **图表里的数是活的，图表外面的字不是**：标题里的结论、左上角的大数字、`donut` 圆心和旁边的数、`summary`、`goal`、`big-number` 这些页上的数都是普通文字。在 PPTX 里改了图表的数，这些字要自己跟着改；交付时提醒用户一句。
- **PPTX 只能在浏览器里下载**：用浏览器打开 `index.html`，调出工具栏（见 player.md），点“下载 PPTX”。没有命令行的导出办法。能控制浏览器（后台的也行）的 Agent 可以自己点：按钮是 `#download-pptx`，等文件下载完，一般几秒钟。不能开浏览器点按钮的 Agent，交付时把这几步告诉用户，并请用户下载后在 WPS 或 PowerPoint 里打开看一遍；自己没看过，就不要说检查过了。
- 字体（Indigo Song Title 2、Indigo Song Text 2、Indigo Bodoni 2、Indigo Bodoni Text 2）内嵌在 PPTX 里，没装字体的电脑也能正常显示。
- 在 WPS 里改完存盘，会问要不要把字体嵌入文件：选“嵌入”，不然发到别的电脑上字体会变。
- 中英文样稿共 200 页都在 Mac 版 WPS 里放映核对过：动画、断行、图表、配图都对，停下来的画面和网页一致；30 种图表每种都真改过数，图都跟着变，改完存盘、重新打开也还在（抽查了三种）。PowerPoint 和 Windows 版 WPS 没有核对，交付前打开看一遍。

## 视觉

- **颜色**：底 `#F7F9FC`，字 `#0A2148`，次要字 `#48607F`，红线 `#F0391D`；丝线从浅到深 `#CFE3F2`、`#82B5E0`、`#1F5FA8`、`#0A2D64`。深色页是靛蓝底配白字。不加别的颜色。
- **字体**：中文 Noto Serif SC（宋体，改名为 Indigo Song Title 2 / Indigo Song Text 2），西文和数字 Bodoni Moda（改名为 Indigo Bodoni 2 / Indigo Bodoni Text 2），都是 SIL OFL 1.1，见 `licenses/`。加号、减号、乘号、等号加粗过，数字 1 加了斜钩，小字里也认得清。再改字形就换一个号（2 → 3）：WPS 按名字记住打开过的字体，不换名会显示旧的。
- **版心**：左右从 x=120 到 x=1800，标题在上方 84px。图和主视觉左边对齐标题、右边对齐右上角小字。
- **物件**：丝线、布、线轴、绳结都是渲染好的图片，换数量时自动挑对应的那一张；不要自己画渐变去仿。
- 页面上不放主题名、不放页码角标。
- **深浅要有含义**：颜色由浅到深只用在真有程度差别的地方（越深数越大）；并列的几项用同一种颜色，例如 `rank-bars` 的几根条、`grid` 的八格都是同一种深蓝。
- **一页一种形状**：`badge-columns` 整页都是斜切的（布片、绣章同一个斜度），别往里加圆形的图标。

## 鼠标

一根约 34px 的钢针，针眼里穿着红线，针尖是热点。鼠标走到哪红线拖到哪，停下来线就躺在走过的地方；点一下针尖扎一下，留一个很快消失的小红叉。移到按钮上、编辑文字、看总览、关掉动效和触屏时恢复系统指针。程序在 `source/parts/cursor.js`。

## 维护

动画：动作都在 `source/parts/motion.js`，一个名字一个动作（`window.indigoMotion`）；哪种版式播哪个、要哪些图记在 `source/layouts/indigo_motion.json`，打包时由 `indigo_motion.py` 写到每一页上，图在 `source/motion/`（用到哪页才带哪张）。多数动作直接量页面上的位置，个数变了不用改；量不到的（底图里画好的绳子、布）按个数记在 `by_count`。加了版式没有配动作，就只做淡入。改完要看三样：播到一半的画面、停下来那一格和静止页差不差、项数最少和最多时对不对。

版式程序在 `source/layouts/indigo_*.py`（只用 Python 标准库），`source/layouts.py` 是入口。字段和数量规则在 `indigo_rules.py`（`COUNT`、`SAME`、`RANGE`、`ENUM`、`REF`），字段写法在 `indigo_schema.py` 和 `indigo_custom.py`。字长了怎么缩、什么时候停在 `indigo_fit.py`；每个版式标题能占几行记在 `indigo_fitplan.json`，加了版式（样稿或 `spare-pages.json`）或改了样稿标题后，在主题文件夹里运行 `python3 source/layouts/indigo_fit.py` 重新量。末行只剩一个词时怎么收窄在 `indigo_widow.py`（每页排好、`indigo_fit` 量过以后最后做；只动普通文字，大数字、带底色的签、竖排字、写了 `<br>` 的不动；导出 PPTX 时文本框会放宽一点，`indigo_widow.py` 里的 `pptx()` 照着 `parts/pptx-export.js` 的放宽算，改了其中一个要一起改；放宽后行数会变少的那几段，`text()` 会反过来收窄，让 WPS 和网页在同一处折行）。改了版式之后，用样稿 `pages.json` 打包一遍，再每个版式按最少、最多的数量各打一页，并把字写长一半、写短一半各打一页看一遍。
