"""第三批“常用图表”6 页（12-17 加）：柱子加折线（左右两根轴）、几条折线、满意度条（百分比堆积）、同心圆环、产品线大表、数据看板。
图表都是原生的（indigo_chart 写 XML，改数字图跟着变）；网页上的 SVG 按 WPS 的画法算位置。图表外面的字和线用 deco()，导出时变成 PPTX 里的形状。文案在 indigo_text（键名见 pages()）。"""
import math
from indigo_base import P
from indigo_text import T
import indigo_chart as C
from indigo_a import INK, MUT, RED, em, big, BGI, H, TR, automax
import indigo_a
from indigo_b import fig, cols, txt, bars, deco, tw, money, show
LINE = '#C5D3E4'; AX = '#9DB0C8'

def groups(years, n, cw, w, y=0):
    """横轴下面再写一行年份：每年一组，上面一根细线（单独一张 deco，导出成线和字）"""
    k = len(years); per = n // k; s = ''
    for j, yr in enumerate(years):
        a = cw * per * j + 24; b = cw * per * (j + 1) - 24
        s += f'<line x1="{a:.1f}" x2="{b:.1f}" y1="{y + 2}" y2="{y + 2}" stroke="{LINE}" stroke-width="2"/>' + txt((a + b) / 2, y + 46, yr, 30, MUT)
    return s

def combo(cats, years, rev, mar, names, lab, x=120, y=236, w=1680, h=680, top=56, gap=40, bar=None, band=(.71, .92), cap=.78):      # 12-24：柱子拉高加粗（原来最高的柱子只到图高的一半、间隙 58%）。bar=None 时柱子能多高就多高（最高到图高的 cap），只要每根柱子顶上的数字离红线上的点还有 22 像素；红线排在 band 那一条带里（从下往上 71%–92%），贴着柱顶走、互不相碰
    """营收柱 + 利润率折线：柱子用左轴（去年浅丝、今年深靛蓝丝），红线用右边的次坐标轴，排在柱子上方那一条带里，两组数各管各的刻度。"""
    V = [money(v) for v in rev]; n = len(cats); k = n // len(years); ph = h - 64; P_ = ph - top
    lo, hi = min(mar), max(mar); R_ = max(hi - lo, .5) / (band[1] - band[0]); mn2 = lo - band[0] * R_; mx2 = mn2 + R_
    if bar is None: bar = max(.3, min([cap] + [((m - mn2) / R_ - (16 + .8 * (34 if i >= n - k else 30) + 7.5 + 22) / P_) * max(V) / v for i, (v, m) in enumerate(zip(V, mar)) if v > 0]))
    mx = max(V) / bar      # 左轴不显示刻度，最大值不用凑整
    st = indigo_a.step(max(V), mx)      # 顶不写死，写格距：在 PPTX 里把营收改大，柱子整排变矮，不会顶到头
    dm = max(1, C.places(mar)); pf = C.code('0"%"', dm)      # 线上的百分数：至少一位小数，写了两位就两位
    xr = C.lines(cats, [dict(name=names[1], vals=mar, color=RED, w=4.5, fmt=C.code('0', dm), marker=dict(size=9, fill='#FFFFFF', line=(RED, 3)), labels=dict(size=30, pos='t', color=RED, fmt=pf))],
                 (0, top / h, 1, P_ / h), dict(line=AX, lineW=3, size=32, color=MUT, max=None if st else mx, unit=st, min=0),
                 bars=[dict(name=names[0], vals=V, fill=dict(pic='a'), pts={i: dict(pic='b') for i in range(n - k, n)},
                            labels=dict(size=30, pos='outEnd', color=MUT, fmt=T['fmt'], each=[dict(i=i, color=INK, size=34) for i in range(n - k, n)]))],
                 ax2=dict(min=round(mn2, 3), max=round(mx2, 3)), gap=gap)
    cw, bw, X = cols(n, w, gap, 1); Y = lambda v: top + P_ * (1 - v / mx); Y2 = lambda v: top + P_ * (1 - (v - mn2) / (mx2 - mn2))
    s = bars('a', 'stripa', [(X(i), Y(v), bw, ph - Y(v)) for i, v in enumerate(V) if i < n - k]) + bars('b', 'stripb', [(X(i), Y(v), bw, ph - Y(v)) for i, v in enumerate(V) if i >= n - k])
    s += ''.join(txt(X(i) + bw / 2, Y(v) - 16, show(v), 34 if i >= n - k else 30, INK if i >= n - k else MUT) for i, v in enumerate(V))
    s += f'<line x1="0" x2="{w}" y1="{ph}" y2="{ph}" stroke="{AX}" stroke-width="3"/>' + ''.join(txt(cw * (i + .5), ph + 46, c, 32, MUT) for i, c in enumerate(cats))
    pts = [(cw * (i + .5), Y2(m)) for i, m in enumerate(mar)]
    s += f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{RED}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>'
    s += ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="7.5" fill="#FFFFFF" stroke="{RED}" stroke-width="3"/>' + txt(a, b - 22, f'{m:.{dm}f}%', 30, RED) for (a, b), m in zip(pts, mar))
    return fig(x, y, w, h, xr, s, ['a', 'b'], lab) + deco(x, y + h + 4, w, 60, groups(years, n, cw, w))

