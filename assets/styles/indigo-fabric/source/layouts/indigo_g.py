"""100 页计划第二批（12-17）——便当格、阶梯数字块、四字方针、竖排金句、杂志式长文、产品竖图卡、截图展示、多条做法网格、附录、发展历程。
文案在 indigo_text（键名见 pages()），照片来源见 licenses/Photos-Pexels.txt。"""
import math
import indigo_a
from indigo_base import P
from indigo_text import T
import indigo_chart as C
from indigo_a import INK, MUT, RED, BG, em, fit, big, BGI
from indigo_b import tw, deco, fig, cols, bars, txt
from indigo_c import nlines
from indigo_f import PIC, L, lines_h, LINE


_DF = {}
def dlines(t, size, w, ls=0):
    """标题（展示字体：中文 SongTitle、西文 Bodoni Moda）按真实字宽折行，返回行数。正文的 lines_h 是按正文字体量的，标题会估窄。"""
    from indigo_metrics import width
    cw = lambda c: (width('SongTitle' if ord(c) > 0x2E80 else 'Bodoni', c) / 100 + ls) * size
    n = 0
    for para in t.split('<br>'):
        toks = [] ; cur = ''
        for c in para:
            if ord(c) > 0x2E80: (toks.append(cur) if cur else None); toks.append(c); cur = ''
            elif c == ' ': toks.append(cur + ' '); cur = ''
            else: cur += c
        if cur: toks.append(cur)
        n += 1; x = 0
        for k in toks:
            wk = sum(cw(c) for c in k); wt = sum(cw(c) for c in k.rstrip())
            if x and x + wt > w: n += 1; x = wk
            else: x += wk
    return n


def card(x, y, w, h, r=18): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="#FFFFFF" stroke="{LINE}" stroke-width="2"/>'


# ---------- 年度亮点 · 便当格 ----------
BENTO = {5: [(0, 0, 2, 2), (2, 0, 1, 1), (3, 0, 1, 1), (2, 1, 1, 1), (3, 1, 1, 1)],
         6: [(0, 0, 2, 2), (2, 0, 2, 1), (2, 1, 1, 1), (3, 1, 1, 1), (0, 2, 2, 1), (2, 2, 2, 1)],
         7: [(0, 0, 2, 2), (2, 0, 1, 1), (3, 0, 1, 1), (2, 1, 1, 1), (3, 1, 1, 1), (0, 2, 2, 1), (2, 2, 2, 1)],
         8: [(0, 0, 2, 2), (2, 0, 1, 1), (3, 0, 1, 1), (2, 1, 1, 1), (3, 1, 1, 1), (0, 2, 1, 1), (1, 2, 1, 1), (2, 2, 2, 1)],
         9: [(0, 0, 2, 2), (2, 0, 1, 1), (3, 0, 1, 1), (2, 1, 1, 1), (3, 1, 1, 1), (0, 2, 1, 1), (1, 2, 1, 1), (2, 2, 1, 1), (3, 2, 1, 1)]}
