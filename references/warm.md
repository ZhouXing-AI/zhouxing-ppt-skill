# Warm · 暖调水彩（`warm`）

第三套（以前叫“暖意”）。暖纸底、鲜亮的水彩小物、手写体标题。图表、流程、对比、原话都画成日常的东西：猫抱着二维码，橙子一瓣一瓣掰开，每周人数是两只风筝。适合关怀、服务、社区、教育、用户体验、团队文化、活动邀请、个人和小店的年终总结这类要有温度的内容。严肃的财务、审计、党建汇报换别的主题。

**只做这套主题时，读这一份就够**，SKILL.md 第 1 步里列的 `authoring.md`、`typography.md`、`content-layout.md`、`chart-composition.md` 都不用看：折行、字号、图表程序会排。打包报了看不懂的错，再去翻 `authoring.md` 的“打包和常见报错”。

样稿是一间虚构的“街角客厅”的一年，中英文各 100 页，99 种版式。先看总览图挑版式：`assets/styles/warm/previews/overview-zh-1.webp` 到 `-4.webp`（中文，每张 25 页，标着页码和版式名；英文是 `overview-en-…`），想看大图再看 `slide-NN.webp`（大图拍的是英文样稿，中文同一页版式一样）。

## 写法：只改 `source/pages.json`

每页写“用哪种版式 + 内容是什么”，字号、折行、间距、图表、插图、动效都由程序按内容排好。不要改生成出来的 `source/slides.html`。

```json
[
  {"layout": "cover", "title": "把心意，\n慢慢暖开。", "sub": "给匆忙的日常，留一点从容。"},
  {"layout": "columns", "title": "来的人，一周比一周多。", "axis": "每周人数", "unit": "人", "items": [
    {"name": "第1周", "value": 12}, {"name": "第2周", "value": 18}, {"name": "第3周", "value": 31}
  ]}
]
```

下面的命令都在**工作副本**里运行（先用 `create_deck.py` 建好副本，再 `cd` 进去）。

1. 工作副本里的 `pages.json` 一开始是 100 页样稿。**不要把 100 页交出去**：用户说几页就做几页，没说就按内容做 8–15 页，写成一份新的列表。
2. 先到下面“按用途找”里挑版式，再打印这几种版式的字段、字数上限和例子（只看挑中的，不用读全部）：

   ```sh
   python3 source/layouts/warm_make.py --show cover columns letters
   ```

3. 写完先查一遍，不用打包，一两秒就有结果；没问题了再打包、截图：

   ```sh
   python3 source/layouts/warm_make.py
   python3 <Skill 文件夹>/scripts/build_deck.py --project .
   ```

   英文稿也一样；`--show` 会多给一个英文例子。有问题会一次列出所有页的：第几页、哪种版式、哪个字段、大约能写几个字。照着改，不要绕过。第几项从 1 数起，`items[2]` 是第二项。

### 它会自动做的事

- **数量变了自动重排**：表里写 `items` 3–6 的，写几项就排几项，图、间距、字号一起变。同一种版式可以用很多次。
- **字长了先缩小、再折行**：同一组的名称、说明始终一样大；优先断在标点后面，末行不会只剩一两个字。想自己定折行就写 `\n`。词偶尔会从中间断开，看截图时发现了就自己加 `\n`。`--show` 里标了“只能写一行的”字段不要加 `\n`；自己加的 `\n` 程序照办，别让末行只剩一个字。
- **图按数字画**：柱、条、环、格子、瀑布都按真实比例。合计不对、起止对不上会停下来。千分位逗号自动加；金额直接写 `¥1,200`、`£25`。
- **颜色统一调好**：不用配色。想换底色，和 `layout` 写在同一层：`"paper": "pink"`。浅色页可选 `cream`、`sage`、`pink`、`beige`，深色页可选 `green`、`brown`。相邻两页最好不同色。

### 写内容时要守的

- **只写用户给的**：数字照抄；自己算出来的差值、比例可以写，交稿时告诉用户哪些是算的。还没做到的事写成“想改成”“计划”，别写得像已经做完。
- **每个字段都重写**，不要留下样稿里的人名、街名、电话和数字。标着“可不写”的字段没有内容就不写，不要编。
- **标题写成一句结论**，两行、每行四到八个字最好看，用 `\n` 断开。每句话单独看就要懂，别写要靠背景才明白的话。
- **字少才好看**：字数上限是放得下的极限，不是目标。说明写到上限的一半左右，画面最舒服。
- **字号由程序定**：标题 80–110px，名称 40–60px，说明一般 28–38px，刻度和小标签 24–30px，比 SKILL.md 里的下限小一档，这是这套主题的样子，不用想办法改大。要在大会场远看，就多用 `tear-off`、`moon`、`balloons`、`glasses`、`picture-line` 这类大字的版式。
- **比喻要对得上**：`cake-stands` 是领奖台，别放坏消息；`orchard`、`fortune` 这类轻松的画面，别用来讲事故和裁员。

