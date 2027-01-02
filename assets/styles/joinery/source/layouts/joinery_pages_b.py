# -*- coding: utf-8 -*-
"""Joinery layouts 11–20: flows, distributions, progress, causes, stacked shares, scatter, funnel, treemap, ups and downs, histogram."""
import math
from joinery_core import *
from joinery_pages_a import T, S, shares

@layout('bentwood', '东西从哪来、到哪去：2–3 列木块之间用弯木条连着，宽窄就是数量', 'as-bent', title=T, sub=S, columns=F('list', '每一列，从左到右', 2, 3, dict(name=F('text', '列名'), items=F('texts', '这一列的木块名字，从上到下', 2, 4))), flows=F('list', '每一条流向：从左边一列的哪块到右边一列的哪块', 2, 16, dict(source=F('text', '从哪块（写它的名字）'), target=F('text', '到哪块'), value=F('num', '数量', 0))), hot=F('text', '最后一列里刷成红色的那块，不写就是最大的', opt=True))
def bentwood(c, p):
    C = p['columns']; k = len(C); names = [q['items'] for q in C]; where = {}
    for i, L in enumerate(names):
        for j, q in enumerate(L):
            if q in where: c.stop(f'"{q}" appears twice; every block needs its own name')
            where[q] = (i, j)
    F2 = []
    for i, f in enumerate(p['flows']):
        for e in ('source', 'target'):
            if f[e] not in where: c.stop(f'"flows[{i+1}].{e}" is "{f[e]}"'+c.near(f[e], where)+f'; blocks: {", ".join(where)}')
        a, b = where[f['source']], where[f['target']]
        if b[0] != a[0]+1: c.stop(f'"flows[{i+1}]" goes from column {a[0]+1} to column {b[0]+1}; a flow joins one column to the next one on its right')
        if f['value'] > 0: F2.append((a[0], a[1], b[1], f['value']))
    V = []
    for i, L in enumerate(names):
        for j, q in enumerate(L):
            out, inn = sum(f[3] for f in F2 if f[:2] == (i, j)), sum(f[3] for f in F2 if (f[0]+1, f[2]) == (i, j))
            if 0 < i < k-1 and abs(out-inn) > 1e-6: c.stop(f'"{q}" receives {num(inn)} but passes on {num(out)}; what flows in must flow out')
            v = inn if i else out
            if v <= 0: c.stop(f'nothing flows through "{q}"; remove it from "columns" or add its flow')
            V.append((q, i, j, v))
    tot = sum(v for _, i, _, v in V if i == 0); mg = min(76, 190/max(1, max(map(len, names))-1)); unit = min((638-len(L)*20-(len(L)-1)*(mg-20))/tot for L in names); last = [v for v in V if v[1] == k-1]
    h = p.get('hot')
    if h and h not in names[-1]: c.stop(f'"hot" is "{h}"'+c.near(h, names[-1])+f'; it must be a block of the last column: {", ".join(names[-1])}')
    h = h or max(last, key=lambda v: (v[3], -v[2]))[0]; rest = iter(('blue', 'ivory', 'pale')); first = ('pale', 'mid', 'wal', 'ivory'); c.facts.update(total=num(tot), top=h, top_value=num(next(v[3] for v in V if v[0] == h)), top_share=f'{r0(next(v[3] for v in V if v[0] == h)/tot*100)}%')
    o = c.head(p)+'\n <div class="as-stage79 as-flowing">'+c.pic(joint([f'{f["source"]} → {f["target"]} {num(f["value"])}' for f in p['flows']], c.zh)); [c.room(f'columns[{i+1}].name', q['name'], 'sans4', 28, 260) for i, q in enumerate(C)]; o += ''.join(f'<p class="as-head"{ED}>{E(q["name"])}</p>' for q in C)
    for q, i, j, v in V:
        hh = v*unit+20; f = f'columns[{i+1}].items[{j+1}]'; m = first[j] if i == 0 else 'ivory' if i < k-1 else 'red' if q == h else next(rest); st = ''
        if hh < 66: c.stop(f'"{q}" is only {r0(v/tot*100)}% of the total, too thin a block for its name. Merge the small ones into "{c.z("其他", "Other")}"')
        if hh < 150:
            z = c.room(f, q, 'sans6', 30, 250-24-10-12-width(num(v), 'serif6', 64, -.03), c.z(28, 26), why=' beside its number on a thin block')
            if z < c.z(30, 28): st = f';--hf:{z:g}px'
        else: c.room(f, q, 'sans6', c.z(32, 28), 218, 28)
        o += f'<div class="as-node" data-m="{m}" style="--c:{i};--v:{num(v)}{st}"><h3{ED}>{E(q)}</h3><b{ED}>{num(v)}</b></div>'
    return o+''.join(f'<i class="as-flow" style="--c:{a};--a:{b};--b:{d};--v:{num(v)}"></i>' for a, b, d, v in F2)+'</div>'

