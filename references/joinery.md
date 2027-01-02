# Joinery · 红蓝木作（`joinery`）

第四套（以前叫 Assembly“构合”）。暖纸底、雾蓝、朱红漆、浅色原木，宋体大标题。每一页都是一件真的木头小物，按你写的内容和数搭出来：走势是一根被木板顶弯的红木条，占比是一张拼起来的圆桌，一周的安排是插在木架上的五张卡片，风险是一座被抽掉几块的叠叠木塔。适合方案、复盘、方法、流程、产品、经营数据、年终总结这类要讲清楚“怎么搭起来的”内容。要很热闹、很亲切的（活动邀请、社区故事）换 Warm。

**只做这套主题时，读这一份就够**，SKILL.md 第 1 步里列的 `authoring.md`、`typography.md`、`content-layout.md`、`chart-composition.md` 都不用看：折行、字号、图表程序会排。打包报了看不懂的错，再去翻 `authoring.md` 的“打包和常见报错”。

样稿讲的是一间虚构的木工坊和它的一把椅子，中英文各 100 页，100 种版式，一页一种。先看总览图挑版式：`assets/styles/joinery/previews/overview-zh-1.webp` 到 `-4.webp`（中文，每张 25 页，标着页码和版式名；英文是 `overview-en-…`），想看大图再看 `slide-NN.webp`（大图拍的是英文样稿，中文同一页版式一样）。

## 写法：只改 `source/pages.json`

每页写“用哪种版式 + 内容是什么”，字号、折行、间距、图表、动效都由程序按内容排好。不要改生成出来的 `source/slides.html`。

```json
[
  {"layout": "cover", "title": "把等待，\n从两小时\n减到一小时", "sub": "门诊流程改进小结"},
  {"layout": "beams", "title": "每一步都短了", "before": "改之前", "after": "现在", "unit": "分钟", "total": "平均用时", "items": [
    {"name": "挂号", "before": 18, "after": 6}, {"name": "候诊", "before": 74, "after": 41}
  ]},
  {"layout": "card-rack", "title": "下周五天，\n先试一个诊室", "items": [
    {"day": "周一", "name": "讲一遍新流程"}, {"day": "周二", "name": "试一个上午"}, {"day": "周三", "name": "改一版指路牌"}
  ], "hot": "周二"}
]
```

下面的命令都在**工作副本**里运行（先用 `create_deck.py` 建好副本，再 `cd` 进去）。

1. 工作副本里的 `pages.json` 一开始是 100 页样稿。**不要把 100 页交出去**：用户说几页就做几页，没说就按内容做 8–15 页，写成一份新的列表。
2. 先到下面“按用途找”里挑版式，再打印这几种版式的字段、字数上限和例子（只看挑中的，不用读全部）：

   ```sh
   python3 source/layouts/joinery_make.py --show cover beams card-rack
   ```

3. 写完先查一遍，不用打包，一两秒就有结果；没问题了再打包、截图：

   ```sh
   python3 source/layouts/joinery_make.py
   python3 <Skill 文件夹>/scripts/build_deck.py --project .
   python3 <Skill 文件夹>/scripts/capture_previews.py --deck index.html --out shots
   ```

   有问题会一次列出所有页的：第几页、哪种版式、哪个字段、大约能写几个字。照着改，不要绕过。第几项从 1 数起，`items[2]` 是第二项。没问题时会打印每一页程序算出来的数（合计、降了百分之几、哪一项最大），拿它核对标题里的说法。

### 它会自动做的事

- **数量变了自动重排**：表里写 `items` 3–6 的，写几项就排几项，木头、间距、字号一起变。同一种版式一份稿子里可以用好几次。
- **图按数字搭**：长短、高低、宽窄、线轴上绕了多少线都是真实比例。合计、降幅、平均数、剩下百分之几、日历上的星期由程序算，**不用你写**；合计不对、流量对不上、日子不存在会停下来。
- **红色自动给最要紧的那一项**（差得最多、占得最多、推荐的那个）。想强调别的，在有 `hot` 字段的版式里写它的名称。其他颜色不用管。
- **大数自动加逗号**：1200 在图上写成 1,200，标题和说明里也照这样写。只有 `counter` 的滚筒一格一个数，不写逗号。
- **图上的数一般不带单位**：元、£、本写进 `sub`；有 `unit` 字段的写在那里；字段写着“数字带单位”的直接写 `£11`。
- **字长了先缩小、再折行**：同一组的名称始终一样大，末行不会只剩一两个字。标题想自己断行就写 `\n`，**大多数版式标题写两行最好看**；有些版式画面占得大，标题只放得下一行，写了 `\n` 也会并成一行，这是对的，不是写错了。别的文字把“4 位师傅”这类数和字拆到两行时，也在那里写 `\n`。
- **说明里能用算好的数**：`sub`、`callout` 里写 `{total}`、`{diff}` 这类花括号，程序会填。每种版式能用哪些，`--show` 里有。

### 写内容时要守的

