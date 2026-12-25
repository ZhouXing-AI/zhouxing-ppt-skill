"""深蓝布纹：热力图、量筒、排名变化、分支图、分工表、路线、看板。"""
import json, math, pathlib
from indigo_schema import PageError
from indigo_base import P
from indigo_text import T
import indigo_chart as C
from indigo_a import INK, MUT, RED, em, fit, big, IMG, BGI
from indigo_b import tw, deco, fig, cols, bars, txt, legend, show, money
from indigo_f import PIC, L
from indigo_g import dlines
from indigo_h import hdr

D1, D2 = (0, 140, 280, 420, 560, 700), (0, 60, 120, 180, 240)      # 分支绳子现成的几种落点（像素）
MEDIA = dict(b5heat='b5-heat.webp', b5duty='b5-duty.webp', b5glass='b5-glass.webp', b5dye='b5-dye.png', b5fr='b5-fr.webp', b5fb='b5-fb.webp', b5slabel='b5-slabel.webp', b5rthread='b5-rthread.webp', b5btnlead='b5-btnlead.webp', b5btnsup='b5-btnsup.webp', b5pearl='b5-pearl.webp',
             **{f'b5kp{i}': f'b5-kp{i}.webp' for i in (1, 2, 3)}, **{f'b5sw{i}': f'b5-sw{i}.webp' for i in range(1, 7)}, **{f'b5route{n}': f'b5-route{n}.jpg' for n in (3, 4, 5, 6)}, b5c0='b5-c0.webp',
             **{f'b5c{l}d{d}{m}': f'b5-c{l}-{d}{m}.webp' for l, D in ((1, D1), (2, D2)) for d in D for m in ('', 'm') if d or not m})
SK, SKD = '#FF6A4D', '#C3D8F2'      # 深布上的红字、浅蓝字
def stop(msg): raise PageError(msg)
def fits(what, texts, w, hi, lo, lines=1):
    """一组字排进 w 宽：先缩（hi → lo），还不行就折到 lines 行，再不行就停。返回 (字号, 最多几行)"""
    F = fit(texts, w, hi, lo)
    ln = lambda t, f: max(dlines(t, f, w), 1 if tw(t, f) <= w else 2 if tw(t, f) <= w * 1.75 else 3)      # 标题字、正文字宽窄不一样：两种都量，按宽的算
    while F > lo and max(ln(t, F) for t in texts) > 1: F -= 1
    n = max(ln(t, F) for t in texts)
    if n > lines: t = max(texts, key=lambda q: tw(q, 1)); stop(f'{what} "{t}" is too long: about {max(2, int(w * lines / lo * (1.9 if T["lang"] == "en" else 1)))} characters fit. Shorten it')
    return F, n


# ---------- 热力图 ----------
RAMP = [(0, (218, 231, 246)), (.36, (150, 190, 235)), (.56, (76, 134, 207)), (.78, (26, 82, 162)), (1, (14, 46, 104))]
BASE, AL = (66, 116, 186), .80      # 底布的平均颜色、格子底色的不透明度：底布的织纹从格子里透出来
def shade(t):
    for (a, p), (b, q) in zip(RAMP, RAMP[1:]):
        if t <= b: k = (t - a) / (b - a); return tuple(p[i] + (q[i] - p[i]) * k for i in range(3))
    return RAMP[-1][1]
