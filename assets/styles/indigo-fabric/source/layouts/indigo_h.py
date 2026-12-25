"""100 页计划第三批（12-17）——预算与实际、点阵占比、份额变化、流向图、甘特图、中心辐射、韦恩图、分层架构、方案对比、风险矩阵。
文案在 indigo_text（键名见 pages()）。图表都是原生的（改表格里的数，图跟着变）；流向图、韦恩图、辐射图、分层图、风险矩阵是可编辑的形状（数变了要自己挪）。"""
import math, re
from indigo_base import P
from indigo_text import T
import indigo_chart as C
from indigo_a import INK, MUT, RED, BG, em, fit, big, BGI
from indigo_b import tw, deco, fig, cols, bars, txt, legend
from indigo_f import PIC, L, lines_h, LINE
from indigo_g import dlines, card
from indigo_c import nlines
from indigo_schema import PageError

MID = '#1D4F9C'      # 中靛蓝（点、带子）
PALE = '#DCE6F3'


def hdr(title, tr=None, dark=False):
    c = ';color:#fff' if dark else ''
    return P(120, 84, 'reveal', title, 1560 if not tr else 1100, 'h2', c[1:] if dark else '') + (P(1100, 98, 'sub reveal', tr, 700, 'p', 'text-align:right' + (';color:#9DBBE6' if dark else '')) if tr else '')


# ---------- 预算与实际 ----------
def budget(title, tr, heads, items, names, x=120, y=250, w=1680, h=740, gap=75):      # 12-24：横条加粗（间隙从条宽的 120% 收到 75%，六行时条高 56 → 70）
    """预算与实际（子弹图）：每项一行，浅色丝 = 预算（都是 100%，右端对齐成一条线），深色丝 = 实际用了预算的百分之几，超了的那段伸出线外、变红。
    原生横条图（两组叠在一起）；表格里填预算、实际两列（万元），“用了预算的”一列是公式 = 实际 ÷ 预算，改金额条就跟着变。行数 3–8。"""
    n = len(items); cats = [a for a, *_ in items]; pct = [round(c / b * 100) for _, b, c in items]; over = [i for i, v in enumerate(pct) if v > 100]
    F = 34 if n <= 6 else 30; Lw = max(tw(c, F) for c in cats) + 22; mx = max(104, max(pct) + 4); lw_ = lambda v: tw(f'{v}%', F) * 1.04
    def lay(pw):
        X = lambda v: Lw + pw * v / mx
        hop = {i: X(100) - X(v) for i, v in enumerate(pct) if v < 100 and X(v) + 14 + tw(f'{v}%', F) * 1.06 > X(100) - 8}      # 差一点到 100% 的，数字会压在虚线上：挪到虚线右边
        return X, hop, max([X(100) + tw('100%', 28) / 2] + [X(v) + 14 + lw_(v) for v in pct if v > 100] + [X(100) + 14 + lw_(pct[i]) for i in hop])
    # 12-24：左右对齐版心——最长的名字左边在 x（原来缩进去 22），最靠右的那个数字（超支那根的，或挪到虚线右边的）正好收在 x + w（原来差 60 多）。
    # 刻度顶 = 最大值多一点；图框比版心宽一点（fw），里面的东西不出版心。
    pw = w - Lw - 100
    for _ in range(8): X, hop, e = lay(pw); pw += (w - e) * mx / max(100, max(pct))
    X, hop, e = lay(pw); fw = max(w, math.ceil(Lw + pw) + 2)
    # 12-24 WPS：图框左右各比版心多出 M。名字的左边、“112%”的右边正好贴着图框时，WPS 要在图框边上留一点空（约 10 像素），会把整张图往右挤、把数字往左挤，
    # 虚线（单独的形状，不跟着动）就对不上横条的 100% 了，“112%”还会贴到红条上。图框放宽以后里面的东西位置不变。
    M = 40; FW = fw + 2 * M; X_ = X; X = lambda v: M + X_(v)
    xr = C.bar(cats, [dict(name=names[0], vals=[100] * n, fill=dict(pic='b')),
                      dict(name=heads[3], vals=pct, fill=dict(pic='a'), pts={i: dict(pic='r') for i in over},
                           labels=dict(size=F, pos='outEnd', color=INK, fmt='0"%"', each=sorted([dict(i=i, color=RED) for i in over] + [dict(i=i, lx=d / FW, ly=0) for i, d in hop.items()], key=lambda e: e['i'])))],
               ((M + Lw) / FW, 0, pw / FW, 1), dict(max=mx, min=0, rev=1, size=F, color=INK), dir='bar', gap=gap, overlap=100)
    rows = xr[1]; rows[0] += [heads[1], heads[2]]
    for i, (_, b, c) in enumerate(items): r = i + 2; rows[i + 1][2] = dict(f=f'ROUND(E{r}/D{r}*100,0)', v=pct[i]); rows[i + 1] += [b, c]
    rh = h / n; bh = rh / (1 + gap / 100); s = ''
    s += bars('b', 'hs3', [(X(0), rh * i + (rh - bh) / 2, X(100) - X(0), bh) for i in range(n)])
    s += bars('a', 'hs1', [(X(0), rh * i + (rh - bh) / 2, X(min(v, mx)) - X(0), bh) for i, v in enumerate(pct) if i not in over])
    s += bars('r', 'hsr', [(X(0), rh * i + (rh - bh) / 2, X(min(v, mx)) - X(0), bh) for i, v in enumerate(pct) if i in over])
    s += ''.join(txt(X(min(v, mx)) + 14 + hop.get(i, 0), rh * i + rh / 2 + F * .35, f'{v}%', F, RED if i in over else INK, 'start') + txt(M + Lw - 22, rh * i + rh / 2 + F * .35, cats[i], F, INK, 'end') for i, v in enumerate(pct))
    ln = f'<line x1="{X(100):.1f}" x2="{X(100):.1f}" y1="-16" y2="{h + 12}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 8"/>' + txt(X(100), h + 44, '100%', 28, MUT)      # 图外面的线：导出成形状
    lg = legend([('hs3', names[0]), ('hs1', names[1]), ('hsr', names[2])], y=176)
    return hdr(title) + lg + fig(x - M, y, FW, h, (xr[0], rows), s, ['a', 'b', 'r'], tr) + deco(x - M, y, FW, h, ln)