- **只写用户给的**：数字照抄；自己算出来的可以写，交稿时告诉用户哪些是算的。还没做到的事写成“想改成”“计划”，别写得像已经做完。
- **每个字段都重写**，不要留下样稿里的词（椅子、木料、榫头、工坊）。标着“可不写”的字段没有内容就不写，不要编。
- **标题写成一句结论**，一行 6–14 个字，或两行、每行 4–8 个字。标题里提到的数要和图上一致。
- **单独看就要懂**：每句话不靠背景也能看明白；比喻留给画面，文字说人话。画面是漏斗，文字不用再提漏斗。
- **字少才好看**：字数上限是放得下的极限，不是目标，写到一半左右画面最舒服。名称 2–6 个字最好。
- **字号由程序定**：标题 60–168px，名称 28–46px，说明和刻度 26–36px，比 SKILL.md 里的下限小一档，这是这套主题的样子，不用想办法改大。
- **英文稿**：名称 1–3 个词，标题两行、每行 2–5 个词。

## 按用途找

- **开头、目录、章节、过渡、收尾**：`cover`、`folding-ruler`、`chapter-number`、`tree-rings`、`statement`、`shavings`、`circled`、`packing-crate`、`closing`
- **数：一个关键数**：`counter`、`kitchen-scale`、`hourglass`、`weights`、`portrait`
- **数：大小、排名**：`pencils`、`xylophone`、`staircase`
- **数：前后对比**：`beams`、`racetrack`、`saw`、`signpost`、`shuttles`
- **数：走势和起伏**：`trend`、`yarn-board`、`layers`、`stacks`、`marble-run`、`smile`
- **数：占比**：`round-table`、`cabinet`、`seesaw`、`hundred`
- **数：分布和表格**：`bead-tray`、`hills`、`drawers`、`lattice-table`
- **数：进度、短板、一步步变少**：`pounding-bench`、`spools`、`target`、`barrel`、`spinning-top`、`funnel`
- **选择和取舍**：`tray`、`pegboard`、`score-slats`、`sliders`、`balance`、`two-crates`、`stalls`、`line-up`
- **步骤、流程、循环**：`steps-up`、`workbench`、`railway`、`gears`、`ring`、`climbing-wall`、`fork`
- **时间和排期**：`hooks`、`schedule`、`shelf-plan`、`calendar`、`card-rack`、`sundial`、`telescope`
- **拆开一件事、层次、关系**：`hangtags`、`fishbone`、`mind-tree`、`lamp-parts`、`bowls`、`rainbow`、`pyramid`、`float`、`overlap`、`bentwood`、`bead-maze`
- **常见的分析框架**：`swot`、`pressure`、`toy-house`、`expanding-rack`、`arrow`、`smile`、`target`、`pyramid`、`funnel`
- **从现在到目标、风险**：`bridge`、`block-tower`
- **人、原话、问答**：`rowboat`、`portrait`、`quote-marks`、`folding-screen`、`two-chairs`、`windows`、`question-mark`
- **规矩、清单、物料**：`fence`、`switches`、`tool-wall`、`blueprint`
- **讲清一个词、一段长文**：`two-words`、`letter`
- **照片、截图、作品**：`easel`、`photo-shelf`、`sliding-door`、`plinths`、`line-up`
- **地点、联系方式**：`island`、`stamp`

**数字用哪种**：要让人看准大小，用 `pencils`、`xylophone`、`beams`、`shuttles`、`staircase`、`trend`；想让人记住一个数，用 `counter`（就一个）或 `weights`（2–5 个）；“一百个里有几个”用 `hundred`；字和数混在一起的普通表格用 `lattice-table`，全是数、要看哪一列最高用 `drawers`。

**一份稿子怎么搭**：`cover` 开头；内容多就接一页 `folding-ruler` 目录，每章前面放 `chapter-number` 或 `tree-rings`（一份稿子里用同一种）；中间放一页 `statement`、`shavings` 或 `circled` 换口气；最后用 `closing`（和封面是同一把椅子：开头散着，最后装好了，这两页最好成对用）、`stamp`（要人扫码）、`question-mark`（要讨论）或 `packing-crate`（道谢）收尾。同一种版式别连着用，图表页和画面页隔开放，底色深的（红、蓝）和浅的也换着来。例如：

- **流程改进复盘（10 页）**：`cover` → `beams`（每一步前后用时）→ `fishbone`（原来为什么慢）→ `seesaw`（哪几个原因占大头）→ `saw`（总时长怎么降下来的）→ `statement` → `railway`（现在的流程）→ `pounding-bench`（还差多少）→ `schedule`（下季度安排）→ `closing`
- **产品季度汇报（12 页）**：`cover` → `weights`（四个关键数）→ `trend`（活跃用户）→ `funnel`（从看到到付费）→ `marble-run`（用户一路上的心情）→ `folding-screen`（用户原话）→ `statement` → `two-crates`（两种做法逐条比）→ `line-up`（三个版本）→ `shelf-plan`（几个组下季度做什么）→ `block-tower`（风险）→ `closing`
- **部门年终总结（15 页）**：`cover` → `folding-ruler`（目录）→ `counter`（一年里最要紧的那个数）→ `pencils`（每个月多少）→ `staircase`（总数怎么来的）→ `hooks`（一年里的大事）→ `rowboat`（团队）→ `quote-marks`（一句原话）→ `swot` → `circled` → `telescope`（明年和以后）→ `target`（明年目标）→ `calendar`（第一个月先做什么）→ `question-mark` → `closing`
- **新品发布或招商（10 页）**：`cover` → `circled`（一句话讲清楚）→ `float`（看得见的和背后的工夫）→ `lamp-parts` 或 `hangtags`（由什么组成）→ `photo-shelf`（几张产品照片）→ `toy-house`（生意怎么转）→ `stalls`（价格）→ `windows`（常见问题）→ `island`（在哪能看到）→ `stamp`（扫码）

