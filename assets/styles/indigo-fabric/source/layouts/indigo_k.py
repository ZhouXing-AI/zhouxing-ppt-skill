"""深蓝布纹：手风琴、钉住的布片、垂布、棋盘、拱形、截图放大、大圆外扩；斜裁绣章、大圆角格子、三扇窗、折角、绣绷当 0。
这 12 种都是排版设计，不是图表。标题自己排（heading），不归 indigo_fit 管。由 out/merge/new12.py 从样稿程序生成。"""
import math, re
from indigo_schema import PageError
from indigo_base import P
from indigo_text import T
import indigo_chart as C
from indigo_a import INK, MUT, RED, fit, big, IMG, BGI
from indigo_b import tw, deco, fig
from indigo_f import PIC, L
from indigo_g import dlines
from indigo_j import fits, stop, SKD, V
from indigo_fit import too_long

BADGE = dict(target='aim', team='team', building='care', checklist='done', growth='growth', idea='idea', clock='time', wallet='money', shield='shield', pin='place', search='search', talk='talk')      # 绣章：pages.json 里的名字 → 图
KEYS = [f'slant{n}' for n in (3, 4, 5)] + ['quilt4', 'quilt6', 'corner', 'win1', 'win2', 'win3']
MEDIA = dict(b6pin='b6-pin.webp', b6winsh='b6-winsh.webp', b6win='b6-win.jpg', b6winen='b6-win-en.jpg', b6discbg='b6-discbg.jpg', b6btnlead='b5-btnlead.webp', b6btnsup='b5-btnsup.webp', b6s0='b4-s0.jpg',
             **{f'b6fold{i}': f'b6-fold{i}.jpg' for i in (1, 2, 3, 4)}, **{f'b6snip{i}': f'b6-snip{i}.webp' for i in (1, 2, 3, 4)}, **{f'b6hang{i}': f'b6-hang{i}.webp' for i in (1, 2, 3)},
             **{f'b6disc{i}': f'b6-disc{i}.webp' for i in (0, 1, 2)}, **{f'b6fab{i}': f'b6-fab{i}.jpg' for i in (1, 2, 4, 5)},
             **{f'b7{k}': f'b7f-{k}.jpg' for k in KEYS}, **{f'b7{k}': f'b7f-{k}.webp' for k in (*BADGE.values(), 'reel', 'hoop1', 'tail')}, b7deep='b4-cloth0.jpg', b7weave='sw5.jpg')
TEX = 'color:#DCE9F8;-webkit-text-fill-color:transparent;background:url({{b7weave}}) 0 0/2100px;-webkit-background-clip:text;background-clip:text;filter:drop-shadow(0 12px 18px #04122E66)'      # 布纹填的大数字；PPTX 里是同色的可改文字


def own(k): return '.' in str(k)      # 是不是用户自己放进 source/media 的图（写的是文件名）
def splits(t, k):
    """标题没写 <br> 时，能分成几行：英文在词之间断，中文在标点后面断，断得越匀越好；写了 <br> 就照写的来"""
    if '<br>' in t: return [t]
    cjk = re.search('[\u3400-\u9fff]', t); out = [t]; A = [p for p in (re.split('(?<=[，、：；。！？])', t) if cjk else re.split('(?<= )', t)) if p.strip()]
    for n in range(2, min(k, len(A)) + 1):
        best_ = None
        def go(i, left, acc):
            nonlocal best_
            if left == 1:
                q = acc + [''.join(A[i:]).strip()]; v = max(tw(x, 1) for x in q)
                if best_ is None or v < best_[0]: best_ = (v, q)
                return
            for j in range(i + 1, len(A) - left + 2): go(j, left - 1, acc + [''.join(A[i:j]).strip()])
        if len(A) <= 14: go(0, n, []); out.append('<br>'.join(best_[1]))
    if cjk and len(A) == 1 and k > 1 and len(t) > 7:      # 没有标点：从中间断（不拆数字和英文）
        ok = [i for i in range(3, len(t) - 2) if not re.match('[A-Za-z0-9.%][A-Za-z0-9.%]', t[i - 1:i + 1])]
        if ok: i = min(ok, key=lambda i: abs(i - (len(t) + 1) / 2)); out.append(t[:i].strip() + '<br>' + t[i:].strip())
    return out
def heading(title, w, hi, lo, H=1e9, lh=1.24, k=3):
    """标题排进 w 宽、H 高：能少一行就少一行，字小得太多才多折一行。返回 (带 <br> 的标题, 字号)"""
    size = lambda t: min(hi, int(w / wide(t, 1)), int(H / lh / (t.count('<br>') + 1))); L_ = splits(title, k); t = next((t for t in L_ if size(t) >= hi * .8), max(L_, key=size)); F = size(t)
    if F < lo: n = max(1, min(k, int(H / lh / lo))); raise too_long('the title', w, lo, n)
    return t, F
def nl(t, F, w): return max(dlines(t, F, w), sum(1 if tw(q, F) <= w else 2 if tw(q, F) <= w * 1.8 else 3 for q in t.split('<br>')))      # 一段字占几行（标题字、正文字按宽的算）
def wide(t, F): return max(tw(q, F) for q in t.split('<br>')) * 1.03
def fitbr(texts, w, hi, lo): return max(lo, min(hi, min(int(w / wide(t, 1)) for t in texts)))      # 带 <br> 的一组字：最长那行放得下为准
def box(x, y, w, h, c): return f'<div class="abs reveal" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:{c}"></div>'
def best(what, texts, w, hi, lo, lines=2):
    """一组小字：缩一点点就能排成一行的排一行；不然折到 lines 行，字尽量大"""
    ok = lambda F, k: all(nl(t, F, w) <= k for t in texts)
    for F in range(hi, max(lo, round(hi * .85)) - 1, -1):
        if ok(F, 1): return F
    for k in range(2, lines + 1):
        for F in range(hi, lo - 1, -1):
            if ok(F, k): return F
    return fits(what, texts, w, lo, lo, lines)[0]