BENTO_ALT = dict(b2pit=('一口靛蓝染缸，里面泡着布', 'An indigo dye pit with cloth soaking in it'), c1swatch=('白桌布上排着五块样布，从浅蓝到深蓝', 'Five fabric swatches in a row on a white cloth, from pale blue to deep navy'))
def bento(title, items, top=236, bottom=1000, gap=20):
    """便当格：5–9 格按模板拼，第一格（最重要的数）占 2×2、深靛蓝布；标 red 的一格用红布；标了图片键的一格放照片（右键可换），字写在白色小标签里；其余是白卡片。
    每格：数字 + 单位（单位小一号）+ 一行说明，说明在格子底部。"""
    n = len(items); tp = BENTO[n]; rows = max(r + h for _, r, _, h in tp); cw = (1680 - 3 * gap) / 4; rh = (bottom - top - (rows - 1) * gap) / rows
    s = P(120, 84, 'reveal', title, 1500, 'h2'); d = ''; z = ''
    for (a, b, k), (c, r, w, h) in zip(items, tp):
        x = 120 + c * (cw + gap); y = top + r * (rh + gap); W = w * cw + (w - 1) * gap; Hh = h * rh + (h - 1) * gap
        if k.startswith(('b2', 'c1')):      # 照片格：键是图片（b2… / c1…）
            z += PIC(k, x, y, W, Hh, L(*BENTO_ALT.get(k, ('一张照片', 'A photo'))), '18px')
            import indigo_fit as FT; CF = FT.keep([b], 28, W - 100, 20, 'the caption on the photo')
            z += P(round(x + 28), round(y + Hh - 28 - 56), 'reveal', b, None, 'p', f'font-size:{CF}px;line-height:56px;padding:0 22px;background:#FFFFFF;color:{INK};border-radius:8px'); continue
        dark = k in ('big', 'red'); c1, c2 = ('#FFFFFF', '#D6E4F6') if dark else (INK, MUT)
        if dark: z += PIC('b1card4' if k == 'big' else 'b1cardr', x, y, W, Hh, L('一块布', 'A piece of cloth'), '18px')
        else: d += card(x, y, W, Hh)
        q = min(210 if k == 'big' else 96, int((W - 72) / max(.5, em(a.split(' ')[0]) * .62 + (em(a.split(' ')[1]) * .3 if ' ' in a else 0))))
        G = 36 if k == 'big' else 28; pad = 44 if k == 'big' else 34
        tight = lambda g: Hh - pad - lines_h(b, g, W - 2 * pad, 1.5) + g * .25 < pad + q * .89 + 4      # 说明最上面一行顶到数字了
        while G > 22 and tight(G): G -= 2
        if tight(G): import indigo_fit as FT; raise FT.too_long('the text under a number', W - 2 * pad, 22, 2)
        z += P(round(x + pad - 4), round(y + pad - 6), 'wn reveal', big(a, q), None, 'p', f'font-size:{q}px;line-height:{round(q * 1.08)}px;color:{c1}')
        z += P(round(x + pad), round(y + Hh - pad - lines_h(b, G, W - 2 * pad, 1.5)), 'reveal', b, round(W - 2 * pad), 'p', f'font-size:{G}px;line-height:1.5;color:{c2}')
    return s + deco(0, 0, 1920, 1080, d) + z


# ---------- 阶梯数字块 ----------
STEP = ['b2vhs3', 'b2vhs2', 'b2vhs1', 'b2vhs4']
OUT_GAP = lambda q: q * .27 + 9      # 写在块上方的数字：字底离块顶多远。照 WPS 里“数据标签外”的默认位置定的（量出来 96px 的字是 35、80px 是 30），图表里就不用再挪，改了数也不会错位
def steps(title, tr, total, items, x=660, y=300, w=1140, h=700):
    """阶梯数字块（深底）：左边一个总数，右边几块竖丝布按大小排成台阶，最大那块是红的，数字写在块顶。
    原生柱形图（间隙 0，每块一张竖丝贴图，拉伸填充），改数字，块的高低跟着变；3–5 块。
    12-24：换了数才碰到的几件事（样稿那组数 15、11、8、4 都碰不到，画面和原来一样）：
      · 块太矮、数字在里面放不下（会压到底线、贴着下面的名称）→ 数字写在块的上方（白字，图表里是“数据标签外”）；
      · 数带小数 → 图表里的数字格式跟着变（原来固定取整，4.6 导出后会变成 5）；上千的整数加千分位；
      · 数字比块还宽（五位数）→ 缩到块里放得下；左边的总数太长（“24.75”“27,550”）→ 缩到不碰到右边的块。"""
    import indigo_widow as WD
    n = len(items); cats = [a for a, _ in items]; vals = [v for _, v in items]; top = max(vals); ph = h - 80
    order = sorted(range(n), key=lambda i: -vals[i]); keys = {}; blues = iter(STEP[:n - 1] if n < 5 else ['b2vhs4', 'b2vhs3', 'b2vhs2', 'b2vhs1'])
    for i in order: keys[i] = 'b2vhsr' if i == order[0] else next(blues)
    light = lambda k: k in ('b2vhs3', 'b2vhs4'); q = 96 if n < 5 else 80; cw, bw, X = cols(n, w, 0)
    dec = any(not float(v).is_integer() for v in vals); big_ = not dec and top >= 1000
    num = lambda v: f'{int(v):,}' if big_ else f'{int(v)}' if float(v).is_integer() else f'{v}'      # 4.0 写成 4；有小数时照原样写（图表里用“常规”格式，也是照原样）
    wide = max(tw(num(v), q) for v in vals)
    if wide > bw - 28: q = max(36, int(q * (bw - 28) / wide))      # 数字比块还宽：缩到块里放得下
    out = [i for i in range(n) if ph * vals[i] / top < q * .95 + 14 + 20]      # 块比“上留 14 + 一行数字 + 下留 20”还矮：数字写到块的上方
    up = round(ph * .06, 2)      # 自动刻度的顶比最大的数高 6%（indigo_a.step）：PPTX 里的图框往上多出这一截，块的大小和位置就和网页一样；改大数字时顶自己抬
    xr = C.bar(cats, [dict(name=tr, vals=vals, fill=dict(pic=f'p{order[0]}'), pts={i: dict(pic=f'p{i}') for i in range(n)},
                           labels=dict(size=q, pos='inEnd', color='#FFFFFF', fmt='General' if dec else '#,##0' if big_ else '0',
                                       each=[dict(i=i, color=INK) for i in range(n) if light(keys[i]) and i not in out] + [dict(i=i, pos='outEnd', color='#FFFFFF') for i in out]))],
               (0, 0, 1, ph * 1.06 / (h + up)), dict(unit=indigo_a.step(top, top * 1.06), min=0, size=32, color='#C3D8F2'), gap=0)
    sv = ''
    for i in range(n):
        bh = ph * vals[i] / top; sv += bars(f'p{i}', keys[i], [(X(i), ph - bh, bw, bh)])
        if i in out: sv += txt(X(i) + bw / 2, ph - bh - OUT_GAP(q), num(vals[i]), q, '#FFFFFF')
        else: sv += txt(X(i) + bw / 2, ph - bh + q * .95 + 14, num(vals[i]), q, INK if light(keys[i]) else '#FFFFFF')
        sv += txt(X(i) + bw / 2, ph + 50, cats[i], 32, '#C3D8F2')
    a, u, b = total
    # 左边的总数：260px 放不下（碰到右边的块）就缩，单位跟着缩（不小于 48）；字底的位置不动（红线、说明都在它下面）
    S = 260; un = lambda S_: max(48, round(80 * S_ / 260)); room = x - 40 - 112
    need = lambda S_: WD.tw(WD.plain(a), S_, True) * .99 + (WD.tw('\u00a0' + WD.plain(u), un(S_), True) if u else 0)
    if need(S) > room:
        while S > 96 and need(S) > room: S -= 4
        if need(S) > room:
            import indigo_fit as FT; raise FT.too_long('"total.value" (with its unit)', room, 96)
    s = P(120, 84, 'reveal', title, 1500, 'h2', 'color:#fff') + P(1100, 98, 'sub reveal', tr, 700, 'p', 'text-align:right;color:#9DBBE6')
    s += P(112, 330 if S == 260 else 600 - round(S * 270 / 260), 'wn reveal', a + (f'<small style="font-size:{un(S)}px"> {u}</small>' if u else ''), None, 'p', f'font-size:{S}px;line-height:{270 if S == 260 else round(S * 270 / 260)}px;color:#fff')
    s += deco(0, 0, 1920, 1080, f'<line x1="120" x2="240" y1="640" y2="640" stroke="{RED}" stroke-width="6"/>')
    s += P(120, 672, 'reveal', b, 460, 'p', 'font-size:36px;line-height:1.5;color:#C3D8F2')
    return s + fig(x, y, w, h, xr, sv, [f'p{i}' for i in range(n)], tr, up=up)