def lum(c): f = [(v / 255 / 12.92 if v / 255 <= .04045 else ((v / 255 + .055) / 1.055) ** 2.4) for v in c]; return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]
def heat(title, tr, heads, rows, tot, top=318, bottom=946, x=120):
    """热力图：一整块布，一行一个区域、一列一个月，越深数越大。原生表格盖在一整块真布上，格子底色半透明，织纹从下面透出来；在 PPT 里改数字、改这一格的底色都行。
    最大的一格用红线缝一圈。3–6 行、4–12 列都行；最右边是每行合计（自动算；tot 不写就没有合计这一列）。"""
    n, m = len(rows), len(heads); V = [[money(v) for v in r[1]] for r in rows]; lo, hi = min(map(min, V)), max(map(max, V))
    Fn = fit([r[0] for r in rows], 200, 40, 28); fits('the row name', [r[0] for r in rows], 380, Fn, 28); LW = round(max(tw(r[0], Fn) for r in rows) + 36); S = [show(sum(v)) for v in V]; RW = round(max([tw(s, 42) for s in S] + [tw(tot, 28)]) + 40) if tot else 0; cw = (1680 - LW - RW) / m
    F, _ = fits('the number', [show(q) for v in V for q in v], cw - 14, 32 if m > 8 else 36, 22); Fh, _ = fits('the column name', list(heads), cw - 6, 28, 20); rh = (bottom - top) / n; hh = 62
    # 底布图 1390×700，布在图里：x 20–1370、y 30–630，下面是线头
    kx, ky = cw * m / 1350, (bottom - top) / 600; s = hdr(title, tr) + f'<img class="abs reveal" style="left:{x + LW - 20 * kx:.1f}px;top:{top - 30 * ky:.1f}px;width:{1390 * kx:.1f}px;height:{700 * ky:.1f}px" src="{{{{b5heat}}}}" alt="{L("一整块靛蓝织布，下边散着线头", "A length of indigo cloth with a loose fringe")}">'
    st = 'border:0 none transparent;padding:0;'; h = f'<tr style="height:{hh}px"><td style="{st}width:{LW}px"></td>' + ''.join(f'<td style="{st}width:{cw:.2f}px;text-align:center;font-size:{Fh}px;color:{MUT}">{c}</td>' for c in heads) + (f'<td style="{st}width:{RW}px;text-align:right;font-size:28px;color:{MUT}">{tot}</td>' if tot else '') + '</tr>'
    for (nm, _), v, t_ in zip(rows, V, S):
        h += f'<tr style="height:{rh:.1f}px"><td style="{st}font-size:{Fn}px;color:{INK}">{nm}</td>'
        for q in v:
            c = shade((q - lo) / ((hi - lo) or 1)); g = [max(0, min(255, round((c[i] - (1 - AL) * BASE[i]) / AL))) for i in range(3)]; dark = lum(c) < .27
            h += f'<td style="{st}text-align:center;font-size:{F}px;color:{"#FFFFFF" if dark else INK};background:rgba({g[0]},{g[1]},{g[2]},{AL})"><span class="nu">{show(q)}</span></td>'
        h += (f'<td style="{st}text-align:right;font-size:42px;color:{INK}"><span class="nu">{t_}</span></td>' if tot else '') + '</tr>'
    s += f'<table class="abs tb reveal" style="left:{x}px;top:{top - hh}px;width:1680px;table-layout:fixed">{h}</table>'
    r, c = max(((i, j) for i in range(n) for j in range(m)), key=lambda q: V[q[0]][q[1]]); i_ = 9
    return s + deco(round(x + LW + cw * c), round(top + rh * r), round(cw), round(rh), f'<rect x="{i_}" y="{i_}" width="{cw - 2 * i_:.1f}" height="{rh - 2 * i_:.1f}" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="17 9" stroke-linecap="round"/>')


