"""深蓝布纹：布层走势图（几层布从后往前叠成远山）、和同行比（“我们”那一列是一幅搭在红线上垂下来的布）。"""
import math
from indigo_schema import PageError
import indigo_fit as FT
from indigo_c import nlines
from indigo_base import P
from indigo_text import T
import indigo_chart as C
from indigo_a import INK, MUT, RED, em, fit, big, BGI, IMG, H, TR, automax
from indigo_b import fig, txt, deco, tw, money, show, UID
LINE = '#C5D3E4'; EDGE = '#2B5FA8'

def mline2(cats, years, series, hl, lab, x=120, y=236, w=1680, h=704, top=44, m=60, side='up'):
    """几个区域的走势：一个区域一层布，从后往前叠成远山（原生面积图，每层贴一块布；不是堆积，每层的顶边就是它自己的数）。
    几层是同一种斜纹布，都是顶上染得最深、往下变浅（越高越深），所以前一层的深色山脊压在后一层的浅色上，层次自己就分开了；
    要看的那一层（hl）顶边是一根红线、每个季度一个白点，别的层顶边是细白线。每层右头写“名字 数值”，收在版心里。
    布左右对齐版心：第一个点在 x、最后一个点在 x + w；图框比布左右各宽 m，标签才不会被图框挡住。横轴的字是数据标签，头尾两个挪进版心。
    12-24 WPS：要右对齐（或左对齐）在某个点上的标签，用“靠左 / 靠右”的摆法（标签整个在点的一侧、紧挨着点），再按固定的距离挪。原来用“居中在点上方”再挪半个字宽，
    字一宽（超出图框右边）WPS 会先把它往里挤、再挪，结果偏左：“华南 1,090” 偏 30、英文长名字偏 137，压到别的线上。GAP = WPS 里“靠左 / 靠右”的字离点多远（量出来约 20，线越粗再加半个线宽）。"""
    GAP = 20
    S = sorted(((nm, [money(q) for q in v]) for nm, v in series), key=lambda s: -max(s[1])); n = len(cats); k = len(S)
    for (na, va), (nb, vb) in zip(S, S[1:]):      # 布是按最高点从后往前叠的、名字写在右头：前面那层只能偶尔冒到后面那层上面（样稿里就有一处），冒得多了、或者在右头冒出来，就看不明白了
        over = [j for j in range(n) if vb[j] > va[j]]
        if vb[-1] > va[-1]: raise PageError(f'"{nb}" ends above "{na}" although "{na}" has the higher peak: cloth layers are stacked by peak and labelled at the right end, so this data would read wrongly. Use the layout "multi-line"')
        if len(over) * 2 >= n: raise PageError(f'"{nb}" is above "{na}" at {len(over)} of the {n} points although "{na}" has the higher peak: these lines cross too much for cloth layers. Use the layout "multi-line"')
    CS = FT.keep(cats, 32, w / (n - 1) - 20, 22, 'a category name')      # 横轴的字：一格放不下先缩
    ph = h - 64; P_ = ph - top; mx = automax(max(max(v) for _, v in S)); Y = lambda v: top + P_ * (1 - v / mx); Xc = lambda i: m + w * i / (n - 1); W = w + 2 * m
    fmt = T['fmt']; xs = [Xc(i) for i in range(n)]; key = [f'ml{min(i, 4)}' for i in range(k)]
    ground = lambda i: None if i == 0 else S[i - 1][0]      # 这层顶边上面露出来的是哪一层（最后面那层上面是页面）
    UID[0] += 1; cid = f'ml2c{UID[0]}_'; X = []; s = '<defs>' + ''.join(f'<clipPath id="{cid}{i}"><polygon points="{xs[0]:.1f},{ph} ' + ' '.join(f'{a:.1f},{Y(b):.1f}' for a, b in zip(xs, v)) + f' {xs[-1]:.1f},{ph}"/></clipPath>' for i, (_, v) in enumerate(S)) + '</defs>'
    for i, (nm, v) in enumerate(S):
        t0 = Y(max(v)); s += f'<g class="cbar"><g clip-path="url(#{cid}{i})"><image data-pic="l{i}" href="{{{{c1{key[i]}}}}}" x="{m}" y="{t0:.1f}" width="{w}" height="{ph - t0:.1f}" preserveAspectRatio="none"/></g></g>'
    LB = []      # 已经写好的名字的基线
    for i, (nm, v) in enumerate(S):
        red = nm == hl; c = RED if red else '#FFFFFF'; lw = 6 if red else 2.5; pts = [(a, Y(b)) for a, b in zip(xs, v)]; size = 34 if red else 30; lbl = f'{nm} {show(v[-1])}'
        s += f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round"/>'
        if red: s += ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6.5" fill="#FFFFFF" stroke="{RED}" stroke-width="3"/>' for a, b in pts)
        below = side == 'own' or (side == 'mix' and not red); dy = (30 + size * .55) if below else -20; ex, ey = pts[-1]
        if not below:      # 写在线头上方的字：左头别顶到上面那条线（至少留 10），也别压到自己的线（至少留 8）；一般情况不动，仍是线头上方 20
            lx0, lx1 = ex - 14 - tw(lbl, size), ex - 14; at = lambda ys_, q: max(ys_[j] + (ys_[j + 1] - ys_[j]) * (min(max(q, xs[j]), xs[j + 1]) - xs[j]) / (xs[j + 1] - xs[j]) for j in range(n - 1) if xs[j] <= q <= xs[j + 1]) if xs[0] <= q <= xs[-1] else ys_[0 if q < xs[0] else -1]
            qs = [lx0, lx1] + [q for q in xs if lx0 < q < lx1]; own = [b_ for _, b_ in pts]
            if i:
                up = [Y(b_) for b_ in S[i - 1][1]]; ulw = 6 if S[i - 1][0] == hl else 2.5; gap_ = (ey + dy - size * .70) - (max(at(up, q) for q in qs) + ulw / 2)
                if gap_ < 10: dy = min(dy + 10 - gap_, -(8 + lw / 2 + (7 if red else 0)))
            lowest = min(at(own, q) for q in qs) - lw / 2 - 8 - ey
            if dy > lowest: dy = lowest
            LW_ = lambda t: 6 if S[t][0] == hl else 2.5; YS_ = [[Y(b_) for b_ in S[t][1]] for t in range(k)]
            def free(yb):      # 字（基线在 yb）碰没碰到别的线：那条线在字的这一段里整个在字上面、或整个在字下面，才算没碰
                for t in range(k):
                    vs = [at(YS_[t], q) for q in qs]
                    if t != i and not (all(v_ + LW_(t) / 2 <= yb - size * .70 - 4 for v_ in vs) or all(v_ - LW_(t) / 2 >= yb + 4 for v_ in vs)): return False
                return all(abs(yb - q) >= 40 for q in LB)      # 也别和已经写好的名字叠在一起（名字都靠右头对齐，上下至少隔开一行）
            if not free(ey + dy):      # 线头上方放不下（上面那条线贴得太近，或有线从这里穿过）：改写到自己这条线下面（自己这层布上）；下面也没地方就停
                below = True; dy = max(30 + size * .55, max(at(own, q) for q in qs) + lw / 2 + 8 + size * .70 - ey)
                if ey + dy + 6 > ph or not free(ey + dy): raise PageError(f'no room to label "{nm}" at the right end ({show(v[-1])}): another line ends too close to it. Use the layout "multi-line" for this data')
        # 字落在哪块布上：写在线头下面就是自己这层，写在上面就是后一层（最后面那层上面是页面）。布越往下越浅，按字所在的高度估一下染得多深，深底白字、浅底深字
        j = i if below else i - 1; lc = INK
        if j >= 0: t1 = Y(max(S[j][1])); u = min(1, max(0, (ey + dy - size * .35 - t1) / (ph - t1))); lc = '#FFFFFF' if .17 + 1.15 * (1 - u) ** 1.55 > .62 else INK
        s += txt(ex - 14, ey + dy, lbl, size, lc, 'end'); LB.append(ey + dy)
        X.append(dict(name=nm, vals=v, fill=dict(pic=f'l{i}'), line=(c, lw), fmt=fmt, marker=dict(size=8, fill='#FFFFFF', line=(RED, 3)) if red else None,
                      labels=dict(size=size, color=lc, pos='b' if below else 't', fmt=fmt, wrap='none', show=dict(SerName=1, Val=1), sep=' ', each=[dict(i=j, delete=1) for j in range(n - 1)] + [dict(i=n - 1, pos='l', lx=(GAP + lw / 2 - 14) / W, ly=(dy - size * .35 + 1) / h)])))
    # 横轴：季度名写在点的正下方，头一个左对齐、最后一个右对齐（都在版心里）
    al = lambda i: 'start' if i == 0 else 'end' if i == n - 1 else 'middle'
    s += ''.join(txt(xs[i], ph + 46, c, CS, MUT, al(i)) for i, c in enumerate(cats))
    axl = dict(name='（横轴的字，不用改）' if T['lang'] != 'en' else '(axis labels: leave as is)', size=CS, color=MUT, each=[dict(i=i, pos='r' if i == 0 else 'l' if i == n - 1 else 'ctr', ly=(46 - CS * .35) / h, **({'lx': -GAP / W} if i == 0 else {'lx': GAP / W} if i == n - 1 else {})) for i in range(n)])      # 头一个左对齐、最后一个右对齐、中间的居中，都是“字的中心对着点”再往下挪同样多，所以一排字一样高
    xr = C.layers(cats, X, (m / W, top / h, w / W, P_ / h), dict(min=0), axlab=axl)
    per = n // len(years); g = ''
    for j, yr in enumerate(years):      # 年份：每年一段细线，写在季度下面
        a = xs[per * j] - m - (0 if j == 0 else 44); b = xs[per * (j + 1) - 1] - m + (0 if j == len(years) - 1 else 44)
        g += f'<line x1="{a:.1f}" x2="{b:.1f}" y1="2" y2="2" stroke="{LINE}" stroke-width="2"/>' + txt((a + b) / 2, 46, yr, 30, MUT)
    return fig(x - m, y, W, h, xr, s, [f'l{i}' for i in range(k)], lab) + deco(x, y + h + 4, w, 60, g)