# ---------- 四字方针 ----------
def words(title, items, ly=670):
    """四字方针：3–5 个超大字（英文是一个词，按栏宽自动缩），底下一根红线穿过，每个字下面一个小结、一行短标题和一行说明。"""
    n = len(items); st = 1680 / n; zh = T['lang'] != 'en'
    F = min(300, int(st - 60)) if zh else min(150, int((st - 80) / max(tw(a, 1) for a, *_ in items) / 1.1))
    G = fit([b for _, b, _ in items], st - 40, 44); D = fit([c for *_, c in items], st - 40, 30)
    s = P(120, 84, 'reveal', title, 1500, 'h2'); d = f'<line x1="120" x2="1800" y1="{ly}" y2="{ly}" stroke="{RED}" stroke-width="4"/>'
    for i, (a, b, c) in enumerate(items):
        x = 120 + st * i
        s += P(round(x - (8 if zh else 4)), round(ly - 40 - F * (1.04 if zh else .98)), 'sc reveal', a, None, 'p', f'font-size:{F}px;line-height:1;letter-spacing:0')
        d += f'<circle cx="{x + 10:.0f}" cy="{ly}" r="10" fill="{RED}"/>'
        s += P(round(x), ly + 44, 'ti reveal', b, round(st - 40), 'p', f'font-size:{G}px')
        s += P(round(x), ly + 44 + round(G * 1.4) + 10, 'sub reveal', c, round(st - 40), 'p', f'font-size:{D}px')
    return s + deco(0, 0, 1920, 1080, d)