## 按用途找

- **开场、章节、收尾**：`cover`、`bookshelf`、`hills`、`door-ajar`、`picture-line`、`moon`、`lighthouse`、`postcard`、`cat-card`、`bunting`
- **数字：变化**：`columns`、`grouped-columns`、`kites`、`waterfall`、`sunflowers`
- **数字：占比**：`ring`、`hundred-squares`、`stacked-bars`、`glasses`、`funnel`
- **数字：排名和关键数**：`bars`、`cake-stands`、`balloons`、`tear-off`、`lit-windows`、`shoal`
- **步骤和经过**：`steps`、`staircase`、`garden-path`、`hopscotch`、`train`、`scarf-timeline`、`cycle`、`dominoes`、`comic`
- **时间安排和进度**：`dayparts`、`day-clock`、`month`、`toast`、`menu-card`、`stamp-card`、`weather`、`melody`
- **对比和选择**：`rephrase`、`balance`、`wallpaper`、`windows`、`bridge`、`matrix`、`fortune`、`sampler-table`、`signpost`、`orchard`、`cup-phone`
- **几条要点**：`leaves`、`orange`、`mosaic`、`bookmarks`、`letter-points`、`notebook`、`drawers`、`fridge`、`flat-lay`、`window-box`、`house`、`record`、`tiles`
- **关系和原因**：`ripples`、`branches`、`root`、`hoops`、`river`、`layer-cake`、`nesting-dolls`、`zipper`、`puzzle`、`sailboat`、`mended-bowl`、`long-shadow`
- **人和原话**：`coats`、`mobile`、`shared-table`、`quilt`、`letters`、`umbrella`、`two-birds`、`magnifier`
- **讲细一件事**：`newspaper`、`specimen`、`typewriter`、`big-word`
- **照片、截图、产品**：`photo-line`、`gallery-wall`、`television`、`shopfront`
- **活动**：`stage`、`ticket`、`town-map`、`yarn-question`

**数字用哪种**：要让人看准大小，用 `columns`、`bars`、`grouped-columns`、`stacked-bars`、`ring`、`waterfall`；想轻松一点，走势用 `kites`，完成率用 `glasses`，前后都涨了用 `sunflowers`，三五个关键数用 `balloons`。有涨有跌的一堆数用 `sampler-table`（最多 6 列、7 行，列多了把行列对调）。

**一份稿子怎么搭**：`cover` 开头；内容多就接一页 `bookshelf` 目录，每章前面放 `hills` 或 `door-ajar`；最后用 `picture-line`、`postcard` 或 `cat-card` 收尾。同一种版式别连着用，图表页和画面页隔开放。例如：

- **志愿者年度总结（12 页）**：`cover` → `tear-off`（一个最要紧的数）→ `columns`（每月服务次数）→ `ring`（时间花在哪）→ `door-ajar` → `steps`（一次服务怎么走）→ `coats`（谁在做）→ `letters`（受助人的话）→ `gallery-wall`（照片）→ `rephrase`（学会换一种说法）→ `window-box`（明年计划）→ `postcard`
- **用户体验复盘（10 页）**：`cover` → `funnel` → `magnifier`（一句差评）→ `branches`（原因）→ `balance`（取舍）→ `windows`（改前改后）→ `television`（新界面截图）→ `sunflowers`（指标前后）→ `toast`（下周排期）→ `picture-line`
- **活动招募（8 页）**：`cover` → `newspaper` → `day-clock`（当天安排）→ `flat-lay`（要带什么）→ `town-map`（怎么来）→ `two-birds`（参加过的人怎么说）→ `ticket` → `cat-card`（二维码）

**没有某样内容时换什么**：没有照片，不用 `gallery-wall`、`photo-line`，换 `letters`、`comic` 或配 `art` 的版式；没有人名，不用 `coats`、`quilt`，换 `long-shadow`（人数前后变化）、`tear-off`；只有难处、还没有办法，用 `letter-points`、`notebook`，不用 `mended-bowl`；只有一个百分比，用一项的 `glasses`；同一个指标要比几个月或几个班次，用 `sampler-table` 加 `highlight`，再配一页 `columns`。

## 99 种版式

“样稿”是样稿里的第几页，也是预览图 `slide-NN.webp` 的编号。写之前看一眼预览图，再用 `--show` 看字段。

