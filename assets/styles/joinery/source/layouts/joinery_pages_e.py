# -*- coding: utf-8 -*-
"""Joinery layouts 50–74: charts made of wooden objects, maps, calendars, schedules, funnels, and the classic frameworks."""
from joinery_core import *
VAL = F('num', '数值', 0)

@layout('pencils', '3–12 个时期或类别的柱状图：木铅笔越长数越大，最大的是红色', 'as-penciled', title=TL, sub=F('text', '说明，写清单位和总数，可用 {total}、{max}、{max_name}', opt=True), items=F('list', '从左到右', 3, 12, dict(name=F('text', '底下的名称，越短越好'), value=VAL)))
def pencils(c, p):
    I = p['items']; totals(c, I); return scene(c, p, 'as-pen51', alt2(c, I, '木铅笔越长，数越大', 'The longer the pencil, the larger the number'), CHART(51)+rows(I, 'as-pen', lambda q, i: el('h3', num(q['value']))+el('p', q['name']), V))

@layout('staircase', '总数是怎么凑出来的：2–8 笔有加有减，一级级木台阶，最右边是合计', 'as-climbed', title=TL, sub=F('text', '说明，写清单位，可用 {total}', opt=True), items=F('list', '每一笔，减的写负数', 2, 8, dict(name=NM, value=F('num', '加多少，减的写负数'))), total=F('text', '合计那一块底下写什么'))
def staircase(c, p):
    I = p['items']; s = r4(sum(q['value'] for q in I)); c.facts.update(total=num(s)); at = 0
    for i, q in enumerate(I):
        at += q['value']
        if at < -1e-9: c.stop(f'after items[{i+1}] the running total is {num(r4(at))}; it cannot go below zero. Put the additions first')
    return scene(c, p, 'as-climb52', alt2(c, I, '一级级往上的木台阶，最右边是合计', 'Wooden steps that lead up to the total on the right'), CHART(52)+rows(I, 'as-inc', lambda q, i: el('h3', sign(q['value']) if q['value'] else '0')+el('p', q['name']), V)+f'<div class="as-inc sum">{el("h3", num(s))}{el("p", p["total"])}</div>')

@layout('xylophone', '3–8 项从多到少排名：木琴的琴键从长到短，第一名是红色', 'as-ranked', title=TL, sub=F('text', '说明，写清单位，可用 {total}、{max}、{max_name}', opt=True), items=F('list', '顺序随便写，程序从大到小排', 3, 8, dict(name=NM, value=VAL)))
def xylophone(c, p):
    I = sorted(p['items'], key=lambda q: -q['value']); totals(c, I); return scene(c, p, 'as-xylo53', alt2(c, I, '一架木琴，琴键从上到下越来越短', 'A xylophone whose bars get shorter from top to bottom'), CHART(53)+rows(I, 'as-rank', lambda q, i: el('h3', q['name'])+el('p', num(q['value'])), V))

@layout('yarn-board', '1–3 条走势线放在一起比：木钉板上绕着棉绳，最要紧的是红绳', 'as-strung', title=TL, sub=F('text', '说明，写清单位', opt=True), points=F('texts', '横轴上的每一格，从左到右', 2, 12), items=F('list', '每条线，红的写第一个', 1, 3, dict(name=NM, values=F('nums', '每一格的数'))))
def yarn_board(c, p):
    I = p['items']; n = len(p['points']); same_length(c, I, 'values', n, 'points')
    return scene(c, p, 'as-yarn54', (joint([f'{q["name"]} {num(q["values"][0])} → {num(q["values"][-1])}' for q in I], True),)*2, CHART(54)+rows(I, 'as-strand', lambda q, i: el('h3', q['name'])+el('span', num(q['values'][0]), ' class="from"')+el('p', num(q['values'][-1])), lambda q, i: f' data-m="{("red", "ivory", "wood")[i]}" style="--v:{" ".join(raw(v) for v in q["values"])}"')+'<div class="as-xs54">'+''.join(el('span', t) for t in p['points'])+'</div>')