**没有数字时**：用 `steps-up`、`workbench`、`hangtags`、`fishbone`、`tray`、`gears`、`ring`、`rainbow`、`fence`、`two-crates`、`windows`、`folding-screen`，都不用数。**不要为了用图表编数字。** 没有照片就不用 `easel`、`photo-shelf`、`sliding-door`；没有别人说过的话就不用 `quote-marks`、`folding-screen`，不要编原话。

**容易用错的**：
- `beams`、`racetrack`、`saw` 是“越小越好”的，收入、用户数这类越大越好的别用，改用 `trend`、`layers`、`signpost`、`pencils`。
- `round-table`、`cabinet`、`stacks` 写百分比时加起来要正好 100；`round-table`、`cabinet` 也可以直接写数量，程序换算。太小的份画不下：`round-table` 每份至少 6%，`cabinet` 至少 2.5%，有更小的就换 `cabinet`，或者并进“其他”。`hundred` 写的是“一百个里有几个”，一定要正好加到 100。
- `funnel`、`spinning-top` 每一步只能比上一步少；会变多的用 `pencils`。`spinning-top` 的红色总给掉得最多的那一步；`funnel` 的红色标的是走到最后一步的比例，标题讲的是别的一步就用 `hot` 写那一步的名称。
- `fork` 讲“碰到哪种情况，就怎么办”；只是并排列几件事，用 `windows`、`tray` 或 `hangtags`。
- `staircase` 是加出来的总数，减的写负数，合计由程序算。只比大小、不相加的用 `pencils`。
- `pencils` 是按先后排的（月份、季度），`xylophone` 会从大到小重新排。两种的红色都总给最大的那个：想讲最低的那个月，标题也要带上最高的，或者换 `trend`、`yarn-board`。
- `arrow` 的厚薄不按比例，要让人看出差几倍就用 `pencils`；一年比一年少的钱也用 `pencils`，`staircase` 的台阶总是往上走，和“越来越少”的标题打架。
- `pounding-bench` 目标是数量时（1200 位里做到 860 位），页面上写 `"count": "yes"`，`value`、`goal` 直接写数量，百分比由程序算。
- `seesaw` 里叫“其他”的那类总在右边，不算进大头。
- `schedule` 排一件接一件的事，`shelf-plan` 排几个组同时做的事：`start`、`end` 数的是格子，第一格从 0 到 1，做满第三格写 `"end": 3`。
- `schedule` 的 `unit` 写时长的说法：按月排写“个月”，按周排写“周”。
- `hills` 要每组的最小、四分之一、中位、四分之三、最大五个数，用户没给就别用它。
- `pegboard` 圆饼里只放得下一个字母或两个字，名字的意思写进 `sub`。
- `railway` 只有一处判断、又在最后面时，轨道左下会空着；给它写上 `back`（绕回到前面哪一步），圈就大了。
- `hangtags` 牌子上的小字自动折行，不用写 `\n`；要念很多字的内容别挂牌子，换 `steps-up`、`workbench` 或 `fork`。
- `island` 是示意图，不是真地图：各地方的 `x`、`y` 只求大致方位对，旗子之间隔开 15 以上。
- `blueprint` 只画得出主题那把木椅，讲的不是椅子就别用；要放自己的图纸用 `easel`。`lamp-parts` 画的是台灯，讲别的东西时当比喻用，名称写你的内容。
- `tool-wall` 画的是木工工具。讲别的清单（开会要带什么、上线前要备什么）用 `switches` 或 `lattice-table`。
- `toy-house` 的九间屋子位置是固定的，`at` 写哪一间就放哪一间，不用写满九间；中间那间（`value`）最好写上。
- `hourglass` 倒着数：`value` 是还剩几天，写了 `all`（一共几天）才会有珠子漏到下面。交稿那天和演示那天不是同一天时，按演示那天算。
- `circled` 要圈的字放在两个星号中间：`"title": "看一把椅子，\n要看*十年以后*"`。一句话里圈一处就够。

## 100 种版式

“样稿”是样稿里的第几页，也是预览图 `slide-NN.webp` 的编号。