def mline(cats, years, series, hl, lab, x=120, y=236, w=1680, h=690, top=40):
    """几条折线：重点那条红（带点），其他靛蓝由深到浅；每条线末端写“名字 数值”，标签右边对齐末端那个点，收在图里。点在每格正中（不贴边，标签和横轴字都不出版心）。"""
    series = [(nm, [money(q) for q in v]) for nm, v in series]; n = len(cats); ph = h - 64; P_ = ph - top; mx = automax(max(max(v) for _, v in series)); Y = lambda v: top + P_ * (1 - v / mx); cw = w / n; Xc = lambda i: cw * (i + .5)
    blues = iter(['#0A2D64', '#4A75B0', '#8FAFD6', '#B9CCE4']); S = []; s = ''
    fmt = T['fmt']
    ends = [Y(v[-1]) - 20 for _, v in series]; ny = list(ends); order = sorted(range(len(series)), key=lambda i: ends[i])
    PL = [[(Xc(i), Y(a)) for i, a in enumerate(v)] for _, v in series]; LW = [tw(f'{nm} {show(v[-1])}', 32 if nm == hl else 30) for nm, v in series]; xe = Xc(n - 1) + 2
    def hits(b, k, done):      # 末端标签（右边对齐末端点）的框碰没碰到任何一条线、已放好的标签、出没出图
        x0, x1, y0, y1 = xe - LW[k] - 4, xe + 2, b - 26, b + 8
        if y0 < 4 or y1 > ph - 10: return True
        if any(not (y1 < ny[q] - 26 or y0 > ny[q] + 8) for q in done): return True
        if done and b <= max(ny[q] for q in done): return True      # 名字从上到下的次序和线末端的次序一样
        for pl in PL:
            for (ax, ay), (bx, by) in zip(pl, pl[1:]):
                if bx < x0 or ax > x1: continue
                for t in range(21):
                    px, py = ax + (bx - ax) * t / 20, ay + (by - ay) * t / 20
                    if x0 <= px <= x1 and y0 - 3 <= py <= y1 + 3: return True
        return False
    done = []
    for k in order:      # 从上往下一条条放：先试末端点正上方；碰到线或别的字，就上下每 4px 找离末端最近、什么都不碰的地方；实在没有就退回“不压别的字”的位置
        e = ends[k]; cand = sorted(range(int(e) - 160, int(e) + 161, 4), key=lambda b: (abs(b - e), b)); cand = [e] + cand
        ok = next((b for b in cand if not hits(b, k, done)), None)
        if ok is None:
            ok = next((b for b in cand if 4 + 26 <= b <= ph - 18 and all(b - ny[q] >= 36 for q in done)), max([e] + [ny[q] + 36 for q in done]))
        ny[k] = ok; done.append(k)
    if ny and max(ny) > ph - 14:      # 挤到横轴上了：整排往上推
        up = max(ny) - (ph - 14); ny = [q - up for q in ny]
    for si, (nm, v) in enumerate(series):
        dy = ny[si] - ends[si]; V = v; red = nm == hl; c = RED if red else next(blues); lbl = f'{nm} {show(V[-1])}'; size = 32 if red else 30
        off = -(tw(lbl, size) / 2 + 2) / w
        S.append(dict(name=nm, vals=V, color=c, w=6 if red else 4.5, fmt=fmt, marker=dict(size=8, fill='#FFFFFF', line=(RED, 3)) if red else None,
                      labels=dict(size=size, color=c, pos='t', fmt=fmt, show=dict(SerName=1, Val=1), sep=' ', each=[dict(i=j, delete=1) for j in range(n - 1)] + [dict(i=n - 1, lx=off, **({'ly': dy / h} if abs(dy) > .01 else {}))])))
        pts = [(Xc(i), Y(a)) for i, a in enumerate(V)]
        s += f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="{6 if red else 4.5}" stroke-linejoin="round" stroke-linecap="round"/>'
        if red: s += ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6.5" fill="#FFFFFF" stroke="{RED}" stroke-width="3"/>' for a, b in pts)
        a, b = pts[-1]; s += txt(a + 2, b - 20 + dy, lbl, size, c, 'end')
    st = indigo_a.step(max(max(v) for _, v in series), mx); xr = C.lines(cats, S, (0, top / h, 1, P_ / h), dict(line=AX, lineW=3, size=32, color=MUT, min=0, max=None if st else mx, unit=st), between='between')
    s += f'<line x1="0" x2="{w}" y1="{ph}" y2="{ph}" stroke="{AX}" stroke-width="3"/>' + ''.join(txt(Xc(i), ph + 46, c, 32, MUT) for i, c in enumerate(cats))
    k = n // len(years)
    dv = deco(x, y, w, ph, ''.join(f'<line x1="{cw * k * j:.1f}" x2="{cw * k * j:.1f}" y1="{top - 10}" y2="{ph - 4}" stroke="{LINE}" stroke-width="2" stroke-dasharray="10 10"/>' for j in range(1, len(years))))
    return dv + fig(x, y, w, h, xr, s, [], lab) + deco(x, y + h + 4, w, 60, groups(years, n, cw, w))