def bigw(v, F): a, _, u = v.partition(' '); return tw(a, F * 1.04) + tw(u, F * .46) + (F * .1 if u else 0)      # “2,600 万元”按大数字、小单位量宽


# ---------- 手风琴 ----------
def fold(title, lead, items, imgs):
    """手风琴：最重要的一条拉开，其余收窄，照片从上到下铺满。lead = (名称, 数, 一句话)，items = [(名称, 数, 一句话或空)]，2–5 条；imgs 是照片的键（大图在前）。"""
    n = len(items); w = {2: 360, 3: 920 / 3, 4: 270, 5: 232}[n]; X = 1920 - w * n; en = T['lang'] == 'en'; a, v, c = lead; W = X - 110 - 60
    s = PIC(imgs[0], 0, 0, X, 1080, L(f'{a}的照片', f'Photo: {a}'), cls='abs'); z = ''
    title, F = heading(title, W, 76, 46, 400, 1.3); FV = min(210, int(210 * W / bigw(v, 210))); FC = fits('the line under the big number', [c], W, 34, 26)[0]
    z += P(110, 92, 'reveal', title, None, 'h2', f'font-size:{F}px;line-height:1.3') + P(110, 676, 'ti reveal', a, W, 'p', 'font-size:52px;line-height:1.3') + P(102, 744, 'wn reveal', big(v, FV * .6), None, 'p', f'font-size:{FV}px;line-height:1;letter-spacing:-.03em') + P(114, 744 + FV + 18, 'sub reveal', c, None, 'p', f'font-size:{FC}px;color:#1C3A66')
    if own(imgs[0]): s += box(0, 0, X, round(92 + F * 1.3 * (title.count('<br>') + 1) + 44), 'rgba(247,249,252,.88)') + box(0, 640, X, 440, 'rgba(247,249,252,.88)')      # 自己的照片深浅不一定：标题和大数字后面各垫一条浅底，照片从中间露出来
    if en: items = [(a.replace('’', "'"), *z_) for a, *z_ in items]      # 竖着排时弯撇号会占一整格
    FN = fitbr([a for a, *_ in items], 600, 60, 36); [stop(f'the name "{a}" runs down the strip and is too long: about {int(600 / 36 * (2 if en else .9))} characters fit') for a, *_ in items if tw(a, FN) * (1 if en else 1.12) > 660]; FB = min(76, int(76 * (w - 36) / max(bigw(v, 76) for _, v, _ in items))); FS, _ = fits('the line under a strip', [c for *_, c in items if c] or ['x'], w - 24, 28, 22)
    for i, (a, v, c) in enumerate(items):
        x = X + w * i; s += PIC(imgs[i + 1], x, 0, w + 1, 1080, L(f'{a}的照片', f'Photo: {a}'), cls='abs') + (box(x, 0, w + 1, 1080, 'rgba(12,44,98,.58)') if own(imgs[i + 1]) else ''); lh = round(FN * 1.34)
        s += f'<div class="abs" style="left:{x:.1f}px;top:0;width:2px;height:1080px;background:#F7F9FC"></div>'
        z += P(round(x + w / 2 - lh / 2), 92, 'ti reveal', a, lh, 'p', f'writing-mode:vertical-rl;font-size:{FN}px;line-height:{lh}px;letter-spacing:{".02em" if en else ".12em"};color:#fff;white-space:nowrap')
        z += P(round(x), 906, 'wn reveal', big(v, FB), round(w), 'p', f'font-size:{FB}px;line-height:1;text-align:center;color:#fff') + (P(round(x), 994, 'sub reveal', c, round(w), 'p', f'font-size:{FS}px;text-align:center;color:{SKD}') if c else '')
    return s + f'<img class="abs" style="left:{X - 15:.0f}px;top:0;width:30px;height:1080px" src="{{{{stitch}}}}" alt="{L("红色针脚", "Red stitches")}">' + z


# ---------- 钉住的布片 ----------
SPOT = {3: (430, [(190, 540, -4), (770, 470, 3), (1340, 300, -3)]), 4: (400, [(110, 560, -5), (575, 610, 4), (1010, 330, -3), (1440, 470, 4)]),
        5: (376, [(110, 540, -5), (490, 640, 4), (850, 330, -3), (1192, 646, 3), (1484, 262, 5)]), 6: (316, [(96, 520, -5), (410, 680, 4), (716, 420, -3), (1016, 670, 3), (1300, 300, -4), (1564, 610, 4)])}