| 版式 | 样稿 | 什么时候用 | 放几项 |
|---|---|---|---|
| `cover` | 1 | 封面：散开的木椅，左边大标题 | — |
| `steps-up` | 2 | 2–5 步往上走的台阶：阶段、成长、由浅入深 | `items` 2–5 |
| `beams` | 3 | 2–5 项前后对比，数越小越好（用时、成本、出错）：整根木梁是之前，红段是现在 | `items` 2–5 |
| `trend` | 4 | 3–8 个时间点的走势：红木条被木板顶弯，最后一个数最大 | `items` 3–8 |
| `round-table` | 5 | 2–5 份怎么分：时间、预算、人手的占比，桌面按比例拼成 | `items` 2–5 |
| `tray` | 6 | 把 3–10 件事放进四个格子：投入和收益、紧急和重要 | `cells` 4；`items` 3–10 |
| `schedule` | 7 | 3–7 件事的排期，木料从左下往右上搭：项目计划、里程碑 | `periods` 3–12；`items` 3–7 |
| `saw` | 8 | 一个总数怎么降下来的：一根木料锯掉 1–5 段，也可以接上几段 | `items` 2–6 |
| `barrel` | 9 | 4–8 项得分找短板：桶板高低就是得分，水只到最短的那块 | `items` 4–8 |
| `drawers` | 10 | 3–6 行 × 3–7 列的数字表：抽屉拉出多少就是多大，平均最高的一列是红色 | `columns` 3–7；`items` 3–6 |
| `bentwood` | 11 | 东西从哪来、到哪去：2–3 列木块之间用弯木条连着，宽窄就是数量 | `columns` 2–3；`flows` 2–16 |
| `hills` | 12 | 2–4 组数据的分布：山越窄越稳定，越靠左越小（用时、价格、误差） | `items` 2–4 |
| `pounding-bench` | 13 | 3–6 项进度离目标多远：木桩露在外面的就是没做完的，差得最多的挨木槌。百分比、实际数量都行 | `items` 3–6 |
| `seesaw` | 14 | 3–8 类原因或来源，少数几类占了大头：加起来最接近八成的几类压下跷跷板左边，“其他”总在右边 | `items` 3–8 |
| `stacks` | 15 | 占比怎么变：2–6 个时期，每个时期一摞圆木，2–4 类叠到 100% | `series` 2–4；`items` 2–6 |
| `pegboard` | 16 | 3–9 个方案比两个数：横轴投入、纵轴结果，圆饼大小是规模 | `items` 3–9 |
| `spinning-top` | 17 | 3–6 步的人数一路变少：转化、留存，掉得最多的一步是红色 | `items` 3–6 |
| `cabinet` | 18 | 3–8 份的占比，份数多、大小差得多时用：柜门越大占得越多 | `items` 3–8 |
| `signpost` | 19 | 4–8 项有涨有跌：涨的牌子朝右，跌的朝左，跌得最多的是红色 | `items` 4–8 |
| `bead-tray` | 20 | 3–8 个区间或类别各有多少个：木珠一颗颗装进格子，最集中的几格是红色。时间段、分数段、意见分类都行 | `items` 3–8 |
| `racetrack` | 21 | 3–7 项的前后对比，越小越好：方格是上次，小车是这次，开得最远的是红车 | `items` 3–7 |
| `railway` | 22 | 有判断、会返工的流程：3–6 站，1–2 块圆牌提问，答“否”就从下面绕回去；两处判断、或判断在中间时画面最满 | `items` 3–6 |
| `layers` | 23 | 总量怎么一层层加起来：4–8 个时期，2–4 类叠成木层，最右边是最新 | `periods` 4–8；`items` 2–4 |
| `bead-maze` | 24 | 3–6 样东西的名次变化：2–4 轮，升得最多的是红色铁丝 | `rounds` 2–4；`items` 3–6 |
| `score-slats` | 25 | 2–5 个方案按 3–6 条标准打分，加权算出总分，最高的一列自动变红 | `options` 2–5；`items` 3–6 |
| `hangtags` | 26 | 把一件事拆开：一个总名，2–4 个部分，每部分挂 1–3 块牌子（一共 3–8 块） | `items` 2–4 |
| `fishbone` | 27 | 一个结果背后的原因：3–6 根刺，每根 1–3 条线索，鱼头是结果；4 根或 6 根最匀称 | `items` 3–6 |
| `statement` | 28 | 满屏红底一句最要紧的话，右边木架一格格长高：过渡页、结论、金句 | — |
| `workbench` | 29 | 3–6 步怎么把一件事做出来：一根木料一路画线、敲合、量直角、上漆 | `items` 3–6 |
| `folding-ruler` | 30 | 目录：一把折成蛇形的木尺，一节写一章 | `items` 3–8 |
| `chapter-number` | 31 | 章节页：一个比人还高的红漆木数字 | — |
| `rowboat` | 32 | 介绍团队：3–8 个木头小人坐在同一条红船上 | `items` 3–8 |
| `quote-marks` | 33 | 一句原话：一对木头引号夹着那句话 | — |
| `counter` | 34 | 一个大数字：木头计数器，滚筒转到那个数 | — |
| `two-chairs` | 35 | 一问一答：红椅子和蓝椅子面对面，你一句我一句，2–4 句 | `items` 2–4 |
| `weights` | 36 | 2–5 个关键数字：一排木砝码从大到小 | `items` 2–5 |
| `easel` | 37 | 放一张大图、截图或图纸：木画架夹着它 | — |
| `photo-shelf` | 38 | 放 3–6 张图：木格展示架，一格一张 | `items` 3–6 |
| `sliding-door` | 39 | 两张图前后对比：木推拉门左边是以前，右边是现在 | `items` 2 |
| `hooks` | 40 | 3–8 个时间点发生了什么：一排木挂钩，每个挂一块牌子 | `items` 3–8 |
| `ring` | 41 | 3–6 步转一圈又回到开头：弯木接成一个圆 | `items` 3–6 |
| `gears` | 42 | 3–5 个环节一个带动一个：木齿轮从小到大咬在一起 | `items` 3–5 |
| `bowls` | 43 | 从里到外 3–5 层：从上往下看一套木碗，最里面是最要紧的 | `items` 3–5 |
| `overlap` | 44 | 2–3 样东西哪里一样、哪里不一样：圆木片叠在一起，叠住的地方是红色 | `items` 2–3 |
| `rainbow` | 45 | 由基础到顶层 3–6 层：拱形积木一层罩一层 | `items` 3–6 |
| `float` | 46 | 看得见的和看不见的：木球浮在水里，一小截露在外面，大半在水下 | `items` 2–5 |
| `sliders` | 47 | 在两头之间怎么取舍：3–6 条木滑槽，旋钮推到哪儿就偏哪儿 | `items` 3–6 |
| `two-crates` | 48 | 两种做法逐条对照：左右两只木箱，2–5 条，更好的那边刷成红色 | `items` 2–5 |
| `switches` | 49 | 检查清单：4–8 个木头开关，做完的拨上去露出红漆 | `items` 4–8 |
| `pencils` | 50 | 3–12 个时期或类别的柱状图：木铅笔越长数越大，最大的是红色 | `items` 3–12 |
| `staircase` | 51 | 总数是怎么凑出来的：2–8 笔有加有减，一级级木台阶，最右边是合计 | `items` 2–8 |
| `xylophone` | 52 | 3–8 项从多到少排名：木琴的琴键从长到短，第一名是红色 | `items` 3–8 |
| `yarn-board` | 53 | 1–3 条走势线放在一起比：木钉板上绕着棉绳，最要紧的是红绳 | `points` 2–12；`items` 1–3 |
| `hundred` | 54 | 一百个里有几个：一百个木头小人分成 2–5 种，加起来正好 100 | `items` 2–5 |
| `kitchen-scale` | 55 | 一个指标离目标还差多少：木头台秤，红针指现在，蓝钉标目标 | — |
| `spools` | 56 | 1–5 样东西各做到百分之几：木线轴绕得越满，做得越多 | `items` 1–5 |
| `shuttles` | 57 | 两群人或两个时期逐项比：3–7 只木梭子，左半截红、右半截蓝，两头长短就是多少 | `items` 3–7 |
| `island` | 58 | 3–8 个地方各有什么：胶合板叠成的小岛，插着木旗。是示意图，不是真地图 | `items` 3–8 |
| `calendar` | 59 | 一个月里哪 1–6 天要记住：木头日历牌，程序自己排星期 | `items` 1–6 |
| `tree-rings` | 60 | 章节页的另一种：满屏年轮，第几章就把第几圈刷成红色 | — |
| `card-rack` | 61 | 一周或几天怎么安排：3–7 张卡片插在木架上，一天一张 | `items` 3–7 |
| `sundial` | 62 | 一天里 3–8 个时刻做什么：半圆的木日晷，影子指着最要紧的时刻 | `items` 3–8 |
| `climbing-wall` | 63 | 4–7 步爬到一个大目标：木头攀岩墙，从左下到右上，最高处插着旗 | `items` 4–7 |
| `marble-run` | 64 | 3–8 个时刻的高低起伏：木头滚珠轨道，最低或最高的那颗球是红色。满意度、心情、温度都行 | `items` 3–8 |
| `fork` | 65 | 按情况分开处理：木球顺着分岔的槽滚下来，落到 2–5 个格子里 | `items` 2–5 |
| `shelf-plan` | 66 | 几个组同时做什么：多层木架，一层一个组，一件事一块木头 | `periods` 2–12；`items` 2–5 |
| `funnel` | 67 | 一步步剩下多少：3–6 层木漏斗，越往下越细，红色标出走到最后一步的比例 | `items` 3–6 |
| `swot` | 68 | 长处、短处、机会、风险：四块木板铺满整页，中间一只蝴蝶榫写标题 | `items` 4 |
| `pressure` | 69 | 3–6 股力量从四面挤过来（五力分析、几方压力）：尖头木料顶着中间的木板，越粗越狠 | `items` 3–6 |
| `toy-house` | 70 | 生意怎么转起来（商业模式画布）：敞开的木头玩具屋，4–9 间屋子各写一件事 | `items` 4–9 |
| `bridge` | 71 | 现在到目标还差什么：木头拱桥缺了 1–5 块红板，每块写一样还差的 | `items` 1–5 |
| `pyramid` | 72 | 越往上越少、越要紧：3–6 层木塔 | `items` 3–6 |
| `expanding-rack` | 73 | 先放开、再收拢（双钻）：拉开的伸缩木衣架，4 段是两个来回，6 段是三个来回 | `items` 4–6 |
| `balance` | 74 | 两边的理由称一称：木天平，每边 1–5 条，越重的木块越厚，重的那边往下沉 | `left_items` 1–5；`right_items` 1–5 |
| `mind-tree` | 75 | 从一个词想开去：树桩写标题，长出 4–8 根树枝，枝头挂叶子木牌 | `items` 4–8 |
| `arrow` | 76 | 一环接一环，哪一环最多（价值链、各步工时）：大木箭锯成 3–7 段，数最大的那段是红色；厚薄只看得出先后，不按比例 | `items` 3–7 |
| `smile` | 77 | 两头高、中间低（微笑曲线），别的弧形起伏也行：一根弯木条，3–7 处 | `items` 3–7 |
| `target` | 78 | 一个目标、1–5 个关键结果（OKR）：木靶上的箭，越靠近红心做得越满 | `items` 1–5 |
| `letter` | 79 | 一段长文、一封信、一个故事：木写字板夹着信纸 | `paragraphs` 1–5 |
| `folding-screen` | 80 | 2–4 位客户或同事的话：一扇木屏风站满整页，一折写一位 | `items` 2–4 |
| `circled` | 81 | 一句话占满整页，红铅笔圈出最要紧的几个字 | — |
| `portrait` | 82 | 介绍一个人：一个很大的木头人占满右半页，左边 1–4 条 | `items` 1–4 |
| `windows` | 83 | 3–6 个常见问题：蓝木墙上大小不一的木窗，一扇一问一答 | `items` 3–6 |
| `two-words` | 84 | 讲清一对词：两大块木头扣在一起，一边一个词 | `items` 2 |
| `fence` | 85 | 3–6 条约定、禁令或原则：木篱笆从左到右越来越高，一根写一条 | `items` 3–6 |
| `stalls` | 86 | 2–4 个价格方案：木头小摊，推荐的那个最大、站在最前面 | `items` 2–4 |
| `lattice-table` | 87 | 一张普通表格，字和数都行：木格窗，2–6 列、2–8 行 | `columns` 2–6；`items` 2–8 |
| `tool-wall` | 88 | 5–12 样工具或手艺活的物料清单：蓝色工具墙，每样挂在自己的白影子里 | `items` 5–12 |
| `lamp-parts` | 89 | 一件东西由 3–7 块组成：拆散的木台灯沿斜线排开，一块一条说明。讲别的东西时当比喻用 | `items` 3–7 |
| `blueprint` | 90 | 尺寸图：只画得出主题这把木椅，内容不是椅子就别用 | `items` 3–8；`notes` 1–4 |
| `line-up` | 91 | 2–4 款并排比：新旧款、几个型号，推荐的那款更大，规格写在脚下 | `items` 2–4 |
| `plinths` | 92 | 3–6 件作品、商品或成果摆在高低展台上，最要紧的一件最大、站得最高 | `items` 3–6 |
| `shavings` | 93 | 整页大字的过渡页：红底，木刨子推出一条长长的刨花绕过整页 | — |
| `hourglass` | 94 | 倒计时：木沙漏，上面还剩几颗红木珠就是还剩几天 | — |
| `block-tower` | 95 | 2–5 条风险：很高的叠叠木塔，抽出来的红木头一块写一条 | `items` 2–5 |
| `telescope` | 96 | 近期、中期、远期：木望远镜 2–4 节，越往后越粗，最后一节是红色 | `items` 2–4 |
| `question-mark` | 97 | 向全场提 1–3 个问题：弯木大问号占满左半页 | `items` 1–3 |
| `stamp` | 98 | 联系方式和二维码：木印章刚盖出一个码 | `items` 1–4 |
| `packing-crate` | 99 | 谢谢、寄出去、交付：木条箱装好了零件，正面钉着收件标签 | — |
| `closing` | 100 | 结尾：同一把椅子装好了，左边一句收尾的话 | — |