# ---------- 竖排金句 ----------
def vquote(a, b, who):
    """竖排金句：右边一台织到一半的布，上面是白经线、下面已经织成靛蓝，一根红线从页顶垂下来接进织口；左边中文两列竖排（从右往左读），每列一个字一行。
    英文改成左边一栏大字。在 PPTX 里是普通文本框（窄到一行只放得下一个字），改字照样竖着排。"""
    bg = BGI('t4loomq', L('一台正在织的布：上半是绷直的白经线，下半已经织成靛蓝斜纹，一根红线从页顶垂下来织进去', 'Cloth on the loom: white warp above, finished indigo twill below, a red thread dropping in from the top of the page'))
    if T['lang'] != 'en':
        F = min(104, int(900 / (max(len(a), len(b)) + 1) / 1.12)); lh = round(F * 1.12); h = max(len(a), len(b)) * lh; y = (1080 - h - lh) // 2; x1 = 600; x2 = x1 - F - 80      # 第二列往下错一个字，总高按多一行算
        s = P(x1, y, 'sc reveal', a, F + 6, 'p', f'font-size:{F}px;line-height:{lh}px;letter-spacing:0') + P(x2, y + lh, 'sc reveal', b, F + 6, 'p', f'font-size:{F}px;line-height:{lh}px;letter-spacing:0')
        G = 30; hw = len(who) * round(G * 1.3)
        return bg + s + P(x2 - 130, y + h + lh - hw, 'sub reveal', who, G + 4, 'p', f'font-size:{G}px;line-height:{round(G * 1.3)}px')
    w = 780; F = 76; t = f'{a} {b}'; h = dlines(t, F, w) * F * 1.35; y = (1080 - h - 90) / 2; x = 120
    return bg + P(x, round(y), 'sc reveal', t, w, 'p', f'font-size:{F}px;line-height:1.35') + P(x + 2, round(y + h + 40), 'sub reveal', who, w, 'p', 'font-size:30px')


# ---------- 杂志式长文 ----------
def magazine(m, xl=120, xr=1290, bottom=1016):
    """杂志式长文：左边标题、导语、两栏正文（前一半段落放左栏，红字引文和后一半放右栏），右边一整幅竖照片。
    正文字号从 30 往下缩（中文最小 26、英文最小 25），直到两栏都放得下；引文一行放得下就不折。"""
    zh = T['lang'] != 'en'; W = xr - xl; lh = 1.7 if zh else 1.55
    s = PIC('b2drying', 1350, 0, 570, 1080, L('一排排刚染好的靛蓝印花布挂在竹架上晾着', 'Rows of freshly dyed indigo cloth hanging to dry on bamboo frames'), cls='abs')
    s += P(xl, 72, 'reveal', m['kicker'], None, 'p', f'font-size:28px;line-height:1.4;letter-spacing:.2em;color:{RED}')
    TF = 84 if zh else 76; y = 118; s += P(xl - 4, y, 'reveal', m['title'], W, 'h1', f'font-size:{TF}px;line-height:1.2' + (';letter-spacing:0' if not zh else '')); y += round(dlines(m['title'], TF, W, .01 if zh else 0) * TF * 1.2) + 18
    LF = 34 if zh else 31; s += P(xl, y, 'reveal', m['lead'], W, 'p', f'font-size:{LF}px;line-height:1.55;color:{INK}'); y += round(lines_h(m['lead'], LF, W, 1.55)) + 28
    d = f'<line x1="{xl}" x2="{xr}" y1="{y}" y2="{y}" stroke="{LINE}" stroke-width="2"/>'; y += 30
    ps = m['paras']; k = math.ceil(len(ps) / 2); cw = (W - 60) / 2; Q = 40 if zh else 36; qt = m['quote'].replace('<br>', '' if zh else ' '); qt = qt if dlines(qt, Q, cw * .97) == 1 else m['quote']
    for B in range(30, 25 if zh else 24, -1):
        g = B * .8; h1 = sum(lines_h(p, B, cw * .97, lh) + g for p in ps[:k]) - g; qh = dlines(qt, Q, cw) * Q * 1.4 + 6 + 28 * 1.5 + 26
        h2 = qh + sum(lines_h(p, B, cw * .97, lh) + g for p in ps[k:]) - g
        if y + max(h1, h2) <= bottom: break
    else:      # 缩到 22 还超：估的偏高一点（英文样稿估 1053、实排 1025），超过 1060 才算真放不下
        if y + max(h1, h2) > bottom + 60:
            from indigo_schema import PageError
            raise PageError(f'the story is too long: even at the smallest text size it runs off the bottom of the slide. Shorten the paragraphs (about {math.ceil(100 * (1 - (bottom + 60 - y) / max(h1, h2)))}% less text) or move some to another page')
    yy = y
    for p in ps[:k]: s += P(xl, round(yy), 'reveal', p, round(cw), 'p', f'font-size:{B}px;line-height:{lh};color:#2B4266'); yy += lines_h(p, B, cw * .97, lh) + g
    x2 = xl + cw + 60; yy = y
    s += P(round(x2), round(yy), 'sc reveal', qt, round(cw), 'p', f'font-size:{Q}px;line-height:1.4;color:{RED}'); yy += dlines(qt, Q, cw) * Q * 1.4 + 6
    s += P(round(x2), round(yy), 'sub reveal', '— ' + m['who'], round(cw), 'p', 'font-size:28px'); yy += 28 * 1.5 + 26
    for p in ps[k:]: s += P(round(x2), round(yy), 'reveal', p, round(cw), 'p', f'font-size:{B}px;line-height:{lh};color:#2B4266'); yy += lines_h(p, B, cw * .97, lh) + g
    return s + deco(0, 0, 1920, 1080, d)