# ---------- 点阵占比 ----------
def dots(title, sub, now, last, bignum, keys, note, S=740, x=120, y=258):
    """点阵占比：10×10 个点，一个点是 1%。深靛蓝 = 去年就有的，红 = 今年多出来的，浅色 = 没有的；右边一个大数和三行图例。
    原生散点图：表格里改 H2（去年）、H3（今年）两个数，公式把每个点分到三组里，点就跟着变色。"""
    zh = T['lang'] != 'en'; nm = [a for a, _ in keys]
    rows = [['#', 'x', 'y'] + nm + ['', '']]; groups = [[], [], []]
    for k in range(1, 101):
        r, c = divmod(k - 1, 10); xv, yv = c + 1, 10 - r; g = 0 if k <= last else 1 if k <= now else 2; R_ = k + 1
        fs = [f'IF(A{R_}<=$H$2,C{R_},NA())', f'IF(AND(A{R_}>$H$2,A{R_}<=$H$3),C{R_},NA())', f'IF(A{R_}>$H$3,C{R_},NA())']
        rows.append([k, xv, yv] + [dict(f=fs[j], v=yv) if j == g else dict(f=fs[j], v='#N/A', t='e') for j in range(3)] + ([('去年' if zh else 'Last year'), last] if k == 1 else [('今年' if zh else 'This year'), now] if k == 2 else ['', '']))
        for j in range(3): groups[j].append(yv if j == g else None)
    xs = [(k - 1) % 10 + 1 for k in range(1, 101)]; fills = [MID, RED, PALE]; D = S / 10 * .64
    ser = ''.join(f'<c:ser><c:idx val="{j}"/><c:order val="{j}"/><c:tx>{C.strref(C.ref(3 + j, 1), [nm[j]])}</c:tx><c:spPr><a:ln w="19050"><a:noFill/></a:ln></c:spPr>'
                  f'<c:marker><c:symbol val="circle"/><c:size val="{round(D / 2)}"/>{C.sppr(fills[j])}</c:marker>' + C.dlbls(None) +
                  f'<c:xVal>{C.numref("Sheet1!$B$2:$B$101", xs)}</c:xVal><c:yVal>{C.numref(f"Sheet1!${C.col(3 + j)}$2:${C.col(3 + j)}$101", groups[j])}</c:yVal><c:smooth val="0"/></c:ser>' for j in range(3))
    ax = lambda i, c, p: (f'<c:valAx><c:axId val="{i}"/><c:scaling><c:orientation val="minMax"/><c:max val="10.5"/><c:min val="0.5"/></c:scaling><c:delete val="1"/><c:axPos val="{p}"/>'
                          f'<c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="none"/><c:crossAx val="{c}"/><c:crosses val="autoZero"/><c:crossBetween val="midCat"/></c:valAx>')
    xml = C.space((0, 0, 1, 1), f'<c:scatterChart><c:scatterStyle val="lineMarker"/><c:varyColors val="0"/>{ser}<c:axId val="111"/><c:axId val="222"/></c:scatterChart>' + ax(111, 222, 'b') + ax(222, 111, 'l'))
    sv = ''.join(f'<circle cx="{(xs[k] - .5) * S / 10:.1f}" cy="{(k // 10 + .5) * S / 10:.1f}" r="{D / 2:.1f}" fill="{fills[0 if k + 1 <= last else 1 if k + 1 <= now else 2]}"/>' for k in range(100))
    a, u, b = bignum; X0 = x + S + 140; W = 1800 - X0
    s = hdr(title) + fig(x, y, S, S, (xml, rows), sv, [], sub)
    s += P(X0 - 8, 250, 'sn reveal', a + f'<small style="font-size:150px;letter-spacing:0">{u}</small>', None, 'p', 'font-size:300px;line-height:300px')
    s += P(X0, 566, 'ti reveal', b, W, 'p', 'font-size:40px') + P(X0, 626, 'sub reveal', sub, W, 'p', f'font-size:32px;color:{RED}')
    d = f'<line x1="{X0}" x2="{X0 + 120}" y1="702" y2="702" stroke="{RED}" stroke-width="5"/>'; yy = 736
    for (t_, v), f_ in zip(keys, fills):
        d += f'<circle cx="{X0 + 14}" cy="{yy + 22}" r="14" fill="{f_}"/>'
        s += P(X0 + 46, yy, 'reveal', t_, W - 200, 'p', f'font-size:30px;line-height:44px;color:{INK}') + P(X0 + W - 180, yy, 'reveal', v, 180, 'p', f'font-size:30px;line-height:44px;text-align:right;color:{INK}'); yy += 56
    s += P(X0, yy + 18, 'sub reveal', note, W, 'p', 'font-size:28px;line-height:1.5')
    return s + deco(0, 0, 1920, 1080, d)