## 换成自己的图

**不放图也是完整的**：除了三种放照片的版式，别的画面都由程序搭好。不会画图、用户没给图，照样好看，不要留空框，也别写“此处放图”。能放图的有九种：

**一件东西，抠好了站在画面里**（写 `art`，白底由程序去掉）：

| 版式 | 写在哪 | 画面的框（宽×高） | 不写时 |
|---|---|---|---|
| `cover` | 页面上写 `art` | 1090×940 | 一把散开的木椅，打开时会慢慢散开 |
| `closing` | 页面上写 `art` | 900×900 | 同一把椅子装好了 |
| `steps-up` | `items` 每一项都写 `art`，要写就全写 | 440×400，台阶越多越小 | 椅子一步步装起来（2–4 级；5 级必须自己放图） |
| `line-up` | `items` 每一项都写 `art`，要写就全写 | 2 款 750×560，3 款 550×560，4 款 405×480 | 四种配色的木椅，用 `chair` 挑 |
| `plinths` | `items` 每一项都写 `art`，要写就全写 | 主角 430×470，其余 260×330，越多越小 | 六件小木头玩具，用 `toy` 挑 |

**一整张图，不抠，照原样放**（写 `photo`，照片、截图、图纸、海报都行）：

| 版式 | 写在哪 | 画面的框（宽×高） |
|---|---|---|
| `easel` | 页面上写 `photo` | 最大 1004×634，框会跟着图的长宽变，横图竖图都不裁 |
| `photo-shelf` | `items` 每一项写 `photo` | 第一张 4:3 最大，其余 3:2 左右，会裁满格子 |
| `sliding-door` | `items` 两项各写 `photo` | 800×530 左右，会裁满 |