# ---------- 产品介绍 · 竖图卡 ----------
def products(title, text, items, hi=0, top=330, ph=520, gap=28):
    """产品竖图卡：3–4 张竖照片（右键可换），照片下面写名称和一行数；hi 那张名字红、照片下沿一根红线。标题下面一段介绍。"""
    n = len(items); w = (1680 - gap * (n - 1)) / n; F = fit([a for a, _ in items], w - 10, 44)
    s = P(120, 84, 'reveal', title, 1500, 'h2') + P(120, 186, 'sub reveal', text, 1500, 'p', 'font-size:34px;line-height:1.5'); d = ''
    for i, (a, b) in enumerate(items):
        x = 120 + i * (w + gap)
        s += PIC(f'b2prod{i % 4 + 1}', x, top, w, ph, L(f'{a}的照片', f'Photo: {a}'), '16px')
        if i == hi: d += f'<line x1="{x:.0f}" x2="{x + w:.0f}" y1="{top + ph + 18}" y2="{top + ph + 18}" stroke="{RED}" stroke-width="5"/>'
        s += P(round(x), top + ph + 44, 'ti reveal', a, round(w), 'p', f'font-size:{F}px' + (f';color:{RED}' if i == hi else ''))
        s += P(round(x), top + ph + 44 + round(F * 1.4) + 4, 'sub reveal', b, round(w), 'p', 'font-size:30px')
    return s + deco(0, 0, 1920, 1080, d)


# ---------- 截图展示 ----------
def screen(title, points, key, x=700, w=1100, top=236, bottom=1000):
    """截图展示：右边一个浏览器窗口，里面是系统截图（右键“更改图片”换成自己的，16:10）；左边 2–4 条要点，编号红色。"""
    ih = w * .625; fh = 48 + ih; y = top + (bottom - top - fh) / 2
    d = f'<rect x="{x}" y="{y:.0f}" width="{w}" height="{fh:.0f}" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="2"/>' + ''.join(f'<circle cx="{x + 30 + 22 * k}" cy="{y + 24:.0f}" r="7" fill="{LINE}"/>' for k in range(3))
    s = P(120, 84, 'reveal', title, 1600, 'h2') + deco(0, 0, 1920, 1080, d) + PIC(key, x + 2, y + 48, w - 4, ih - 2, L('排期系统的截图：一张甘特图，延期的项目是红色', 'Screenshot of the scheduler: a Gantt chart with the late project in red'))
    n = len(points); cw = 520; G = 40; D = 30
    G = fit([a for a, _ in points], cw - 76, 40, 32); th = [dlines(a, G, cw - 76) * G * 1.4 for a, _ in points]; hs = [t_ + 10 + lines_h(b, D, (cw - 76) * .94, 1.5) for t_, (_, b) in zip(th, points)]; gp = min(80, (bottom - top - sum(hs)) / max(1, n - 1) if n > 1 else 0); yy = top + (bottom - top - sum(hs) - gp * (n - 1)) / 2
    for i, ((a, b), hh) in enumerate(zip(points, hs)):
        s += P(120, round(yy), 'no reveal', f'{i + 1:02d}', None, 'p', f'font-size:40px;line-height:{round(G * 1.4)}px;color:{RED}')
        s += P(196, round(yy), 'ti reveal', a, cw - 76, 'p', f'font-size:{G}px')
        s += P(196, round(yy + th[i] + 10), 'sub reveal', b, cw - 76, 'p', f'font-size:{D}px'); yy += hh + gp
    return s