@layout('hundred', '一百个里有几个：一百个木头小人分成 2–5 种，加起来正好 100', 'as-hundred', title=TL, sub=SB, items=F('list', '每一种，最多的写第一个', 2, 5, dict(name=NM, value=F('num', '一百个里有几个，写整数', 0, 100))), shape=F('one', '不是人就写 peg，换成木桩', of=['people', 'peg'], opt=True))
def hundred(c, p):
    I = p['items']; s = sum(whole(c, 'items.value', q['value']) for q in I)
    if s != 100: c.stop(f'the values add up to {s}, not 100. Turn the real counts into "how many out of 100" first')
    return scene(c, p, 'as-crowd55', alt2(c, I, '一百个木头小人', 'One hundred little wooden people'), CHART(55)+rows(I, 'as-part', lambda q, i: el('h3', num(q['value']))+el('p', q['name']), V), attrs=' data-kind="peg"' if p.get('shape') == 'peg' else '')

@layout('kitchen-scale', '一个指标离目标还差多少：木头台秤，红针指现在，蓝钉标目标', 'as-weighed', title=TL, sub=SB, value=F('num', '现在多少', 0), goal=F('num', '目标多少', 0), unit=F('text', '单位，如 公斤、%', opt=True), name=F('text', '“现在”那个数下面的话，如 公斤，已经收回来'), goal_text=F('text', '目标下面的话，如 今年的目标'), gap_text=F('text', '差多少下面的话，不写就是“还差”', opt=True), load=F('one', '秤盘里放什么：wood 旧木板（不写就是它），none 空着', of=['wood', 'none'], opt=True))
def kitchen_scale(c, p):
    v, g = p['value'], p['goal']; d = r4(abs(g-v)); u = p.get('unit') or ''; w = lambda x: num(x)+(u if not u or u[0] in '%％°' else ' '+u); c.facts.update(value=w(v), goal=w(g), gap=w(d))
    if g <= 0: c.stop('"goal" must be more than 0')
    return scene(c, p, 'as-dial56', (f'一台木头台秤，红针指着 {w(v)}，目标 {w(g)}', f'A wooden scale: the red needle is at {w(v)}, the goal is {w(g)}'), CHART(56)+f'<div class="as-read">{el("h3", num(v))}{el("p", p["name"])}</div><div class="as-aim">{el("h3", w(g))}{el("p", p["goal_text"])}</div><div class="as-lack">{el("h3", w(d))}{el("p", p.get("gap_text") or (c.z("还差", "to go") if v < g else c.z("超过目标", "over the goal")))}</div>', style=f'--v:{raw(v)};--g:{raw(g)}', attrs=' data-load="none"' if p.get('load') == 'none' else '')

@layout('spools', '1–5 样东西各做到百分之几：木线轴绕得越满，做得越多', 'as-reeled', title=TL, sub=SB, items=F('list', '从多到少写最好看', 1, 5, dict(name=NM, value=F('num', '百分之几', 0, 100))))
def spools(c, p): return scene(c, p, 'as-spool57', alt2(c, p['items'], '木线轴，线绕得越满完成得越多', 'Wooden spools; the fuller, the closer to done', '%'), CHART(57)+rows(p['items'], 'as-reel', lambda q, i: el('h3', num(q['value'])+'%')+el('p', q['name']), V))

@layout('shuttles', '两群人或两个时期逐项比：3–7 只木梭子，左半截红、右半截蓝，两头长短就是多少', 'as-shuttled', title=TL, sub=F('text', '说明，写清单位', opt=True), left=F('text', '红的那边是谁'), right=F('text', '蓝的那边是谁'), items=F('list', '从上到下', 3, 7, dict(name=F('text', '比什么'), left=F('num', '红的那边多少', 0), right=F('num', '蓝的那边多少', 0))), unit=F('text', '跟在数后面的单位，如 %，写在说明里更清爽', opt=True))
def shuttles(c, p):
    u = p.get('unit') or ''; w = lambda x: num(x)+(u if not u or u[0] in '%％' else ' '+u); return scene(c, p, 'as-loom58', (joint([f'{q["name"]} {w(q["left"])} / {w(q["right"])}' for q in p['items']], True),)*2, CHART(58)+f'<div class="as-sides">{el("h3", p["left"])}{el("h3", p["right"])}</div>'+rows(p['items'], 'as-duo', lambda q, i: el('h3', q['name'])+el('b', w(q['left']), ' class="a"')+el('b', w(q['right']), ' class="b"'), lambda q, i: f' style="--a:{raw(q["left"])};--b:{raw(q["right"])}"'))