def snips(title, items):
    """钉住的布片：几块锯齿边的布歪着、错着高低，用红珠针钉在一根红线上，顺着线看。items = [(做法, 一句话)]，3–6 块。布片、珠针、字都是单独的，可以拖。"""
    n = len(items); W, sp = SPOT[n]; k = W / 376; title, F0 = heading(title, 660, 124, 56, sp[0][1] - 220); s = BGI('veilh') + P(110, 84, 'reveal', title, None, 'h2', f'font-size:{F0}px;line-height:1.24'); w = W - 70 * k
    F = best('the name on a swatch', [a for a, _ in items], w, round(36 * k), 28 if n < 6 else 26); G = best('the line on a swatch', [q for _, b in items for q in b.split('<br>')], w, round(28 * k), 24 if n < 6 else 22, 3); N = round(92 * k); pad = 40 * k
    pin = [(x + W / 2, y + 30) for x, y, _ in sp]; d = f'M-40 {pin[0][1] - 160}Q{pin[0][0] - 90} {pin[0][1] - 150} {pin[0][0]} {pin[0][1]}'
    for (x0, y0), (x1, y1) in zip(pin, pin[1:]): d += f'C{x0 + (x1 - x0) * .45:.0f} {y0 + 95:.0f} {x1 - (x1 - x0) * .45:.0f} {y1 + (-120 if y1 > y0 else 120):.0f} {x1:.0f} {y1:.0f}'
    d += f'Q{pin[-1][0] + 130:.0f} {pin[-1][1] + 10:.0f} 1960 {pin[-1][1] - 120:.0f}'
    s += deco(0, 0, 1920, 1080, f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="4.5" stroke-linecap="round" style="filter:drop-shadow(0 5px 4px #0A214855)"/>')
    for i, ((x, y, r), (a, b), t_) in enumerate(zip(sp, items, (1, 2, 3, 4, 2, 1))):
        cx, cy = x + W / 2, y + W / 2; c, c2 = ('#fff', SKD if t_ == 1 else '#E4EEFA') if t_ in (1, 4) else (INK, MUT if t_ == 2 else '#1C3A66'); rot = lambda X, Y: f'transform:rotate({r}deg);transform-origin:{cx - X:.0f}px {cy - Y:.0f}px;'
        na, nb = nl(a, F, w), nl(b, G, w); H = N + 14 + F * 1.3 * na + 10 + G * 1.45 * nb; y0 = y + max(58 * k, 64 * k + (W - 64 * k - 28 * k - H) / 2)
        if y0 + H > y + W - 14: stop(f'the text on the swatch "{a}" is too long: shorten the name or the line under it')
        X = round(x + 40 * k); y1 = round(y0 + N + 14); y2 = round(y1 + F * 1.3 * na + 10); Y0 = round(y0)
        s += f'<img class="abs reveal" style="left:{x - pad:.0f}px;top:{y - pad:.0f}px;width:{W + 2 * pad:.0f}px;height:{W + 2 * pad:.0f}px;{rot(x - pad, y - pad)}" src="{{{{b6snip{t_}}}}}" alt="{L("一块锯齿剪刀剪的布片", "A swatch of cloth with pinked edges") if not i else ""}">'
        s += P(X, Y0, 'wn reveal', str(i + 1), round(w), 'p', f'font-size:{N}px;line-height:1;color:{RED if t_ == 2 else c};' + rot(X, Y0)) + P(X, y1, 'ti reveal', a, round(w), 'p', f'font-size:{F}px;line-height:1.3;color:{c};' + rot(X, y1)) + P(X, y2, 'sub reveal', b, round(w), 'p', f'font-size:{G}px;line-height:1.45;color:{c2};' + rot(X, y2))
    return s + ''.join(IMG('b6pin', a - 30, b - 30, 60, 60, '') for a, b in pin)


# ---------- 垂下来的布 ----------
def hang(title, cols, unit):
    """几幅布一样长、标题没处放时，把布收短一点再试"""
    for bot in (964, 900, 840, 780, 720):
        try: return _hang(title, cols, unit, bot)
        except NoRoom as e: err = e
        except PageError:
            if bot == 964: raise
            break
    raise PageError(str(err))
class NoRoom(PageError): pass
def _hang(title, cols, unit, bot):
    """垂下来的布：几幅布从页顶挂下来，做了几件就垂多长；标题自己找布短的地方放。cols = [(时段, [(月份或空, 事)])]，3–6 幅，每幅最多 5 件。没写月份的那幅用浅色布。"""
    n = len(cols); w = 1920 / n; k = w / 384; m = max(len(q) for _, q in cols); st = min(172, (bot - 262) / m); dated = any(a for _, q in cols for a, _ in q); s = BGI('veilh'); z = ''; tx = w - 84; hs = []
    F = best('the item', [a for _, q in cols for _, a in q], tx, 32, 26 if n < 6 else 23); FU = min(150, int(150 * w / 384)); lab = max(tw(q, 34) for q, _ in cols); two = lab + bigw(f'{m} {unit}', FU) + 10 > w - 88
    for i, (q, L_) in enumerate(cols):
        lt = dated and not any(a for a, _ in L_); t_ = 1 if lt else 3 if i % 2 == 0 else 2; c, c2 = (INK, MUT) if lt else ('#fff', '#DCE9F8'); step = st - (64 if lt else 0); used = (40 if L_[-1][0] else 0) + nl(L_[-1][1], F, tx) * F * 1.3; h = 262 + step * len(L_) + max(0, 52 - (step - used)); x = w * i; hs.append(h + 40 * k)      # 线头随布宽一起放大，最后一行字下面留够
        s += f'<img class="abs reveal" style="left:{x - 30 * k:.1f}px;top:0;width:{444 * k:.1f}px;height:{h - 21 + 87 * k:.0f}px;object-fit:cover;object-position:50% 100%" src="{{{{b6hang{t_}}}}}" alt="{L("一幅布从页面顶上垂下来，下边散着线头", "A length of cloth hanging from the top, its fringe loose") if not i else ""}">'
        z += P(round(x + 44), 58, 'wn reveal', big(f'{len(L_)} {unit}'.strip(), FU * .65), None, 'p', f'font-size:{FU}px;line-height:1;color:{c}') + (P(round(x + 44), 204, 'sub reveal', q, None, 'p', f'font-size:30px;line-height:40px;color:{c2}') if two else P(round(x + 88), 146, 'sub reveal', q, round(w - 132), 'p', f'font-size:34px;line-height:44px;text-align:right;color:{c2}'))
        for j, (a, b) in enumerate(L_):
            y = 262 + step * j; ln = nl(b, F, tx)
            if (40 if a else 0) + ln * F * 1.3 > step - 8: stop(f'"{b}" is too long: keep it on one line, about {int(tx / F * (1.9 if T["lang"] == "en" else 1))} characters')
            z += (P(round(x + 46), round(y), 'sub reveal', a, None, 'p', f'font-size:28px;line-height:36px;color:{c2}') if a else '') + P(round(x + 44), round(y + (40 if a else 0)), 'ti reveal', b, round(tx), 'p', f'font-size:{F}px;line-height:1.3;color:{c}')
    for Ft in range(124, 55, -4):      # 标题：从大到小试，找一段连着的、布够短的地方，靠右的优先
        g = [(j, l_, t, Ft * 1.24 * (t.count('<br>') + 1)) for t in splits(title, 3) for l_ in range(1, n + 1) for j in range(n - l_, -1, -1) if wide(t, Ft) <= w * l_ - 76 and max(hs[j:j + l_]) + 44 + Ft * 1.24 * (t.count('<br>') + 1) <= 1050]
        if g: j, l_, title, H = g[0]; return s + P(round(w * j + 40), round(1050 - H), 'reveal', title, None, 'h2', f'font-size:{Ft}px;line-height:1.24') + z
    raise NoRoom('no room for the title: shorten it, or give one or two neighbouring columns fewer items')


# ---------- 棋盘 ----------
def chess(title, items, unit=''):
    """棋盘：一格布、一格字，上下错开铺满整页；中文标题竖着排在最左边，英文横着排。items = [(名称, 说明, 数, 布样号)]，3–5 种。第一种的数是红的。"""
    n = len(items); w = 1520 / n; en = T['lang'] == 'en'; s = PIC('b6s0', 0, 0, 400, 1080, '', cls='abs'); z = ''
    if en or re.search('[A-Za-z0-9]', title.replace('<br>', '')):      # 英文，或者标题里有数字、字母（竖着排会横躺）：横着排
        t = title.replace('<br>', ' ').split() if en else re.findall('[A-Za-z0-9.%]+', title.replace('<br>', ' ')); F = next((f for f in range(54, 37, -2) if all(tw(q, f) <= 262 for q in t) and nl(title, f, 262) * f * 1.28 <= 860), None)
        if F is None: raise too_long('the title', 262, 38, 14)
        s += P(96, 100, 'reveal', title, 262, 'h2', f'font-size:{F}px;line-height:1.28')
    else:
        size = lambda t: min(66, int(880 / (max(len(a) for a in t.split('<br>')) * 1.1)), int(330 / 1.62 / (t.count('<br>') + 1)))
        T_ = splits(title, 3); title = next((t for t in T_ if size(t) >= 56), max(T_, key=size)); F = size(title); q = [x.rstrip('，、；') for x in title.split('<br>')]; title = '<br>'.join(q); lh = round(F * 1.62); W = lh * len(q)
        if F < 44: raise PageError('the title is too long: it runs down the narrow column on the left, about 18 characters a line on up to three lines. Shorten it')
        s += P(round(200 - W / 2), 96, 'reveal', title, W, 'h2', f'writing-mode:vertical-rl;font-size:{F}px;line-height:{lh}px;letter-spacing:.1em;white-space:nowrap')
    F, _ = fits('the name', [a for a, *_ in items], w - 80, 60, 36); G, _ = fits('the line under a name', [b for _, b, *_ in items], w - 80, 30, 22, 2); FV = min(150, int(150 * (w - 76) / max(bigw(v, 150) for *_, v, _ in items)))
    for i, (a, b, v, f) in enumerate(items):
        x = 400 + w * i; fy, ty = (0, 540) if i % 2 == 0 else (540, 0); s += PIC(f if own(f) else f'b6fab{f}', x, fy, w + 1, 540, L(f'{a}的照片' if own(f) else f'{a}的织纹', f'Photo: {a}' if own(f) else f'{a}, close up'), cls='abs reveal') + f'<div class="abs" style="left:{x:.1f}px;top:{ty}px;width:{w + .6:.1f}px;height:540px;background:#FFFFFF"></div>'
        z += P(round(x + 44), ty + 58, 'ti reveal', a, round(w - 60), 'p', f'font-size:{F}px;line-height:1.3') + P(round(x + 46), ty + 146, 'sub reveal', b, round(w - 60), 'p', f'font-size:{G}px') + P(round(x + 40), ty + 490 - FV, 'wn reveal', big(v, FV * .65), None, 'p', f'font-size:{FV}px;line-height:1;letter-spacing:-.02em;color:{RED if i == 0 else INK}')
    return s + z


# ---------- 拱形 ----------
def arch(num, title, items, hi):
    """拱形：几步沿着一道拱排开，中间空出来放最重要的数和标题。items = [(步骤, 多久)]，3–7 步；hi 是最花时间的那步，用大一点的红扣子。"""
    n = len(items); cx, cy, rx, ry, K = 960, 880, 740, 660, .5523; pp = [(cx - rx * math.cos(math.pi * i / (n - 1)), cy - ry * math.sin(math.pi * i / (n - 1))) for i in range(n)]; z = ''
    d = f'M-20 {cy + 120}Q{cx - rx - 20} {cy + 110} {cx - rx} {cy}C{cx - rx} {cy - ry * K:.0f} {cx - rx * K:.0f} {cy - ry} {cx} {cy - ry}C{cx + rx * K:.0f} {cy - ry} {cx + rx} {cy - ry * K:.0f} {cx + rx} {cy}Q{cx + rx + 20} {cy + 110} 1940 {cy + 120}'
    s = BGI('veilh') + deco(0, 0, 1920, 1080, f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round" style="filter:drop-shadow(0 8px 6px #0A214844)"/>'); q = 1 if n < 6 else .84
    F, _ = fits('the step', [f'{a}　{b}' for a, b in items], 300, round(44 * (1 if n < 6 else .9)), 28)
    for i, ((x, y), (a, b)) in enumerate(zip(pp, items)):
        D = (250 if i == hi else 210) * q; s += IMG('b6btnlead' if i == hi else 'b6btnsup', x - D / 2, y - D / 2, D, D, L('一颗缝住的扣子', 'A button sewn on') if not i else '')
        side = 0 if i in (0, n - 1) or abs(x - cx) < 300 else -1 if x < cx else 1; X, Y, al = (x - 160, y + D * .5 + 6, 'center') if not side else (x + 92 * q, y + 58 * q, 'left') if side < 0 else (x - 92 * q - 320, y + 58 * q, 'right')
        z += P(round(X), round(Y), 'ti reveal', f'{a} <span class="gx" style="font-size:{round(F * .72)}px;color:{MUT}">{b}</span>', 320, 'p', f'font-size:{F}px;line-height:1.3;text-align:{al};color:{RED if i == hi else INK}')
    FV = min(330, int(330 * 860 / bigw(num, 330))); title, F2 = heading(title, 900, 60, 38, 130, 1.3, 2)
    return s + P(460, round(886 - FV), 'wn reveal', big(num, FV * .565), 1000, 'p', f'font-size:{FV}px;line-height:1;letter-spacing:-.03em;text-align:center') + P(460, 896, 'reveal', title, 1000, 'h2', f'font-size:{F2}px;line-height:1.3;text-align:center') + z


# ---------- 截图放大 ----------
def window(title, points, img):
    """截图放大：截图伸出页面右边和下边，字看得清；左边 2–4 条，和截图上带号的红珠针一一对应。points = [(要点, 说明, (珠针在页面上的 x, y))]。截图放 1210×810、左上角对齐；没给位置的那条，截图上就不放珠针。"""
    n = len(points); X, Y = 740, 300; title, F0 = heading(title, 1690, 88, 50, 196, 1.3, 2); s = BGI('veilh') + P(110, 84, 'reveal', title, None, 'h2', f'font-size:{F0}px;line-height:1.3') + f'<img class="abs reveal" style="left:{X - 120}px;top:{Y - 120}px;width:1360px;height:960px" src="{{{{b6winsh}}}}" alt="">'
    s += PIC(img, X, Y, 1210, 810, L('截图', 'Screenshot'), '22px').replace('object-fit:cover', 'object-fit:cover;object-position:0 0') if own(img) else PIC(img, X, Y, 1210, 810, L('排期系统的截图：一张甘特图，延期的项目是红色', 'Screenshot of the scheduler: a Gantt chart with the late project in red'), '22px'); w = X - 60 - 190; z = ''
    F = best('the point', [a for a, *_ in points], w, 40, 32); G = best('the line under a point', [q for _, b, _ in points for q in b.split('<br>')], w, 29, 25, 2); hh = [nl(a, F, w) * F * 1.35 + 12 + nl(b, G, w) * G * 1.55 for a, b, _ in points]; st = min(240, (1040 - 330 - hh[-1]) / max(1, n - 1))
    if n > 1 and max(hh[:-1]) > st - 16: stop('the points on the left are too long: shorten the lines or use fewer points')
    for i, (a, b, (px, py)) in enumerate(points):
        y = 330 + st * i; y2 = y + nl(a, F, w) * F * 1.35 + 12
        z += IMG('b6pin', 106, y - 6, 64, 64, '') + P(106, round(y - 6), 'wn reveal', str(i + 1), 64, 'p', 'font-size:32px;line-height:64px;text-align:center;color:#fff') + P(190, round(y), 'ti reveal', a, w, 'p', f'font-size:{F}px;line-height:1.35') + P(192, round(y2), 'sub reveal', b, w, 'p', f'font-size:{G}px;line-height:1.55')
        if px is not None: z += IMG('b6pin', px - 42, py - 42, 84, 84, '') + P(px - 42, py - 42, 'wn reveal', str(i + 1), 84, 'p', 'font-size:42px;line-height:84px;text-align:center;color:#fff')
    return s + z


# ---------- 大圆外扩 ----------
def rings(title, core, items):
    """大圆外扩：从中间的红圆一圈圈往外推，最外一圈冲出画面。core = (数, 一句话)，items = [(名称, 说明)]，正好三圈（从里到外）。"""
    if len(items) != 3: stop('this layout takes exactly three rings around the centre')
    cx, cy = 420, 690; s = BGI('b6discbg') + f'<img class="abs reveal" style="left:0;top:0;width:1610px;height:1080px" src="{{{{b6disc2}}}}" alt=""><img class="abs reveal" style="left:0;top:0;width:1190px;height:1080px" src="{{{{b6disc1}}}}" alt=""><img class="abs reveal" style="left:85px;top:355px;width:670px;height:670px" src="{{{{b6disc0}}}}" alt="{L("一层一层往外扩的圆形布片，中间是红的", "Rounds of cloth spreading outward from a red centre")}">'
    s += deco(cx - 260, cy - 260, 520, 520, '<circle cx="260" cy="260" r="252" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="17 12" stroke-linecap="round" stroke-opacity=".9"/>')
    title, F0 = heading(title, 690, 78, 46, 240, 1.32); v, c = core; FV = min(168, int(168 * 420 / bigw(v, 168))); FC = fits('the line in the centre', [c], 415, 28, 22)[0]
    s += P(110, 84, 'reveal', title, None, 'h2', f'font-size:{F0}px;line-height:1.32;color:#fff') + P(cx - 275, round(cy + 64 - FV), 'wn reveal', big(v, FV * .87), 550, 'p', f'font-size:{FV}px;line-height:1;letter-spacing:-.03em;text-align:center;color:#fff') + P(cx - 275, cy + 72, 'sub reveal', c, 550, 'p', f'font-size:{FC}px;text-align:center;color:#FFE9E4')
    sp = ((752, 350, '#fff', SKD), (1190, 326, INK, '#1C3A66'), (1606, 280, INK, MUT)); F = min(fits('the ring name', [a], w, 58, 38)[0] for (a, _), (_, w, *_) in zip(items, sp)); G = min(fits('the line in a ring', b.split('<br>'), w, 30, 24, 2)[0] if '<br>' in b else best('the line in a ring', [b], w, 30, 24, 4) for (_, b), (_, w, *_) in zip(items, sp))
    for (a, b), (x, w, c1, c2) in zip(items, sp): s += P(x, round(cy + 1 - F * 1.3), 'ti reveal', a, w, 'p', f'font-size:{F}px;line-height:1.3;color:{c1}') + P(x + 2, cy + 16, 'sub reveal', b, w, 'p', f'font-size:{G}px;line-height:1.6;color:{c2}')
    return s


def slant(title, items):
    """斜裁绣章：上面深布放大标题，下面浅布斜着裁成 3–5 片一模一样的平行四边形（最左、最右两片的外边也照样斜着裁，露出一条深布），每片压一枚斜切的绣章，绣章的斜度和斜缝一样。
    items = [(名称, 说明, 绣章)]，绣章见 BADGE。并列的几件事用，十二枚绣章同样大小、同样粗细，每枚只有一处红。
    整页只用“斜切”一种形状：绣章别换成圆的，两头的布片别改成直边；绣章的影子要薄，贴着布。"""
    n = len(items)
    if n not in (3, 4, 5): stop('this layout takes 3 to 5 items')
    st = 1840 / n; D = 292 if n < 5 else 260; TOP = 490; s = BGI(f'b7slant{n}'); title, F0 = heading(title, 1700, 168, 72, 250, 1.2, 1); s += P(110, round(174 - F0 * .6), 'reveal', title, None, 'h2', f'font-size:{F0}px;line-height:1.2;letter-spacing:.02em;color:#fff')
    F, _ = fits('the name', [a for a, *_ in items], st - 112, 68, 38 if n < 5 else 32)
    if any(tw(q, 28) > st - 141 for _, b, _ in items for q in b.split('<br>')): items = [(a, b.replace('<br>', ' ' if T['lang'] == 'en' else ''), g) for a, b, g in items]      # 格子窄，写好的断行放不下：接成一段重新折，免得每行尾巴掉一两个字
    for ln in (2, 3, 4, 5):      # 斜线越往下越靠左：行数越多，能用的宽度越窄
        w = st - 130 - 11 * (ln - 1)
        try: G = best('the line under a name', [q for _, b, _ in items for q in b.split('<br>')], w, 33, 26, ln)
        except ValueError: continue
        if max(nl(b, G, w) for _, b, _ in items) <= ln: break
    else: stop('a description is too long: keep it under five lines')
    up = round(max(0, ln - 2) * G * 1.62 * .5); m = D / 640; big_ = 752 * m      # 说明多出来的行，一半往上顶、一半往下放，底边留白不至于太少
    for i, (a, b, g) in enumerate(items):
        X = 110 + st * i; s += IMG('b7' + g, X - 10 - 56 * m, TOP + 10 - D / 2 - 56 * m, big_, big_, L('一枚绣章', 'An embroidered badge') if not i else '')      # 绣章左下角正好落在文字左边线上
        s += P(round(X), round(738 - up + (68 - F) * .5), 'ti reveal', a, round(st - 70), 'p', f'font-size:{F}px;line-height:1.3;color:{INK}') + P(round(X + 2), 858 - up, 'sub reveal', b, round(w + 4), 'p', f'font-size:{G}px;line-height:1.62;color:#3D5578')
    return s


def quilt(title, note, said, cards, months):
    """大圆角格子看板：左边一整条标题布，右边 4 或 6 个大圆角格彼此贴住，四角之间露出星形的底布。cards = [(指标, 大数字, 比去年, 12 个月的数, 是不是好消息)]，小走势是原生图表。said 不是空的就换掉每张卡上的大数字和比去年那句。"""
    cards = [(a, *(said[i] if said else (v, d)), *z) for i, (a, v, d, *z) in enumerate(cards)]; n = len(cards)
    if n not in (4, 6): stop('this layout takes 4 or 6 cards')
    M, TW = 54, 434; c = n // 2; gw, gh = (1920 - 2 * M - TW) / c, (1080 - 2 * M) / 2; w = round(gw - 116); s = BGI(f'b7quilt{n}'); title, F0 = heading(title, TW - 112, 104, 48, 450, 1.24, 4)
    s += P(M + 62, M + 74, 'reveal', title, TW - 80, 'h2', f'font-size:{F0}px;line-height:1.24;color:#fff') + IMG('b7reel', M + 32, 610, 272, 295.5, L('一卷靛蓝丝线，腰上缠着一圈红线', 'A reel of indigo silk with a turn of red thread'))
    G = fits('the note', [note], TW - 112, 27, 22, 2)[0]; s += P(M + 64, round(972 - nl(note, G, TW - 112) * G * 1.4), 'sub reveal', note, TW - 100, 'p', f'font-size:{G}px;line-height:1.4;color:#E4EEFA')
    F = fits('the card name', [a for a, *_ in cards], w, 36, 28)[0]; H_ = fits('the comparison', [d for _, _, d, *_ in cards], w, 30, 24)[0]; FV = min(132, min(int(w * .98 / (tw(v.partition(' ')[0], 1.0) + tw(v.partition(' ')[2], .37) + .09)) for _, v, *_ in cards))
    for i, (nm, v, dl, sp, up) in enumerate(cards):
        x, y = M + TW + gw * (i % c) + 58, M + gh * (i // c); s += P(round(x), round(y + 54), 'ti reveal', nm, w, 'p', f'font-size:{F}px;line-height:1.3;color:{INK}') + P(round(x - 4), round(y + 116 + (132 - FV) * .55), 'wn reveal', big(v, FV * .8), w + 20, 'p', f'font-size:{FV}px;line-height:1;letter-spacing:-.025em;color:{INK}') + P(round(x), round(y + 258), 'sub reveal', dl, w, 'p', f'font-size:{H_}px;line-height:1.3;color:{MUT if up else RED}')
        lo, hi = min(sp), max(sp); g = max(hi - lo, 1e-6); mn, mx = lo - g * .55, hi + g * .14; h, ex = 92, 14; Y = lambda q: h * (1 - (q - mn) / (mx - mn)); pts = [(w * k / (len(sp) - 1), Y(q)) for k, q in enumerate(sp)]; pl = ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts); t0 = min(b for _, b in pts)
        xr = C.area(months, dict(name=nm, vals=sp, fill=dict(pic='s')), (0, ex / (h + ex), w / (w + ex), h / (h + ex)), dict(hideCats=1, min=round(mn, 3), max=round(mx, 3)), top=dict(color='#1F4F94', w=3.5, dpts=[dict(i=len(sp) - 1, size=8, fill='#FFFFFF', line=(RED, 3))]))
        g_ = (f'<clipPath id="quiltsp{i}"><polygon points="0,{h} {pl} {w},{h}"/></clipPath><image data-pic="s" href="{{{{spark}}}}" x="0" y="{t0:.1f}" width="{w}" height="{h - t0:.1f}" preserveAspectRatio="none" clip-path="url(#quiltsp{i})"/><polyline points="{pl}" fill="none" stroke="#1F4F94" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="7" fill="#FFFFFF" stroke="{RED}" stroke-width="3.5"/>')
        s += fig(round(x), round(y + 332 - ex), w + ex, h + ex, xr, f'<g transform="translate(0 {ex})">{g_}</g>', ['s'], f'{nm}：{v}')
    return s


def panes(title, items, pics):
    """三扇窗：右边三张图，圆角有大有小、中间留缝；左边大标题和 2–4 行事实。pics = 三张图的键（左上、左下、右边竖长的）。圆角是真形状，PPTX 里换图形状不变。"""
    n = len(items); X, Y, w1, w2, hh, gp = 900, 96, 430, 446, 432, 24; s = BGI('veilh'); title, F0 = heading(title, 700, 124, 60, 794 - (124 if n < 4 else 104) * n)
    if n not in (2, 3, 4) or len(pics) != 3: stop('this layout takes 2 to 4 facts and exactly three pictures')
    s += P(110, 150, 'reveal', title, 760, 'h2', f'font-size:{F0}px;line-height:1.26'); st = 124 if n < 4 else 104; y0 = 984 - st * n; F = fits('the name', [a for a, _ in items], 240, 46, 30)[0]; xc = 112 + max(218, round(max(tw(a, F) for a, _ in items) * 1.06 + 40)); G = fits('the fact', [b for _, b in items], 734 - xc, 34, 26, 2)[0]
    for i, (a, b) in enumerate(items): y = y0 + st * i; s += box(114, y, 620, 2, '#BFD2E9') + P(112, round(y + st / 2 - F * .65), 'ti reveal', a, None, 'p', f'font-size:{F}px;line-height:1.3;color:{INK}') + P(xc, round(y + st / 2 - G * .65 * nl(b, G, 734 - xc) + 2), 'sub reveal', b, None if nl(b, G, 734 - xc) == 1 else 734 - xc, 'p', f'font-size:{G}px;line-height:1.3;color:{MUT}')
    al = [a for a, _ in items] + [''] * 3
    return s + PIC(pics[0], X, Y, w1, hh, al[0], '64px 250px 40px 64px') + PIC(pics[1], X, Y + hh + gp, w1, hh, al[1], '64px 40px 250px 64px') + PIC(pics[2], X + w1 + gp, Y, w2, 2 * hh + gp, al[2], '64px')


def corner(title, heads, good, less):
    """折起一角：一整块布，正面写做到的（2–4 条），右上角翻过来的背面写还差的（1–2 条），露出的桌面放标题。只适合一多一少的两组。"""
    n = len(good)
    if n not in (2, 3, 4) or len(less) not in (1, 2): stop('this layout takes 2 to 4 points on the cloth and 1 or 2 on the folded corner')
    edge = lambda y: 1160 - (y - 70) * .277; hem = lambda y: 1918 - 1.33 * (y - 290)      # 折线左边到哪、折角右下的斜边到哪
    s = BGI('b7corner', L('一块靛蓝布，右上角折过来，露出浅色的背面和一道红针脚', 'Indigo cloth with one corner folded over, showing the pale back and a line of red stitches')); st = {2: 330, 3: 274, 4: 212}[n]; y0 = 214 if n > 2 else 330; ys = [y0 + st * i for i in range(n)]; k = 1 if n < 4 else .84
    F = min(fits('the point', [a], edge(y + 90) - 150, round(76 * k), 40)[0] for (a, _), y in zip(good, ys)); G = min(fits('the line under a point', [b], edge(y + 150) - 150, 35, 26)[0] for (_, b), y in zip(good, ys)); s += P(112, 92, 'sub reveal', heads[0], 700, 'p', f'font-size:38px;line-height:1.3;color:{SKD}')
    for (a, b), y in zip(good, ys): s += P(110, y, 'ti reveal', a, round(edge(y + 90) - 130), 'p', f'font-size:{F}px;line-height:1.3;color:#fff') + P(113, round(y + F * 1.3 + 17 * k), 'sub reveal', b, round(edge(y + 150) - 133), 'p', f'font-size:{G}px;line-height:1.3;color:{SKD}')
    yr = [262 + 172 * i for i in range(len(less))]; F = min(fits('the point on the corner', [a], hem(y + 78) - 1240, 60, 36)[0] for (a, _), y in zip(less, yr)); G = min(fits('the line on the corner', [b], hem(y + 130) - 1236, 33, 26)[0] for (_, b), y in zip(less, yr)); s += P(1202, 194, 'sub reveal', heads[1], None, 'p', f'font-size:{fits("the heading on the corner", [heads[1]], 215, 38, 28)[0]}px;line-height:1.3;color:{RED}')
    for (a, b), y in zip(less, yr): s += P(1200, y, 'ti reveal', a, round(hem(y + 78) - 1215), 'p', f'font-size:{F}px;line-height:1.3;color:{INK}') + P(1202, round(y + F * 1.3 + 8), 'sub reveal', b, round(hem(y + 130) - 1210), 'p', f'font-size:{G}px;line-height:1.3;color:#2A4A78')
    title, F0 = heading(title, 500, 92, 48, 232); m = title.count('<br>') + 1; return s + P(1300, round(1030 - m * F0 * 1.24), 'reveal', title, None, 'h2', f'font-size:{F0}px;line-height:1.24;color:{INK}')


def hoops(title, main, items):
    """绣绷当 0：最大的那个数，末尾两个 0 是两只绣绷，另外两件事绣在绷子里，红线从第二只绷子连到针上。
    main = (名称, '2,600 万', 说明)，items = 两件 (名称, 数, 说明)，数写成字（六人 / Six），免得和大数字混。
    前面只剩一两位、末尾正好两个 0 才当 0 用；别的数（126、¥26M）大数字单独写，两只绷子一高一低挂在右边，不会读成 0。"""
    if len(items) != 2: stop('this layout takes one main number and exactly two other items')
    nm, v, nt = main
    if not re.search(r'\d', v): stop(f'"main", "value" is "{v}"; it needs a number, with a space before the unit, e.g. "2,600 万" or "¥26M"')
    num, _, unit = v.partition(' '); dg = num.replace(',', ''); zero = dg.isdigit() and len(dg) in (3, 4) and dg.endswith('00'); s = BGI('b7deep'); title, F0 = heading(title, 1180, 104, 58, 290)
    s += P(110, 58, 'reveal', title, None, 'h2', f'font-size:{F0}px;line-height:1.24;color:#fff'); lab = lambda y: P(112, y, 'ti reveal', nm, None, 'p', 'font-size:46px;line-height:1.3;color:#fff') + P(round(112 + tw(nm, 46) * 1.06 + 24), y + 9, 'sub reveal', nt, None, 'p', f'font-size:32px;line-height:1.3;color:{SKD}')
    # 大数字的行高用 1.25：这个值下网页和 WPS / PowerPoint 的基线落在同一处；写成 1 的话，710 像素的字在 WPS 里会高出 45 像素
    if zero:
        d = dg[:-2]; F = 710; W = 788; k, hx, dy = 1, (1085, 1507), (0, 0); s += lab(372) + P(82 if len(d) == 2 else 470, 318, 'wn reveal', d, W if len(d) == 2 else 400, 'p', f'font-size:{F}px;line-height:1.25;letter-spacing:-.02em;white-space:nowrap;{TEX}')
        if unit: s += P(1724, 926, 'ti reveal', unit, None, 'p', 'font-size:88px;line-height:1.1;color:#E4EEFA')
    else:
        a, d, b = re.match(r'^([^\d]*)([\d.,]+)(.*)$', num + (' ' + unit if unit else '')).groups(); b = b.strip(); W = 880; r = .36; k, hx, dy = .9, (1240, 1604), (-96, 0); F = min(620, int(W / (tw(d, 1.04) + tw(a + b, r) + (.05 if b else 0)))); sm = lambda q: f'<small style="font-size:{round(F * r)}px;letter-spacing:0">{q}</small>' if q else ''
        s += lab(round(1010 - F * .7 - 104)) + P(104, round(1117 - F * 1.125 - (710 - F) * .15), 'wn reveal', sm(a) + d + sm(b), W + 60, 'p', f'font-size:{F}px;line-height:1.25;letter-spacing:-.02em;white-space:nowrap;{TEX}')
    X = lambda x, i: hx[i] + (x - (1085, 1507)[i]) * k; Y = lambda y, i: 1010 + (y - 1010) * k + dy[i]
    for i, (a, q, e) in enumerate(items):
        s += IMG('b7hoop1', X((850, 1272)[i], i), Y(420, i), 480 * k, 650 * k, (L(f'一只绣绷，是 {num} 里的一个 0', f'An embroidery hoop standing in for a zero in {num}') if zero else L('一只绣绷', 'An embroidery hoop')))
    s += IMG('b7tail', X(1450, 1), Y(30, 1), 410 * k, 800 * k, L('红线从绣绷里牵出来，穿着针', 'Red thread leading from the hoop to a needle')); w = 246 * k
    F1 = fits('the name in a hoop', [a for a, *_ in items], w, round(34 * k), 24)[0]; F2 = fits('the number in a hoop', [q for _, q, _ in items], (232 if any(re.search(r'\d', q) for _, q, _ in items) else 268) * k, round(104 * k), 56)[0]; F3 = fits('the line in a hoop', [e for *_, e in items], w, round(32 * k), 24)[0]; W2 = round(w + 24)
    for i, (a, q, e) in enumerate(items):
        x = round(hx[i] - W2 / 2); s += P(x, round(Y(594, i)), 'sub reveal', a, W2, 'p', f'font-size:{F1}px;line-height:1.3;text-align:center;color:{SKD}') + P(x, round(Y(707, i) - F2 * .625), 'ti reveal', q, W2, 'p', f'font-size:{F2}px;line-height:1.25;text-align:center;color:#fff') + P(x, round(Y(822, i)), 'sub reveal', e, W2, 'p', f'font-size:{F3}px;line-height:1.3;text-align:center;color:#fff')
    return s


def plain_(x):
    """'1.28<small> 亿元</small>' → '1.28 亿元'：这几种版式自己把单位排小"""
    if isinstance(x, str): return re.sub(r'\s*<small>\s*(.*?)\s*</small>', r' \1', x)
    return type(x)(plain_(y) for y in x) if isinstance(x, (list, tuple)) else x
def _page_手风琴(sec): return sec('产品介绍', V() + fold(*plain_(T['fold'])))
def _page_布片(sec): return sec('要点清单', snips(*plain_(T['snips'])))
def _page_垂布(sec): return sec('全年工作清单', hang(*plain_(T['hang'])))
def _page_棋盘(sec): return sec('新品布样', chess(*plain_(T['chess'])))
def _page_拱形(sec): return sec('工作流程', arch(*plain_(T['arch'])))
def _page_截图放大(sec): return sec('截图展示', window(*plain_(T['window'])))
def _page_圆层(sec): return sec('目标层级', rings(*plain_(T['rings'])), True)
def _page_绣章(sec): return sec('岗位职责', slant(*plain_(T['slant'])), True)
def _page_大格(sec): return sec('数据看板', quilt(*plain_(T['quilt'])), True)
def _page_三窗(sec): return sec('图片展示', panes(*plain_(T['panes'])))
def _page_折角(sec): return sec('成长与不足', corner(*plain_(T['corner'])), True)
def _page_绣绷(sec): return sec('需要的支持', hoops(*plain_(T['hoops'])), True)
PAGES = {'手风琴': _page_手风琴, '布片': _page_布片, '垂布': _page_垂布, '棋盘': _page_棋盘, '拱形': _page_拱形, '截图放大': _page_截图放大, '圆层': _page_圆层, '绣章': _page_绣章, '大格': _page_大格, '三窗': _page_三窗, '折角': _page_折角, '绣绷': _page_绣绷}
