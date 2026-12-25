"""样稿每个版式那一页：[目录里的名字, 那一页自己的标题]。gen.py 生成，别手改。
用处：照着样稿的一页改了内容、却忘了改 nav 时，目录不露出样稿的名字。"""
SAMPLE = {
 "zh": {
  "cover": [
   "封面",
   "年度工作总结"
  ],
  "contents": [
   "目录",
   "目录"
  ],
  "profile": [
   "个人介绍",
   "八年，从销售做到部门负责人"
  ],
  "badge-columns": [
   "岗位职责",
   "我负责的四件事"
  ],
  "summary": [
   "全年摘要",
   "四件事都比去年好"
  ],
  "stat-quilt": [
   "数据看板",
   "一页看全年"
  ],
  "prose": [
   "全年回顾",
   "这一年，先把基本功做扎实"
  ],
  "history": [
   "发展历程",
   "十四年，从一间小染坊开始"
  ],
  "section-spool": [
   "章节过渡 1",
   "全年营收"
  ],
  "revenue-chart": [
   "全年营收与目标",
   "3 月起，每月营收都超过目标"
  ],
  "heatmap": [
   "区域热力图",
   "越到年底，四个区域都卖得越多"
  ],
  "bar-line": [
   "营收和利润率",
   "每一季都比去年高，利润率也跟着涨"
  ],
  "spool-columns": [
   "五年营收",
   "五年时间，营收翻了一倍多"
  ],
  "cumulative-line": [
   "累计新客户",
   "新客户一个月一个月攒，攒到 38 家"
  ],
  "stacked-band": [
   "收入构成",
   "面料占了将近一半"
  ],
  "share-shift": [
   "份额变化",
   "染色服务的份额，五年翻了一倍"
  ],
  "product-table": [
   "产品线明细",
   "十条产品线，代工染整涨得最快"
  ],
  "accordion": [
   "产品介绍",
   "四条主要的面料线"
  ],
  "donut": [
   "客户行业分布",
   "家纺客户最多，将近一半"
  ],
  "woven-table": [
   "分区域对比",
   "四个区域都在涨，华南最快"
  ],
  "multi-area": [
   "各区域走势",
   "四个区域都在涨，华南追得最快"
  ],
  "rank-bars": [
   "前五大客户",
   "前五大客户，占了全年营收的一半多"
  ],
  "funnel": [
   "新客户漏斗",
   "四百条线索，签下三十八家"
  ],
  "stair-numbers": [
   "阶梯数字",
   "新客户，四成是老客户介绍来的"
  ],
  "sankey": [
   "流向图",
   "400 条线索签下 38 家，老客户介绍的最容易成"
  ],
  "bridge": [
   "从营收到利润",
   "1.28 亿营收，落下 2,400 万利润"
  ],
  "budget": [
   "预算与实际",
   "只有原料超了预算，染料涨价多花了 550 万"
  ],
  "gauges": [
   "指标量筒",
   "五项指标，三项超额完成"
  ],
  "rate-rings": [
   "四个比率",
   "四个比率，三个过了九成"
  ],
  "dot-matrix": [
   "点阵占比",
   "每 100 家老客户，91 家今年接着下单"
  ],
  "big-number": [
   "一个大数字",
   "2026 年新调出的颜色"
  ],
  "section-sky": [
   "章节过渡 2",
   "重点成果"
  ],
  "rank-lines": [
   "排名变化",
   "新布“雨后靛”，从第六卖到第一"
  ],
  "bento": [
   "年度亮点",
   "成都这一年：头五个月没签单，年底签了九家"
  ],
  "pinned-notes": [
   "要点清单",
   "今年做对的五件事"
  ],
  "events": [
   "大事记",
   "这一年的六件大事"
  ],
  "hanging-list": [
   "全年工作清单",
   "全年做完的十四件事"
  ],
  "checker-swatches": [
   "新品布样",
   "今年推出三十一种新布卖得最好的是这四种"
  ],
  "case": [
   "客户案例",
   "青禾家纺六周上线，退货少了三成"
  ],
  "feature": [
   "杂志长文",
   "从一张桌子，到九个客户"
  ],
  "quote": [
   "客户评价",
   "客户说得最多的，是不用返工了"
  ],
  "logo-wall": [
   "合作伙伴",
   "一起合作的十二个品牌"
  ],
  "likert": [
   "客户满意度",
   "客户最满意打样速度，最不满意价格"
  ],
  "honors": [
   "荣誉",
   "今年拿到的三块牌子"
  ],
  "photo-panes": [
   "图片展示",
   "这一年，做了这些布"
  ],
  "full-photo": [
   "满版照片",
   "一根线织成一匹布，要过二十多道工序"
  ],
  "before-after": [
   "前后对比",
   "三件事，换了做法"
  ],
  "image-story": [
   "左图右文",
   "一缸蓝，染三遍"
  ],
  "arch-steps": [
   "工作流程",
   "一张订单，十四天走完"
  ],
  "cycle": [
   "工作循环",
   "每个月都这样转一圈"
  ],
  "hub": [
   "中心辐射",
   "围着客户，做好六件事"
  ],
  "pins": [
   "按期率走势",
   "按期交付，两年提高了 16 个点"
  ],
  "bubbles": [
   "客户分层",
   "老客户稳，新客户涨得快"
  ],
  "personas": [
   "人物画像",
   "三类客户，要的东西不一样"
  ],
  "radar": [
   "能力评估",
   "六项能力，五项比去年强"
  ],
  "rope-team": [
   "团队介绍",
   "三十二个人，拧成一股绳"
  ],
  "branches": [
   "组织分支",
   "一个负责人，三个组"
  ],
  "layers": [
   "分层架构",
   "一张订单，从上到下穿过四层"
  ],
  "photo-wall": [
   "团队照片墙",
   "一起把这一年做成的人"
  ],
  "statement": [
   "一句话",
   "把老客户服务好，新客户会自己来。"
  ],
  "section-dark": [
   "章节过渡 3",
   "问题与改进"
  ],
  "self-review": [
   "自我评价",
   "扎实有余，开拓不够"
  ],
  "folded-corner": [
   "成长与不足",
   "长进了三样，还差两样"
  ],
  "tangle-fix": [
   "问题与改进",
   "三个问题，办法都定了"
  ],
  "fishbone": [
   "原因分析",
   "晚交的订单，原因出在五处"
  ],
  "dumbbell": [
   "指标进步",
   "四个指标，都往前挪了一截"
  ],
  "screen-zoom": [
   "截图展示",
   "排期系统 5 月上线，延期一眼就能看到"
  ],
  "risks": [
   "风险与应对",
   "三个风险，提前绑牢"
  ],
  "risk-matrix": [
   "风险矩阵",
   "六个风险，先防右上角那两个"
  ],
  "versus": [
   "和同行比",
   "和两家同行比，快是我们的长处"
  ],
  "swot": [
   "优势与不足",
   "底子稳，缺的是人手"
  ],
  "venn": [
   "韦恩图",
   "该做的，是三件事的交集"
  ],
  "vertical-quote": [
   "竖排金句",
   "布要一寸一寸地织事要一件一件地做"
  ],
  "section-cones": [
   "章节过渡 4",
   "明年计划"
  ],
  "two-columns": [
   "两栏对照",
   "客户在变，我们也在变"
  ],
  "goal": [
   "明年目标",
   "2027 年，比今年多做 2,200 万元"
  ],
  "motto": [
   "四字方针",
   "明年做事，就四个字"
  ],
  "ring-layers": [
   "目标层级",
   "明年的目标，一层一层往下拆"
  ],
  "quarter-stack": [
   "目标拆到季度",
   "1.5 亿，拆到每个季度"
  ],
  "three-steps": [
   "三步走",
   "明年分三步走"
  ],
  "plan": [
   "明年计划",
   "2027 年四件事，年底前全部完成"
  ],
  "options": [
   "方案对比",
   "数码打样扩产：建议买一台"
  ],
  "duty-matrix": [
   "分工表",
   "四件大事，每件都有一个人负责到底"
  ],
  "gantt": [
   "甘特图",
   "明年八个项目，酒店布草要做满七个月"
  ],
  "status-table": [
   "项目进度",
   "六个重点项目，一个延期"
  ],
  "route": [
   "推进路线",
   "新区域项目，10 月三城正式运营"
  ],
  "board": [
   "任务看板",
   "五个原因，五件事，已经做完两件"
  ],
  "grid": [
   "八件事",
   "明年八件具体的事"
  ],
  "hoop-number": [
   "需要的支持",
   "三件事，需要公司支持"
  ],
  "ribbon": [
   "整页大图",
   "颜色是一遍一遍染深的，客户也是一年一年处出来的。"
  ],
  "qa": [
   "常见问题",
   "大家最常问的三个问题"
  ],
  "questions": [
   "欢迎提问",
   "欢迎提问"
  ],
  "glossary": [
   "附录",
   "附录：名词和数据口径"
  ],
  "closing": [
   "结束",
   "谢谢"
  ],
  "cover-dark": [
   "备选封面 · 深底",
   "年度工作总结"
  ],
  "cover-split": [
   "备选封面 · 左右分屏",
   "年度工作总结"
  ],
  "contents-cards": [
   "备选目录 · 卡片",
   "目录"
  ],
  "contents-list": [
   "备选目录 · 列表",
   "目录"
  ],
  "agenda": [
   "会议议程",
   "年度总结会议程"
  ],
  "contact": [
   "联系方式",
   "保持联系"
  ],
  "quarter-columns": [
   "季度对比",
   "每个季度，都比去年多"
  ],
  "kpi-bars": [
   "指标完成",
   "五项指标，三项超额完成"
  ],
  "ring-wins": [
   "重点成果",
   "十个老客户，九个续了约"
  ],
  "org": [
   "组织架构",
   "一个负责人，三个组"
  ],
  "projects": [
   "重点项目",
   "四个重点项目，人和时间都定了"
  ],
  "knots": [
   "项目时间线",
   "新区域项目，10 月三城正式运营"
  ],
  "todo": [
   "行动清单",
   "五个原因，五件事，一季度做完"
  ],
  "duties": [
   "岗位职责",
   "我负责的四件事"
  ],
  "dashboard": [
   "数据看板",
   "一页看全年"
  ],
  "products": [
   "产品介绍",
   "四条主要的面料线"
  ],
  "points": [
   "要点清单",
   "今年做对的五件事"
  ],
  "long-list": [
   "全年工作清单",
   "全年做完的十四件事"
  ],
  "swatches": [
   "新品布样",
   "今年推出 31 种新布，卖得最好的是这四种"
  ],
  "photos": [
   "图片展示",
   "这一年，做了这些布"
  ],
  "flow": [
   "工作流程",
   "一张订单，十四天走完"
  ],
  "strengths-gaps": [
   "成长与不足",
   "长进了三样，还差两样"
  ],
  "screenshot": [
   "截图展示",
   "排期系统 5 月上线，延期一眼就能看到"
  ],
  "pyramid": [
   "目标层级",
   "明年的目标，一层一层往下拆"
  ],
  "needs": [
   "需要的支持",
   "三件事，需要公司支持"
  ],
  "multi-line": [
   "各区域走势",
   "四个区域都在涨，华南追得最快"
  ]
 },
 "en": {
  "cover": [
   "Cover",
   "Annual Review"
  ],
  "contents": [
   "Contents",
   "Contents"
  ],
  "profile": [
   "About Me",
   "Eight years, from sales to team lead"
  ],
  "badge-columns": [
   "My Role",
   "My four responsibilities"
  ],
  "summary": [
   "Year in Brief",
   "All four numbers beat last year"
  ],
  "stat-quilt": [
   "Dashboard",
   "The year on one page"
  ],
  "prose": [
   "Year in Review",
   "Getting the basics right"
  ],
  "history": [
   "Our History",
   "Fourteen years, from one small dye shop"
  ],
  "section-spool": [
   "Section 1",
   "Revenue"
  ],
  "revenue-chart": [
   "Revenue vs Target",
   "Above target every month since March"
  ],
  "heatmap": [
   "Regional Heatmap",
   "Every region sold more towards year-end"
  ],
  "bar-line": [
   "Revenue and Margin",
   "Revenue grew, and so did our margin"
  ],
  "spool-columns": [
   "Five-Year Revenue",
   "Revenue has more than doubled in five years"
  ],
  "cumulative-line": [
   "New Clients Over the Year",
   "38 new clients, one month at a time"
  ],
  "stacked-band": [
   "Revenue Mix",
   "Fabric brings in almost half"
  ],
  "share-shift": [
   "Share Shift",
   "Dyeing services doubled their share in five years"
  ],
  "product-table": [
   "Product Lines",
   "Ten product lines; contract dyeing grew fastest"
  ],
  "accordion": [
   "Product Showcase",
   "Our four main fabric lines"
  ],
  "donut": [
   "Clients by Industry",
   "Home textiles: nearly half our clients"
  ],
  "woven-table": [
   "By Region",
   "South China grew fastest"
  ],
  "multi-area": [
   "Regions Over Time",
   "All four regions growing; the South is catching up fastest"
  ],
  "rank-bars": [
   "Top Five Clients",
   "Top five clients bring in over half"
  ],
  "funnel": [
   "New Client Funnel",
   "400 leads became 38 clients"
  ],
  "stair-numbers": [
   "Stepped Numbers",
   "Four in ten new clients came through referrals"
  ],
  "sankey": [
   "Flow Chart",
   "400 leads became 38 clients; referrals convert best"
  ],
  "bridge": [
   "Revenue to Profit",
   "From ¥128M revenue to ¥24M profit"
  ],
  "budget": [
   "Budget vs Actual",
   "Only materials ran over: dyes cost ¥5.5M more"
  ],
  "gauges": [
   "Target Gauges",
   "Five targets, three beaten"
  ],
  "rate-rings": [
   "Four Rates",
   "Four rates, three above 90%"
  ],
  "dot-matrix": [
   "Dot Matrix",
   "Of every 100 clients, 91 ordered again this year"
  ],
  "big-number": [
   "One Big Number",
   "New colours mixed in 2026"
  ],
  "section-sky": [
   "Section 2",
   "Results"
  ],
  "rank-lines": [
   "Rank Changes",
   "Rain Indigo started sixth and finished first"
  ],
  "bento": [
   "Highlights",
   "Chengdu: no orders for five months, then nine clients"
  ],
  "pinned-notes": [
   "Key Points",
   "Five things we got right"
  ],
  "events": [
   "Milestones",
   "Six milestones"
  ],
  "hanging-list": [
   "Everything We Finished",
   "Fourteen things we finished"
  ],
  "checker-swatches": [
   "New Fabrics",
   "31 new fabrics this year; these four sold best"
  ],
  "case": [
   "Client Case",
   "Live in six weeks, returns down 31%"
  ],
  "feature": [
   "Feature Story",
   "From one desk to nine clients"
  ],
  "quote": [
   "Client Quote",
   "What clients say most: no more rework"
  ],
  "logo-wall": [
   "Partners",
   "Twelve brands we work with"
  ],
  "likert": [
   "Client Satisfaction",
   "Clients rate sampling speed highest, price lowest"
  ],
  "honors": [
   "Awards",
   "Three awards this year"
  ],
  "photo-panes": [
   "Photos",
   "What we wove this year"
  ],
  "full-photo": [
   "Full-Bleed Photo",
   "From one thread to a bolt of cloth takes more than twenty steps"
  ],
  "before-after": [
   "Before and After",
   "What we now do differently"
  ],
  "image-story": [
   "Image and Text",
   "One vat, three dips"
  ],
  "arch-steps": [
   "Process",
   "One order, start to finish"
  ],
  "cycle": [
   "Work Cycle",
   "The same loop, every month"
  ],
  "hub": [
   "Hub and Spokes",
   "Six things we do around every client"
  ],
  "pins": [
   "On-Time Trend",
   "On-time delivery up 16 points"
  ],
  "bubbles": [
   "Client Tiers",
   "Old clients hold steady, new ones grow fast"
  ],
  "personas": [
   "Personas",
   "Three kinds of client, three different needs"
  ],
  "radar": [
   "Capabilities",
   "Six capabilities, five stronger"
  ],
  "rope-team": [
   "Team",
   "Thirty-two people, one rope"
  ],
  "branches": [
   "Team Branches",
   "One lead, three teams"
  ],
  "layers": [
   "Layered Stack",
   "One order passes down through four layers"
  ],
  "photo-wall": [
   "Team Photos",
   "The people behind this year"
  ],
  "statement": [
   "Statement",
   "Serve the clients we have. New ones will follow."
  ],
  "section-dark": [
   "Section 3",
   "Problems"
  ],
  "self-review": [
   "Self-Review",
   "Solid, but not bold enough"
  ],
  "folded-corner": [
   "Strengths and Gaps",
   "Three gains, two gaps"
  ],
  "tangle-fix": [
   "Problems and Fixes",
   "Three problems, each with a fix"
  ],
  "fishbone": [
   "Root Causes",
   "Why 14% of orders shipped late"
  ],
  "dumbbell": [
   "Metrics Improved",
   "Four metrics, all moved up"
  ],
  "screen-zoom": [
   "Screenshot",
   "Since May, every delay shows up at a glance"
  ],
  "risks": [
   "Risks",
   "Three risks, tied down early"
  ],
  "risk-matrix": [
   "Risk Matrix",
   "Six risks: guard the top-right two first"
  ],
  "versus": [
   "Versus Rivals",
   "Against two rivals, speed is our edge"
  ],
  "swot": [
   "SWOT",
   "A steady base, short of hands"
  ],
  "venn": [
   "Venn Diagram",
   "What we should do sits where three things meet"
  ],
  "vertical-quote": [
   "Vertical Quote",
   "Cloth is woven an inch at a time, and work is done one job at a time."
  ],
  "section-cones": [
   "Section 4",
   "2027 Plan"
  ],
  "two-columns": [
   "Side by Side",
   "Clients are changing, and so are we"
  ],
  "goal": [
   "2027 Target",
   "¥22M more than this year"
  ],
  "motto": [
   "Four Words",
   "Next year in four words"
  ],
  "ring-layers": [
   "Goal Layers",
   "Next year’s target, layer by layer"
  ],
  "quarter-stack": [
   "Quarterly Targets",
   "¥150M, split by quarter"
  ],
  "three-steps": [
   "Three Steps",
   "Three steps next year"
  ],
  "plan": [
   "2027 Plan",
   "Four goals, all done by year-end"
  ],
  "options": [
   "Options",
   "More sampling capacity: we recommend buying one"
  ],
  "duty-matrix": [
   "Who Does What",
   "Four big jobs, each with one owner"
  ],
  "gantt": [
   "Gantt Chart",
   "Eight projects; hotel linen runs longest"
  ],
  "status-table": [
   "Project Status",
   "Six key projects, one behind"
  ],
  "route": [
   "Route Map",
   "New cities: all three open in October"
  ],
  "board": [
   "Action Board",
   "Five causes, five actions, two already done"
  ],
  "grid": [
   "Eight Steps",
   "Eight concrete steps for next year"
  ],
  "hoop-number": [
   "Support Needed",
   "Three things we need from the company"
  ],
  "ribbon": [
   "Full-Page Image",
   "Colour deepens one dip at a time. So does a client, one year at a time."
  ],
  "qa": [
   "FAQ",
   "Three questions we hear most"
  ],
  "questions": [
   "Questions",
   "Questions?"
  ],
  "glossary": [
   "Appendix",
   "Appendix: terms and data"
  ],
  "closing": [
   "Closing",
   "Thank you"
  ],
  "cover-dark": [
   "Alt Cover: Dark",
   "Annual Review"
  ],
  "cover-split": [
   "Alt Cover: Split",
   "Annual Review"
  ],
  "contents-cards": [
   "Alt Contents: Cards",
   "Contents"
  ],
  "contents-list": [
   "Alt Contents: List",
   "Contents"
  ],
  "agenda": [
   "Agenda",
   "Annual review meeting"
  ],
  "contact": [
   "Contact",
   "Keep in touch"
  ],
  "quarter-columns": [
   "Quarter by Quarter",
   "Every quarter beat last year"
  ],
  "kpi-bars": [
   "Targets Met",
   "Five targets, three beaten"
  ],
  "ring-wins": [
   "Key Results",
   "Nine in ten clients renewed"
  ],
  "org": [
   "Organization",
   "One lead, three teams"
  ],
  "projects": [
   "Key Projects",
   "Four key projects, each with an owner and a date"
  ],
  "knots": [
   "Timeline",
   "New cities: all three open in October"
  ],
  "todo": [
   "Action List",
   "Five causes, five actions, done in Q1"
  ],
  "duties": [
   "My Role",
   "The four things I am responsible for"
  ],
  "dashboard": [
   "Dashboard",
   "The year on one page"
  ],
  "products": [
   "Product Showcase",
   "Our four main fabric lines"
  ],
  "points": [
   "Key Points",
   "Five things we got right"
  ],
  "long-list": [
   "Everything We Finished",
   "Fourteen things we finished this year"
  ],
  "swatches": [
   "New Fabrics",
   "31 new fabrics this year; these four sold best"
  ],
  "photos": [
   "Photos",
   "What we wove this year"
  ],
  "flow": [
   "Process",
   "One order, fourteen days"
  ],
  "strengths-gaps": [
   "Strengths and Gaps",
   "Three things I learned, two I still lack"
  ],
  "screenshot": [
   "Screenshot",
   "Since May, every delay shows up at a glance"
  ],
  "pyramid": [
   "Goal Pyramid",
   "Next year’s target, layer by layer"
  ],
  "needs": [
   "Support Needed",
   "Three things we need from the company"
  ],
  "multi-line": [
   "Regions Over Time",
   "All four regions growing; the South is catching up fastest"
  ]
 }
}
# 每个版式里写文字的地方（样稿那一页同一处是字符串）。这些地方写成了数字，打包时当成文字。gen.py 生成，别手改。
TEXT = {
 "accordion": [
  "items[].name",
  "items[].text",
  "items[].value",
  "main.name",
  "main.text",
  "main.value",
  "title"
 ],
 "agenda": [
  "date.day",
  "date.hours",
  "date.month",
  "date.weekday",
  "header[]",
  "items[].kind",
  "items[].time",
  "items[].topic",
  "items[].who",
  "place",
  "title"
 ],
 "arch-steps": [
  "items[].name",
  "items[].time",
  "key",
  "title",
  "value"
 ],
 "badge-columns": [
  "items[].badge",
  "items[].name",
  "items[].text",
  "title"
 ],
 "bar-line": [
  "categories[]",
  "chart_name",
  "groups[]",
  "note",
  "series[]",
  "title"
 ],
 "before-after": [
  "items[].after",
  "items[].before",
  "labels[]",
  "title"
 ],
 "bento": [
  "items[].style",
  "items[].text",
  "items[].value",
  "title"
 ],
 "big-number": [
  "kicker",
  "text",
  "unit",
  "value"
 ],
 "board": [
  "columns[].items[].name",
  "columns[].items[].text",
  "columns[].name",
  "note",
  "title"
 ],
 "branches": [
  "lead.name",
  "lead.text",
  "teams[].lead",
  "teams[].members[].name",
  "teams[].name",
  "title"
 ],
 "bridge": [
  "categories[]",
  "chart_name",
  "formats.base",
  "formats.minus",
  "note",
  "side.text",
  "side.value",
  "title"
 ],
 "bubbles": [
  "chart_name",
  "items[].name",
  "labels[]",
  "note",
  "title",
  "x_label"
 ],
 "budget": [
  "header[]",
  "items[].name",
  "legend[]",
  "note",
  "title"
 ],
 "case": [
  "facts[].text",
  "facts[].value",
  "text",
  "title"
 ],
 "checker-swatches": [
  "items[].kind",
  "items[].name",
  "items[].value",
  "title"
 ],
 "closing": [
  "byline",
  "text",
  "title"
 ],
 "contact": [
  "codes[].label",
  "line",
  "text",
  "title"
 ],
 "contents": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "contents-cards": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "contents-list": [
  "items[].name",
  "items[].text",
  "page_label",
  "title"
 ],
 "cover": [
  "byline",
  "subtitle",
  "title"
 ],
 "cover-dark": [
  "byline",
  "kicker",
  "subtitle",
  "title"
 ],
 "cover-split": [
  "byline",
  "kicker",
  "subtitle",
  "title"
 ],
 "cumulative-line": [
  "categories[]",
  "chart_name",
  "label",
  "note",
  "previous_label",
  "previous_name",
  "title"
 ],
 "cycle": [
  "center",
  "items[].name",
  "items[].text",
  "note",
  "title"
 ],
 "dashboard": [
  "cards[].change",
  "cards[].name",
  "cards[].value",
  "months[]",
  "note",
  "title"
 ],
 "donut": [
  "categories[]",
  "center.text",
  "center.value",
  "chart_name",
  "note",
  "notes[].text",
  "notes[].value",
  "title"
 ],
 "dot-matrix": [
  "hero.text",
  "hero.unit",
  "hero.value",
  "items[].name",
  "items[].value",
  "note",
  "text",
  "title"
 ],
 "dumbbell": [
  "chart_name",
  "items[].name",
  "labels[]",
  "legend[]",
  "title"
 ],
 "duties": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "duty-matrix": [
  "items[].lead",
  "items[].name",
  "items[].support[]",
  "items[].text",
  "labels.lead",
  "labels.support",
  "people[].name",
  "title"
 ],
 "events": [
  "items[].day",
  "items[].name",
  "items[].tag",
  "items[].text",
  "items[].unit",
  "title"
 ],
 "feature": [
  "kicker",
  "lead",
  "paragraphs[]",
  "quote",
  "title",
  "who"
 ],
 "fishbone": [
  "head.text",
  "head.value",
  "items[].name",
  "items[].text",
  "title"
 ],
 "flow": [
  "items[].name",
  "items[].time",
  "title"
 ],
 "folded-corner": [
  "gaps[].name",
  "gaps[].text",
  "labels[]",
  "strengths[].name",
  "strengths[].text",
  "title"
 ],
 "full-photo": [
  "caption",
  "title"
 ],
 "funnel": [
  "items[].name",
  "rate",
  "title"
 ],
 "gantt": [
  "items[].name",
  "key",
  "months[]",
  "note",
  "quarters[]",
  "title",
  "unit"
 ],
 "gauges": [
  "items[].name",
  "items[].text",
  "note",
  "target.name",
  "target.text",
  "title"
 ],
 "glossary": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "goal": [
  "items[].text",
  "items[].value",
  "title",
  "value"
 ],
 "grid": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "hanging-list": [
  "columns[].items[].name",
  "columns[].items[].when",
  "columns[].name",
  "title",
  "unit"
 ],
 "heatmap": [
  "columns[]",
  "note",
  "rows[].name",
  "title",
  "total"
 ],
 "history": [
  "items[].text",
  "title"
 ],
 "honors": [
  "items[].name",
  "items[].text",
  "title",
  "unit",
  "value"
 ],
 "hoop-number": [
  "items[].name",
  "items[].text",
  "items[].value",
  "main.name",
  "main.text",
  "main.value",
  "title"
 ],
 "hub": [
  "center",
  "items[].name",
  "items[].text",
  "key",
  "title"
 ],
 "image-story": [
  "facts[].text",
  "facts[].value",
  "paragraphs[]",
  "title"
 ],
 "knots": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "kpi-bars": [
  "chart_name",
  "items[].name",
  "labels[]",
  "note",
  "title"
 ],
 "layers": [
  "items[].name",
  "items[].parts[]",
  "path[]",
  "side.text",
  "side.value",
  "text",
  "title"
 ],
 "likert": [
  "chart_name",
  "items[].name",
  "note",
  "scale[]",
  "title"
 ],
 "logo-wall": [
  "names[]",
  "new[]",
  "tag.note",
  "tag.tag",
  "title"
 ],
 "long-list": [
  "items[].name",
  "items[].when",
  "note",
  "title"
 ],
 "motto": [
  "items[].name",
  "items[].text",
  "items[].word",
  "title"
 ],
 "multi-area": [
  "categories[]",
  "chart_name",
  "groups[]",
  "key",
  "note",
  "series[].name",
  "title"
 ],
 "multi-line": [
  "categories[]",
  "chart_name",
  "groups[]",
  "key",
  "note",
  "series[].name",
  "title"
 ],
 "needs": [
  "items[].name",
  "items[].text",
  "items[].value",
  "title"
 ],
 "options": [
  "items[].label",
  "items[].name",
  "items[].points[]",
  "items[].unit",
  "items[].value",
  "key",
  "key_label",
  "note",
  "title"
 ],
 "org": [
  "groups[].members[]",
  "groups[].name",
  "groups[].unit",
  "head.name",
  "head.text",
  "title"
 ],
 "personas": [
  "items[].meta",
  "items[].name",
  "items[].pains[]",
  "items[].quote",
  "items[].wants[]",
  "labels[]",
  "title"
 ],
 "photo-panes": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "photo-wall": [
  "note",
  "people[].name",
  "people[].role",
  "title"
 ],
 "photos": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "pinned-notes": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "pins": [
  "categories[]",
  "chart_name",
  "note",
  "series",
  "title"
 ],
 "plan": [
  "items[].goal",
  "items[].name",
  "note",
  "title"
 ],
 "points": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "product-table": [
  "header[]",
  "note",
  "rows[].name",
  "title",
  "total"
 ],
 "products": [
  "items[].name",
  "items[].value",
  "key",
  "text",
  "title"
 ],
 "profile": [
  "facts[].text",
  "facts[].value",
  "paragraphs[]",
  "person.name",
  "person.role",
  "person.since",
  "title"
 ],
 "projects": [
  "items[].name",
  "items[].owner",
  "items[].when",
  "labels[]",
  "title",
  "unit"
 ],
 "prose": [
  "lead",
  "paragraphs[]",
  "title"
 ],
 "pyramid": [
  "items[].text",
  "items[].value",
  "title"
 ],
 "qa": [
  "items[].answer",
  "items[].question",
  "title"
 ],
 "quarter-columns": [
  "categories[]",
  "chart_name",
  "note",
  "series[]",
  "title"
 ],
 "quarter-stack": [
  "categories[]",
  "chart_name",
  "series[]",
  "title",
  "total"
 ],
 "questions": [
  "text",
  "title"
 ],
 "quote": [
  "quote",
  "role",
  "title",
  "who"
 ],
 "radar": [
  "axes[]",
  "chart_name",
  "note",
  "notes[].text",
  "notes[].value",
  "series[]",
  "title"
 ],
 "rank-bars": [
  "categories[]",
  "chart_name",
  "note",
  "title",
  "total.text"
 ],
 "rank-lines": [
  "items[].name",
  "items[].text",
  "note",
  "periods[]",
  "title"
 ],
 "rate-rings": [
  "chart_name",
  "items[].name",
  "key_note",
  "note",
  "text",
  "title"
 ],
 "revenue-chart": [
  "months[]",
  "note",
  "series",
  "target",
  "text",
  "title",
  "value"
 ],
 "ribbon": [
  "title"
 ],
 "ring-layers": [
  "core.text",
  "core.value",
  "items[].name",
  "items[].text",
  "title"
 ],
 "ring-wins": [
  "items[].text",
  "items[].value",
  "text",
  "title"
 ],
 "risk-matrix": [
  "action_label",
  "axes[]",
  "columns[]",
  "items[].action",
  "items[].impact",
  "items[].likelihood",
  "items[].name",
  "note",
  "rows[]",
  "title"
 ],
 "risks": [
  "items[].action",
  "items[].cause",
  "items[].name",
  "title"
 ],
 "rope-team": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "route": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "sankey": [
  "key.outcome",
  "key.source",
  "note",
  "outcomes[].name",
  "sources[].name",
  "text",
  "title"
 ],
 "screen-zoom": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "screenshot": [
  "items[].name",
  "items[].text",
  "title"
 ],
 "section-cones": [
  "text",
  "title"
 ],
 "section-dark": [
  "text",
  "title"
 ],
 "section-sky": [
  "text",
  "title"
 ],
 "section-spool": [
  "text",
  "title"
 ],
 "self-review": [
  "items[].name",
  "items[].text",
  "text",
  "title"
 ],
 "share-shift": [
  "categories[]",
  "key",
  "note",
  "series[].name",
  "title"
 ],
 "spool-columns": [
  "categories[]",
  "chart_name",
  "note",
  "title"
 ],
 "stacked-band": [
  "chart_name",
  "items[].name",
  "note",
  "text",
  "title"
 ],
 "stair-numbers": [
  "items[].name",
  "note",
  "title",
  "total.text",
  "total.unit",
  "total.value"
 ],
 "stat-quilt": [
  "cards[].change",
  "cards[].name",
  "cards[].value",
  "months[]",
  "note",
  "title"
 ],
 "statement": [
  "text",
  "title"
 ],
 "status-table": [
  "header[]",
  "items[].due",
  "items[].name",
  "items[].owner",
  "items[].state",
  "note",
  "states.done",
  "states.late",
  "states.on",
  "title"
 ],
 "strengths-gaps": [
  "gaps[].name",
  "gaps[].text",
  "labels[]",
  "strengths[].name",
  "strengths[].text",
  "title"
 ],
 "summary": [
  "items[].name",
  "items[].text",
  "items[].value",
  "title"
 ],
 "swatches": [
  "items[].kind",
  "items[].name",
  "items[].value",
  "title"
 ],
 "swot": [
  "items[].name",
  "items[].points[]",
  "title"
 ],
 "tangle-fix": [
  "items[].fix",
  "items[].problem",
  "title"
 ],
 "three-steps": [
  "items[].name",
  "items[].text",
  "items[].when",
  "title"
 ],
 "todo": [
  "header[]",
  "items[].cause",
  "items[].name",
  "items[].owner",
  "items[].when",
  "note",
  "title"
 ],
 "two-columns": [
  "columns[].heading",
  "columns[].name",
  "columns[].paragraphs[]",
  "title"
 ],
 "venn": [
  "center",
  "items[].name",
  "items[].text",
  "text",
  "title"
 ],
 "versus": [
  "items[].best",
  "items[].name",
  "items[].values[]",
  "note",
  "players[]",
  "title"
 ],
 "vertical-quote": [
  "first",
  "second",
  "who"
 ],
 "woven-table": [
  "header[]",
  "rows[].name",
  "rows[].reason",
  "title"
 ]
}