| 版式 | 样稿 | 什么时候用 | 放几项 |
|---|---|---|---|
| `window-box` | 40 | 几件正在长的事：明年计划、各组目标、培养中的项目 | `items` 3–6 |
| `letters` | 41 | 两到四段原话：客户评价、感谢信、采访摘录 | `items` 2–4 |
| `tear-off` | 42 | 一个最要紧的数字，配一句结论，最多再带三个小数字 | `facts` 1–3 |
| `layer-cake` | 43 | 一样东西是怎么一层层搭起来的：最下面是地基，最上面是看得见的 | `layers` 2–5 |
| `photo-line` | 44 | 一小组照片或截图：活动、门店、作品，每张带说明 | `photos` 3–5 |
| `menu-card` | 45 | 日程、节目单、价目表：左边写名称，右边写时间或价格 | `sections` 1–3 |
| `scarf-timeline` | 46 | 一年或一个项目的三到六个阶段，每段一种花纹 | `steps` 3–6 |
| `specimen` | 47 | 把一个人、一件事讲细：左边一幅画（或你的照片）带小标签，右边一段长文 | `facts` 2–4 |
| `windows` | 48 | 同一个地方的不同时候：两扇是前后对比，三四扇是几种情形 | `items` 2–4 |
| `sampler-table` | 49 | 对照表、技能表、排班表：打勾是绣上去的心，格子里也能写短字；能突出一列 | `columns` 2–6；`rows` 2–7 |
| `door-ajar` | 50 | 章节页：门后亮着灯，一句标题，讲接下来是什么 | — |
| `record` | 51 | 一份清单：目录、节目单、年度回顾；左边唱片封面能放图，右边最多 12 条 | `sides` 1–2 |
| `nesting-dolls` | 52 | 把一个大目标拆成几个小的：从左边最小的写到右边最大的 | `dolls` 3–5 |
| `newspaper` | 53 | 讲清一件事的长文：报头、大标题、分栏正文、一张图，右边还能放几条短消息 | `dateline` 1–3；`briefs` 1–3 |
| `staircase` | 54 | 往上走的步骤：新人培训、学习路线、三到六步的流程 | `steps` 3–6 |
| `balance` | 55 | 做取舍：两边各写几条理由，重的那边沉下去，结论写在秤上 | `sides` 2 |
| `two-birds` | 56 | 两个人一问一答：常见问题、采访、客户对话 | `lines` 2–6 |
| `drawers` | 57 | 一眼看全 5–12 样东西：功能、工具、主题，一个抽屉一样 | `drawers` 5–12 |
| `television` | 58 | 把一张截图、视频画面或照片放大看，旁边配几句话 | `points` 1–3 |
| `quilt` | 59 | 致谢、合作方、团队名单：6–16 个名字或标志拼成一整床被子 | `names` 6–16 |
| `balloons` | 60 | 三到五个关键数字，一个气球一个，最右边那个飞得最高，留给最想让人记住的 | `items` 3–5 |
| `root` | 61 | 冰山那种意思：上面是大家看得见的结果，土里是没人看见的功夫 | `items` 2–5 |
| `hoops` | 62 | 一加一等于几：两到四样东西合起来得到一个结果 | `items` 3–5 |
| `moon` | 63 | 一句金句，写在月亮上；适合收尾、过场、发刊词 | — |
| `mobile` | 64 | 团队和组织：最上面一个名字，下面二到四组，每组最多四个人或四件事 | `groups` 2–4 |
| `shopfront` | 65 | 二到四件产品、服务或套餐，每件一扇橱窗，能挂价签 | `items` 2–4 |
| `stage` | 66 | 宣布一件事：发布、颁奖、定日子；幕布拉开，灯打在它身上 | — |
| `stamp-card` | 67 | 四到十件事的进度：做完的盖章，没做的是空圈 | `items` 4–10 |
| `gallery-wall` | 68 | 三到六张作品、门店或活动照片，挂在沙发上面，第一张最大 | `photos` 3–6 |
| `yarn-question` | 69 | 向全场提一个问题：开场、讨论、答疑 | `prompts` 1–3 |
| `ticket` | 70 | 活动邀请：一件事，加上哪天、几点、在哪儿 | `facts` 2–4 |
| `orchard` | 71 | 先做什么：三到六件事挂在树上，容易的挂得低，难的挂得高 | `items` 3–6 |
| `sailboat` | 72 | 复盘：什么推着我们（风）、什么拖住我们（锚）、前面有什么险（礁石）、要去哪儿（岛） | — |
| `tiles` | 73 | 关键词：一个主词横着排，一到四个词竖着和它交叉，像拼字游戏 | `cross` 1–4 |
| `bridge` | 74 | 从现在到以后：左岸是现状，右岸是目标，桥上挂二到五件要做的事 | `items` 2–5 |
| `weather` | 75 | 项目或小组的状态：晴是顺利，多云是有点担心，下雨是卡住了要帮忙，彩虹是刚熬过来 | `items` 2–5 |
| `cup-phone` | 76 | 说的和听见的不一样：误会、需求沟通、话里的意思 | `sides` 2 |
| `train` | 77 | 分阶段的计划：二到五节车厢，一节一个阶段，火车头往上坡开 | `items` 2–5 |
| `cake-stands` | 78 | 排名：三到五名，第一名在中间最高 | `items` 3–5 |
| `fridge` | 79 | 约定、规矩、提醒：三到六张便条贴在冰箱上 | `items` 3–6 |
| `signpost` | 80 | 几个方向选一个：哪种人往哪儿走、哪种情况选哪个，一块路牌一个 | `items` 3–6 |
| `magnifier` | 81 | 一段原话里最要紧的几个字：来信、差评、访谈、合同条款，放大镜照着那几个字 | — |
| `day-clock` | 82 | 一天怎么过：四到八个时间点，各自对着钟面上自己的那一刻 | `items` 4–8 |
| `wallpaper` | 83 | 前后对比：旧墙纸揭开，露出新的；也能放两张照片或截图对比 | `sides` 2 |
| `lighthouse` | 84 | 一句使命、承诺或愿景，写在灯塔的光里 | — |
| `month` | 85 | 这个月哪几天要记住：给年、月和日期，月历自己排好 | `days` 1–6 |
| `puzzle` | 86 | 三到八块凑成一整件事，最后一块正要放进去 | `pieces` 3–8 |
| `typewriter` | 87 | 公开信、声明、开场白、通知，从打字机里打出来 | — |
| `dominoes` | 88 | 连锁反应：一件小事带出后面几件事 | `items` 3–6 |
| `bunting` | 89 | 庆祝：生日、周年、开业、欢迎、感谢，标题一个字一面彩旗 | `pictures` 1–3 |
| `orange` | 90 | 一样好东西的三到七个方面：并列的要点、部门、城市、好处，一瓣橙子写一个 | `items` 3–7 |
| `zipper` | 91 | 两边合到一起：两个部门、两家公司、线上和线下；拉链头的吊牌上写让它们合起来的那样东西 | `sides` 2 |
| `melody` | 92 | 心情或热度的起伏：客户体验、一场活动、四季销量，四到八个时刻，5 最高、1 最低 | `items` 4–8 |
| `lit-windows` | 93 | 几个里面有几个：多少户、多少店、多少人，亮灯的窗户自己数好；总数最多 96，超过了用 `glasses` | — |
| `mended-bowl` | 94 | 出过的问题和怎么补上的：复盘、事故总结，一块碎片一个问题，用金线补起来 | `items` 2–5 |
| `hopscotch` | 95 | 有先后、有并排的步骤：两格并排就是两件事同时做，最后一格写要到的地方 | `steps` 3–6 |
| `comic` | 96 | 一个小故事：三到六格漫画，客户案例、使用场景、一件事的经过；能放素材也能放自己的照片 | `panels` 3–6 |
| `shoal` | 97 | 一句“合起来就很大”的话：招募、团队、联合，60 到 200 条小鱼游成一条大鱼 | — |
| `long-shadow` | 98 | 现在很小、以后很大：愿景、长期目标，灯下的小苗投出大树的影子，还有纸船变大船、小猫变狮子 | `now` 1；`later` 1 |
| `cat-card` | 99 | 请大家扫码：关注、报名、提问、加群，给网址就自动画二维码，也能放自己的二维码图 | `facts` 0–3 |
| `sunflowers` | 11 | 前后两次打分，都涨了：能力测评、满意度、体检指标，三到六项 | `items` 3–6 |
| `river` | 12 | 几件小事合到一起，带来几个结果：原因和结果、几个部门合成一个项目，不带数字 | `sources` 3–6；`results` 2–6 |
| `toast` | 13 | 一周里挑几天做事：四到七天，有安排的那几天抹果酱 | `days` 4–7 |
| `kites` | 14 | 一条或两条走势线：每周、每月、每季度的数，四到十二个时间点 | `series` 1–2 |
| `fortune` | 15 | 一件事的四个面：SWOT、重要和紧急、四种人 | `items` 4 |
| `glasses` | 23 | 一到五个百分比：完成率、占比、选了这一项的人，杯子有多满就是多少 | `items` 1–5 |
| `cover` | 1 | 封面：大标题、一两行小字、一幅画 | — |
| `picture-line` | 9、100 | 一句话配一幅大画，深色底：过场、金句、最后一页 | — |
| `letter-points` | 2 | 左边一封短信，右边二到四条编号的要点：致词、开场说明、对客户说的话 | `points` 2–4 |
| `columns` | 3 | 一组数随时间或分组的变化，三到十二根柱子，右边再带一两个关键数字 | `items` 3–12；`facts` 1–2 |
| `bars` | 4 | 排名：三到七个数从长到短横着排，左边是一句结论 | `items` 3–7 |
| `steps` | 5 | 三到五步横着排，每步一幅小图：流程、方法 | `items` 3–5 |
| `ripples` | 6 | 从里到外的三四层：为什么、怎么做、做什么，或影响怎么一圈圈传开 | `rings` 3–4 |
| `rephrase` | 7 | 两种说法、两种做法一条条对着写：以前和现在、不要和要、问题和办法 | `items` 2–5 |
| `hundred-squares` | 8 | 二到五份占比，画成一百个小方格：钱花在哪、时间花在哪 | `items` 2–5 |
| `notebook` | 10 | 左页一个问题，右页二到四个选项或检查项 | `options` 2–4 |
| `matrix` | 16 | 按两个条件分格，2–3 列乘 2–3 行，每格一件事和一幅小图：什么客户怎么对待 | `columns` 2–3；`rows` 2–3 |
| `ring` | 17 | 二到六份占比的圆环，中间能写总数 | `items` 2–6 |
| `cycle` | 18 | 三四步转一圈又回到开头：循环、复购、闭环 | `items` 3–4 |
| `bookmarks` | 19 | 二到四条要守的规矩：左边一把书签写短词，右边写清楚 | `items` 2–4 |
| `stacked-bars` | 20 | 几行里各由几部分组成：合计 100 的占比，或真实数量带合计 | `series` 2–4；`rows` 2–7 |
| `branches` | 21 | 一个结果由哪几个原因长出来：原因分析、鱼骨图 | `items` 2–6 |
| `dayparts` | 22 | 三到五块高高的色块，每块一个大字或短词：早中晚、四季、几个时段、几个档位 | `items` 3–5 |
| `funnel` | 24 | 一层比一层少的三到六步：转化、筛选、招聘 | `items` 3–6 |
| `garden-path` | 25 | 三到五个时刻沿着小路往上走：成长经历、关系怎么变熟、大事记 | `items` 3–5 |
| `waterfall` | 26 | 几笔增加和减少怎么凑成最后的数：利润、预算、人数变化 | `items` 2–8 |
| `grouped-columns` | 29 | 两三组数放在一起比，二到八个时间点或分组 | `series` 2–3；`rows` 2–8 |
| `leaves` | 27 | 合成一件事的三四个方面，中间写核心，左边一句话点明 | `items` 3–4 |
| `mosaic` | 28 | 三到五件要做的事，大小不同的纸片，第一件最要紧 | `items` 3–5 |
| `bookshelf` | 30 | 目录：三到八章，一章一本书，书下面写页码 | `items` 3–8 |
| `hills` | 31 | 章节页：远山、小屋，标题竖着写（英文横着） | — |
| `big-word` | 32 | 讲透一个字或词：像字典那样，一个大字，加上怎么理解 | `big` 1–2；`marks` 2；`rows` 1–3 |
| `house` | 33 | 一栋房子五到七间屋，一间一件事：各部门的成绩、一家人的分工 | `rooms` 5–7 |
| `coats` | 34 | 三到六个人，一人一件外套：团队介绍、值班表 | `people` 3–6 |
| `shared-table` | 35 | 四到六个人各带一道菜：分工、聚餐、谁出什么 | `items` 4–6 |
| `flat-lay` | 36 | 四到八样要带、要准备的东西，摆在桌上从上往下看 | `items` 4–8 |
| `town-map` | 37 | 怎么走：三到五个地点连成一条路，最后一个是目的地 | `stops` 3–5 |
| `umbrella` | 38 | 一句客户或同事的原话，配上谁说的 | — |
| `postcard` | 39 | 联系我们：一张明信片，写地址、电话、时间，适合最后一页 | `postmark` 1–3；`rows` 2–5 |