# ---------- 多条做法 · 网格 ----------
TABS = ['hs1', 'hs2', 'hs3']
def grid(title, items, top=236, bottom=1000, gap=24):
    """多条做法：4–9 条，2×2 / 3 列 / 4 列自动排；每张白卡片左上角一小段丝带（第一条是红丝带），编号、短标题、一两行说明。"""
    n = len(items); c = 2 if n <= 4 else 3 if n in (5, 6, 9) else 4; rows = math.ceil(n / c)
    if (c, rows) == (4, 2) and n == 8: return plaid(title, items, top, bottom)
    w = (1680 - gap * (c - 1)) / c; h = (bottom - top - gap * (rows - 1)) / rows; F = fit([a for a, _ in items], w - 80, 46 if c < 4 else 44); D = 32 if c < 4 else 30
    def room(F, D, tight=False):      # 每排标题的位置要在丝带下面；标题长到编号底下时还要让开编号
        for r in range(rows):
            row = items[r * c:r * c + c]; y = top + r * (h + gap); hb = max(lines_h(q, D, (w - 72) * .94, 1.5) for _, q in row)
            lim = 56 if tight else 100 if max(tw(a, F) for a, _ in row) > w - 72 - 190 else 72
            if tight and max(tw(a, F) for a, _ in row) > (w - 72 - 70) * .97: return False
            if y + h - 40 - hb - 12 - F * 1.4 < y + lim: return False
        return True
    F0, D0, tight = F, D, False
    for k_ in range(4):
        if room(F, D): break
        F, D = max(30, F - 2), max(26, D - 2)
    else:      # 卡片矮（三排）、字长（英文）：丝带和编号缩小放在顶上一行，标题往上提
        F, D, tight = F0, D0, True
        for k_ in range(10):
            if room(F, D, True): break
            F, D = max(28, F - 2), max(24, D - 2)
        else:
            from indigo_schema import PageError
            raise PageError(f'the text is too long for {n} cards; shorten the names or the descriptions, or use fewer items')
    s = P(120, 84, 'reveal', title, 1500, 'h2'); d = ''; z = ''
    for i, (a, b) in enumerate(items):
        r, k = divmod(i, c); x = 120 + k * (w + gap); y = top + r * (h + gap); d += card(x, y, w, h, 14)
        if tight:
            z += PIC('hsr' if i == 0 else TABS[i % 3], x + 36, y + 30, 72, 12, L('一小段丝带', 'A short silk ribbon'), '3px')
            z += P(round(x + w - 36 - 100), round(y + 14), 'no reveal', f'{i + 1:02d}', 100, 'p', f'font-size:40px;line-height:48px;text-align:right;color:{MUT}')
        else:
            z += PIC('hsr' if i == 0 else TABS[i % 3], x + 36, y + 48, 96, 14, L('一小段丝带', 'A short silk ribbon'), '3px')
            z += P(round(x + w - 36 - 160), round(y + 22), 'no reveal', f'{i + 1:02d}', 160, 'p', f'font-size:64px;line-height:72px;text-align:right;color:{MUT}')
        hb = max(lines_h(q, D, (w - 72) * .94, 1.5) for _, q in items[r * c:r * c + c]); yb = y + h - 40 - hb; ya = yb - 12 - F * 1.4      # 标题和说明放卡片下半截；同一行按最长的说明对齐，标题都在一条线上
        z += P(round(x + 36), round(ya), 'ti reveal', a, round(w - 72), 'p', f'font-size:{F}px')
        z += P(round(x + 36), round(yb), 'sub reveal', b, round(w - 72), 'p', f'font-size:{D}px')
    return s + deco(0, 0, 1920, 1080, d) + z


def bal(t, size, w):
    """同样行数下尽量窄：两行字长短匀一点，末行不会只剩一两个字"""
    n = round(lines_h(t, size, w, 1) / size); ww = w
    while ww > w * .6 and round(lines_h(t, size, ww - 6, 1) / size) == n: ww -= 6
    return min(w, ww + size * .8)      # 留大半个字的余量：网页和 WPS 量字略有出入