@layout('island', '3–8 个地方各有什么：胶合板叠成的小岛，插着木旗。是示意图，不是真地图', 'as-isled', title=TL, sub=SB, items=F('list', '每个地方', 3, 8, dict(name=NM, text=TX, x=F('num', '岛上从左到右的位置', 0, 100), y=F('num', '从上到下的位置，旗子之间隔开 15 以上', 0, 100))), hot=F('text', '红旗插在哪，写名称；不写就不插红旗', opt=True))
def island(c, p):
    k = c.hot('hot', p, p['items'], -1); return scene(c, p, 'as-isle59', ('一座胶合板叠出来的小岛，插着几面木旗', 'An island of stacked plywood with wooden flags'), rows(p['items'], 'as-spot', NT, lambda q, i: f' style="--x:{raw(q["x"])};--y:{raw(q["y"])}"'+(' data-hot' if i == k else '')))

@layout('calendar', '一个月里哪 1–6 天要记住：木头日历牌，程序自己排星期', 'as-dated', title=TL, year=F('num', '哪一年', 1900, 2200), month=F('num', '哪一月', 1, 12), items=F('list', '要记住的日子', 1, 6, dict(day=F('num', '几号', 1, 31), name=F('text', '不写就是“5 日”', opt=True), text=TX)), hot=F('num', '哪一天刷成红色，写几号；不写就是第一个', opt=True), week=F('one', '一周从哪天开始，不写就是 monday', of=['monday', 'sunday'], opt=True))
def calendar(c, p):
    import calendar as K
    y, m = whole(c, 'year', p['year']), whole(c, 'month', p['month']); last = K.monthrange(y, m)[1]; sun = p.get('week') == 'sunday'; I = p['items']; D = [whole(c, f'items[{i+1}].day', q['day']) for i, q in enumerate(I)]; hot = p.get('hot', D[0])
    if max(D) > last: c.stop(f'there is no day {max(D)} in month {m} of {y}')
    if len(set(D)) < len(D): c.stop('two entries have the same day; join them')
    if hot not in D: c.stop(f'"hot" is {num(hot)}; it must be one of the days: {", ".join(map(str, D))}')
    W = list('一二三四五六日') if c.zh else ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; W = W[-1:]+W[:-1] if sun else W; big = f'{m} 月' if c.zh else K.month_name[m]
    return scene(c, p, 'as-cal60', (f'一块木头日历牌，{y} 年 {m} 月', f'A wooden calendar for {K.month_name[m]} {y}'), f'<div class="as-month">{el("h3", big)}{el("p", f"{y} 年" if c.zh else y)}</div><div class="as-wk60">'+''.join(el('i', w) for w in W)+'</div>'+rows(I, 'as-mark', lambda q, i: el('h3', q.get('name') or (f'{D[i]} 日' if c.zh else f'{K.month_abbr[m]} {D[i]}'))+el('p', q.get('text')), lambda q, i: f' style="--d:{D[i]}" data-c="{"red" if D[i] == hot else "blue"}"'), style=f'--yr:{y};--mo:{m}', attrs=' data-week="sun"' if sun else '')

@layout('tree-rings', '章节页的另一种：满屏年轮，第几章就把第几圈刷成红色', 'as-ringed', title=F('text', '这一章的名字，一行'), number=F('num', '第几章，也就是第几圈', 1, 9), label=F('text', '不写就是“第 5 章”', opt=True), sub=F('text', '一句说明', opt=True))
def tree_rings(c, p):
    n = whole(c, 'number', p['number']); q = dict(p, sub=None); return scene(c, q, 'as-rings61', (f'整页都是一棵树的年轮，从里往外数第 {n} 圈是红色', f'The growth rings of a tree fill the page; ring {n} is red'), el('p', p.get('label') or c.z(f'第 {n} 章', f'Chapter {n}'), ' class="as-nth61"')+el('p', p.get('sub'), ' class="as-sub61"'), style=f'--n:{n}')