## 图

三种写法，都不会挤占文字，不写就按文字自动配或不放：

- `art`：单独一个物件，不加框、不裁，直接立在页面上。写本主题 30 幅水彩的代号（一览见 `previews/artwork.webp`），或者写你自己画的图：`"art": "media/scooter.png"`，见下面“自己画图”。没有对得上的就别硬配。

  `art` 可以写的代号：`warm-tea` 暖茶与心意、`warm-letter` 一封暖意、`warm-bouquet` 安静的心意、`warm-lamplight` 灯下小憩、`warm-window` 靠窗小憩、`warm-kindness` 温暖相伴、`warm-reading` 书页与眼镜、`warm-candle` 烛火与晚安、`warm-garden` 浇水与新叶、`warm-breakfast` 面包与果酱、`warm-teapot` 一壶暖茶、`warm-knitting` 一篮手作、`warm-journal` 手账与心事、`warm-picnic` 周末野餐、`warm-radio` 电台与午后、`warm-clock` 慢一点的早晨、`warm-baking` 刚出炉的心意、`warm-fruit` 一碗当季、`warm-parcel` 为你打包、`warm-winter` 围巾与冬日、`warm-birdhouse` 枝头的来信、`warm-rain` 雨天也温柔、`warm-wildflowers` 瓶中的小花园、`warm-memories` 把瞬间收好、`warm-cake` 为你庆祝、`warm-telephone` 打个电话回家、`warm-soup` 一锅热汤、`warm-door` 欢迎回家、`warm-cat` 打盹的猫、`warm-guitar` 为你弹一首。