LIK = (('a', 'hs1', '#FFFFFF'), ('b', 'hs2', '#FFFFFF'), ('c', 'hs3', INK), ('r', 'hsr', '#FFFFFF'))
def likert(cats, items, lab, x=120, y=320, w=1680, h=690, gap=48):
    """满意度：每项一根横条，四段从“非常满意”到“不满意”（深靛蓝 → 浅 → 红），加起来 100%。原生百分比堆积条形图，丝线贴图拉伸；太窄的段不写数（红段总写）。"""
    n = len(items); k = len(cats); names = [a for a, _ in items]; lw = max(tw(a, 34) for a in names) + 40; pw = w - lw; dp = C.places(*[v for _, v in items])
    S = []; hide = lambda v, j: (v[j] < 5 and j < k - 1) or tw(C.num(v[j], dp), 30) + 6 > pw * v[j] / sum(v)      # 12-24：字比这一段还宽也不写
    for j, c in enumerate(cats):
        key, src, col = LIK[j] if j < k - 1 else LIK[3]
        S.append(dict(name=c, vals=[v[j] for _, v in items], fill=dict(pic=key),
                      labels=dict(size=30, pos='ctr', color=col, fmt=C.code('0', dp), each=[dict(i=i, delete=1) for i, (_, v) in enumerate(items) if hide(v, j)])))
    xr = C.bar(names, S, (lw / w, 0, pw / w, 1), dict(rev=1, size=34, color=INK), dir='bar', grouping='percentStacked', gap=gap)
    rb = h / n; bt = rb / (1 + gap / 100); s = ''
    for j, c in enumerate(cats):
        key, src, col = LIK[j] if j < k - 1 else LIK[3]; R_ = []; T_ = ''
        for i, (_, v) in enumerate(items):
            a = sum(v[:j]) / sum(v); b = v[j] / sum(v); yy = rb * i + (rb - bt) / 2; R_.append((lw + pw * a, yy, pw * b, bt))
            if not hide(v, j): T_ += txt(lw + pw * (a + b / 2), yy + bt / 2 + 11, C.num(v[j], dp), 30, col)
        s += bars(key, src, R_) + T_
    s += ''.join(txt(lw - 26, rb * i + rb / 2 + 12, a, 34, INK, 'end') for i, a in enumerate(names))
    # 图例：在条形上方，从条形左边起排（和条形对齐）
    lg = ''; lx = x + lw
    for j, c in enumerate(cats):
        key, src, col = LIK[j] if j < k - 1 else LIK[3]
        lg += f'<img class="abs reveal" style="left:{lx:.0f}px;top:{y - 74}px;width:30px;height:30px;object-fit:cover;border-radius:3px" src="{{{{sw{src}}}}}" alt="">' + P(round(lx + 44), y - 82, 'sub reveal', c, None, 'p', 'font-size:30px')
        lx += 44 + tw(c, 30) + 56
    return fig(x, y, w, h, xr, s, ['a', 'b', 'c', 'r'], lab) + lg