@layout('card-rack', '一周或几天怎么安排：3–7 张卡片插在木架上，一天一张', 'as-carded', title=TL, sub=SB, items=F('list', '从左到右', 3, 7, dict(day=F('text', '周几、几号'), value=F('text', '大字，如 30 把；没有数就不写', opt=True), name=F('text', '这天做什么'), text=TX)), hot=F('text', '红卡片是哪天，写 day；不写就没有', opt=True))
def card_rack(c, p):
    k = c.hot('hot', p, [dict(name=q['day']) for q in p['items']], -1); return scene(c, p, 'as-rack62', ('墙上的木头插卡架，一天一张卡片', 'A wooden card rack with one card for each day'), rows(p['items'], 'as-card62', lambda q, i: el('h4', q['day'])+el('strong', q.get('value'))+NT(q, i), HOT(k)))

@layout('sundial', '一天里 3–8 个时刻做什么：半圆的木日晷，影子指着最要紧的时刻', 'as-sunny', title=TL, sub=SB, items=F('list', '从早到晚', 3, 8, dict(time=F('text', '钟点，24 小时制，如 9:30'), text=F('text', '做什么'))), hot=F('text', '影子指着哪个钟点；不写就是第一个', opt=True))
def sundial(c, p):
    I = p['items']; H = []
    for i, q in enumerate(I):
        m = re.fullmatch(r'(\d{1,2})[:：](\d{2})', q['time'])
        if not m or int(m[1]) > 24 or int(m[2]) > 59: c.stop(f'"items[{i+1}].time" is "{q["time"]}"; write it like 9:30 or 14:00')
        H.append(r4(int(m[1])+int(m[2])/60)); q['name'] = q['time']
    if H != sorted(H) or len(set(H)) < len(H): c.stop('the times must go from morning to night, each one only once')
    k = c.hot('hot', p, I, 0); return scene(c, p, 'as-sun63', (f'一只半圆的木日晷，影子指着 {I[k]["time"]}', f'A wooden sundial; its shadow points to {I[k]["time"]}'), rows(I, 'as-hour', lambda q, i: el('h3', q['time'])+el('p', q['text']), lambda q, i: f' style="--t:{raw(H[i])}"'+(' data-hot' if i == k else '')))

@layout('climbing-wall', '4–7 步爬到一个大目标：木头攀岩墙，从左下到右上，最高处插着旗', 'as-scaled', title=TL, items=F('list', '从最低的一步到最高的目标', 4, 7, dict(name=NM, text=TX)))
def climbing_wall(c, p): return scene(c, p, 'as-wall64', ('一面攀岩墙，岩点从左下排到右上，最高处插着一面小旗', 'A climbing wall with holds from lower left to upper right and a flag at the top'), rows(p['items'], 'as-climb', NT))

@layout('marble-run', '3–8 个时刻的高低起伏：木头滚珠轨道，最低或最高的那颗球是红色。满意度、心情、温度都行', 'as-rolled', title=TL, sub=F('text', '说明，写清满分是几', opt=True), items=F('list', '从左到右', 3, 8, dict(name=NM, value=F('num', '数值'))), max=F('num', '满分或最高能到多少'), min=F('num', '最低从多少算起，不写就是 0', opt=True), hot=F('one', '红球给谁：low 最低的（不写就是它），high 最高的', of=['low', 'high'], opt=True), unit=F('text', '跟在数后面的单位，如 %', opt=True))
def marble_run(c, p):
    a, b = p.get('min', 0), p['max']; I = p['items']; u = p.get('unit') or ''
    if b <= a: c.stop('"max" must be larger than "min"')
    for i, q in enumerate(I):
        if not a <= q['value'] <= b: c.stop(f'"items[{i+1}].value" is {num(q["value"])}, outside {num(a)}–{num(b)}; change "max" or "min"')
    lo, hi = min(I, key=lambda q: q['value']), max(I, key=lambda q: q['value']); c.facts.update(low=num(lo['value'])+u, low_name=lo['name'], high=num(hi['value'])+u, high_name=hi['name'])
    return scene(c, p, 'as-track65', alt2(c, I, '一条高高低低的木头滚珠轨道', 'A wooden marble run that goes up and down', u), CHART(65)+rows(I, 'as-beat', lambda q, i: el('h3', num(q['value'])+u)+el('p', q['name']), V), style=(f'--min:{raw(a)};' if a else '')+f'--max:{raw(b)}', attrs=' data-red="high"' if p.get('hot') == 'high' else '')