- `image`：用户自己的照片或截图。把文件放进工作副本的 `source/media/`，写 `"image": "media/team.jpg"`（jpg、png、webp，长边 2000 像素以内就够）。和 `art` 都写时用 `image`。照片会自动裁满图框，`--show` 里写着每种版式的图框多大：**截图、合影先按那个比例裁好**，边上的字和人才不会被切掉。要让人看清截图里的字，用 `newspaper`（图框最宽）；只要让人知道长什么样，用 `television`、`photo-line`、`picture-line`。截图里有真实客户姓名、电话的，先打码。
- `pic`：流程、时段这类版式里的小图。

  `pic` 可以写的小图：`note` 信笺和叶子、`tea` 一杯热茶、`envelope` 带花的信封、`daisies` 一束雏菊、`postcard` 明信片、`phone` 电话、`cup` 热气杯子、`path` 小路、`leafnote` 贴叶子的纸条、`gift` 礼物盒、`twocups` 两只茶碗、`clock` 闹钟、`pad` 便签、`sprout` 小苗、`pot` 盆栽、`morning` 早茶和太阳、`noodles` 一碗面、`sunset` 夕阳和小路、`night` 书、蜡烛和月亮、`heartletter` 带爱心的信、`cheers` 两杯咖啡、`bench` 长椅、`openletter` 打开的信、`writing` 信和铅笔、`hourglass` 沙漏、`bag` 购物袋、`calendar` 日历。