def crings(items, lab, note, key='', x=1020, y=232, d=780, hole=36):
    """同心圆环：一个比率一圈，100% = 3/4 圈（从 12 点顺时针到 9 点），左上角空出来，每圈的名字和数写在圈头左边。
    底下是一张真丝线绕的圈（rings270），原生圆环图盖在上面：完成那段不填（透出丝线），没完成那段蒙一层浅色纱，留白段不填。改完成率，露出来的丝线就跟着变长变短。"""
    n = len(items); names = [a for a, _ in items]; vals = [v for _, v in items]; low = min(range(n), key=lambda i: vals[i]); veil = ('#F5F8FC', .84)
    xr = C.rings(names, vals, [(None, veil, None)] * n, (0, 0, 1, 1), hole=hole, gap=round(100 / 3, 4))
    R0 = d / 2; r0 = R0 * hole / 100; t = (R0 - r0) / n; cx = cy = d / 2; s = ''
    pt = lambda f, r: (cx + r * math.sin(f * 2 * math.pi), cy - r * math.cos(f * 2 * math.pi))
    for i, v in enumerate(vals):
        a, b = .75 * v / 100, .75; ri, ro = r0 + t * i, r0 + t * (i + 1)
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = pt(a, ro), pt(b, ro), pt(b, ri), pt(a, ri); g = int(b - a > .5)
        s += f'<path d="M{x1:.1f} {y1:.1f}A{ro:.1f} {ro:.1f} 0 {g} 1 {x2:.1f} {y2:.1f}L{x3:.1f} {y3:.1f}A{ri:.1f} {ri:.1f} 0 {g} 0 {x4:.1f} {y4:.1f}Z" fill="{veil[0]}" fill-opacity="{veil[1]}"/>'
    o = f'<img class="abs reveal" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px" src="{{{{rings270}}}}" alt="几圈丝线绕成的环，每圈四分之三圈，最外面一圈是红的">' + fig(x, y, d, d, xr, s, [], lab)
    for i, (nm, v) in enumerate(items):
        ym = y + cy - (r0 + t * (i + .5)); vt = f'{v}%'; vw = tw(vt, 40) + 6; nw = tw(nm, 30) + 8; R = x + cx - 22
        o += P(round(R - vw), round(ym - 28), 'wn reveal', vt, round(vw), 'p', f'font-size:40px;line-height:48px;text-align:right;color:{RED if i == low else INK}')
        o += P(round(R - vw - 14 - nw), round(ym - 21), 'sub reveal', nm, round(nw), 'p', f'font-size:30px;line-height:40px;text-align:right;color:{RED if i == low else MUT}')
    # 左边：离目标最远的那一项单独放大（红色大数 + 名字 + 一句话），和右边的圈上下对齐，左下角不空
    v = vals[low]; o += P(120, 318, 'sub reveal', key, 760, 'p', 'font-size:30px;letter-spacing:.06em')
    o += P(110, 368, 'sn reveal', f'{v}<small style="font-size:150px;letter-spacing:0">%</small>', None, 'p', f'font-size:300px;line-height:300px;color:{RED}')
    o += P(120, 690, 'ti reveal', names[low], 760, 'p', 'font-size:48px')
    o += deco(0, 0, 1920, 1080, f'<line x1="120" x2="240" y1="776" y2="776" stroke="{RED}" stroke-width="5"/>')
    return o + P(120, 808, 'reveal', note, 820, 'p', 'font-size:34px;line-height:1.6;color:#33496A')