**二维码**用 `stamp`：写 `url` 程序自己画码；微信群、小程序、公众号的码是图片，写 `code`。**样稿里的网址是示例，一定要换**；用户没给就别用这一页，不要编网址。

- **截图、合影先按框的比例裁好**，边上的字和人才不会被切掉。截图里有真实客户姓名、电话的，先打码。
- 照片长边 2000 像素以内就够，单张不超过 12 MB。
- **椅子和内容不搭时才换封面**：讲的是“把零散的东西搭起来”，椅子正合适；讲外卖、门诊、课程，画一件主角更好。换了封面，收尾页也换成同一件东西或同一批里的另一件，别一头是小货车、一头是椅子。**画不了图、也没有图**：开头用 `statement`、`circled` 或 `tree-rings`，收尾用 `question-mark`、`circled` 或 `stamp`，这几种画面里没有椅子（`packing-crate` 箱子里装的是椅子零件）。

### 自己画图

你有画图工具就照下面画。一份 10–15 页的稿子画 2–4 张就够：先给封面，再给收尾页，有产品要比就给 `line-up` 或 `plinths`。图表、带字的图都不用画，版式会做。

**先想好是哪一种**：单独一件东西写进 `art`；整幅画面（一间店、一条街、一个房间）写进 `photo`。**提示词照抄，只换方括号里的字**，英文工具用英文那份：