成品里没有“替换素材”按钮，图都由你在 `pages.json` 里定。要换图就改这里，重新打包。

### 自己画图

你有画图工具，而 30 幅里没有对得上的，就自己画。一份 10–15 页的稿子画 2–4 张就够：先给封面，再给最要紧的一句话、收尾页。画图表、画带字的图都不用，版式会做。

**先想好是哪一种**：

- **单独一个物件**（最常用）：一辆车、一只药箱、一台机器。写进 `art`。底色和物件底下那圈浅影子由程序去掉，空边也会裁掉，画完不用自己抠图。
- **整幅画面**：一间店、一条街。写进 `image`，会放进相框、电视机、报纸里，按图框的比例画，主角放中间。

**提示词照抄，只换方括号里的字**，英文工具用英文那份：

```text
单独一个物件：
One [delivery scooter with a wooden crate on the back], hand-painted watercolor illustration in a gentle picture-book style, front three-quarter view, clean translucent washes with a light paper grain, thin warm-brown contour lines, soft light from the upper left, bright limited palette of leaf green, warm red, honey yellow and cream, [tyres and handles] painted dark chestnut brown, no black, no grey, a tiny sprig of green leaves touching its base, everything grouped tightly as one compact shape, fully visible and centered with an empty margin, isolated on a plain pure white background, no shadow, no ground, no text, no logo, no people, no frame

一个[后面绑着木箱的小电动车]，手绘水彩，温柔的绘本画风，正面稍微偏一点的角度，干净透明的薄涂，带一点纸的颗粒，细细的暖棕色轮廓线，光从左上方来，颜色只用叶绿、暖红、蜜黄、奶油色，[轮胎和把手]画成深栗棕色，不要黑色和灰色，脚边挨着一小枝绿叶，所有东西紧紧挨在一起成为一个整体，完整居中，四周留空，纯白背景，不要影子，不要地面，不要文字、标志、人物和边框

整幅画面：
[A cosy neighbourhood bakery shopfront in the morning], hand-painted watercolor illustration in a gentle picture-book style filling the whole picture edge to edge, clean translucent washes with a light paper grain, thin warm-brown contour lines, soft light from the upper left, bright limited palette of leaf green, warm red, honey yellow and cream, the darkest tone is warm chestnut brown, no black, no grey, calm simple composition with one clear subject in the middle, no text, no logo, no people, no border

[清晨街角的一家小面包店]，手绘水彩，温柔的绘本画风，铺满整张画面，干净透明的薄涂，带一点纸的颗粒，细细的暖棕色轮廓线，光从左上方来，颜色只用叶绿、暖红、蜜黄、奶油色，最深只到栗棕色，不要黑色和灰色，构图简单，一个主角放在中间，不要文字、标志、人物和边框
```