@layout('fork', '按情况分开处理：木球顺着分岔的槽滚下来，落到 2–5 个格子里', 'as-forked', title=TL, sub=SB, items=F('list', '每种情况', 2, 5, dict(name=F('text', '什么情况'), text=F('text', '怎么办', opt=True))), hot=F('text', '红的那格是哪种，写名称', opt=True))
def fork(c, p): return scene(c, p, 'as-fork66', ('一块木板上刻着分岔的槽，木球落到下面的格子里', 'A board with branching grooves; wooden balls drop into the slots below'), rows(p['items'], 'as-way', NT, HOT(c.hot('hot', p, p['items'], -1))))

@layout('shelf-plan', '几个组同时做什么：多层木架，一层一个组，一件事一块木头', 'as-racked', title=TL, sub=SB, periods=F('texts', '每一格时间，从左到右，如 1 月、2 月', 2, 12), items=F('list', '每个组，从上到下', 2, 5, dict(name=F('text', '组名'), jobs=F('list', '这个组的事，时间不能重叠', 1, 4, dict(name=F('text', '做什么'), start=F('num', '从第几格开始：0 是最左边，1.5 是第二格的中间', 0), end=F('num', '到第几格结束；做满第三格写 3', 0))))), hot=F('text', '哪件事是红色，写它的 name；不写就是最后结束的那件', opt=True))
def shelf_plan(c, p):
    n = len(p['periods']); J = [(a, b, q) for a, g in enumerate(p['items']) for b, q in enumerate(g['jobs'])]; hot = c.hot('hot', p, [q for *_, q in J], max(range(len(J)), key=lambda i: (J[i][2]['end'], J[i][2]['end']-J[i][2]['start']))); H = J[hot][2]; o = ''
    for a, g in enumerate(p['items']):
        last = 0; s = ''
        for b, q in enumerate(g['jobs']):
            f = f'items[{a+1}].jobs[{b+1}]'
            if not q['start'] < q['end'] <= n: c.stop(f'"{f}": start must be before end, and end cannot be past {n} (the number of periods)')
            if q['start'] < last-1e-9: c.stop(f'"{f}" starts before the one in front of it ends')
            last = q['end']; s += f'<div class="as-job67" style="--s:{raw(q["start"])};--e:{raw(q["end"])}"'+(' data-hot' if q is H else f' data-m="{("blue", "ivory", "mid")[(b+(0, 2, 1, 2, 0)[a])%3]}"')+f'>{el("p", q["name"])}</div>'
        o += f'<div class="as-team">{el("h3", g["name"])}{s}</div>'
    return scene(c, p, 'as-shelf67', ('多层木架，一层一个组，一件事一块木头', 'A tall wooden shelf: one level for each team, one block for each job'), '<div class="as-cols">'+''.join(el('span', t) for t in p['periods'])+'</div>'+o)

@layout('funnel', '一步步剩下多少：3–6 层木漏斗，越往下越细，红色标出走到最后一步的比例', 'as-funneled', title=TL, sub=SB, items=F('list', '从上到下，越来越少', 3, 6, dict(name=NM, value=F('num', '有多少', 0))), hot=F('text', '红色标出走到哪一步的比例，写那一步的名称；不写就是最后一步', opt=True))
def funnel(c, p):
    I = p['items']; V_ = [q['value'] for q in I]
    for i in range(1, len(I)):
        if V_[i] > V_[i-1]: c.stop(f'"items[{i+1}].value" ({num(V_[i])}) is larger than the step above it ({num(V_[i-1])}); each step must be the same or smaller')
    if V_[0] <= 0: c.stop('the first step must be more than 0')
    c.facts.update(first=num(V_[0]), last=num(V_[-1]), rate=f'{r1(V_[-1]/V_[0]*100):g}%'); k = c.hot('hot', p, I, len(I)-1)
    if not k: c.stop('"hot" is the first step; nothing comes before it, so it has no percentage')
    return scene(c, p, 'as-funnel68', alt2(c, I, '一只木漏斗，木球从大口进、从细嘴出', 'A wooden funnel with balls going in at the top and out at the tip'), rows(I, 'as-sift', lambda q, i: el('h3', q['name'])+el('b', num(q['value'])), lambda q, i: V(q, i)+(' data-hot' if i == k and i < len(I)-1 else '')))