def scale(lo, hi, most=8):
    """Round ticks that cover lo–hi."""
    for e in range(-3, 9):
        for s in (1, 2, 2.5, 5):
            st = s*10**e; a = 0 if lo <= .45*hi else math.floor(lo/st+1e-9)*st; b = math.ceil(hi/st-1e-9)*st
            if round((b-a)/st) <= most: return [round(a+i*st, 6) for i in range(int(round((b-a)/st))+1)]
def hill(Q, X0, X1, lo, hi):
    """The outline of one hill, as the picture draws it: [(x, height)] with an area of 1."""
    Q = list(Q)
    for k in range(1, 5): Q[k] = max(Q[k], Q[k-1]+.05)
    W = Q[4]-Q[0]; D = [.25/(b-a) for a, b in zip(Q, Q[1:])]; sg = .135*W*math.sqrt(2); F = []
    def sm(t): t = clamp(0, t, 1); return t*t*t*(t*(6*t-15)+10)
    for i in range(121): x = Q[0]+W*i/120; e = [-1]+[math.erf((q-x)/sg) for q in Q[1:4]]+[1]; F.append(sum(d*(e[j+1]-e[j])/2 for j, d in enumerate(D))*sm(i/36)*sm((120-i)/36))
    A = sum(F)*W/120; return [(X0+(Q[0]+W*i/120-lo)/(hi-lo)*(X1-X0), f/A) for i, f in enumerate(F)]
def label_step(I, L, top):
    """How far apart the labels at the right can stand without touching a hillside."""
    n = len(I); st = min(.95, 2.75/n); H = [(hill([q[k] for k in ('min', 'q1', 'median', 'q3', 'max')], 152, 1700, L[0], L[-1]), 912-(.35+i*st)*35.07, st*.72*35.07) for i, q in enumerate(I)]
    room = min((y-t-352)/max(f for _, f in P) for P, y, t in H); low = min([y-f*room-t for P, y, t in H for x, f in P if x > 1232]+[912-140])-14; return (low-top-(104 if n > 3 else 136))/(n-1)
@layout('hills', '2–4 组数据的分布：山越窄越稳定，越靠左越小（用时、价格、误差）', 'as-range', title=T, sub=S, unit=F('text', '单位'), low=F('text', '最小值怎么叫，不写是 最低', opt=True), high=F('text', '最大值怎么叫，不写是 最高', opt=True), items=F('list', '每一组，最后一组是红色的山', 2, 4, dict(name=F('text', '名称'), min=F('num', '最小值', 0), q1=F('num', '从小到大排，四分之一处的数', 0), median=F('num', '中位数', 0), q3=F('num', '四分之三处的数', 0), max=F('num', '最大值', 0))), callout=F('text', '尺子下面的话，用 {diff} 代表第一组和最后一组中位数的差，如 中位用时减少 {diff} 分钟', opt=True))
def hills(c, p):
    I = p['items']; n = len(I); lo, hi = p.get('low') or c.z('最低', 'min'), p.get('high') or c.z('最高', 'max'); K = ('min', 'q1', 'median', 'q3', 'max'); c.room('unit', p['unit'], 'sans5', 30, 200)
    for i, q in enumerate(I):
        if any(q[a] > q[b] for a, b in zip(K, K[1:])) or q['min'] == q['max']: c.stop(f'"items[{i+1}]" ("{q["name"]}"): min, q1, median, q3 and max must rise in this order')
    L = scale(min(q['min'] for q in I), max(q['max'] for q in I)); need = 126 if n > 2 else 142
    for _ in range(6):      # longer ruler, hills further left, until the labels at the right have room
        if label_step(I, L, c.z(164, 232)) >= need: break
        L.append(round(2*L[-1]-L[-2], 6))
    else: c.stop('the hills reach under their labels at the right; use fewer entries')
    d = r1(abs(I[0]['median']-I[-1]['median'])); c.facts.update(diff=num(d), first=num(I[0]['median']), last=num(I[-1]['median'])); M = {2: ('ivory', 'red'), 3: ('ivory', 'mid', 'red'), 4: ('ivory', 'mid', 'wal', 'red')}[n]
    o = c.head(p, 'h2', limit=c.z(1110, 1696), low=1110)+'\n <div class="as-stage79 as-hills">'+c.pic(joint([f'{q["name"]} {c.z("中位数", "median")} {num(q["median"])} {p["unit"]}, {lo} {num(q["min"])}, {hi} {num(q["max"])}' for q in I], c.zh))+''.join(f'<p class="as-tick"{ED}>{num(v)}</p>' for v in L)
    for i, q in enumerate(I):
        s = f'{lo} {num(q["min"])}{c.z("，", ", ")}{hi} {num(q["max"])}'; c.room(f'items[{i+1}].name', q['name'], 'sans6', 32, 546-18-width(s, 'sans4', 28), why=' beside its range')
        o += f'<div class="as-hill" data-m="{M[i]}" style="--a:{num(q["min"])};--q1:{num(q["q1"])};--m:{num(q["median"])};--q3:{num(q["q3"])};--z:{num(q["max"])}"><h3{ED}>{E(q["name"])}</h3><b{ED}>{num(q["median"])}<span>{E(p["unit"])}</span></b><small{ED}>{E(s)}</small></div>'
    if d: 
        t = p.get('callout') or c.z('中位数相差 {diff} ', 'Medians differ by {diff} ')+p['unit']; a, x, b = t.partition('{diff}')
        if not x: c.stop('"callout" must contain {diff}, the difference between the two medians; the page fills in the number')
        a, b = c.fill('callout', a), c.fill('callout', b); c.room('callout', a+num(d)+b, 'sans5', 30, 560); o += f'<div class="as-less"><p{ED}>{E(a)}<strong>{num(d)}</strong>{E(b)}</p></div>'
    return o+'</div>'