- **容易画黑的地方要点名**：轮胎、屏幕、把手、耳机，写明画成深栗棕色，光写“不要黑色”没用。
- **配件要挨着主角**：听诊器搭在药箱上，别各放各的，不然放到台子上像飘着。
- **白色的东西**（白杯子、白衣服）写明“带淡淡的米色阴影”，不然会和背景一起被去掉。
- **不要的东西别写进提示词**：写了 `no red cross`，反而会画出红十字。换成说清楚要什么，例如 `a plain solid red heart sign above the door`；医院别写 `clinic`，写成亮着灯的小店。品牌商标和红十字（受法律保护）画出来了就重画。
- **比喻的颜色会被当真**：`coral heart` 会画成一块珊瑚，写 `solid red heart`。
- **尺寸**：物件画 1024×1024 或 1152×896；画面长边 1200 以上。同一份稿子里的图用同一段提示词，才像一套。
- 工具能出透明底就用透明底 PNG，不能就用纯白底，png、jpg、webp 都行。

**放进去**：图存到工作副本的 `source/media/`，在 `pages.json` 里写路径，再照常打包：

```json
{"layout": "cover", "title": "半小时，\n送到楼下。", "sub": "社区配送站 2026 年度小结。", "art": "media/scooter.png"}
{"layout": "television", "title": "第一家店，\n开在街角。", "image": "media/bakery.png"}
```

打包时会在旁边多出一个 `scooter.cut-….png`，那是去掉底色的版本，不用管。背景不是纯色，或者主角顶到画面边上被切掉了，会停下来告诉你怎么改。

**能放图的 31 种版式**（没有列出的不能放图；“画面的框”是 `image` 的大小，照这个比例画）：

| 版式 | 写在哪、最多几张 | 画面的框（宽×高） |
|---|---|---|
| `cover` | 页面上，1 张 | 698×618 |
| `picture-line` | 页面上，1 张 | 796×656 |
| `stage` | 页面上，1 张 | 437×281 |
| `specimen` | 页面上，1 张 | 592×864 |
| `ticket` | 页面上，1 张 | 440×664 |
| `television` | 页面上，1 张 | 642×433 |
| `newspaper` | 页面上，1 张 | 1083×518、519×210 |
| `photo-line` | `photos` 每项里，5 张 | 314×365、392×360、286×338、350×375 |
| `gallery-wall` | `photos` 每项里，6 张 | 546×386、377×234、148×214、364×224 |
| `comic` | `panels` 每项里，6 张 | 1027×464、498×446、664×446 |
| `cake-stands` | `items` 每项里，5 张 | 320×316 |
| `shopfront` | `items` 每项里，4 张 | 400×290 |
| `bunting` | `pictures` 每项里，3 张 | 355×267、451×340 |
| `hoops` | `items` 每项里，5 张 | 271×271、398×398 |
| `month` | 页面上，1 张 | 802×286 |
| `record` | 页面上，1 张 | 606×514 |
| `quilt` | `names` 每项里，16 张，只能写 `image` | 放标志，整个露出来 |
| `fridge` | 页面上，1 张 | 272×184 |
| `wallpaper` | `sides` 每项里，2 张 | 左 1150×1080、右 1920×1080，铺满整页 |
| `cat-card` | 页面上，1 张，只能写 `image` | 放二维码 |
| `letter-points` | 页面上，1 张 | 300×200 |
| `steps` | `items` 每项里，5 张 | 小图，画物件 |
| `matrix` | `rows.cells` 每项里，9 张 | 小图，画物件 |
| `cycle` | `items` 每项里，4 张 | 小图，画物件 |
| `branches` | `items` 每项里，6 张 | 小图，画物件 |
| `dayparts` | `items` 每项里，5 张 | 小图，画物件 |
| `garden-path` | `items` 每项里，5 张 | 小图，画物件 |
| `mosaic` | `items` 每项里，5 张 | 小图，画物件 |
| `house` | `rooms` 每项里，7 张 | 小图，画物件 |
| `flat-lay` | `items` 每项里，8 张 | 小图，画物件 |
| `postcard` | 页面上，1 张 | 178×218 |