def bigtable(heads, rows, total, top=236, bottom=1016):
    """大表格（原生表格）：表头是一条靛蓝斜纹布，底边一根红线；十来行用细线隔开；增长最快的那个数标红，合计自动算。行数 6–12 都排得下。"""
    zh = T['lang'] != 'en'; num = lambda v: show(money(v)); L = list(rows); S0 = sum(r[1] for r in L); S1 = sum(r[2] for r in L)
    M = [(a, b, c, (c / b - 1) * 100, c / S1 * 100, m) for a, b, c, m in L]; best = max(range(len(M)), key=lambda i: M[i][3])
    M.append((total, S0, S1, (S1 / S0 - 1) * 100, 100.0, sum(c * m for _, _, c, m in L) / S1))
    n = len(M); hh = 84; rh = min(76, (bottom - top - hh - 6) / n); F = round(min(34, rh * .5)); W = [470, 230, 230, 250, 230, 270]
    pc = lambda v, sg=False: ('+' if sg and v >= 0 else '−' if v < 0 else '') + f'{abs(v):.1f}%'
    def td(c, t, st, r):
        last = r == n - 1; bd = f'border-top:{3 if last else 1.5}px solid {INK if last else "#D5DFEC"}' if r else 'border-top:0 none transparent'
        al = 'left' if c == 0 else 'right'
        return f'<td style="width:{W[c]}px;{bd};text-align:{al};padding:0 {28 if c == len(W) - 1 else 0}px 0 {28 if c == 0 else 0}px;{st}">{t}</td>'
    b = ''
    for r, (a, x0, x1, g, sh, m) in enumerate(M):
        f = f'font-size:{F}px'; fn = f'font-size:{F + 2}px'; last = r == n - 1
        b += (f'<tr style="height:{rh:.1f}px">' + td(0, a, f + f';color:{INK}', r) + td(1, f'<span class="nu">{num(x0)}</span>', fn + f';color:{MUT}', r) + td(2, f'<span class="nu">{num(x1)}</span>', fn + f';color:{INK}', r)
              + td(3, f'<span class="nu">{pc(g, True)}</span>', fn + f';color:{RED if r == best else MUT if g < 0 else INK}', r) + td(4, f'<span class="nu">{pc(sh)}</span>', fn + f';color:{INK}', r)
              + td(5, f'<span class="nu">{pc(m)}</span>', fn + f';color:{INK}', r) + '</tr>')
    th = lambda c, t: f'<th style="width:{W[c]}px;text-align:{"left" if c == 0 else "right"};padding:0 {28 if c == len(W) - 1 else 0}px 0 {28 if c == 0 else 0}px;color:#FFFFFF;font-size:30px;border:0 none transparent">{t}</th>'
    return (f'<img class="abs reveal" style="left:120px;top:{top}px;width:1680px;height:{hh}px" src="{{{{band}}}}" alt="">'
            + f'<div class="abs reveal" style="left:120px;top:{top + hh}px;width:1680px;height:4px;background:{RED}"></div>'
            + f'<table class="abs tb reveal" style="left:120px;top:{top}px;width:1680px"><tr style="height:{hh}px">' + ''.join(th(c, t) for c, t in enumerate(heads)) + f'</tr>{b}</table>')