def plaid(title, items, top=236, bottom=1000, same='deep'):
    """八件事（12-17 重做）：一整块真织的布（Blender 渲染，b3-plaid），分成 4×2 八格，上排四格浅蓝、下排四格深靛蓝（每格深浅再差一点），格与格之间织着本白线；
    每格左上角绣一小段平针（第一格是红线），右上角大号编号，标题和说明放下半截、同一排对齐。浅格深字，深格白字。
    别的格数要按同样参数重渲（r3.sh plaid … cols= rows=），图和字的格子位置都从版心 120–1800、top–bottom 算。
    12-24：八件事是并列的，上浅下深没有含义，所以多了两种“八格同色”的底图（tools/jw_fix1224.sh plaid）：same=True / 'light' 统一浅蓝（c1-plaid，深字），same='deep' 统一深蓝（c1-plaid-d，白字）；
    same=False / 'old' 是原来上浅下深那版（b3-plaid）。Skill 里只用统一深蓝这一版。"""
    deep = True
    c, rows = 4, 2; w = 1680 / c; h = (bottom - top) / rows; F = fit([a for a, _ in items], w - 80, 44); D = 28
    s = P(120, 84, 'reveal', title, 1500, 'h2')
    z = PIC('c1plaidd', 96, 212, 1728, 812, L('一整块织出来的深蓝布，分成八格，格与格之间是本白线', 'One woven deep blue cloth in eight panels, with undyed threads between them'), cls='abs')
    for i, (a, b) in enumerate(items):
        r, k = divmod(i, c); x = 120 + k * w; y = top + r * h; dark = deep or (r == 1 and not same)      # 统一深蓝：全是白字；上浅下深那版：上排浅布深字、下排深布白字
        z += P(round(x + w - 40 - 160), round(y + 26), 'no reveal', f'{i + 1:02d}', 160, 'p', f'font-size:72px;line-height:80px;text-align:right;color:{"#BFD4EE" if dark else "#5F82B8"}')
        hb = max(lines_h(q, D, (w - 80) * .94, 1.5) for _, q in items[r * c:r * c + c]); yb = y + h - 40 - hb; ya = yb - 12 - dlines(a, F, w - 80) * F * 1.3      # 标题折两行就往上长
        z += P(round(x + 40), round(ya), 'ti reveal', a, round(w - 80), 'p', f'font-size:{F}px;line-height:1.3' + (';color:#FFFFFF' if dark else ''))
        z += P(round(x + 40), round(yb), 'sub reveal', b, round(bal(b, D, (w - 80) * .94) / .94), 'p', f'font-size:{D}px;line-height:1.5;color:{"#ECF2FB" if deep else "#D6E4F6" if dark else "#33496A"}')      # 折行收窄一点，末行别只剩一两个字（统一深蓝那版布中间受光偏亮，小字用更白的）
    return s + z


# ---------- 附录 · 名词与口径 ----------
def glossary(title, items, top=236, bottom=1000):
    """附录：8–16 条名词，分左右两栏；每条一根细线隔开，名词在左、解释在右。条数多了行距自动收紧，字号跟着小一号。"""
    n = len(items); per = math.ceil(n / 2); rh = (bottom - top) / per; F = 32 if per <= 6 else 28; D = 28 if per <= 6 else 24; tw_ = 230 if T['lang'] != 'en' else 250
    s = P(120, 84, 'reveal', title, 1500, 'h2'); d = f'<line x1="120" x2="200" y1="184" y2="184" stroke="{RED}" stroke-width="5"/>'
    for i, (a, b) in enumerate(items):
        k, r = divmod(i, per); x = 120 + k * 880; y = top + r * rh; ww = 800 - tw_
        d += f'<line x1="{x}" x2="{x + 800}" y1="{y:.0f}" y2="{y:.0f}" stroke="{LINE}" stroke-width="2"/>'
        hb = lines_h(b, D, ww, 1.5); yt = y + (rh - max(F * 1.4, hb)) / 2
        s += P(x, round(yt), 'ti reveal', a, tw_ - 20, 'p', f'font-size:{F}px')
        s += P(x + tw_, round(yt + (F * 1.4 - D * 1.5) / 2 if hb < F * 1.4 else yt), 'sub reveal', b, ww, 'p', f'font-size:{D}px')
    for k in range(2): d += f'<line x1="{120 + k * 880}" x2="{920 + k * 880}" y1="{bottom}" y2="{bottom}" stroke="{LINE}" stroke-width="2"/>'
    return s + deco(0, 0, 1920, 1080, d)