```text
单独一件东西：
一个[要画的东西]，做成圆润厚实的木头积木玩具，造型简化，只保留最有特征的部分。从左前方略高处看，写实的产品渲染。浅色榉木有细木纹，板材侧面露出一层层的胶合板纹；主要的一块是偏橙的朱红亮漆，另一两块是哑光的灰蓝漆，其余是浅色原木，只有这三种颜色。所有零件都是木头，没有金属、橡胶、玻璃、贴纸。左上方柔和的日光。整件东西连成一体，完整居中，四周留白，纯白背景，没有地面，没有影子，没有文字，没有标志，没有人。

One [object] made as a chunky wooden block toy, simplified shape that keeps only its most recognisable features, seen from the front left slightly above, photorealistic product render, pale beech wood with fine grain and layered plywood edges, the main part in glossy orange-red vermilion lacquer, one or two parts in matte dusty grey-blue paint, everything else bare pale beech, only these three colours, every part is wood including the wheels, no metal, no rubber, no glass, no stickers, soft daylight from the upper left, one connected object, fully visible and centered with an empty margin, plain pure white background, no ground, no shadow, no text, no logo, no people

整幅画面：
[一间小面包店的正面：条纹雨棚、一扇门、一扇摆满面包的大橱窗]，整个场景都是用木头积木和胶合板搭出来的微缩模型，造型圆润简化。写实的产品摄影，平视略高。浅色榉木有细木纹，一两处最要紧的地方是偏橙的朱红亮漆，几块哑光的灰蓝漆，其余都是浅色原木。背景是一面干净的暖米色墙，左上方柔和的日光，淡淡的影子。构图简单，一个主角放在中间，铺满整张画面。没有文字，没有标志，没有真人。

[The front of a small bakery shop with a striped awning, a door and a big window full of bread loaves], the whole scene is a miniature model built from wooden blocks and plywood, rounded simplified shapes, photorealistic product photography, eye level slightly above, pale beech wood with fine grain, one or two key parts in glossy orange-red vermilion lacquer, a few parts in matte dusty grey-blue paint, everything else bare pale beech, clean warm beige wall behind, soft daylight from the upper left, light soft shadows, calm simple composition with one clear subject in the middle, filling the whole picture edge to edge, no text, no logo, no real people
```

用这份提示词画小货车、放进封面的样子见 `assets/styles/joinery/previews/own-picture.webp`；几件东西放上展台、一幅画面放上画架的样子见 `own-pictures-2.webp`。画出来的颜色和木纹要像这两张。

- **先挑好画的东西**：一眼认得出、能立在桌上的单件物品（小货车、药箱、书、咖啡杯、小房子、秤、放大镜）。抽象的词先换成东西再写：配送写“车顶放着三个包裹的小货车”，门诊写“打开的药箱”。一张图只画一件，不要场景，不要一堆零散的小东西。
- **写看得见的东西，不写概念**：整幅画面要说清由哪几样组成（雨棚、门、橱窗里的面包），只写“街角面包店”会画成一个认不出来的木架子；英文里别用 `hand cart`、`corner shop` 这类会被拆开理解的词，前者会画出一只真人的手，换成 `a small cart with a long handle`。
- **尺寸**：封面和收尾用方的或略宽的，长边 1280 像素以上；台阶、并排、展台 800 像素以上就够；整幅画面按上面那个框的比例画，长边 1200 以上。单独的东西四周留一圈空白，别顶到边。
- **一排几件（`steps-up`、`line-up`、`plinths`）**：用同一份提示词、同一个角度、差不多的大小，一件一张图。`steps-up` 一级比一级完整（一块板 → 车身 → 装上轮子 → 装好包裹）；`line-up` 画同一件东西的几个版本，只改不一样的地方；`plinths` 里给 `hot` 那件用最多的红，别的少一点红。
- **底要平、站得住**：这几种都是放在木台子上的，飘着的、倒着的、只有上半截的不行。
- **不要让它写字**：画图工具写的字常常是乱的，要写的话放在页面文字里。
- **不要的东西别写进提示词**：写了 `no red cross` 反而会画出红十字，换成说清楚要什么，例如 `a plain solid red lid`。品牌商标和红十字（受法律保护）画出来了就重画。
- **画出来太像真东西、不像木头玩具时**（锅、杯子、灯这类常这样），在“做成……玩具”后面加一句“是给孩子玩的过家家玩具，整件用实木车出来，漆面下看得见木纹”；英文加 `a children's play toy turned from solid wood, the grain visible through the lacquer`。
- **画完放大看一遍**：有没有冒出来的标志、金属螺丝、黑轮胎；红是不是偏橙的朱红，不要酒红。有就换个随机数重画，两三次里通常有一张能用。