# ---------- 量筒 ----------
def gauge(title, tr, items, goal, y=212, x=120, w=1680):
    """量筒：一项指标一支玻璃量筒，染液装到几成就是完成了几成，一根红线横在 100%，没过红线就是超额完成。3–6 支。
    items = [(名称, 完成率, 说明)]。染液是原生柱状图（贴图拉伸填充），改数字，液面跟着升降；刻度一格 10%。"""
    n = len(items); V = [v for _, v, _ in items]; lx = max(0, 96 - (w / n / 2 - 74)); X0 = x; x += lx; w -= lx; cw = w / n      # 量筒图 260×720：筒内液柱 x 63.5–196.5，底在 y 661.5（按 1:1 摆）
    mx = max(120, math.ceil(max(V) / 10) * 10 + 10); bw = 133; bt = y + 655; ph = 560; Y = lambda v: ph * (1 - v / mx); gap = (cw / bw - 1) * 100; xc = lambda i: cw * (i + .5)
    s = hdr(title, tr)
    for i in range(n): s += IMG('b5glass', x + xc(i) - 130, y, 260, 720, L('一支玻璃量筒', 'A glass measuring cylinder') if not i else '')
    LB = [f'{C.num(v, C.places(V))}%' for v in V]; FS = max(26, min(42, int(42 * (bw - 14) / max(tw(t, 42) for t in LB))))      # 带小数的数（107.5%）比染液还宽：整排一起缩小，不伸出量筒
    top = [abs((Y(v) + ph) / 2 - Y(100)) < FS / 2 + 12 for v in V]; LY = [Y(v) + FS / 2 + 24 if t else (Y(v) + ph) / 2 for v, t in zip(V, top)]      # 完成率 190% 上下：居中的数字正好压在 100% 的红线上，这一支改写到液面下面
    xr = C.bar([a for a, *_ in items], [dict(name=tr or title, vals=V, fill=dict(pic='a'), labels=dict(size=FS, pos='ctr', color='#FFFFFF', fmt=C.code('0"%"', C.places(V)), **(dict(each=[dict(i=i, pos='inEnd') for i, t in enumerate(top) if t]) if any(top) else {})))], (0, 0, 1, 1), dict(max=mx, min=0, hideCats=1, size=30), gap=gap)
    sv = bars('a', 'b5dye', [(xc(i) - bw / 2, Y(v), bw, ph - Y(v)) for i, v in enumerate(V)]) + ''.join(txt(xc(i), LY[i] + round(FS / 3), LB[i], FS, '#FFFFFF') for i, v in enumerate(V))
    s += fig(x, bt - ph, w, ph, xr, sv, ['a'], tr or title); d = ''
    for i, v in enumerate(V):      # 刻度：液面以上深色、以下白色，各是一个形状
        for lo, hi, c in ((0, v, '#FFFFFF'), (v, mx, '#3E6FB0')):
            q = [(g, 12 if g < v else 26 if g % 50 == 0 else 16) for g in range(10, mx, 10) if lo < g <= hi and abs(g - v) > .5 and abs(Y(g) - LY[i]) > 26]
            if q: d += f'<path d="{" ".join(f"M{xc(i) + 62 - ln:.1f} {Y(g):.1f}L{xc(i) + 62:.1f} {Y(g):.1f}" for g, ln in q)}" fill="none" stroke="{c}" stroke-width="2.5" stroke-opacity=".75"/>'
    s += deco(x, bt - ph, w, ph, d) + f'<img class="abs reveal" style="left:{X0}px;top:{bt - ph + Y(100) - 10:.1f}px;width:{w + lx}px;height:20px" src="{{{{b5rthread}}}}" alt="{L("一根绷直的红线，标着目标", "A taut red thread marking the target")}">'
    a, b = goal; s += P(X0, round(bt - ph + Y(100) - 44), 'sub reveal', a, None, 'p', f'font-size:26px;line-height:34px;color:{RED}') + P(X0, round(bt - ph + Y(100) + 14), 'reveal', b, None, 'p', f'font-size:26px;line-height:34px;color:{RED}')
    F, _ = fits('the name', [a for a, *_ in items], cw - 40, 40, 28); D, _ = fits('the line under a cylinder', [c for *_, c in items], cw - 24, 28, 22)
    for i, (a, _, c) in enumerate(items): s += P(round(x + xc(i) - cw / 2 + 8), y + 726, 'ti reveal', a, round(cw - 16), 'p', f'font-size:{F}px;line-height:1.35;text-align:center') + P(round(x + xc(i) - cw / 2 + 8), round(y + 726 + F * 1.35 + 6), 'sub reveal', c, round(cw - 16), 'p', f'font-size:{D}px;text-align:center')
    return s