def dash(cards, months, top=262):
    """数据看板：3 × 2 张卡片（4、5 张也能排：一行最多 3 张），每张写指标名、大数字、比去年，底下一条原生小走势（浅丝布 + 靛蓝线，最后一个月一个红圈）。降了的那项字是红的。"""
    n = len(cards); per = 3; rows = math.ceil(n / per); cw = 472; st = (1680 - cw) / (per - 1); rh = (1010 - top) / rows; o = ''
    (f1, f2, f3), (o1, o2, o3, o4), sh = ((40, 144, 34), (40, 100, 290, 380), 290) if rows == 1 else ((32, 92, 28), (14, 58, 168, 226), 112)      # 只有一行（3 张）：字和走势放大，填满整页
    for i, (nm, v, dl, sp, up) in enumerate(cards):
        r, c = divmod(i, per); L = 120 + st * c; y0 = top + rh * r
        if c: o += f'<div class="abs reveal" style="left:{L - (st - cw) / 2:.0f}px;top:{y0 + 18:.0f}px;width:2px;height:{rh - 56:.0f}px;background:#D5DFEC"></div>'
        if r and c == 0: o += f'<div class="abs reveal" style="left:120px;top:{y0 - 20:.0f}px;width:1680px;height:2px;background:#D5DFEC"></div>'
        o += P(round(L), round(y0 + o1), 'sub reveal', nm, cw, 'p', f'font-size:{f1}px')
        o += P(round(L - 4), round(y0 + o2), 'wn reveal', big(v, f2), cw, 'p', f'font-size:{f2}px;line-height:{round(f2 * 1.087)}px')
        o += P(round(L), round(y0 + o3), 'sub reveal', dl, cw, 'p', f'font-size:{f3}px;color:{"#33496A" if up else RED}')
        lo, hi = min(sp), max(sp); g = max(hi - lo, 1e-6); mn, mx = lo - g * .9, hi + g * .18; h = sh; w = cw; Y = lambda q: h * (1 - (q - mn) / (mx - mn)); Xc = lambda k: w * k / (len(sp) - 1)
        ex = 14   # 图框往右、往上多留 14 像素，最后那个红圈不被图框切掉（线还是到卡片右边为止）
        xr = C.area(months, dict(name=nm, vals=sp, fill=dict(pic='s')), (0, ex / (h + ex), w / (w + ex), h / (h + ex)), dict(hideCats=1, min=round(mn, 3), max=round(mx, 3)),
                    top=dict(color='#1F4F94', w=3.5, dpts=[dict(i=len(sp) - 1, size=8, fill='#FFFFFF', line=(RED, 3))]))
        pts = [(Xc(k), Y(q)) for k, q in enumerate(sp)]; pl = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        s = (f'<clipPath id="dashsp{i}"><polygon points="0,{h} {pl} {w},{h}"/></clipPath><image data-pic="s" href="{{{{spark}}}}" x="0" y="{min(b for _, b in pts):.1f}" width="{w}" height="{h - min(b for _, b in pts):.1f}" preserveAspectRatio="none" clip-path="url(#dashsp{i})"/>'
             f'<polyline points="{pl}" fill="none" stroke="#1F4F94" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="6.5" fill="#FFFFFF" stroke="{RED}" stroke-width="3"/>')
        o += fig(round(L), round(y0 + o4 - ex), w + ex, h + ex, xr, f'<g transform="translate(0 {ex})">{s}</g>', ['s'], f'{nm}：{v}')
    return o

def _page_双轴(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, ys, rv, mr, nm, l = t['combo']
    d['双轴'] = sec('营收和利润率', V + combo(c, ys, rv, mr, nm, l) + H(a, 1000) + TR(b, 1150))
    return d['双轴']

def _page_走势(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, ys, S, hl, l = t['mline']
    d['走势'] = sec('各区域走势', V + mline(c, ys, S, hl, l) + H(a, 1000) + TR(b, 1150))
    return d['走势']

def _page_满意度(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, L, l = t['likert']
    d['满意度'] = sec('客户满意度', V + likert(c, L, l) + H(a, 1000) + TR(b, 1150))
    return d['满意度']

def _page_比率(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, L, l, nt = t['crings']
    d['比率'] = sec('四个比率', V + crings(L, l, nt, t['cringsk']) + H(a, 1000) + TR(b, 1150))
    return d['比率']

def _page_明细(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, hs, L, tt = t['bigtable']
    d['明细'] = sec('产品线明细', V + bigtable(hs, L, tt) + H(a, 1500) + TR(b, 1300))
    return d['明细']

def _page_看板(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, L = t['dash']
    d['看板'] = sec('数据看板', V + dash(L, t['months']) + H(a, 1150) + TR(b, 1100))
    return d['看板']
PAGES = {'双轴': _page_双轴, '走势': _page_走势, '满意度': _page_满意度, '比率': _page_比率, '明细': _page_明细, '看板': _page_看板}

MEDIA = dict(rings270='rings270.png', band='band.jpg', spark='spark.jpg', **{f'{k}': f'{k}.jpg' for k in ('hs1', 'hs2', 'hs3', 'hsr')}, **{f'sw{k}': f'sw-{k}.jpg' for k in ('hs1', 'hs2', 'hs3', 'hsr')})