@layout('pounding-bench', '3–6 项进度离目标多远：木桩露在外面的就是没做完的，差得最多的挨木槌。百分比、实际数量都行', 'as-pound', title=T, sub=S, items=F('list', '每一项', 3, 6, dict(name=F('text', '名称'), value=F('num', '现在多少：写百分之几；页面上写了 count 就写实际数量', 0), goal=F('num', '目标多少，同上', 0), unit=F('text', '写实际数量时的单位，如 位、户', opt=True))), count=F('one', '写 yes：value、goal 是实际数量，如 860 和 1200，程序换算成完成百分之几，数量写在旁边', of=['yes', 'no'], opt=True), goal_word=F('text', '“目标”两个字怎么叫，不写是 目标', opt=True))
def pounding_bench(c, p):
    I = p['items']; n = len(I); cw = 1568/n; G = p.get('goal_word') or c.z('目标', 'Target'); cnt = p.get('count') == 'yes'; S = []
    for i, q in enumerate(I):
        a, b = q['value'], q['goal']
        if b <= 0: c.stop(f'"items[{i+1}].goal" must be more than 0')
        if not cnt and (b > 100 or a > 200): c.stop(f'"items[{i+1}]": {num(a)} and {num(b)} are read as percentages. For real quantities add "count": "yes" to the page; the page works out the percentage')
        if q.get('unit') and not cnt: c.stop(f'"items[{i+1}].unit" only goes with real quantities: add "count": "yes" to the page and write "value" and "goal" as quantities')
        if cnt: S.append(f'{num(a)} / {num(b)}'+(c.z(' ', ' ')+q['unit'] if q.get('unit') else '')); q['value'], q['goal'] = r0(a/b*100), 100
        else: S.append(f'{G} {num(b)}%')
        if q['value'] > 200: c.stop(f'"items[{i+1}]" is at {num(q["value"])}% of its target; more than 200% does not fit this picture')
    D = [r1(q['goal']-q['value']) for q in I]; k = max(range(n), key=lambda i: (D[i], -i)); x = 176+cw*(k+.5); free = D[k] > 0 and x-100 > 1240
    c.facts.update(worst=I[k]['name'], gap=f'{num(max(0, D[k]))}%', done=str(sum(d <= 0 for d in D)))
    for i, q in enumerate(I):
        c.room(f'items[{i+1}].name', q['name'], 'sans6', 32, cw-22, why=f' with {n} entries'); f = 52 if c.zh and n > 5 else clamp(c.z(60, 58), cw*.225, 88); v = width(num(q['value']), 'serif6', f, -.03)+width('%', 'serif6', f*.5)+f*.06; g = width(S[i], 'sans5', 28)
        if not c.zh: v = v/f*42
        if v+16+g > cw-4: c.stop(f'"items[{i+1}]": "{S[i]}" does not fit beside {num(q["value"])}% with {n} entries. Use a shorter {chr(34)+"unit"+chr(34) if cnt else chr(34)+"goal_word"+chr(34)}, whole numbers or fewer entries')
    o = c.head(p, limit=min(1696, x-130-112-40) if free else 1696)+'\n <div class="as-stage79 as-bench"'+(' data-count="1"' if cnt else '')+'>'+c.pic(joint([f'{q["name"]} {num(q["value"])}%, {t}' for q, t in zip(I, S)], c.zh))
    return o+''.join(f'<div class="as-task" style="--v:{num(q["value"])};--g:{num(q["goal"])}"><h3{ED}>{E(q["name"])}</h3><b{"" if cnt else ED}>{num(q["value"])}<span>%</span></b><small{ED}>{E(t)}</small><i class="as-gap"></i></div>' for q, t in zip(I, S))+'</div>'