def versus2(heads, rows, x=120, top=248, w=1680, nw=470):
    """和同行比：表格，“我们”那一列是一幅搭在红线上垂下来的深靛蓝布（下边散着线头），布上的字是白的；每行最好的那格旁边一个红线绣的勾。2–4 家、3–7 行。
    布的宽度跟着列宽走；行高按“布面垂到最后一行下面一点、线头和影子还留在页面里”算。"""
    k, n = len(heads), len(rows); cw = (w - nw) / k; sc = cw / 576; y0 = top + 82; yt = top - 44      # 素材 c1-hang：图宽 666，布宽 576（左右各 45 是影子）；图高 1730，布面到 1613，下面 80 是线头、再 30 是影子
    rh = min(150, (1080 - 24 - 110 * sc - 16 - y0) / n); yb = y0 + rh * n; cx0 = x + nw; s = ''; LN = '#C5D3E4'
    s += f'<div class="abs reveal" style="left:{x}px;top:{yt - 2}px;width:{w}px;height:4px;background:{RED}"></div>'      # 红线：整张表的顶线，布就搭在它上面
    s += (f'<img class="abs reveal" style="left:{cx0 - 45 * sc:.1f}px;top:{yt - 4}px;width:{666 * sc:.1f}px;height:{yb + 16 + 117 * sc - yt + 4:.0f}px;object-fit:cover;object-position:50% 100%" src="{{{{c1hang}}}}" '
          f'alt="{"一幅深靛蓝的布搭在红线上垂下来，下边散着线头" if T["lang"] != "en" else "A length of deep indigo cloth hanging over a red thread, its fringe loose"}">')
    HS = FT.keep(heads, 34, cw - 24, 24, 'a name in "players"')      # 列头一行放不下先缩
    for j, h_ in enumerate(heads):
        s += P(round(cx0 + cw * j), top, 'reveal' if j == 0 else 'sub reveal', h_, round(cw), 'p', f'font-size:{HS}px;line-height:48px;text-align:center;color:{"#FFFFFF" if j == 0 else MUT}')
    F = fit([r[0] for r in rows], nw - 30, 40, 26)
    if any(nlines(r[0], F, nw - 20) * F * 1.3 > rh - 8 for r in rows): raise FT.too_long('the name of a row', nw - 20, 26, max(1, int((rh - 8) / (26 * 1.3))))
    FV = []      # 每一列的数：放不下（连同后面的勾）先整列缩小，缩到 28 还放不下就停
    for j in range(k):
        fs = 52 if j == 0 else 44; need = max(tw(FT.plain(r[1][j]), fs) * .97 + (2 * 78 if r[2] == j else 0) for r in rows)
        if need > cw - 8: fs = int(fs * (cw - 8) / need)
        if fs < 28: raise FT.too_long('a value', cw - 8 - 2 * 78, 28)
        FV.append(fs)
    for r, (nm, vals, best) in enumerate(rows):
        y = y0 + rh * r
        for yy in ((y, y + rh) if r == n - 1 else (y,)):      # 横线：布的左右两边是灰蓝细线，布上是一道淡淡的白线
            s += f'<div class="abs reveal" style="left:{x}px;top:{yy:.0f}px;width:{nw}px;height:2px;background:{LN}"></div>' + (f'<div class="abs reveal" style="left:{cx0 + cw:.0f}px;top:{yy:.0f}px;width:{w - nw - cw:.0f}px;height:2px;background:{LN}"></div>' if k > 1 else '')
            s += f'<div class="abs reveal" style="left:{cx0:.0f}px;top:{yy:.0f}px;width:{cw:.0f}px;height:2px;background:rgba(255,255,255,.26)"></div>'
        s += P(x, round(y + rh / 2 - F * .68 - (nlines(nm, F, nw - 20) - 1) * F * .65), 'reveal', nm, nw - 20, 'p', f'font-size:{F}px;line-height:1.3;color:{INK}')
        for j, v in enumerate(vals):
            fs = FV[j]; cx = cx0 + cw * (j + .5)
            s += P(round(cx - cw / 2), round(y + rh / 2 - fs * .62), 'wn reveal', v, round(cw), 'p', f'font-size:{fs}px;line-height:1.2;text-align:center;color:{"#FFFFFF" if j == 0 else MUT}')
            if j == best: s += IMG('check', cx + tw(v, fs) * .97 / 2 + 14, y + rh / 2 - 40, 64, 64, '')      # 勾紧跟在字后面：按真实字宽算（em() 对英文大写估得偏宽，勾会离得远）
    return s

def V(): return BGI('veilh')
def _page_布层(sec):
    a, b, c, ys, S, hl, l = T['mline']
    return sec('各区域走势', V() + mline2(c, ys, S, hl, l) + H(a, 1000) + TR(b, 1150))
def _page_同行(sec):
    a, b, hs, L = T['versus']
    return sec('和同行比', V() + versus2(hs, L) + H(a, 1100) + TR(b, 1100))
PAGES = {'布层': _page_布层, '同行': _page_同行}
MEDIA = dict({f'c1{k}': f'c1-{k}.jpg' for k in ('ml0', 'ml1', 'ml2', 'ml3', 'ml4')}, c1hang='c1-hang.webp', c1loom='c1-loom.jpg', c1drying='c1-drying.jpg', c1swatch='c1-swatch.jpg', c1tape='c1-tape.jpg', **{f'c1fish{n}': f'c1-fish{n}.jpg' for n in (3, 4, 5, 6)}, **{f'c1stairs{n}': f'c1-stairs{n}.jpg' for n in (3, 4, 5)}, c1plaidd='c1-plaid-d.jpg')