**放进去**：图存到工作副本的 `source/media/`，在 `pages.json` 里写路径，再照常打包：

```json
{"layout": "cover", "title": "半小时，\n送到楼下", "sub": "社区配送站年度小结", "art": "media/van.png"}
{"layout": "line-up", "title": "三种车，\n各跑一段路", "items": [
  {"name": "小推车", "texts": ["一公里以内"], "art": "media/cart.png"},
  {"name": "三轮车", "texts": ["三公里以内"], "art": "media/trike.png"},
  {"name": "小货车", "texts": ["跨区的大件"], "art": "media/van.png"}], "hot": "三轮车"}
{"layout": "easel", "title": "第一家店，\n开在街角", "photo": "media/bakery.png", "alt": "街角的小面包店"}
```

`art` 的白底由程序去掉，空边会裁掉，脚下会加一层淡影子（图里本来就有影子的，留用原来那层），不用自己抠图。已经抠好的透明背景 PNG 也能直接放，但要把底下的影子一起抠掉，不然会叠出两层。旁边多出来的 `van.cut-….png` 是去掉底色的版本，不用管。背景不是纯色、主角顶到画面边上被切掉了，会停下来告诉你怎么改。**有背景的照片不能写进 `art`**，写进 `photo`。

**放完一定看截图**：木头、红漆、雾蓝和别的页像不像一套；边上有没有白边；**颜色有没有被抠掉一块**；东西是不是立住了；照片有没有把要紧的地方裁掉。不像就重画一次，还不行就不写 `art`，用主题自带的。

## 视觉

- **颜色**：暖纸 `#F4EDE6`、木色纸 `#EADFCE`、雾蓝（`#ABC9E7` 到 `#8FB2D3` 的渐变）、整屏朱红 `#DF4125`。字是墨色 `#2B2623`，红字只给最要紧的一处。底色跟着版式走，不能改。
- **字体**：标题和数字用思源宋体（`JoinerySerif`），正文用思源黑体（`JoinerySans`），中英文版都内嵌，英文版里能写中文。
- **动效**：每页进场一次，木头自己搭起来，播完停在静态画面。
- **鼠标**：一枚静态小箭头，一面朱红漆、一面雾蓝漆，包着原木边，左上角的尖是点击位置，没有拖尾。移到按钮上、改字时是系统鼠标。
- **画面是在浏览器里画的**：打开后先画当前页，其余在后台一张张画，十来页的稿子约 6 秒、100 页约一分半，翻到哪页哪页先画。截图脚本会等画完再拍；**你自己写脚本截图时，先等 `await joineryReady()`**。

## 下载 PPTX

- 在浏览器里打开 `index.html`，点播放器上的“下载 PPTX”。没有命令行的导出办法：自己点不了，就把这一步写进交付说明，不要说已经检查过。100 页约两分钟、中文 110 MB（英文 101 MB）；十来页的稿子约 10 秒、中文 18 MB 上下（英文 9 MB）。木件还没画完也能点，不会缺东西。
- **能改的**：全部文字是文本框；木头一块一张透明图（一块桌板、一个抽屉、一颗木珠、一节轨道），能单独挪、删、右键“更改图片”。
- **十种版式是 PPT 原生图表**：`beams`、`pencils`、`staircase`、`xylophone`、`yarn-board`、`hundred`、`kitchen-scale`、`spools`、`shuttles`、`marble-run`。右键“编辑数据”改数，木头和上面的数字跟着动，形状不会走样。表里后面几列带“（公式）”的不要动；只改数，不要增减行。标题、说明里写到的数是普通文字，要自己改。
- **其余版式的木件是图片加文字**：改字可以，改数木头不会变。要改数，在网页里点“编辑文字”改（木头会重搭），或者改 `pages.json` 重新打包，再下载一次 PPTX。这一句要写进交付说明。
- 封面和收尾在网页上是慢慢拆开、合拢的小影片，在 PPTX 里是静止的一张图；`seesaw` 的木板在网页上会晃，在 PPTX 里停在最后的角度。
- 字体内嵌：中文稿 9,949 字，再生僻的字会换成电脑自带的字体；英文稿只嵌了西文，**英文稿里夹中文的话，那几个字在 PPTX 里会换字体**。在 WPS 里存盘时会问要不要嵌入字体，选“嵌入”，不然换一台电脑字会变样；这一句也写进交付说明。
- 进场动效一起带进 PPTX，换成 PPT 自带的动画：翻到哪页就自动播，不用点；编辑时画面是静止的完整页，在“动画”面板里能改能删。
- 中英文样稿各 100 页在 Mac 版 WPS 里逐页放映、和网页比对过，十种原生图表都真改过数；PowerPoint 和 Windows 版 WPS 没有试过。

## 做不到的

- 没有素材库和“替换素材”按钮；换图写 `art` 或 `photo` 重新打包。
- 成品里点“编辑文字”能直接改字；图上的数也能改，木头会跟着重新搭（总数、降幅、合计一起变）。加一项、减一项要回到 `pages.json` 改了重新打包。
- 100 种都不合适时，换个说法或把一页拆成两页，不要往 `slides.html` 里手写页面，打包会覆盖。