@layout('swot', '长处、短处、机会、风险：四块木板铺满整页，中间一只蝴蝶榫写标题', 'as-swotted', title=F('text', '写在中间木榫上，两行，每行 3–6 个字'), items=F('list', '左上、右上、左下、右下', 4, 4, dict(name=NM, texts=F('texts', '一条一行', 1, 3))), hot=F('text', '哪一块是红色，写名称；不写就是右上', opt=True))
def swot(c, p): return scene(c, p, 'as-swot69', ('四块木板铺满整页，正中间一只蝴蝶形的木榫', 'Four wooden panels fill the page, held by a butterfly joint in the middle'), rows(p['items'], 'as-quad69', lambda q, i: el('h3', q['name'])+''.join(el('p', t) for t in q['texts']), HOT(c.hot('hot', p, p['items'], 1))))

@layout('pressure', '3–6 股力量从四面挤过来（五力分析、几方压力）：尖头木料顶着中间的木板，越粗越狠', 'as-pressed', title=TL, sub=SB, items=F('list', '从左上起：左边、右边、最后一个从正下方顶上来', 3, 6, dict(name=NM, text=TX, value=F('num', '有多狠，1–5', 1, 5))), hot=F('text', '哪一根换颜色，写名称；不写就是最狠的', opt=True))
def pressure(c, p):
    k = c.hot('hot', p, p['items'], -1); return scene(c, p, 'as-press70', ('几根尖头木料从页面四边顶住中间的木板', 'Pointed timbers press on a board in the middle from every side'), rows(p['items'], 'as-force', NT, lambda q, i: V(q, i)+(' data-hot' if i == k else '')))

ROOMS = dict(partners='左上：谁来帮忙', work='每天做什么', assets='靠什么做', value='正中：客人图什么', care='怎么留住人', shops='在哪儿卖', buyers='右边：卖给谁', cost='左下：钱花在哪', income='右下：钱从哪来')
@layout('toy-house', '生意怎么转起来（商业模式画布）：敞开的木头玩具屋，4–9 间屋子各写一件事', 'as-canvased', title=F('text', '写在红屋顶上'), items=F('list', '每间屋子，不用写满九间', 4, 9, dict(at=F('one', '哪一间：'+'；'.join(f'{k} {v}' for k, v in ROOMS.items()), of=list(ROOMS)), name=F('text', '这间叫什么'), text=F('text', '一句话'), figures=F('texts', '屋里站谁：red、blue、ivory、wood、dark、pale 是小木人，chair 是蓝椅子', 1, 3, opt=True))), hot=F('one', '哪一间是红色；不写就是 value；最下面两个抽屉（cost、income）一直是木色', of=[r for r in ROOMS if r not in ('cost', 'income')], opt=True))
def toy_house(c, p):
    I = p['items']; A = [q['at'] for q in I]; h = p.get('hot') or next((a for a in ['value']+A if a in A and a not in ('cost', 'income')), A[0])
    if len(set(A)) < len(A): c.stop('two entries have the same "at"; each room takes one')
    if h not in A: c.stop(f'"hot" is {h}, but no entry has that "at"')
    for i, q in enumerate(I):
        for g in q.get('figures', []):
            if g not in ('red', 'blue', 'ivory', 'wood', 'dark', 'pale', 'chair'): c.stop(f'"items[{i+1}].figures" has "{g}"; use red, blue, ivory, wood, dark, pale or chair')
    return scene(c, p, 'as-house71', ('一座敞开的木头玩具屋，红屋顶上是标题，每间屋子写一件事', 'An open wooden toy house with the title on the red roof and one point in each room'), rows(I, 'as-cell71', NT, lambda q, i: f' data-at="{q["at"]}"'+(' data-hot' if q['at'] == h else '')+(f' data-fig="{" ".join(q["figures"])}"' if q.get('figures') else '')))