# ---------- 份额变化 ----------
VS = ['b2vhs1', 'b2vhs2', 'b2vhs3', 'b2vhs4']
def share(title, tr, years, series, hi, x=120, y=262, w=1680, h=740, gap=60):      # 12-24：柱子加宽（间隙从柱宽的 110% 收到 60%），第一根的左边、最后一根的右边正好对齐版心（图框比版心左右各宽半个间隙）
    """份额变化：百分比堆积柱，一年一根，每块业务一种丝，涨得最快的那块是红丝；相邻两根之间有细线连着各块的分界（原生“系列线”），看得出谁在变多。
    表格里填各块的百分比（每年加起来 100），改了柱子跟着变。3–5 块 × 3–8 年。"""
    n = len(years); k = len(series); ph = h - 64; keys = []; blue = iter(VS); dp = C.places(*[v for _, v in series]); w0 = w; w = w0 / (1 - (1 - 1 / (1 + gap / 100)) / n); x = x - (w - w0) / 2
    for j in range(k): keys.append('b2vhsr' if j == hi else next(blue))
    light = lambda key: key in ('b2vhs3', 'b2vhs4')
    thin = lambda v: ph * v / 100 < 36      # 12-24：比字还矮的一段不写数（1% 那种细条，字会压着上下两段）
    S_ = [dict(name=nm, vals=v, fill=dict(pic=f's{j}'), labels=dict(size=30, pos='ctr', color=INK if light(keys[j]) else '#FFFFFF', fmt=C.code('0"%"', dp),
                                                           **(dict(each=[dict(i=i, delete=1) for i, u in enumerate(v) if thin(u)]) if any(thin(u) for u in v) else {}))) for j, (nm, v) in enumerate(series)]
    xml, rows = C.bar(years, S_, (0, 0, 1, ph / h), dict(max=1, min=0, size=32, color=MUT), grouping='percentStacked', gap=gap)      # 百分比堆积的轴按 0–1 算（1 = 100%），写 100 在 WPS 里柱子会塌到底
    xml = xml.replace('<c:axId val="111"/><c:axId val="222"/></c:barChart>', f'<c:serLines>{C.sppr(None, ("#8FA6C6", 1.5))}</c:serLines><c:axId val="111"/><c:axId val="222"/></c:barChart>')
    cw, bw, X = cols(n, w, gap); sv = ''; tops = []
    for i in range(n):
        acc = 0; t_ = []
        for j in range(k):
            v = series[j][1][i]; y0 = ph - ph * (acc + v) / 100; t_.append((y0, ph - ph * acc / 100)); acc += v
        tops.append(t_)
    for j in range(k):
        sv += bars(f's{j}', keys[j], [(X(i), tops[i][j][0], bw, tops[i][j][1] - tops[i][j][0]) for i in range(n)])
    for i in range(n - 1):
        for j in range(k - 1): sv += f'<line x1="{X(i) + bw:.1f}" x2="{X(i + 1):.1f}" y1="{tops[i][j][0]:.1f}" y2="{tops[i + 1][j][0]:.1f}" stroke="#8FA6C6" stroke-width="1.5"/>'
    for i in range(n):
        for j in range(k): sv += '' if thin(series[j][1][i]) else txt(X(i) + bw / 2, (tops[i][j][0] + tops[i][j][1]) / 2 + 11, f'{C.num(series[j][1][i], dp)}%', 30, INK if light(keys[j]) else '#FFFFFF')
        sv += txt(X(i) + bw / 2, ph + 50, years[i], 32, MUT)
    lg = legend([(keys[j].replace('b2', 'b2'), series[j][0]) for j in reversed(range(k))], y=176, real=True)
    return hdr(title) + lg + fig(x, y, w, h, (xml, rows), sv, [f's{j}' for j in range(k)], tr)


# ---------- 流向图 ----------
def sankey(title, tr, src, dst, flows, hi, note, xl=None, xr=None, top=250, bottom=900, gap=26, nw=22):
    """流向图：左边几个来源、右边几个去向，中间的带子越粗量越大；最值得说的那一条是红的，其余按去向深浅不同。
    PPT 里没有这种原生图：带子是可编辑的形状，数变了要重新生成（Skill 里按数算好）。来源、去向各 2–5 个。"""
    lw = lambda ns: max(tw(nm, 36) for nm, _ in ns) * 1.08 + 8      # 名字最长的那个左边贴版心 120、右边贴 1800
    xl = xl or round(120 + lw(src) + 30); xr = xr or round(1800 - lw(dst) - 30 - nw)
    tot = sum(v for _, v in src); H = bottom - top; k = (H - gap * (max(len(src), len(dst)) - 1)) / tot
    def place(nodes):
        hs = [v * k for _, v in nodes]; t = top + (H - sum(hs) - gap * (len(nodes) - 1)) / 2; out = []
        for h_ in hs: out.append(t); t += h_ + gap
        return out
    ys, yd = place(src), place(dst); cs = [0] * len(src); cd = [0] * len(dst); d = ''; z = ''; tone = [.34, .2, .1]
    bands = []
    for i in range(len(src)):
        for j in range(len(dst)):
            v = flows[i][j] * k; a0 = ys[i] + cs[i]; cs[i] += v; bands.append((i, j, a0, v))
    for j in range(len(dst)):
        for i in range(len(src)):
            for b in bands:
                if b[0] == i and b[1] == j: b_ = b; break
            v = b_[3]; d0 = yd[j] + cd[j]; cd[j] += v; bands[bands.index(b_)] = b_ + (d0,)
    xm = (xl + nw + xr) / 2
    for i, j, a0, v, d0 in sorted(bands, key=lambda b: (b[0], b[1]) == tuple(hi)):
        red = (i, j) == tuple(hi); x0 = xl + nw; x1 = xr
        d += (f'<path d="M{x0} {a0:.1f} C{xm:.1f} {a0:.1f} {xm:.1f} {d0:.1f} {x1} {d0:.1f} L{x1} {d0 + v:.1f} C{xm:.1f} {d0 + v:.1f} {xm:.1f} {a0 + v:.1f} {x0} {a0 + v:.1f} Z" '
              f'fill="{RED if red else MID}" fill-opacity="{.82 if red else tone[min(j, 2)]}"/>')
    for (nm, v), t in zip(src, ys):
        h_ = v * k; d += f'<rect x="{xl}" y="{t:.1f}" width="{nw}" height="{h_:.1f}" fill="{INK}"/>'; c = t + h_ / 2
        z += P(110, round(c - 46), 'ti reveal', nm, xl - 140, 'p', 'font-size:36px;text-align:right') + P(110, round(c + 6), 'sub reveal', f'{v}', xl - 140, 'p', 'font-size:30px;text-align:right')
    for j, ((nm, v), t) in enumerate(zip(dst, yd)):
        h_ = v * k; d += f'<rect x="{xr}" y="{t:.1f}" width="{nw}" height="{h_:.1f}" fill="{RED if j == hi[1] else INK}"/>'; c = t + h_ / 2
        z += P(xr + nw + 28, round(c - 46), 'ti reveal', nm, 1800 - xr - nw - 28, 'p', 'font-size:36px' + (f';color:{RED}' if j == hi[1] else '')) + P(xr + nw + 28, round(c + 6), 'sub reveal', f'{v}', 300, 'p', 'font-size:30px')
    z += P(xl, bottom + 40, 'sub reveal', note, xr + nw - xl, 'p', 'font-size:30px;line-height:1.5')
    return hdr(title) + deco(0, 0, 1920, 1080, d) + z