@layout('seesaw', '3–8 类原因或来源，少数几类占了大头：加起来最接近八成的几类压下跷跷板左边，“其他”总在右边', 'as-weigh', title=T, sub=S, heavy=F('text', '左边那几类叫什么，{n} 是几类（程序数），如 前{n}类原因'), light=F('text', '右边那几类叫什么，如 其余{n}类'), items=F('list', '每一类，顺序随意，程序从大到小排', 3, 8, dict(name=F('text', '名称'), value=F('num', '数量', 0))))
def seesaw(c, p):
    rest = lambda q: re.fullmatch(r'(其他|其它|其余|别的|others?|the rest|misc\w*|everything else)', q['name'].strip().lower()) is not None
    I = sorted(p['items'], key=lambda q: (rest(q), -q['value'])); n = len(I); tot = sum(q['value'] for q in I)
    if tot <= 0: c.stop('every value is 0')
    acc = [sum(q['value'] for q in I[:k]) for k in range(n)]; m = min(range(1, n), key=lambda k: (abs(acc[k]/tot-.8), k)); s = acc[m]
    pct = r0(s/tot*100); C = c.z('零一两三四五六七八九十', ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']); bw = min(218, 766/max(m, n-m)-22); wd = c.z(1, 1.06)
    if n-m == 1 or m == 1: c.notes.append(f'{m} on the left, {n-m} on the right')
    for i, q in enumerate(I): c.room(f'items ("{q["name"]}")', q['name'], 'sans6', 32, (bw+10)/wd, 27, why=f' under a block when one side has {max(m, n-m)}')
    c.facts.update(n=C[m], pct=f'{pct}%', total=num(tot)); hv = c.fill('heavy', p['heavy']); c.facts['n'] = C[n-m]; lt = c.fill('light', p['light']); c.facts['n'] = C[m]; c.room('heavy', hv, 'sans5', 32, 620); c.room('light', lt, 'sans5', 32, 520)
    o = c.head(p)+'\n <div class="as-stage79 as-seesaw">'+c.pic(joint([f'{q["name"]} {num(q["value"])}' for q in I], c.zh))+''.join(f'<div class="as-load"{" data-rest=1" if rest(q) else ""} style="--v:{num(q["value"])}"><h3{ED}>{E(q["name"])}</h3><b{ED}>{num(q["value"])}</b></div>' for q in I)
    return o+f'<div class="as-side many"><p{ED}>{E(hv)}</p><strong{ED}>{pct}<span>%</span></strong></div><div class="as-side few"><p{ED}>{E(lt)}</p><strong{ED}>{100-pct}<span>%</span></strong></div></div>'

@layout('stacks', '占比怎么变：2–6 个时期，每个时期一摞圆木，2–4 类叠到 100%', 'as-spindle', title=T, sub=S, series=F('texts', '类别，从下往上；第一类是红色，右上角的数讲的就是它', 2, 4), items=F('list', '每个时期，从早到晚', 2, 6, dict(name=F('text', '时期'), values=F('nums', '每一类的占比，和 series 一样多，加起来 100', 0))), callout=F('text', '右上角大数字下面的话，如 制作占比提升；数字自动算', opt=True))
def stacks(c, p):
    L, I = p['series'], p['items']; n, m = len(I), len(L); M = ('red', 'blue', 'ivory', 'mid'); x0 = c.z(430, 482); st = min(520, (1650-x0)/(n-1)); R = 120*min(1, st*.42/120)
    for i, q in enumerate(I):
        if len(q['values']) != m: c.stop(f'"items[{i+1}].values" has {len(q["values"])} numbers, but "series" has {m}')
        if abs(sum(q['values'])-100) > .6: c.stop(f'"items[{i+1}].values" add up to {num(sum(q["values"]))}; every period must add up to 100')
        c.room(f'items[{i+1}].name', q['name'], 'sans6', 32, st-20 if n > 2 else 480)
    for i, q in enumerate(L): c.room(f'series[{i+1}]', q, 'sans6', c.z(34, 32), c.z(318, 370)-R-c.z(40, 36), 28)
    d = r1(I[-1]['values'][0]-I[0]['values'][0]); c.facts.update(change=sign(d), first=num(I[0]['values'][0])+'%', last=num(I[-1]['values'][0])+'%', series=L[0]); u = c.z('个百分点', 'points' if abs(d) != 1 else 'point')
    fig, a, b = c.corner('as-gain', sign(d), u, p.get('callout') or c.z('{series}占比'+('提升' if d > 0 else '下降' if d < 0 else '没有变化'), '{series} '+('gains share' if d > 0 else 'loses share' if d < 0 else 'holds its share')), half=False, usize=34)
    o = c.head(p, 'h2', right=a+24, right2=b)+'\n <div class="as-stage79 as-stacks">'+c.pic(joint([q['name']+' '+', '.join(f'{s} {num(v)}%' for s, v in zip(L, q['values'])) for q in I], c.zh))
    o += ''.join(f'<div class="as-pile"><h3{ED}>{E(q["name"])}</h3>'+''.join(f'<b data-m="{M[j]}" style="--v:{num(v)}"{ED}>{num(v)}%</b>' for j, v in enumerate(q['values']))+'</div>' for q in I)
    return o+''.join(f'<p class="as-tag" data-m="{M[j]}"{ED}>{E(q)}</p>' for j, q in enumerate(L))+fig+'</div>'

@layout('pegboard', '3–9 个方案比两个数：横轴投入、纵轴结果，圆饼大小是规模', 'as-pegs', title=T, sub=S, x=F('text', '横轴叫什么，如 人天'), y=F('text', '纵轴叫什么，如 完成率；都是百分比'), size=F('text', '圆饼里小数字的单位，如 人；英文版不显示单位', opt=True), hot=F('text', '推荐的那个，刷成红色（写它的 name）'), items=F('list', '每个方案', 3, 9, dict(name=F('text', '一个字母或一两个字'), x=F('num', '横轴的数', 0), y=F('num', '纵轴，0–100', 0, 100), size=F('num', '规模', 0))), callout=F('text', '右上角大数字下面的话，可用 {name} {x}；大数字是推荐方案的纵轴', opt=True))
def pegboard(c, p):
    I = p['items']; k = c.hot('hot', p, I, 0); X0, Y0 = I[k]['x'], I[k]['y']; u = p.get('size') or ''; D = aside(c, I); q = I[k]; c.room('y', p['y'], 'sans5', 28, 420); c.room('x', p['x'], 'sans5', 28, c.z(420, 460))
    for i, (a, R) in enumerate(zip(I, D)):
        if a['size'] <= 0: c.stop(f'"items[{i+1}].size" must be more than 0')
        if width(a['name'], 'serif6', clamp(38, R*.78, 78)) > R*1.62: c.stop(f'"items[{i+1}].name" ("{a["name"]}") does not fit on its disc; use one letter or up to two characters, and explain the names in "sub" or on another page')
    if any(width(f'{num(a["size"])}{" "+u if u else ""}', 'sans5', 28) > R*1.66 for a, R in zip(I, D)): u = ''; c.notes.append('the discs are small, so they show the number without its unit; say in "sub" what the disc size means')
    if any(width(num(a['size']), 'sans5', 28) > R*1.7 for a, R in zip(I, D)): c.stop('the numbers on the discs are too long; use a larger unit')
    if not c.zh: u = ''
    c.facts.update(name=q['name'], x=num(X0), y=num(Y0)+'%'); fig, a, b = c.corner('as-best', num(Y0), '%', p.get('callout') or c.z('方案 {name} 的'+p['y']+'，'+p['x']+' {x}', 'Option {name}: '+p['y'].lower()+' at {x}'))
    tail = c.zh and width(p['x'], 'sans5', 28) <= 90; o = c.head(p, right=a, right2=b)+'\n <div class="as-stage79 as-points"'+(f' data-x="{E(p["x"])}"' if tail else '')+'>'+c.pic(joint([f'{t["name"]}: {p["x"]} {num(t["x"])}, {p["y"]} {num(t["y"])}%, {num(t["size"])}' for t in I], c.zh))
    if not tail: o += f'<p class="as-yname as-xname"{ED}>{E(p["x"])}</p>'
    o += f'<p class="as-yname"{ED}>{E(p["y"])}</p>'+''.join(f'<div class="as-disc" data-m="{"red" if i == k else "blue"}" style="--a:{num(t["x"])};--b:{num(t["y"])};--n:{num(t["size"])}"><b{ED}>{E(t["name"])}</b><small{ED}>{num(t["size"])}{" "+E(u) if u else ""}</small></div>' for i, t in enumerate(I))
    return o+fig+'</div>'
def aside(c, I):
    """Discs that nearly cover each other step aside by at most half a peg; a true overlap is a matter for the author."""
    X0, Y0 = pegs(I, True)[:2]; moved = set()
    for _ in range(60):
        R = pegs(I); X, Y, st, P, Q = pegs(I, True); hit = [(i, j) for i in range(len(I)) for j in range(i) if math.hypot(X[i]-X[j], Y[i]-Y[j]) < R[i]+R[j]-6]
        if not hit: break
        for i, j in hit:
            d = math.hypot(X[i]-X[j], Y[i]-Y[j]); ux, uy = ((X[i]-X[j])/d, (Y[i]-Y[j])/d) if d > 1 else (1, 0); s = min(9, (R[i]+R[j]-6-d)/2+1)
            for t, g in ((i, 1), (j, -1)):
                nx, ny = X[t]+g*ux*s, Y[t]+g*uy*s
                if math.hypot(nx-X0[t], ny-Y0[t]) <= 38: I[t]['x'] = max(0, round(I[t]['x']+g*ux*s/P*st, 4)); I[t]['y'] = clamp(0, round(I[t]['y']-g*uy*s/Q*10, 4), 100); moved.add(t)
    else:
        i, j = hit[0]; c.stop(f'"{I[j]["name"]}" and "{I[i]["name"]}" stand on almost the same spot, so one disc would hide the other. Put them into one entry, or leave one out and say so in "sub"')
    if moved: c.notes.append('nearly the same spot, so these discs stand slightly apart: '+', '.join(I[t]['name'] for t in sorted(moved)))
    return pegs(I)
def pegs(I, raw=False):
    """The disc radii the picture will use (same rules as the drawing)."""
    mx = max(1e-6, max(q['x'] for q in I))*1.03; st = next((s for s in (.05, .1, .25, .5, 1, 2.5, 5, 10, 25, 50, 100, 250, 500, 1000) if mx/s <= 28), 5000); hi = math.ceil(mx/(4*st)-1e-9)*4*st; nx = round(hi/st); P = 1454/nx; top = max(100, math.ceil(max(q['y'] for q in I)/20)*20); lo = max(0, math.floor((min(q['y'] for q in I)-8)/20)*20)
    while lo > 0 and (top-lo+20)/10*P <= 512: lo -= 20
    Q = min(P, 508/((top-lo)/10)); X = [258+q['x']/st*P for q in I]; Y = [378+(top-q['y'])/10*Q for q in I]; mn = max(max(.01, q['size']) for q in I); Z = [math.sqrt(max(.01, q['size'])/mn) for q in I]; k = 98
    if raw: return X, Y, st, P, Q
    for x, y, z in zip(X, Y, Z): k = min(k, max(46, min(y-316, 984-y, 1770-x)/z))
    for i in range(len(I)):
        for j in range(i+1, len(I)): k = min(k, max(78, (math.hypot(X[i]-X[j], Y[i]-Y[j])-8)/(Z[i]+Z[j])))
    return [max(42, z*k) for z in Z]

@layout('spinning-top', '3–6 步的人数一路变少：转化、留存，掉得最多的一步是红色', 'as-spin', title=T, sub=S, items=F('list', '每一步，从多到少', 3, 6, dict(name=F('text', '这一步叫什么'), value=F('num', '人数或次数', 0))), kept=F('text', '每步之间的百分比叫什么，不写是 留存', opt=True), lost=F('text', '掉得最多的那步，少了多少怎么说，用 {} 代表数，如 流失 {} 人', opt=True), total=F('text', '右上角百分比叫什么，如 总留存率'))
def spinning_top(c, p):
    I = p['items']; n = len(I); V = [q['value'] for q in I]
    for i in range(n-1):
        if V[i+1] > V[i]: c.stop(f'"items[{i+2}].value" ({num(V[i+1])}) is larger than the step before it ({num(V[i])}); every step must be the same or smaller. For values that rise use "trend" or "layers"')
    if V[-1] <= 0: c.stop('the last value is 0; end with the last step that still has someone in it')
    K = [r1(b/a*100) for a, b in zip(V, V[1:])]; h = K.index(min(K)); it = iter(('ivory', 'blue', 'mid', 'ivory', 'blue')); M = ['red' if i == h+1 else next(it) for i in range(n)]; tot = r1(V[-1]/V[0]*100)
    kept, lost = p.get('kept') or c.z('留存', 'Kept'), p.get('lost') or c.z('少了 {}', '{} lost')
    if '{}' not in lost: c.stop('"lost" must contain {}, where the number goes')
    c.room('kept', kept+'100%', 'sans5', 32, 268); c.room('lost', lost.replace('{}', num(r1(V[h]-V[h+1]))), 'sans5', 28, 268); c.facts.update(total=f'{num(tot)}%', first=num(V[0]), last=num(V[-1]), worst=I[h+1]['name'], worst_kept=f'{num(K[h])}%', worst_lost=num(r1(V[h]-V[h+1])))
    for i, q in enumerate(I): c.room(f'items[{i+1}].name', q['name'], 'sans6', 36, 300 if i == 0 else 330, 30)
    fig, a, b = c.corner('as-total', num(tot), '%', p['total']); fig = fig.replace('{total}', num(tot)); dk = '' if kept == c.z('留存', 'Kept') else f' data-kept="{E(kept)}"'; dl = f' data-lost="{E(lost)}"'
    o = c.head(p, right=a, right2=b)+f'\n <div class="as-stage79 as-lathe"{dk}{dl}>'+c.pic(joint([f'{q["name"]} {num(q["value"])}' for q in I], c.zh))
    return o+''.join(f'<div class="as-step" data-m="{m}" style="--v:{num(q["value"])}"><h3{ED}>{E(q["name"])}</h3><b{ED}>{num(q["value"])}</b></div>' for q, m in zip(I, M))+fig+'</div>'

def squarify(V, x, y, w, h):
    """The same rectangles the picture uses."""
    t = sum(V); A = [v/t*w*h for v in V]; R = []; i = 0
    def bad(L, s): q = sum(L)/s; return max(max(a/q/q, q/(a/q)) for a in L)
    while i < len(A):
        s = min(w, h); L = [A[i]]; j = i+1
        while j < len(A) and bad(L+[A[j]], s) <= bad(L, s): L.append(A[j]); j += 1
        q = sum(L)/s; o = 0
        for a in L: R.append((x, y+o, q, a/q) if w >= h else (x+o, y, a/q, q)); o += a/q
        if w >= h: x += q; w -= q
        else: y += q; h -= q
        i = j
    return R
@layout('cabinet', '3–8 份的占比，份数多、大小差得多时用：柜门越大占得越多', 'as-mondrian', title=T, sub=S, items=F('list', '每一份', 3, 8, dict(name=F('text', '名称'), value=F('num', '占比；写数量也行，会自动换算成百分比', 0))))
def cabinet(c, p):
    I = p['items']; V = shares(c, I, least=2.5); n = len(I); od = sorted(range(n), key=lambda i: (-V[i], i)); M = ('red', 'blue', 'ivory', 'mid', 'blue', 'ivory', 'mid', 'blue') if n < 7 else ('red', 'blue', 'ivory', 'mid', 'ivory', 'wal', 'blue', 'ivory'); R = squarify([V[i] for i in od], 126, 356, 1614, 562); c.facts.update(top=I[od[0]]['name'], top_value=num(V[od[0]])+'%'); col = {}
    for r, i in enumerate(od):
        w, h = R[r][2]-12, R[r][3]-12; col[i] = M[r]; pad = clamp(14, min(w, h)*.09, 34); u = width(I[i]['name'], 'sans6', 28)
        if u > w-2*pad+6 or h < 118: c.stop(f'the door of "{I[i]["name"]}" ({num(V[i])}%) is too small for its name'+(f'; about {max(1, int(len(I[i]["name"])*(w-2*pad)/u))} characters fit' if h >= 118 else '')+f'. Shorten it or merge the smallest ones into "{c.z("其他", "Other")}"')
    o = c.head(p)+'\n <div class="as-stage79 as-doors">'+c.pic(joint([f'{q["name"]} {num(v)}%' for q, v in zip(I, V)], c.zh))
    return o+''.join(f'<div class="as-door" data-m="{col[i]}" style="--v:{num(v)}"><h3{ED}>{E(q["name"])}</h3><b{ED}>{num(v)}<span>%</span></b></div>' for i, (q, v) in enumerate(zip(I, V)))+'</div>'

@layout('signpost', '4–8 项有涨有跌：涨的牌子朝右，跌的朝左，跌得最多的是红色', 'as-signpost', title=T, sub=S, unit=F('text', '单位，如 分'), items=F('list', '每一项', 4, 8, dict(name=F('text', '名称'), value=F('num', '变化，涨是正数，跌是负数'))), callout=F('text', '大数字下面的话，可用 {name}（跌得最多的那项；全涨时是涨得最多的）', opt=True))
def signpost(c, p):
    I = p['items']; B = sorted(range(len(I)), key=lambda i: (-I[i]['value'], i)); n = len(I); neg = [i for i in B if I[i]['value'] < 0]; k = B[-1] if neg else B[0]; q = I[k]
    if all(t['value'] == 0 for t in I): c.stop('every value is 0')
    [c.room(f'items[{i+1}].name', t['name'], 'sans6', 36, 330) for i, t in enumerate(I)]; W = [width(t['name'], 'sans6', 36) for t in I]; up, dn = max(0, max(t['value'] for t in I)), max(0, max(-t['value'] for t in I))
    nL, nR = max([w+34 for w, t in zip(W, I) if t['value'] >= 0] or [0]), max([w+34 for w, t in zip(W, I) if t['value'] < 0] or [0]); u = 1573/max(1e-6, up+dn)
    if dn*u < nL: u = (1573-nL)/max(1e-6, up)
    elif up*u < nR: u = (1573-nR)/max(1e-6, dn)
    low = len(neg)*530/n+90 >= 220 and (nR or 144)+112+max(dn*u, nL)+55+55 < 1160; c.facts.update(name=q['name'], value=sign(q['value'])+p['unit'])
    fig, a, b = c.corner('as-worst'+(' low' if low else ''), sign(q['value']), p['unit'], p.get('callout') or '{name}'+(c.z('下降最多', ' dropped most') if neg else c.z('提升最多', ' improved most')), size=210 if low else 136, half=False)
    o = (c.head(p) if low else c.head(p, right=a, right2=b))+'\n <div class="as-stage79 as-signs">'+c.pic(joint([f'{t["name"]} {sign(t["value"])}' for t in I], c.zh))
    return o+''.join(f'<div class="as-arm{" up" if t["value"] >= 0 else ""}" style="--v:{num(t["value"])}"><h3{ED}>{E(t["name"])}</h3><b{ED}>{sign(t["value"])}</b></div>' for t in I)+fig+'</div>'

@layout('bead-tray', '3–8 个区间或类别各有多少个：木珠一颗颗装进格子，最集中的几格是红色。时间段、分数段、意见分类都行', 'as-marbles', title=T, sub=S, bead=F('text', '一颗木珠代表什么，用 {k} 代表几个（程序算），如 一颗木珠代表 {k} 次；接在 sub 后面'), items=F('list', '每个区间或类别，从左到右；类别从多到少排', 3, 8, dict(name=F('text', '区间或类别'), value=F('num', '个数', 0))), hot=F('num', '红色标几格连着的，不写是 2', 1, 4, opt=True), callout=F('text', '右上角百分比下面的话，可用 {count}（红色几格加起来）{from} {to}（第一格、最后一格的名字）', opt=True))
def bead_tray(c, p):
    I = p['items']; n = len(I); V = [q['value'] for q in I]; tot = sum(V); m = int(p.get('hot') or min(2, n-1))
    if tot <= 0: c.stop('every value is 0')
    if m >= n: c.stop(f'"hot" is {m}, but there are only {n} entries')
    k = next((k for k in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 100000, 1000000) if max(V)/k <= 42 and tot/k <= 180), 10000000); a = max(range(n-m+1), key=lambda i: (sum(V[i:i+m]), -i)); r = sum(V[a:a+m]); IW = 1618
    for i, q in enumerate(I): c.room(f'items[{i+1}].name', q['name'], 'sans5', 32, IW/n-16, 28, why=f' with {n} entries'); c.room(f'items[{i+1}].value', num(q['value']), 'serif6', 60, IW/n-10)
    c.facts.update(k=str(k), total=num(tot), count=num(r), pct=f'{r0(r/tot*100)}%', **{'from': I[a]['name'], 'to': I[a+m-1]['name']}); per = c.fill('bead', p['bead'])
    if '{k}' not in p['bead']: c.stop('"bead" must contain {k}: how many one bead stands for (the program works it out)')
    if not c.zh and k == 1: per = re.sub(r'(\b1 \w+?)s\b', r'\1', per)
    fig, w, b = c.corner('as-packed', str(r0(r/tot*100)), '%', p.get('callout') or c.z('{from}'+(' 到 {to}' if m > 1 else '')+'，共 {count}', '{from}'+(' to {to}' if m > 1 else '')+': {count}')); sub = c.fill('sub', p.get('sub') or ''); sep = '' if not sub else ('' if sub[-1] in '，。；：' else '，') if c.zh else ('' if sub[-1] in ',.;:' else ';')+' '
    o = c.head(dict(p, sub=sub+sep+per), right=w, right2=b); i = o.rindex(E(per)); o = o[:i]+f'<span class="as-per">{E(per)}</span>'+o[i+len(E(per)):]
    return o+'\n <div class="as-stage79 as-beads">'+c.pic(joint([f'{q["name"]} {num(q["value"])}' for q in I], c.zh))+''.join(f'<div class="as-bin" data-m="{"red" if a <= i < a+m else "ivory"}" style="--v:{num(q["value"])}"><b{ED}>{num(q["value"])}</b><span{ED}>{E(q["name"])}</span></div>' for i, q in enumerate(I))+fig+'</div>'