@layout('bridge', '现在到目标还差什么：木头拱桥缺了 1–5 块红板，每块写一样还差的', 'as-bridged', title=TL, start=F('list', '左岸：现在', 1, 1, dict(name=F('text', '如 现在'), value=F('text', '大字，如 30 把'), text=TX)), goal=F('list', '右岸：目标', 1, 1, dict(name=F('text', '如 明年'), value=F('text', '大字，如 60 把'), text=TX)), items=F('list', '缺的每一块板', 1, 5, dict(name=NM, text=TX)))
def bridge(c, p):
    k = lambda q, i: el('h3', q['name'])+el('b', q['value'])+el('p', q.get('text')); return scene(c, p, 'as-bridge72', (f'一座木头拱桥，桥面缺了 {len(p["items"])} 块红板，小木人等着过桥', f'A wooden bridge with {len(p["items"])} red planks missing; a wooden person waits to cross'), rows(p['start'], 'as-bank72', k)+rows(p['goal'], 'as-bank72', k)+rows(p['items'], 'as-gap72', NT), attrs=' data-who="blue"')

@layout('pyramid', '越往上越少、越要紧：3–6 层木塔', 'as-tiered', title=TL, sub=SB, items=F('list', '从塔尖到塔底', 3, 6, dict(name=F('text', '塔上的大字，塔尖那一层要短'), text=F('text', '塔旁边的说明', opt=True))))
def pyramid(c, p): return scene(c, p, 'as-pyramid73', (f'{len(p["items"])} 层木头叠成的尖塔，越往上越小', f'A wooden pyramid of {len(p["items"])} levels'), rows(p['items'], 'as-tier73', NT))

@layout('expanding-rack', '先放开、再收拢（双钻）：拉开的伸缩木衣架，4 段是两个来回，6 段是三个来回', 'as-unfolded', title=TL, sub=SB, items=F('list', '放开、收拢、放开、收拢……', 4, 6, dict(name=NM, value=F('text', '大字，如 40 位', opt=True), text=TX)))
def expanding_rack(c, p):
    if len(p['items']) == 5: c.stop('"items" has 5 entries; this layout takes 4 or 6, each pair is one "open up, then narrow down"')
    return scene(c, p, 'as-rack74', ('一副拉开的伸缩木衣架，放开、收拢，再放开、再收拢', 'An expanding wooden rack that opens and closes, then opens and closes again'), rows(p['items'], 'as-fold74', lambda q, i: el('h3', q['name'])+el('b', q.get('value'))+el('p', q.get('text'))))

@layout('balance', '两边的理由称一称：木天平，每边 1–5 条，越重的木块越厚，重的那边往下沉', 'as-balanced', title=TL, left=F('text', '左盘是什么'), right=F('text', '右盘是什么'), left_items=F('list', '左边的理由', 1, 5, dict(name=F('text', '一句话'), weight=F('num', '有多重，1–3', 1, 3, opt=True))), right_items=F('list', '右边的理由', 1, 5, dict(name=F('text', '一句话'), weight=F('num', '有多重，1–3', 1, 3, opt=True))))
def balance(c, p):
    W = [sum(q.get('weight', 2) for q in p[k]) for k in ('left_items', 'right_items')]; c.facts.update(left_weight=num(W[0]), right_weight=num(W[1])); pan = lambda t, L: f'<div class="as-pan75">{el("h3", t)}'+''.join(el('p', q['name'], f' data-w="{raw(q.get("weight", 2))}"') for q in L)+'</div>'
    return scene(c, p, 'as-balance75', ('一架木天平，两边盘子里放着木块，重的那边往下沉', 'A wooden balance with blocks on both pans; the heavier side sinks'), pan(p['left'], p['left_items'])+pan(p['right'], p['right_items']))