# ---------- 甘特图 ----------
def gantt(title, tr, months, tasks, hi, fmt, qs, x=120, y=236, w=1680, h=770, head=96, dk=True):
    fg, mu, ln_, bk, bar_, num = ('#FFFFFF', '#C3D8F2', '#3A5C96', '#17407F', 'hs3', INK) if dk else (INK, MUT, LINE, '#EAF0F8', 'hs2', '#FFFFFF')      # dk：深靛蓝布底、浅丝条
    """甘特图：一行一个项目，条从开始月画到结束月；最要紧的那条红。上面一行季度、一行月份，月与月之间细竖线。
    原生堆积条形图：表格里一列“开始”（第几个月之后开始，不显示）、一列“做几个月”，改了条就挪、就变长。4–10 项，月份 6–12 个。"""
    n = len(tasks); m = len(months); cats = [a for a, *_ in tasks]; F = 32 if n <= 8 else 28; Lw = max(tw(c, F) for c in cats) + 48; pw = w - Lw; ph = h - head
    st = [b for _, b, _ in tasks]; du = [c for *_, c in tasks]
    xml, rows = C.bar([c.replace('’', "'") for c in cats], [dict(name='开始' if T['lang'] != 'en' else 'Start', vals=st, hidden=1),      # 图表里的弯撇号 WPS 当全角排，换成直的
                             dict(name='做几个月' if T['lang'] != 'en' else 'Months', vals=du, fill=dict(pic='g'), pts={hi: dict(pic='r')},
                                  labels=dict(size=26, pos='ctr', color=num, fmt=fmt, each=[dict(i=hi, color='#FFFFFF', fmt=fmt, size=26, pos='ctr')]))],
                      (Lw / w, head / h, pw / w, ph / h), dict(max=m, min=0, unit=1, grid=ln_, rev=1, size=F, color=fg), dir='bar', grouping='stacked', gap=90)
    X = lambda v: Lw + pw * v / m; rh = ph / n; bh = rh / 1.9; sv = ''; hd = ''      # hd：表头（季度、月份），图外面单独一张 SVG，导出成形状
    for q in range(m // 3):
        if q % 2 == 0: hd += f'<rect x="{X(q * 3):.1f}" y="0" width="{X(3) - X(0):.1f}" height="{head - 44}" fill="{bk}"/>'
        hd += txt((X(q * 3) + X(q * 3 + 3)) / 2, 36, qs[q], 28, mu)
    for i in range(m + 1): sv += f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{head}" y2="{h}" stroke="{ln_}" stroke-width="1.5"/>'
    hd += ''.join(txt((X(i) + X(i + 1)) / 2, head - 12, months[i], 24, mu) for i in range(m))
    yb = lambda i: head + rh * i + (rh - bh) / 2
    sv += bars('g', bar_, [(X(st[i]), yb(i), X(st[i] + du[i]) - X(st[i]), bh) for i in range(n) if i != hi]) + bars('r', 'hsr', [(X(st[hi]), yb(hi), X(st[hi] + du[hi]) - X(st[hi]), bh)])
    u = fmt.split('"')[1]
    sv += ''.join(txt((X(st[i]) + X(st[i] + du[i])) / 2, yb(i) + bh / 2 + 9, f'{du[i]}{u}', 26, '#FFFFFF' if i == hi else num) + txt(Lw - 24, head + rh * i + rh / 2 + F * .35, cats[i], F, ('#FF6A4D' if dk else RED) if i == hi else fg, 'end') for i in range(n))
    return (BGI('t4cloth0', '') if dk else '') + hdr(title, tr, dk) + deco(x, y, w, head, hd) + fig(x, y, w, h, (xml, rows), sv, ['g', 'r'], tr)


# ---------- 中心辐射 ----------
def hub(title, centre, items, hi, cx=960, cy=610, rx=570, ry=300, R=168):
    """中心辐射（深底）：中间一块圆布写核心，几根细丝线辐射出去连到周围各项；最要紧的那根是红线。4–8 项，按个数均匀排一圈，左边的字右对齐、右边的左对齐、正上正下居中。"""
    n = len(items); d = ''; z = ''
    for i, (a, b) in enumerate(items):
        ang = math.radians(-90 + 360 * i / n); ex, ey = cx + rx * math.cos(ang), cy + ry * math.sin(ang); sx, sy = cx + (R + 22) * math.cos(ang), cy + (R + 22) * math.sin(ang)
        red = i == hi; d += f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{RED if red else "#C9DCF3"}" stroke-width="{6 if red else 5}" stroke-linecap="round" stroke-dasharray="20 14"/>'
        d += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{10 if red else 8}" fill="{RED if red else "#FFFFFF"}"/>'
        dx = ex - cx; W = 440 if abs(dx) < 40 else round(min(340, 1800 - ex - 28, ex - 28 - 120)); hb = 60 + lines_h(b, 28, W * .94, 1.5)
        if abs(dx) < 40 and hb > 110:      # 正上、正下的说明长了：放宽成一行，别顶到标题、别掉出页面
            W = 760; hb = 60 + lines_h(b, 28, W * .94, 1.5)
            if hb > 110:
                import indigo_fit as FT; raise FT.too_long('the text of "' + a + '"', W * .94, 28)
        if abs(dx) < 40:
            al = 'center'; X0 = ex - W / 2
            Y0 = ey - 26 - hb if ey < cy else ey + 26
        else:
            al = 'left' if dx > 0 else 'right'; X0 = ex + 28 if dx > 0 else ex - 28 - W; Y0 = ey - 30
        import indigo_fit as FT; fa = FT.keep([a], 40, W * .98, 32, 'an item name', True)      # 名字折成两行会压到下面的说明
        z += P(round(X0), round(Y0), 'ti reveal', a, W, 'p', f'font-size:{fa}px;text-align:{al};color:{"#FF6A4D" if red else "#FFFFFF"}')
        z += P(round(X0), round(Y0 + 60), 'tu reveal', b, W, 'p', f'font-size:28px;text-align:{al}')
    Q = R * 400 / 324; z0 = PIC('t4patch', cx - Q, cy - Q, 2 * Q, 2 * Q, L('一片浅色圆布，用红线缝在深靛蓝的布上', 'A round pale patch sewn onto deep indigo cloth with red thread'))      # 渲染图 400 宽里布片半径 162
    F = min(68, int((2 * R - 90) / (tw(centre, 1) * 1.12)))      # 展示字体比量字用的正文字体宽一成多
    z0 += P(cx - R, round(cy - F * .62), 'sc reveal', centre, 2 * R, 'p', f'font-size:{F}px;line-height:{round(F * 1.25)}px;text-align:center;color:{INK}')
    return BGI('t4cloth0', '') + hdr(title, dark=True) + deco(0, 0, 1920, 1080, d) + z0 + z


# ---------- 韦恩图 ----------
VENN = dict(cx=520, cy=656, r=225, dist=148, band=10, ex=990)      # 和渲染图 b3-dyed 的参数一致（threads.py dyed … vx vy vr vd ex，布 cx0=142 cx1=898），改了要重渲
def venn(title, concl, circles, note, cx=VENN['cx'], cy=VENN['cy'], r=VENN['r'], dist=VENN['dist']):
    """韦恩图：一块白棉打样布上用靛蓝染了三个圆，染料叠得越多颜色越深，正中三层最深；交集正中红线缝一个叉，红线引到右边写结论。
    圈里只写名字（大字，自动找位置：只在这个圈独占的那块里，离圈边、离别的圈都留够距离）；每个圈的一行说明排在右上角，一条一行，和名字对着看。图的左边对齐版心。"""
    n = len(circles); angs = [-90, 30, 150] if n == 3 else [180, 0]; zh = T['lang'] != 'en'; band = VENN['band']; z = ''
    cs = [(cx + dist * math.cos(math.radians(a)), cy + dist * math.sin(math.radians(a))) for a in angs]
    z += PIC('b3venn', 96, 212, 912, 820, L('一块白棉布上染了三个靛蓝的圆，叠在一起的地方更深，正中缝了一个红叉', 'Three indigo dye circles on a white cotton swatch, deepest where they overlap, a red cross-stitch at the centre'), cls='abs')
    ex = VENN['ex']
    def margin(k, x0, y0, w, h):
        pts = [(x0 + w * u, y0 + h * v) for u in (0, .25, .5, .75, 1) for v in (0, .5, 1)]
        m = min(r - band - math.hypot(px - cs[k][0], py - cs[k][1]) for px, py in pts)
        for j, (qx, qy) in enumerate(cs):
            if j != k: m = min(m, min(math.hypot(px - qx, py - qy) - r - band for px, py in pts))
        if x0 < ex and x0 + w > cx - 36 and y0 < cy + 30 and y0 + h > cy - 30: m = min(m, -60)      # 别压在红叉和红线上
        return m
    for G in range(44 if zh else 40, 25, -2):      # 三个名字一样大：从大往小试，都放得下为止
        got = []
        for k, (a, _) in enumerate(circles):
            best = None
            for W in range(340, 150, -20):
                na = dlines(a, G, W * .97); H = na * G * 1.3
                if zh and na > 1 and (len(a) < 6 or len(a) - (na - 1) * int(W * .97 / G) < 2): continue      # 短名字不折行，折了末行也别只剩一个字
                if max(dlines(w_, G, 9999) and sum(tw(c, G) for c in w_) for w_ in (a.split(' ') if ' ' in a else ['字字字'])) > W * .97: continue
                for x0 in range(round(cs[k][0] - r), round(cs[k][0] + r - W), 6):
                    for y0 in range(round(cs[k][1] - r), round(cs[k][1] + r - H), 6):
                        m = margin(k, x0, y0, W, H); sc_ = min(m, 34) - 14 * na if m >= 14 else -1000 + m
                        if best is None or sc_ > best[0]: best = (sc_, x0, y0, W)
            got.append(best)
        if all(b and b[0] > -500 for b in got): break
    for (a, _), (_, x0, y0, W) in zip(circles, got): z += P(x0, y0, 'ti reveal', a, W, 'p', f'font-size:{G}px;line-height:1.3;text-align:center')
    X = ex + 30; W = 1800 - X; F = 60 if zh else 50
    if zh: F = min(F, int(W / (sum(tw(ch, 1) for ch in concl) * 1.16)))      # 中文结论放一行（WPS 里引号是全角，多留一成）
    else: F = next((k for k in range(54, 41, -1) if dlines(concl, k, W * .97) == 1), 50)      # 英文能一行就一行
    hh = dlines(concl, F, W) * F * 1.3
    # 右上角：名字 + 说明，一条一行
    nm = 34 if zh else 32; w1 = min(360, max(tw(re.sub('<[^>]+>', '', a), nm) for a, _ in circles) * 1.06 + 30); D = 30; y0 = 214; y1 = cy - hh - 22 - 40; tx = [b.replace('<br>', '' if zh else ' ') for _, b in circles]
    for D in range(30, 23, -1):
        hs = [max(nlines(a, nm, w1 - 26) * nm * 1.3, nlines(b, D, W - w1) * D * 1.45) + 34 for (a, _), b in zip(circles, tx)]
        if y0 + sum(hs) <= y1: break
    else: raise PageError(f'the names and lines beside the circles are too long: they run into the conclusion. Shorten them (about {math.ceil(100 * (1 - (y1 - y0) / sum(hs)))}% less text)')
    y = y0; d = ''
    for i, ((a, _), b, h) in enumerate(zip(circles, tx, hs)):
        z += P(X, round(y + 16), 'ti reveal', a, round(w1 - 20), 'p', f'font-size:{nm}px;line-height:1.3;color:{INK}') + P(round(X + w1), round(y + 17 + (nm - D) * .5), 'sub reveal', b, round(W - w1), 'p', f'font-size:{D}px;line-height:1.45'); y += h
        if i < n - 1: d += f'<line x1="{X}" x2="1800" y1="{y:.0f}" y2="{y:.0f}" stroke="{LINE}" stroke-width="2"/>'
    z += P(X, round(cy - hh - 22), 'sc reveal', concl, W, 'p', f'font-size:{F}px;line-height:1.3;color:{RED}')
    z += P(X, cy + 26, 'sub reveal', note, W, 'p', 'font-size:32px;line-height:1.5')
    return hdr(title) + deco(0, 0, 1920, 1080, d) + z


# ---------- 分层架构 ----------
def layers(title, text, rows, path, note, x0=700, top=236, bottom=1000, gap=22):
    """分层架构（左右分屏）：左边标题和一段说明，右边 3–5 层，每层一块浅色布，左边写层名，右边几个白色小块（每层 2–6 个）。
    一根红线从上往下穿过每层的一个小块，画出一张订单走过的路；路上的小块描红边。"""
    x0 = x0 if T['lang'] != 'en' else 640; n = len(rows); bh = (bottom - top - gap * (n - 1)) / n; W = 1800 - x0; lw = max(170, round(max(tw(a, 36) for a, _ in rows) * 1.12 + 50)); cw_ = W - lw - 24; d = ''; z = ''; mids = []      # 层名一栏按最长的层名定宽
    s = hdr(title) + P(120, top, 'sub reveal', text, min(500, x0 - 170), 'p', 'font-size:34px;line-height:1.6')
    FC = min(fit(c, (cw_ - 16 * (len(c) - 1) - 24) / len(c) - 20, 32, 22) for _, c in rows)      # 各层小块的字一样大
    for i, (nm, chips) in enumerate(rows):
        y = top + i * (bh + gap); z += PIC('b1card1', x0, y, W, bh, L('一块浅色的布', 'A piece of pale cloth'), '16px')      # 各层只有先后、没有轻重，一律浅色；试过越往下越深，会让人以为越往下越重要
        G = fit([a for a, _ in rows], lw - 40, 40, 24); z += P(x0 + 26, round(y + bh / 2 - G * .7), 'ti reveal', nm, lw - 30, 'p', f'font-size:{G}px;color:{INK}')
        k = len(chips); g = 16; w_ = (cw_ - g * (k - 1) - 24) / k; ch = bh - 56; F = FC
        for j, c in enumerate(chips):
            x = x0 + lw + j * (w_ + g); yy = y + 28; on = j == path[i]
            d += f'<rect x="{x:.1f}" y="{yy:.1f}" width="{w_:.1f}" height="{ch:.1f}" rx="10" fill="#FFFFFF" stroke="{RED if on else LINE}" stroke-width="{3 if on else 1.5}"/>'
            F2 = min(F, max(20, int((w_ - 8) / max(.1, tw(c, 1)))))      # 块窄了（每层 6 块、英文）按真实字宽再缩；还放不下就折成两行
            if tw(c, F2) > w_ - 8 and ' ' in c:
                h1, h2 = c.split(' ', 1); xm = x + w_ / 2
                d += f'<text x="{xm:.1f}" y="{yy + ch / 2 + F2 * .36 - F2 * .6:.1f}" text-anchor="middle" fill="{RED if on else INK}" style="font-size:{F2}px"><tspan x="{xm:.1f}">{h1}</tspan><tspan x="{xm:.1f}" dy="{F2 * 1.2:.1f}">{h2}</tspan></text>'
            else: d += txt(x + w_ / 2, yy + ch / 2 + F2 * .36, c, F2, RED if on else INK)
            if on: mids.append((x + w_ / 2, yy, yy + ch))
    th = ''
    for (xa, _, ya), (xb, yb, _) in zip(mids, mids[1:]):
        ym = (ya + yb) / 2; th += f'<path d="M{xa:.1f} {ya:.1f} C{xa:.1f} {ym:.1f} {xb:.1f} {ym:.1f} {xb:.1f} {yb:.1f}" fill="none" stroke="{RED}" stroke-width="4"/>'
    th += f'<line x1="{mids[0][0]:.1f}" x2="{mids[0][0]:.1f}" y1="{top - 40}" y2="{mids[0][1]:.1f}" stroke="{RED}" stroke-width="4"/><circle cx="{mids[-1][0]:.1f}" cy="{mids[-1][2] + 14:.1f}" r="8" fill="{RED}"/>'
    a, b = note; s += P(112, bottom - 150 - 104, 'wn reveal', a, None, 'p', 'font-size:120px;line-height:130px') + P(120, bottom - 110, 'sub reveal', b, 500, 'p', 'font-size:30px;line-height:1.5')
    th += f'<line x1="120" x2="200" y1="{bottom - 284}" y2="{bottom - 284}" stroke="{RED}" stroke-width="5"/>'
    return s + z + deco(0, 0, 1920, 1080, th + d)


# ---------- 方案对比 ----------
def plans(title, sub, opts, rec, tag, top=300, bottom=1000, gap=32):
    """方案对比：2–4 张卡片，推荐的那张高出一截、深靛蓝布底、白字，右上角一个红色“推荐”签；每张：方案名、一句话、一个大数（投入）、3–5 条要点。"""
    n = len(opts); w = (1680 - gap * (n - 1)) / n; NF = min(120, *(int((w - 96 - 12 - tw(' ' + u_, 32)) / (tw(m_, 100) * 1.04) * 100) for _, _, m_, u_, _ in opts)); s = hdr(title) + P(120, 186, 'sub reveal', sub, 1500, 'p', 'font-size:34px'); d = ''; z = ''; z0 = ''
    for i, (lab, nm, num, unit, pts) in enumerate(opts):
        x = 120 + i * (w + gap); on = i == rec; y = top - 40 if on else top; h = bottom - y; c1, c2 = ('#FFFFFF', '#C3D8F2') if on else (INK, MUT)
        if on: z0 += PIC('b1card4', x, y, w, h, L('一块深靛蓝的布', 'A piece of deep indigo cloth'), '20px')
        else: d += card(x, y, w, h, 20)
        p = 48; z += P(round(x + p), y + 48, 'reveal', lab, round(w - 2 * p), 'p', f'font-size:26px;letter-spacing:.12em;color:{"#9DBBE6" if on else MUT}')
        z += P(round(x + p), y + 92, 'ti reveal', nm, round(w - 2 * p), 'p', f'font-size:48px;color:{c1}')
        z += P(round(x + p - 4), y + 176, 'wn reveal', num + f'<small style="font-size:32px"> {unit}</small>', None, 'p', f'font-size:{NF}px;line-height:130px;color:{c1}')
        yy = y + 340; d += f'<line x1="{x + p:.1f}" x2="{x + p + 80:.1f}" y1="{yy - 22}" y2="{yy - 22}" stroke="{RED}" stroke-width="4"/>'
        rh = (bottom - 40 - yy) / len(pts); tw2 = w - 2 * p - 30
        for pf, pl in ((30, 42), (28, 38), (26, 36), (24, 34)):      # 要点折行太多就一起缩
            if all(nlines(t, pf, tw2 * .97) * pl <= rh - 8 for t in pts): break
        else:
            from indigo_schema import PageError
            raise PageError(f'the points under "{nm}" are too long for {n} cards; shorten them or use fewer points')
        for k, t in enumerate(pts):
            d += f'<circle cx="{x + p + 8:.1f}" cy="{yy + k * rh + 21:.1f}" r="6" fill="{c1}"/>'
            z += P(round(x + p + 30), round(yy + k * rh), 'reveal', t, round(w - 2 * p - 30), 'p', f'font-size:{pf}px;line-height:{pl}px;color:{c1 if on else INK}')
            if k: d += f'<line x1="{x + p:.1f}" x2="{x + w - p:.1f}" y1="{yy + k * rh - 14:.1f}" y2="{yy + k * rh - 14:.1f}" stroke="{"#5B7DB5" if on else LINE}" stroke-width="1.5"/>'
        if on:
            tw_ = tw(tag, 28) + 44; ty = y + 44 if tw(lab, 26) * 1.12 + 24 <= w - 2 * p - tw_ else y - 25      # 卡片窄、放不下就骑在卡片上沿
            d2 = f'<rect x="{x + w - p - tw_:.1f}" y="{ty}" width="{tw_:.1f}" height="50" rx="25" fill="{RED}"/>' + txt(x + w - p - tw_ / 2, ty + 35, tag, 28, '#FFFFFF')
    return s + z0 + deco(0, 0, 1920, 1080, d) + z + deco(0, 0, 1920, 1080, d2)


# ---------- 风险矩阵 ----------
TINT = ['#EEF3FA', '#DDE7F4', '#C8D8EE', '#AFC5E5', '#F8D9D1']
def riskm(title, tr, axes, rl, cl, risks, head, x0=262, top=232, S=666, LH=720):      # 12-24：九宫格从 720 缩到 666，底下“影响”那行离页底从 25 像素放到 80 多；右边清单的高度（LH）不变
    """风险矩阵：左边 3×3 格（竖着是可能性、横着是影响），越往右上越深，右上角那格是淡红；每个风险一个编号圆点落在格里（右上角的点是红的）。
    右边按编号列出风险和应对。4–8 个风险。格子和点是可编辑的形状。"""
    c = S / 3; d = ''; z = ''; cnt = {}; cloth_ = ''
    for r in range(3):
        for k in range(3):
            sc = (2 - r) + k; cloth_ += PIC("t4sr" if sc == 4 else f"t4s{sc}", x0 + k * c + 3, top + r * c + 3, c - 6, c - 6, "", "4px")
    for r in range(3): d += txt(x0 - 26, top + r * c + c / 2 + 11, rl[r], 30, MUT, 'end')
    for k in range(3): d += txt(x0 + k * c + c / 2, top + S + 48, cl[k], 30, MUT)
    d += f'<line x1="{x0 - 112}" x2="{x0 - 112}" y1="{top + S}" y2="{top}" stroke="{MUT}" stroke-width="2"/><path d="M{x0 - 120} {top + 14} L{x0 - 112} {top} L{x0 - 104} {top + 14}" fill="none" stroke="{MUT}" stroke-width="2"/>'
    d += f'<line x1="{x0}" x2="{x0 + S}" y1="{top + S + 78}" y2="{top + S + 78}" stroke="{MUT}" stroke-width="2"/><path d="M{x0 + S - 14} {top + S + 70} L{x0 + S} {top + S + 78} L{x0 + S - 14} {top + S + 86}" fill="none" stroke="{MUT}" stroke-width="2"/>'
    z += P(120, top - 56, 'sub reveal', axes[0], 240, 'p', 'font-size:28px')
    z += P(x0 + S + 20, top + S + 60, 'sub reveal', axes[1], 200, 'p', 'font-size:28px')
    for i, (nm, r, k, _) in enumerate(risks):
        j = cnt.get((r, k), 0); cnt[(r, k)] = j + 1
    seen = {}
    for i, (nm, r, k, _) in enumerate(risks):
        m = cnt[(r, k)]; j = seen.get((r, k), 0); seen[(r, k)] = j + 1; red = r == 0 and k == 2
        cx = x0 + k * c + c / 2 + (j - (m - 1) / 2) * 76; cy = top + r * c + c / 2; q = 32
        if m > 3:      # 一格里四个以上：排成两行，别跑出格子
            q, sp = (32, 76) if m <= 6 else (26, min(58, (c - 58) / 3)); w_ = math.ceil(m / 2); row = j // w_; here = min(w_, m - row * w_); cx = x0 + k * c + c / 2 + (j % w_ - (here - 1) / 2) * sp; cy += (row - .5) * sp
        d += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{q}" fill="{"#FFFFFF" if red else INK}" stroke="#FFFFFF" stroke-width="{0 if red else 3}"/>' + txt(cx, cy + (11 if q == 32 else 9), str(i + 1), q, RED if red else '#FFFFFF')
    X1 = x0 + S + 130; W = 1800 - X1; rh = LH / len(risks); HF = fit([h_ for *_, h_ in risks], (W - 56) * (.97 if T['lang'] != 'en' else .90), 30, 24)
    import indigo_fit as FT
    for t1, t2, nf, HF, lh in ((18, 66, 34, HF, 1.4), (10, 52, 32, min(HF, 26), 1.3), (8, 46, 30, 24, 1.3)):      # 风险多、应对折成两行时收紧，别压到下一条的线
        if t2 + max(len(FT.wrap(h_, HF, (W - 56) * .97, False)) for *_, h_ in risks) * HF * lh <= rh - 3: break
    else: raise FT.too_long('one of the actions', W - 56, 24, 2 if rh >= 112 else 1)
    z += P(X1, top - 56, 'sub reveal', head, W, 'p', 'font-size:28px;letter-spacing:.12em')
    for i, (nm, r, k, how) in enumerate(risks):
        y = top + i * rh; red = r == 0 and k == 2
        d += f'<line x1="{X1}" x2="1800" y1="{y:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1.5"/>' + f'<circle cx="{X1 + 18}" cy="{y + t1 + 22:.1f}" r="18" fill="{RED if red else INK}"/>' + txt(X1 + 18, y + t1 + 30, str(i + 1), 22, '#FFFFFF')
        z += P(X1 + 56, round(y + t1), 'ti reveal', nm, W - 56, 'p', f'font-size:{nf}px' + (f';color:{RED}' if red else ''))
        z += P(X1 + 56, round(y + t2), 'sub reveal', how, W - 56, 'p', f'font-size:{HF}px;line-height:{lh}')
    return hdr(title, tr) + cloth_ + deco(0, 0, 1920, 1080, d) + z


def _page_预算(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['预算'] = sec('预算与实际', budget(*t['budget']))
    return d['预算']

def _page_点阵(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['点阵'] = sec('点阵占比', dots(*t['dotm']))
    return d['点阵']

def _page_份额(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['份额'] = sec('份额变化', share(*t['share']))
    return d['份额']

def _page_流向(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['流向'] = sec('流向图', sankey(*t['sankey']))
    return d['流向']

def _page_甘特(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['甘特'] = sec('甘特图', gantt(*t['gantt']), True)
    return d['甘特']

def _page_辐射(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['辐射'] = sec('中心辐射', hub(*t['hub']), True)
    return d['辐射']

def _page_韦恩(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['韦恩'] = sec('韦恩图', venn(*t['venn']))
    return d['韦恩']

def _page_分层(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['分层'] = sec('分层架构', layers(*t['layers']))
    return d['分层']

def _page_方案(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['方案'] = sec('方案对比', plans(*t['plans']))
    return d['方案']

def _page_风险矩阵(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['风险矩阵'] = sec('风险矩阵', riskm(*t['riskm']))
    return d['风险矩阵']
PAGES = {'预算': _page_预算, '点阵': _page_点阵, '份额': _page_份额, '流向': _page_流向, '甘特': _page_甘特, '辐射': _page_辐射, '韦恩': _page_韦恩, '分层': _page_分层, '方案': _page_方案, '风险矩阵': _page_风险矩阵}


MEDIA = dict(b3venn='b3-dyed.jpg')