**放完一定看截图**：和旁边主题自带的画摆在一起像不像一套；深色页上物件边上有没有白边；东西是不是立住了，没有飘着。不像就改提示词重画一次，还不行就换回 30 幅里的，或者换一种不放图的版式。

### 没有图也要好看

不会画图、用户也没给图，照样能做好：不用道歉，不要留空框，也别写“此处放图”。

- **一定要图的只有 7 种**：`television`、`photo-line`、`gallery-wall`、`comic`、`shopfront`、`bunting`、`hoops`。没有对得上的图就不用它们。`newspaper` 不放图时别写 `caption`。
- **其余 92 种不给图也是完整的**，画面由版式自己画：`cover` 会配一杯茶，`picture-line` 配一束花或一盏灯，`stage` 在台上放一束花，`steps`、`matrix` 这类会按文字配小图。和内容不搭，就从 30 幅里挑一幅写进 `art`；一幅都不搭，封面用 `warm-door`（一扇开着花的门）、`warm-letter`（一封信）最中性。
- **靠版式撑画面**：图表、流程、大字、原话换着用，一份 10 页的稿子至少六七种版式。

## 视觉

- **颜色**：奶油纸 `#FCF7EC`、浅绿 `#EAF2DB`、浅粉 `#FDE3D5`、浅黄 `#FBF0D8`；深色页是叶绿 `#41663C` 或陶土棕 `#84402A`。字是深棕 `#3A2116`，图形以叶绿、珊瑚红、蜜黄为主。
- **字体**：中文都用霞鹜文楷（`WarmCJK`，只在中文版内嵌）；英文标题、数字和手写小字用 Caveat（`WarmHand`），英文正文用 Instrument Sans（`WarmSans`）。英文版里不能写中文，写了会停下来。
- **动效**：每页进场一次，播完就停在静态画面；图表按数字长出来。
- **鼠标**：一支珊瑚红的水彩小箭头，白边外面一圈细黑线，深浅页都看得清；静态，没有拖尾。移到按钮上、编辑文字时恢复系统指针。图是 `source/parts/cursor.png`（1 倍）和 `cursor-2x.png`（2 倍）。

## 下载 PPTX

- 在浏览器里打开 `index.html`，点播放器上的“下载 PPTX”。没有命令行的导出办法：自己点不了，就把这一步写进交付说明，不要说已经检查过。100 页约 1 分钟、70 MB，十几页的稿子几秒钟。
- **能改的**：全部文字是文本框，线条、卡片是形状；水彩画、照片一样一张图，可以挪、可以右键“更改图片”。例外：`big-word` 那个填了水彩颜色的大字、二维码是图片。
- **图表**：`columns`、`bars`、`ring`、`stacked-bars`、`grouped-columns`、`waterfall` 是 PPT 原生图表，右键“编辑数据”改数字，柱子、圆环和上面的数字跟着变。`stacked-bars` 的合计、`waterfall` 的起止位置是公式，只改自己的数就行；`waterfall` 只改“增减”那一列。`ring` 右边说明里的百分比是普通文字，要自己跟着改。
- **画成东西的图**（`glasses`、`kites`、`sunflowers`、`balloons`、`funnel`、`hundred-squares` 等）是图片加文字：改字可以，改数图不会变，要回到 `pages.json` 改了重新打包、重新下载。标题里写到的数同样不会跟着图表变，交付时提醒用户一句。
- 在 PPTX 里只改数，不要增减行；多一项少一项回到 `pages.json` 改。
- 字体内嵌（中文 10,241 字，含常用繁体和起名用字）；再生僻的字在 PPTX 里会换成电脑自带的字体。
- 进场动效一起带进 PPTX，换成 PPT 自带的动画：放映时翻到哪页就自动播，不用点；编辑时画面是静止的完整页，在“动画”面板里能改能删。原生图表是整张一起展开，网页上是一根接一根。

## 做不到的

- 网页成品里的图表只能改字，改了数字图形不会跟着变：改数要回到 `pages.json` 重新打包，或者下载 PPTX 再改（见上一节）。
- 99 种都不合适时，换个说法或把一页拆成两页，不要往 `slides.html` 里手写页面，打包会覆盖。