# ---------- 排名变化 ----------
LINES = ['#F4F8FE', '#CFE1F6', '#A3C5EE', '#7BA9E3', '#5B8DD6', '#4A79C2']
def smooth(p):
    d = f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for i in range(len(p) - 1):
        a, b, c, e = p[max(0, i - 1)], p[i], p[i + 1], p[min(len(p) - 1, i + 2)]; d += f'C{b[0] + (c[0] - a[0]) / 6:.1f} {b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (e[0] - b[0]) / 6:.1f} {c[1] - (e[1] - b[1]) / 6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d
def ranks(title, tr, cats, items, key=None, x=120, y=232, h=768):
    """排名变化：一样东西一根线，第 1 名在最上面，看谁超过了谁。涨得最多的那根是红线，其余由白到蓝；最右边是现在的名次，配一块布样。
    原生折线图（竖轴倒着放），表格里填的就是名次，改名次线就跟着走。items = [(名称, [每期名次], 说明, 布样号)]，3–6 根，4–8 期。"""
    Fr = 34; w = 1800 - 112 - round(max(max(tw(a, Fr) for a, *_ in items), max(tw(c, 26) for _, _, c, _ in items)) + 4) - 24 - x; n = len(items); m = len(cats); up = max(range(n), key=lambda i: items[i][1][0] - items[i][1][-1]) if key is None else key; fits('the name', [a for a, *_ in items], 330, 34, 34); fits('the line under a name', [c for _, _, c, _ in items], 330, 26, 26); hd = 64; px0, px1 = 86, w - 40; ph = h - hd; rh = ph / n; X = lambda j: px0 + (px1 - px0) * j / (m - 1); Y = lambda r: hd + rh * (r - .5); Fc, _ = fits('the period', list(cats), (px1 - px0) / (m - 1) - 14, 28, 20)
    order = sorted(range(n), key=lambda i: items[i][1][-1]); col = {}; it = iter(LINES)
    for i in order: col[i] = RED if i == up else next(it)
    dr = [i for i in order if i != up] + [up]      # 红线画在最上面
    ser = [dict(name=items[i][0], vals=items[i][1], color=col[i], w=13 if i == up else 8, smooth=True, shadow=True, marker=dict(size=14 if i == up else 10, fill='#0B2C62', line=(col[i], 5 if i == up else 4))) for i in dr]
    xr = C.lines(cats, ser, (px0 / w, hd / h, (px1 - px0) / w, ph / h), dict(size=Fc, color=SKD, vrev=1, min=.5, max=n + .5, unit=1), between='midCat')
    sv = ''.join(txt(X(j), 30, c, Fc, SKD) for j, c in enumerate(cats))
    for i in dr:
        p = [(X(j), Y(r)) for j, r in enumerate(items[i][1])]; W_ = 13 if i == up else 8
        sv += f'<path d="{smooth(p)}" fill="none" stroke="{col[i]}" stroke-width="{W_}" stroke-linecap="round" stroke-linejoin="round" style="filter:drop-shadow(0 5px 4px #03102A88)"/>' + ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{12 if i == up else 9}" fill="#0B2C62" stroke="{col[i]}" stroke-width="{5 if i == up else 4}"/>' for a, b in p)
    s = BGI('t4cloth0', '') + hdr(title, tr, True) + deco(x, y, w, h, ''.join(txt(0, Y(r + 1) + 12, str(r + 1), 34, '#8FB4E6', 'start') for r in range(n))) + fig(x, y, w, h, xr, sv, [], tr)
    xs = x + w + 24; F = Fr
    for r, i in enumerate(order):
        yc = y + hd + rh * (r + .5); s += IMG(f'b5sw{items[i][3]}', xs - 6, yc - 50, 100, 100, '') + P(round(xs + 112), round(yc - F * .7 - 20), 'ti reveal', items[i][0], None, 'p', f'font-size:{F}px;line-height:1.4;color:{SK if i == up else "#FFFFFF"}') + P(round(xs + 112), round(yc + F * .7 - 18), 'sub reveal', items[i][2], None, 'p', f'font-size:26px;line-height:36px;color:{SKD}')
    return s