# ---------- 发展历程 ----------
def history(title, items, band=610, top=250, bottom=970):
    """发展历程：8–14 个节点，沿一根绳子上下交错排。绳子左边只有一根线那么细，三股捻着越往右越粗，一根红线绕到底；每个节点像一面小旗，竖线立在绳上，年份和一句话靠着竖线左对齐；最后一个红色。
    绳子是底图（g3d/shapes4 years），和节点个数无关。"""
    n = len(items); zh = T['lang'] != 'en'; lw = 0; pad = 20; st = 1440 / (n - 1)
    lw = min(320, round(2 * st - pad - 16)); xl = 1800 - pad - lw; st = (xl - 120) / (n - 1); lw = min(320, round(2 * st - pad - 14)); F = 60 if n <= 12 else 48; D = 28 if n <= 12 else 25
    s = BGI('t4years', L('一根由细到粗的靛蓝绳子，一根红线从头绕到尾', 'An indigo rope growing thicker from left to right, a red thread wound along its length')) + P(120, 84, 'reveal', title, 1500, 'h2'); d = ''; z = ''
    import indigo_fit as FT; F = min(F, max(30, int(lw * .96 / max(FT.tw(yr, 1, True) for yr, _ in items))))      # 年份写成“2012–2014”之类：缩到一行
    for yr, _ in items:
        if FT.tw(yr, F, True) > lw: raise FT.too_long(f'"{yr}"', lw, F)
    one = lambda t: all(len(FT.wrap(p, D, lw * .97, False)) == 1 for p in t.split('<br>'))      # 手动换行只在每段都放得下时才留，栏窄了就让它自己折
    items = [(yr, t if '<br>' not in t or one(t) else t.replace('<br>', '' if zh else ' ')) for yr, t in items]
    rr = lambda x: 100 * (.03 + .57 * ((x / 100 + .8) / 20.8) ** 1.25)      # 绳子在 x 处的半径（和渲染参数一致）
    hs = [lines_h(t.replace('&amp;', '&'), D, lw, 1.45) for _, t in items]; hm = max(hs)
    for i, (yr, t) in enumerate(items):
        x = 120 + st * i; up = i % 2 == 0; last = i == n - 1; col = RED if last else INK; H = F * 1.1 + 6 + hs[i]
        yt = max(top, band - 230 - (F * 1.1 + 6 + hm)) if up else band + 190      # 同一侧的年份对齐成一排
        y1, y2 = (yt + 8, band - rr(x) * .5) if up else (band + rr(x) * .5, yt + H - 4)
        d += f'<line x1="{x:.0f}" x2="{x:.0f}" y1="{y1:.0f}" y2="{y2:.0f}" stroke="{RED if last else "#8FA9CC"}" stroke-width="{3 if last else 2}"/>'
        z += f'<circle cx="{x:.0f}" cy="{band}" r="{12 if last else 10}" fill="{RED if last else "#FFFFFF"}" stroke="{"#FFFFFF" if last else INK}" stroke-width="3"/>'
        s += P(round(x + pad), round(yt), 'wn reveal', yr, round(lw), 'p', f'font-size:{F}px;line-height:{round(F * 1.1)}px;color:{col}')
        s += P(round(x + pad), round(yt + F * 1.1 + 6), 'reveal', t, round(lw), 'p', f'font-size:{D}px;line-height:1.45;color:{INK}')
    return s + deco(0, 0, 1920, 1080, d + z)


def _page_便当格(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['便当格'] = sec('年度亮点', bento(*t['bento']))
    return d['便当格']

def _page_阶梯(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['阶梯'] = sec('阶梯数字', BGI('t4cloth0', '') + steps(*t['blocks']), True)
    return d['阶梯']

def _page_四字(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['四字'] = sec('四字方针', words(*t['motto']))
    return d['四字']

def _page_竖排(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['竖排'] = sec('竖排金句', vquote(*t['vquote']))
    return d['竖排']

def _page_杂志(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['杂志'] = sec('杂志长文', magazine(t['mag']))
    return d['杂志']

def _page_产品(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    a, b, L_, hi = t['prod']
    d['产品'] = sec('产品介绍', products(a, b, L_, hi))
    return d['产品']

def _page_截图(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['截图'] = sec('截图展示', screen(*t['screen']))
    return d['截图']

def _page_八件事(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['八件事'] = sec('八件事', grid(*t['grid']))
    return d['八件事']

def _page_附录(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['附录'] = sec('附录', glossary(*t['gloss']))
    return d['附录']

def _page_历程(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    t = T
    d = {}
    d['历程'] = sec('发展历程', history(*t['hist']))
    return d['历程']
PAGES = {'便当格': _page_便当格, '阶梯': _page_阶梯, '四字': _page_四字, '竖排': _page_竖排, '杂志': _page_杂志, '产品': _page_产品, '截图': _page_截图, '八件事': _page_八件事, '附录': _page_附录, '历程': _page_历程}


MEDIA = dict(b2drying='b2-drying.jpg', b2screen='b2-screen.jpg', b2screenen='b2-screen-en.jpg', **{f'b2prod{i}': f'b2-prod{i}.jpg' for i in (1, 2, 3, 4)},
             **{f'b2v{k}': f'b2-v{k}.jpg' for k in ('hs1', 'hs2', 'hs3', 'hsr')}, b2vhs4='b2-vhs4.jpg')