# ---------- 分支图 ----------
def cord(lv, x0, y0, dx):
    """从 (x0, y0) 垂下来、往旁边偏 dx 的一段绳子：现成的几种里挑落点最近的，横着微微拉一点"""
    fam, pad, H, top = (D1, 40, 360, 20) if lv == 1 else (D2, 30, 270, 15); a = abs(dx); d = min(fam, key=lambda q: abs(q - a) if q or a < 20 else 1e9); k = a / d if d else 1; W = (d + 2 * pad) * k
    return IMG(f'b5c{lv}d{d}' + ('m' if dx < 0 and d else ''), round(x0 - pad * k if dx >= 0 or not d else x0 + pad * k - W, 1), y0 - top, round(W, 1), H, '')
def branch(title, root, teams, y=250):
    """分支图：一根粗绳从页顶垂下来，在负责人这里分成几股，每股再分成几根细绳，谁带谁一眼看清。
    teams = [(组名, 组长, 人数, [(小组, 人数)…])]，2–5 组、每组 1–3 个小组，一共不超过 10 个。每段绳子、每个线箍都是单独的图。"""
    lv = [g for *_, L_ in teams for g in L_]; st = 1680 / len(lv); X = []; q = 0; s = P(120, 84, 'reveal', title, 780, 'h2'); z = ''; t_ = ''
    for *_, L_ in teams: X.append([120 + st * (q + i + .5) for i in range(len(L_))]); q += len(L_)
    tx = [sum(v) / len(v) for v in X]; x0 = 960 if len(teams) % 2 == 0 or abs(tx[len(tx) // 2] - 960) > 90 else tx[len(tx) // 2]; y1, y2 = y + 320, y + 560; un = L('人', '')
    LB = [f'{b}　{c} 人' if T['lang'] != 'en' else f'{b}, {c} people' for _, b, c, _ in teams]; av = [(xt - 40 - (tx[i - 1] + 30 if i and tx[i - 1] < x0 - 30 else 120)) if xt < x0 - 30 else ((tx[i + 1] - 30 if i + 1 < len(tx) else 1800) - xt - 40) for i, xt in enumerate(tx)]      # 组名能用的宽度
    F = max(26, min([46] + [int(w_ / tw(a, 1.03)) for (a, *_), w_ in zip(teams, av)])); G = max(22, min([30] + [int(w_ / tw(q_, 1.03)) for q_, w_ in zip(LB, av)])); two = any(tw(q_, G) > w_ for q_, w_ in zip(LB, av)); up = 0
    if two: LB = [q_.replace('　', '<br>').replace(', ', '<br>', 1) for q_ in LB]; up = round(G * 1.4)
    if len(teams) > 3: up = round((F * 1.3 + 4 + G * 1.4 * (2 if two else 1)) / 2 + 2) - 96 + 0      # 四五组时外侧的绳子从名字上方经过：名字放低，和绳结平齐
    H_, _ = fits('the small team name', [a for a, _ in lv], st - 20, 34, 24, 2)
    for (a, *_), q_, w_ in zip(teams, LB, av): fits('the team name', [a], w_, F, F); fits('the line under a team name', q_.split('<br>'), w_, G, G)
    for (a, b, c, L_), xt, xs, lab in zip(teams, tx, X, LB):
        s += ''.join(cord(2, xt, y1, v - xt) for v in xs); z += cord(1, x0, y, xt - x0)
        lf = xt < x0 - 30; wd = 330; xl = round(xt - 40 - wd if lf else xt + 40); al = 'text-align:right;' if lf else ''
        t_ += P(xl, y1 - 96 - up, 'ti reveal', a, wd, 'p', f'{al}font-size:{F}px;line-height:1.3') + P(xl, round(y1 - 96 - up + F * 1.3 + 4), 'sub reveal', lab, wd, 'p', f'{al}font-size:{G}px;line-height:1.4')
        for (nm, k_), v in zip(L_, xs): t_ += P(round(v - st / 2 + 8), y2 + 34, 'wn reveal', big(f'{k_} {un}'.strip(), 84), round(st - 16), 'p', 'font-size:84px;line-height:92px;text-align:center') + P(round(v - st / 2 + 8), y2 + 132, 'sub reveal', nm, round(st - 16), 'p', f'font-size:{H_}px;text-align:center')
    s += z + IMG('b5c0', x0 - 45, y - 252, 90, 257, L(f'一根粗绳从页顶垂下来，分成 {len(teams)} 股，再分成 {len(lv)} 股', f'A thick rope hangs from the top and splits into {len(teams)} cords, then {len(lv)}')) + IMG('b5fr', x0 - 40, y - 30, 80, 60, '')
    for xt, xs in zip(tx, X): s += IMG('b5fb', xt - 33, y1 - 27, 66, 55, '') + ''.join(IMG('b5fb', v - 24, y2 - 20, 48, 40, '') for v in xs)
    fits('the name at the top', [root[0]], 1740 - x0, 46, 46); fits('the line under the name at the top', [root[1]], 1740 - x0, 30, 30)
    return s + P(round(x0 + 56), y - 122, 'ti reveal', root[0], None, 'p', 'font-size:46px;line-height:1.3') + P(round(x0 + 56), y - 56, 'sub reveal', root[1], None, 'p', 'font-size:30px;line-height:1.4') + t_


# ---------- 分工表 ----------
def duty(title, labs, people, rows, top=372, bottom=992, x=120):
    """分工表：横着是人，竖着是事，缝在一整块浅色布上。主要负责的钉一颗红扣子，配合的钉一颗蓝扣子，每行只有一颗红的。
    people = [(名字, 照片号)]，3–7 人；rows = [(事, 说明, {人的序号: 1 负责 / 0 配合})]，3–6 件。底下是原生表格，扣子是单独的图，可以拖、可以复制。"""
    n, m = len(rows), len(people); rh = (bottom - top) / n; lw = 520 if m < 6 else 440; cw = (1680 - lw - 30) / m; b = min(118, rh * .74, cw * .62); D = min(124, cw * .62)
    xl = 1800 - tw(labs[1], 32); xk = xl - 52 - 44 - tw(labs[0], 32); fits('the label', list(labs), 300, 32, 32); s = P(120, 84, 'reveal', title, round(xk - 64 - 48 - 120), 'h2') + ''.join(IMG(k_, round(q_ - 54), 97, 44, 44, '') + P(round(q_), 98, 'sub reveal', a_, None, 'p', 'font-size:32px;line-height:42px') for k_, q_, a_ in (('b5btnlead', xk - 10, labs[0]), ('b5btnsup', xl, labs[1]))) + f'<img class="abs reveal" style="left:{x - 10}px;top:{top - 10}px;width:1700px;height:{bottom - top + 20}px" src="{{{{b5duty}}}}" alt="{L("一块浅蓝的布，锯齿剪刀剪的边", "A pale blue cloth with pinked edges")}">'
    F, _ = fits('the job name', [a for a, *_ in rows], lw - 70, 42, 28); G, gl = fits('the line under a job', [a for _, a, _ in rows], lw - 70, 28, 22, 2)
    while F * 1.4 * (1 + gl) > rh - 6 and F > 26: F -= 1      # 格子里每一行都按大字的行高排
    G = min(G, round(F * .82))
    if F * 1.4 * (1 + gl) > rh - 2: stop(f'the lines under the jobs are too long for {n} rows: keep each on one line, about {int((lw - 70) / 22 * (1.9 if T["lang"] == "en" else 1))} characters')
    st = 'border:0 none transparent;padding:0;'; h = ''
    for r, (a, c, _) in enumerate(rows):
        bd = 'border:0 none transparent;' + (f'border-top:2px solid #7FAAE0;' if r else '')
        h += f'<tr style="height:{rh:.1f}px"><td style="{bd}padding:0 0 0 44px;width:{lw}px;font-size:{F}px;line-height:1.4;color:{INK}">{a}<br><span class="gx" style="font-size:{G}px;color:#2F4F7F">{c}</span></td>' + ''.join(f'<td style="{bd}padding:0;width:{cw:.1f}px"></td>' for _ in people) + f'<td style="{bd}padding:0;width:30px"></td></tr>'
    s += f'<table class="abs tb reveal" style="left:{x}px;top:{top}px;width:1680px;table-layout:fixed">{h}</table>'; N, _ = fits('the name', [a for a, _ in people], cw - 16, 32, 22)
    for j, (nm, k) in enumerate(people):
        xc = x + lw + cw * (j + .5); s += PIC(k if isinstance(k, str) else f'b1team{k}', xc - D / 2, top - 62 - D, D, D, L(f'{nm}的照片', f'Photo of {nm}'), '50%') + P(round(xc - cw / 2 + 8), top - 54, 'reveal', nm, round(cw - 16), 'p', f'font-size:{N}px;line-height:44px;text-align:center;color:{INK}')
        for r, (_, _, who) in enumerate(rows):
            if j in who: q = b if who[j] else b * .86; s += IMG('b5btnlead' if who[j] else 'b5btnsup', xc - q / 2, top + rh * (r + .5) - q / 2, q, q, '')
    return s


# ---------- 路线 ----------
RT = json.loads((pathlib.Path(__file__).parent / 'indigo_routes.json').read_text())
def route(title, tr, items):
    """路线：整幅深靛蓝布上，一根红绳弯弯绕绕铺过去，沿路几站各扎一颗白珠针，最后一站大一点。3–6 站，每种站数一张底图；字放在绳子空出来的那一边。
    items = [(月份, 做什么, 说明)]。珠针是单独的图。"""
    n = len(items); q = RT[str(n)]; w = {3: 440, 4: 360, 5: 310, 6: 262}[n]; F, _ = fits('the name', [a for _, a, _ in items], w, 44, 28); D, _ = fits('the line under a name', [b for *_, b in items], w, 30, 22, 2); B = 104 if n < 6 else 88
    s = BGI(f'b5route{n}', L('深靛蓝的布上，一根红绳弯弯绕绕铺过去', 'A red cord winds its way across deep indigo cloth')) + hdr(title, tr, True)
    for i, ((m, a, b), (px, py), (tx, sd)) in enumerate(zip(items, q['st'], q['tx'])):
        nl = dlines(b, D, w); Ht = B * 1.08 + F * 1.4 + D * 1.45 * nl + 6; e = i == n - 1; r = 66 if e else 52; s += IMG('b5pearl', px - r, py - r, 2 * r, 2 * r, ''); y = py - 62 - Ht if sd < 0 else py + (56 if e else 44)
        if y + Ht > 1064: stop(f'the line under "{a}" is too long for this spot: keep it on one line')
        s += P(tx - 3, round(y), 'mo reveal', T['mo'](m), None, 'p', f'font-size:{B}px;line-height:{round(B * 1.08)}px;color:{SK if e else "#FFFFFF"}') + P(tx, round(y + B * 1.08 + 4), 'ti reveal', a, None, 'p', f'font-size:{F}px;line-height:1.4;color:#FFFFFF') + P(tx, round(y + B * 1.08 + 6 + F * 1.4), 'sub reveal', b, None if nl == 1 else w, 'p', f'font-size:{D}px;line-height:1.45;color:{SKD}')
    return s


# ---------- 看板 ----------
def board(title, tr, lanes, top=322, bottom=964, x=120, gap=30):
    """看板：几块布并排，一块布一个阶段，越往后染得越深；一件事一块白布签，做完的打红勾。2–4 栏，每栏最多 5 张。布签和字都能拖到别的栏。
    lanes = [(阶段, [(事, 说明)], 做完了吗)]。"""
    n = len(lanes); cw = (1680 - gap * (n - 1)) / n; kp = {2: (1, 3), 3: (1, 2, 3), 4: (1, 2, 2, 3)}[n]; mk = max(1, max(len(b) for _, b, _ in lanes)); pad = 30; g = 22; ch = min(222, (bottom - top - 2 * pad - g * (mk - 1)) / mk); H = min(bottom - top, 2 * pad + mk * ch + g * (mk - 1) + (60 if mk > 1 else 200)); lw = cw - 2 * pad; s = hdr(title, tr); z = ''
    ck = lambda dn: 84 if dn else 0; ft = lambda j, hi, lo: max(lo, min(hi, int(min((lw - 74 - ck(dn)) / max(tw(r[j], 1.02) for r in b) for _, b, dn in lanes if b)))); F = min(ft(0, 42, 26 if n < 4 else 24), round(ch * .24)); G = min(ft(1, 30, 20), round(ch * .18), max(20, round(F * .86)))
    for i, ((nm, L_, dn), k) in enumerate(zip(lanes, kp)):
        X = x + i * (cw + gap); kx, ky = cw / 536, H / 680      # 布图 560×760，布在图里：x 12–548、y 24–704，下面是线头
        s += f'<img class="abs reveal" style="left:{X - 12 * kx:.1f}px;top:{top - 24 * ky:.1f}px;width:{560 * kx:.1f}px;height:{760 * ky:.1f}px" src="{{{{b5kp{k}}}}}" alt="{L("一块织布，下边散着线头", "A length of cloth with a loose fringe")}">'
        fits('the column name', [nm], cw - 90, 44, 44); z += P(round(X), top - 86, 'ti reveal', nm, None, 'p', 'font-size:44px;line-height:60px') + P(round(X + tw(nm, 46) + 20), top - 86, 'reveal', str(len(L_)), None, 'p', f'font-size:44px;line-height:60px;color:{RED if dn else MUT}')
        for j, (a, b) in enumerate(L_):
            y = top + pad + j * (ch + g); z += f'<img class="abs reveal" style="left:{X + pad - lw * 10 / 480:.1f}px;top:{y - ch * 10 / 180:.1f}px;width:{lw * 500 / 480:.1f}px;height:{ch * 200 / 180:.1f}px" src="{{{{b5slabel}}}}" alt="">'; tw_ = round(lw - 60 - ck(dn)); nl = dlines(a, F, tw_); n2 = dlines(b, G, tw_); th = F * 1.35 * nl + G * 1.45 * n2 + 4
            if th > ch - 8: stop(f'the card "{a}" is too long: with {mk} cards in a column there is room for one line, about {int(tw_ / F * (1.9 if T["lang"] == "en" else 1))} characters')
            if n2 > 2: stop(f'the line under "{a}" is too long: about {int(tw_ / G * (1.9 if T["lang"] == "en" else 1))} characters fit')
            z += P(round(X + pad + 38), round(y + (ch - th) / 2), 'ti reveal', a, tw_, 'p', f'font-size:{F}px;line-height:1.35') + P(round(X + pad + 38), round(y + (ch - th) / 2 + F * 1.35 * nl + 4), 'sub reveal', b, tw_, 'p', f'font-size:{G}px;line-height:1.45')
            if dn: z += IMG('check', X + cw - pad - 30 - 70, y + ch / 2 - 38, 70, 70, L('做完了', 'Done') if not j else '')
    return s + z


def V(): return BGI('veilh')
def _page_热力图(sec): return sec('区域热力图', V() + heat(*T['heat']))
def _page_量筒(sec): return sec('指标量筒', V() + gauge(*T['gauge']))
def _page_排名(sec): return sec('排名变化', ranks(*T['ranks']), True)
def _page_分支(sec): return sec('组织分支', V() + branch(*T['branch']))
def _page_分工(sec): return sec('分工表', V() + duty(*T['duty']))
def _page_路线(sec): return sec('推进路线', route(*T['route']), True)
def _page_任务板(sec): return sec('任务看板', V() + board(*T['board']))
PAGES = {'热力图': _page_热力图, '量筒': _page_量筒, '排名': _page_排名, '分支': _page_分支, '分工': _page_分工, '路线': _page_路线, '任务板': _page_任务板}
