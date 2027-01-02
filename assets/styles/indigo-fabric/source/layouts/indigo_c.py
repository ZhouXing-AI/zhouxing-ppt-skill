"""第 51 页起的第三批（文字多的页、个人述职、常用图表、结构图、图文）。文案在 indigo_text 里（键名见 pages()）；条数、段数、字数都能变，字号和行距自动算。"""
import re, math
import indigo_art, indigo_chart as C
from indigo_base import P
from indigo_text import T
from indigo_a import INK, MUT, RED, BG, em, fit, big, BGI, IMG, H, HB, TR
from indigo_b import tw
LINE = '#DCE5F0'
def nlines(t, size, w):
    """估一段字在宽 w 里排几行（中文按字断、英文按词断，字宽用真实字体量）"""
    if '<br>' in t: return sum(nlines(q, size, w) for q in t.split('<br>'))      # 手动换行一截一截算
    t = re.sub('<[^>]+>', '', t); n = 1; x = 0
    for tok in re.findall(r'[A-Za-z0-9%¥$.,:;\'’\-–()/&]+ ?|\s|.', t):
        d = tw(tok, size)
        if x + d - (tw(' ', size) if tok.endswith(' ') else 0) > w and x > 0: n += 1; x = d if tok.strip() else 0
        else: x += d
    return n
def flow(paras, w, h, hi, lo, lh=1.75, gap=.7):
    """几段字一起排进 w×h：从大到小试字号，返回 (字号, 每段的 y 偏移, 总高)"""
    for F in range(hi, lo - 1, -2):
        ys = []; y = 0
        for p_ in paras: ys.append(y); y += nlines(p_, F, w) * F * lh + F * lh * gap
        if y - F * lh * gap <= h: return F, ys, y - F * lh * gap
    return lo, ys, y
def body(paras, x, y, w, F, ys, color=INK, lh=1.75, cls='reveal'):
    return ''.join(P(x, round(y + d), cls, p_, w, 'p', f'font-size:{F}px;line-height:{round(F * lh)}px;color:{color}') for p_, d in zip(paras, ys))

def prose(lead, paras, x=120):
    """正文页：一段引语（大一号）+ 2–4 段正文；右边一幅配图（默认两本线装书）。字少图就大、底下留空；字多了才把图收小、把字栏放宽。"""
    for w, top, bot, lo, hi, d, k, box in ((800, 280, 910, 34, 40, 64, .75, (970, 90, 850, 920)), (1000, 262, 1010, 30, 38, 56, .55, (1190, 176, 610, 790))):
        for L in range(52, 39, -2):
            lh_ = nlines(lead, L, w) * L * 1.5; F, ys, hh = flow(paras, w, bot - top - lh_ - d, hi, lo, 1.7, k)
            if top + lh_ + d + hh <= bot: break
        if top + lh_ + d + hh <= bot: break
    if top + lh_ + d + hh > bot + 50:
        from indigo_schema import PageError
        raise PageError(f'the text is too long: even at the smallest size it runs off the bottom. Shorten the lead or paragraphs (about {math.ceil(100 * (1 - (bot + 50 - top - lh_ - d) / hh))}% less text) or split the page')
    s = BGI('veilh') + indigo_art.ART('main', 'books', *box, C.LANG[0] == 'en-US') + P(x, top, 'reveal', lead, w, 'p', f'font-size:{L}px;line-height:{round(L * 1.5)}px;color:{INK}')
    s += f'<div class="abs reveal" style="left:{x}px;top:{round(top + lh_ + d * .44)}px;width:64px;height:3px;background:{RED}"></div>'
    return s + body(paras, x, top + lh_ + d, w, F, ys, '#33496A', 1.7)

def points(items, x=440, top=258, bot=1010):
    """要点清单：左边一条亚麻布带走红线平针，右边一条一条排；3–8 条，行距和字号按条数算。每条 = (要点, 说明)，说明可以不写。"""
    n = len(items); pt_ = min(168, (bot - top) / n); y0 = top + ((bot - top) - pt_ * n) / 2; k = min(1, pt_ / 150)
    F = fit([a for a, *_ in items], 1340 - 110, round(50 * max(.8, k)), 34); G = round(32 * max(.85, k)); s = BGI('runst', '一条本白亚麻布带，顶端毛边，红线从上到下走平针')
    for i, it in enumerate(items):
        a, b = (it if isinstance(it, (tuple, list)) else (it, ''))[:2]; y = y0 + pt_ * i + (pt_ - (F * 1.3 + (G * 1.5 + 8 if b else 0))) / 2
        s += P(x, round(y + F * .08), 'reveal', f'{i + 1:02d}', None, 'p', f'font-size:{round(F * .8)}px;line-height:{round(F * 1.3)}px;color:#9DB0C8;letter-spacing:.02em')
        s += P(x + 110, round(y), 'reveal', a, 1360 - 110, 'p', f'font-size:{F}px;line-height:{round(F * 1.3)}px;color:{INK}')
        if b: s += P(x + 112, round(y + F * 1.3 + 8), 'sub reveal', b, 1240, 'p', f'font-size:{G}px')
        if i: s += f'<div class="abs reveal" style="left:{x}px;top:{round(y0 + pt_ * i)}px;width:{1800 - x}px;height:2px;background:{LINE}"></div>'
    return s

def cols2(cols, top=330, bot=1010, w=600):
    """两栏对照：页面正中一条拉链，上半截拉开；左右各一栏（小标签、标题、几段字）。两栏字号一起算，左右对得齐。"""
    X = (120, 1800 - w); F_h = fit([b for _, b, _ in cols], w, 56, 36)
    while F_h > 36 and max(tw(b, F_h) for _, b, _ in cols) > w: F_h -= 1      # 按真实字宽再缩：能一行就一行（估算偏小时会折出孤零零的一个词）
    hh = F_h * 1.35 * max(nlines(b, F_h, w) for _, b, _ in cols)
    F, _, _ = min((flow(p_, w, bot - top - 70 - hh - 50, 38, 28) for _, _, p_ in cols), key=lambda r: r[0])
    s = BGI('zipper', '一条竖拉链从页面正中穿过，上半截拉开，拉头上挂一圈红绳'); top = round(top + max(0, (bot - top - (70 + hh + 50 + max(flow(p_, w, 10 ** 4, F, F)[2] for *_, p_ in cols))) / 2) * .8)
    for (a, b, p_), x in zip(cols, X):
        _, ys, _ = flow(p_, w, 10 ** 4, F, F)
        s += P(x, top, 'sub reveal', a, w, 'p', f'font-size:30px;letter-spacing:.12em;color:{RED}') + P(x, top + 70, 'reveal', b, w, 'p', f'font-size:{F_h}px;line-height:{round(F_h * 1.35)}px;color:{INK}')
        s += body(p_, x, top + 70 + hh + 50, w, F, ys, '#33496A')
    return s

def longlist(items, cap, top=262, bot=1016):
    """长清单：标题下一根红线横贯版心；10–20 条分左右两列，每条一个编号、一件事、右边一个时间。"""
    n = len(items); k = (n + 1) // 2; pt_ = min(104 if k >= 7 else 150, (bot - top) / k); W = 780; X = (120, 1800 - W)      # 条数少（10–12 条）行距放大、字大一号，铺满版心
    F = fit([a for a, _ in items], W - 90 - 130, round(38 * min(1.18, pt_ / 104)), 26); G = min(32, F - 4); s = BGI('redline', '一根红线横贯版心，左端打了个结') + TR(cap, 1200)
    for i, (a, b) in enumerate(items):
        c, r = divmod(i, k); x = X[c]; y = top + pt_ * r
        s += P(x, round(y + (pt_ - F * 1.3) / 2 + 2), 'reveal', f'{i + 1:02d}', None, 'p', f'font-size:{G}px;line-height:{round(F * 1.3)}px;color:#9DB0C8')
        s += P(x + 76, round(y + (pt_ - F * 1.3) / 2), 'reveal', a, W - 76 - 130, 'p', f'font-size:{F}px;line-height:{round(F * 1.3)}px;color:{INK};white-space:nowrap')
        s += P(x + W - 130, round(y + (pt_ - G * 1.3) / 2), 'sub reveal', b, 130, 'p', f'font-size:{G}px;line-height:{round(G * 1.3)}px;text-align:right')
        s += f'<div class="abs reveal" style="left:{x}px;top:{round(y + pt_ - 1)}px;width:{W}px;height:2px;background:{LINE}"></div>'
    return s

def qa(items, x=120, top=300):
    """问答：2–4 组，一问一答；右边一幅配图（默认正在织的织片，最上面两行是红线）。答案短图就大、底下留空；字多了才把图收小、把字栏放宽。"""
    n = len(items)
    for w, bot, lo, box in ((800, 900, 40, (960, 80, 900, 930)), (980, 1010, 32, (1170, 250, 630, 700))):
        for F in range(48, lo - 1, -2):
            G = round(F * .76); hs = [nlines(q, F, w) * F * 1.35 + 16 + nlines(a, G, w) * G * 1.65 for q, a in items]; gap = (bot - top - sum(hs)) / max(1, n - 1) if n > 1 else 0
            if gap >= 70 or (n < 2 and top + sum(hs) <= bot): break
        if gap >= 70 or (n < 2 and top + sum(hs) <= bot): break
    if gap < 24 and top + sum(hs) + 24 * (n - 1) > bot:
        from indigo_schema import PageError
        raise PageError(f'the questions and answers are too long: even at the smallest size they run off the bottom. Shorten them (about {math.ceil(100 * (1 - (bot - top - 24 * (n - 1)) / sum(hs)))}% less text) or split the page')
    gap = min(gap, 104); y = top; s = BGI('veilh') + indigo_art.ART('main', 'knit', *box, C.LANG[0] == 'en-US')
    for i, ((q, a), hh) in enumerate(zip(items, hs)):
        if i: s += f'<div class="abs reveal" style="left:{x}px;top:{round(y - gap / 2)}px;width:{w}px;height:2px;background:{LINE}"></div>'
        s += P(x, round(y), 'reveal', q, w, 'p', f'font-size:{F}px;line-height:{round(F * 1.35)}px;color:{INK}')
        s += P(x, round(y + nlines(q, F, w) * F * 1.35 + 16), 'reveal', a, w, 'p', f'font-size:{G}px;line-height:{round(G * 1.65)}px;color:#33496A'); y += hh + gap
    return s

def intro(card, paras, facts, x=120, top=262, w=900, bx=1210, by=262, bw=530, bh=748, band=.428, photo='b1team1'):
    """个人介绍：右边一张挂在红挂绳上的工牌（上半截是头像，名字、职位、入职年份写在牌上，都能改）；左边两段简介，底下三个数。
    工牌是底图 c1-badge（tools/jw_fix1224.sh badge，位置大小就是这里的 bx / by / bw / bh / band）；头像盖在工牌上半截那块靛蓝布上，没有照片就把它删掉、露出布。"""
    nm, role, since = card; F = max(30, min(fit([nm], bw - 80, 84, 48), int((bw - 80) * .9 / (tw(nm, 100) / 100 + .06 * len(nm)))));   # 按真实字宽 + 字距算，WPS 里也不换行
    if int((bw - 80) * .9 / (tw(nm, 100) / 100 + .06 * len(nm))) < 30:
        import indigo_fit as FT; raise FT.too_long('"person.name"', (bw - 80) * .9, 30)
    s = BGI('c1badge', '一张白工牌挂在红色罗纹挂绳上，牌子上半截是一块靛蓝织布' if T['lang'] != 'en' else 'A white staff badge on a red ribbed lanyard, an indigo cloth panel on its upper half'); pw_, ph_ = bw - 40, round(band * bh)
    if photo: s += f'<img class="abs reveal" style="left:{bx + 18}px;top:{by + 54}px;width:{pw_ + 6}px;height:{ph_ + 10}px;object-fit:cover;object-position:50% 12%" src="{{{{{photo}}}}}" alt="{nm + "的照片" if T["lang"] != "en" else "Photo of " + nm}">'
    yb = by + 56 + ph_ + 36
    s += P(bx + 40, yb, 'reveal', nm, bw - 80, 'p', f'font-size:{F}px;line-height:{round(F * 1.2)}px;color:{INK};letter-spacing:.06em')
    s += P(bx + 40, yb + round(F * 1.2) + 14, 'sub reveal', role, bw - 80, 'p', 'font-size:30px;line-height:1.45') + f'<div class="abs reveal" style="left:{bx + 40}px;top:{yb + round(F * 1.2) + 14 + 44 * (1 + (nlines(role, 30, bw - 80) > 1)) + 22}px;width:56px;height:3px;background:{RED}"></div>'
    s += P(bx + 40, by + bh - 76, 'sub reveal', since, bw - 80, 'p', 'font-size:26px;letter-spacing:.08em')
    G, ys, hh = flow(paras, w, 330, 40, 30, 1.7, .5); s += body(paras, x, top, w, G, ys, '#33496A', 1.7)
    q = min(104, int((w / len(facts) - 30) / max(em(a.split(' ')[0]) + (em(a.split(' ')[1]) * .46 if ' ' in a else 0) for a, _ in facts)))
    wd = lambda a: tw(a.split(' ')[0], 1) + (tw(a.split(' ')[1], .46) + .1 if ' ' in a else 0); col = w / len(facts)
    q = min(q, int(min((col - 30 if i < len(facts) - 1 else col + 100) / wd(a) for i, (a, _) in enumerate(facts))))      # 再按真实字宽核一遍（英文 ¥128M 比估的宽）：前面几个不能碰到下一个，最后一个右边还有空
    for i, (a, b) in enumerate(facts):
        xx = x + i * w // len(facts); s += P(xx, 740, 'wn reveal', big(a, q), None, 'p', f'font-size:{q}px;line-height:{round(q * 1.08)}px') + P(xx + 2, 740 + round(q * 1.08) + 14, 'sub reveal', b, w // len(facts) - 30, 'p', 'font-size:30px')
    return s

def duties(items, top=262, L=460, y0=800):
    """岗位职责：一根横杆挂着几束绣线（3–6 束），每束底下写一件事。横杆两头对齐版心。"""
    n = len(items); cw = 1680 / n; F = fit([a for a, _ in items], cw - 40, 52, 34); G = min(32, max(24, int(30 * min(1, 4 / n) + 4)))
    s = BGI(f'skeins{n}', f'一根横杆挂着 {n} 束绞好的绣线，从浅到深，第一束是红的')
    na = max(nlines(a, F, (cw - 40) * .97) for a, _ in items)      # 事项名最多折几行（英文长词），说明一起往下让
    if na > 1: y0 -= round(F * 1.3 * (na - 1) / 2); G = max(24, G - 4)      # 整块往上提半行、说明小一号，别贴到页底
    for i, (a, b) in enumerate(items):
        x = round(120 + cw * i + 20); s += P(x, y0, 'reveal', a, round(cw - 40), 'p', f'font-size:{F}px;line-height:{round(F * 1.3)}px;text-align:center;color:{RED if i == 0 else INK}')
        s += P(x, y0 + round(F * 1.3) * na + 14, 'sub reveal', b, round(cw - 40), 'p', f'font-size:{G}px;line-height:1.55;text-align:center')
    return s

def selfrev(lead, keys, x=120, top=286, w=800):
    """自我评价：左边一句结论 + 三个字（或三个词）各带一句话；右半页一块布，放大镜把布纹放大。"""
    L, ys, hh = flow([lead], w, 300, 40, 30, 1.65); s = BGI('tester', '一块靛蓝斜纹布铺开，布里织进一根红线，一把白放大镜搁在上面，镜片里每根纱都看得清') + body([lead], x, top, w, L, ys, '#33496A', 1.65)
    y = top + hh + 70; n = len(keys); pt_ = min(150, (1010 - y) / n); q = min(88, int(pt_ * .62)); K = max(em(a) for a, _ in keys) * q + 40
    G = next((g for g in range(34, 25, -1) if all(nlines(b, g, w - K) * g * 1.4 <= pt_ - 28 for _, b in keys)), 26)      # 说明折两行时和左边的字对中，离上下的线都留开
    for i, (a, b) in enumerate(keys):
        yy = y + pt_ * i; s += P(x, round(yy), 'reveal', a, None, 'p', f'font-size:{q}px;line-height:{round(q * 1.1)}px;color:{INK if i < n - 1 else MUT}')
        s += P(round(x + K), round(yy + q * .55 + 2 - nlines(b, G, w - K) * G * .7), 'reveal', b, round(w - K), 'p', f'font-size:{G}px;line-height:1.4;color:#33496A')
        if i: s += f'<div class="abs reveal" style="left:{x}px;top:{round(yy - (pt_ - q * 1.1) / 2)}px;width:{w}px;height:2px;background:{LINE}"></div>'
    return s

def grow(heads, good, bad, x=900, top=262, w=900, bot=1000):
    """成长与不足：左边一块布，破洞正在用红线织补；右边两组，上面是长进的、下面是不够的（各 1–4 条）。一条一行：左边一件事，右边一句说明，行间一根细线。"""
    n = len(good) + len(bad); g = 56; hh = 62; rh = min(120, (bot - top - 2 * hh - g) / n); w1 = round(w * .47); x2 = x + w1 + 24; w2 = 1800 - x2
    for F in range(44, 27, -2):
        if all(nlines(a, F * 1.06, w1) == 1 for a, _ in good + bad) or (F <= 36 and all(nlines(a, F * 1.06, w1) * F * 1.25 <= rh - 18 for a, _ in good + bad)): break
    for G in range(30, 23, -1):
        if all(nlines(b, G, w2) * G * 1.4 <= rh - 16 for _, b in good + bad): break
    import indigo_fit as FT; F = FT.keep([a for a, _ in good + bad], F, w1, F, 'an item name') if any(nlines(a, F * 1.06, w1) * F * 1.25 > rh - 6 for a, _ in good + bad) else F
    if any(nlines(b, G, w2) * G * 1.4 > rh - 6 for _, b in good + bad): raise FT.too_long('the line beside an item', w2, G, 2)
    s = BGI('darn', '一块靛蓝斜纹布破了个洞，红线正在织补，横线织了一大半，针还别在布上'); y = top + (bot - top - 2 * hh - g - rh * n) / 2
    for k_, (h_, L) in enumerate(zip(heads, (good, bad))):
        if k_: y += g
        s += P(x, round(y), 'sub reveal', h_, w, 'p', f'font-size:30px;line-height:42px;letter-spacing:.12em;color:{RED if k_ else MUT}'); y += hh
        s += f'<div class="abs reveal" style="left:{x}px;top:{round(y - 2)}px;width:{w}px;height:2px;background:{RED if k_ else "#9DB0C8"}"></div>'
        for i, (a, b) in enumerate(L):
            ha, hb = nlines(a, F * 1.06, w1) * F * 1.25, nlines(b, G, w2) * G * 1.4
            s += P(x, round(y + (rh - ha) / 2), 'reveal', a, w1, 'p', f'font-size:{F}px;line-height:{round(F * 1.25)}px;color:{INK}') + P(x2, round(y + (rh - hb) / 2 + 2), 'sub reveal', b, w2, 'p', f'font-size:{G}px;line-height:{round(G * 1.4)}px')
            y += rh
            if i < len(L) - 1: s += f'<div class="abs reveal" style="left:{x}px;top:{round(y - 1)}px;width:{w}px;height:2px;background:{LINE}"></div>'
    return s

def _page_正文(sec):
    t = T
    d = {}
    a, b, c = t['prose']
    d['正文'] = sec('全年回顾', prose(b, c) + HB(a, 850, 72))
    return d['正文']

def _page_要点(sec):
    t = T
    d = {}
    a, L = t['points']
    d['要点'] = sec('要点清单', points(L) + H(a, 1300))
    return d['要点']

def _page_两栏(sec):
    t = T
    d = {}
    a, C = t['cols2']
    d['两栏'] = sec('两栏对照', cols2(C) + H(a, 1300))
    return d['两栏']

def _page_清单(sec):
    t = T
    d = {}
    a, b, L = t['longlist']
    d['清单'] = sec('全年工作清单', longlist(L, b) + H(a, 1080))
    return d['清单']

def _page_问答(sec):
    t = T
    d = {}
    a, L = t['qa']
    d['问答'] = sec('常见问题', qa(L) + HB(a, 820, 76))
    return d['问答']

def _page_个人(sec):
    t = T
    d = {}
    a, c, p_, f_, *ph = t['intro']; ph = ph[0] if ph else None
    d['个人'] = sec('个人介绍', intro(c, p_, f_, photo=None if not ph else ph if isinstance(ph, str) else f'b1team{ph}') + H(a, 1000))
    return d['个人']

def _page_职责(sec):
    t = T
    d = {}
    a, L = t['duties']
    d['职责'] = sec('岗位职责', duties(L) + H(a, 1300))
    return d['职责']

def _page_自评(sec):
    t = T
    d = {}
    a, b, K = t['selfrev']
    d['自评'] = sec('自我评价', selfrev(b, K) + HB(a, 820, 84))
    return d['自评']

def _page_成长(sec):
    t = T
    d = {}
    a, hs, g, b = t['grow']
    d['成长'] = sec('成长与不足', grow(hs, g, b) + H(a, 1300))
    return d['成长']
PAGES = {'正文': _page_正文, '要点': _page_要点, '两栏': _page_两栏, '清单': _page_清单, '问答': _page_问答, '个人': _page_个人, '职责': _page_职责, '自评': _page_自评, '成长': _page_成长}
MEDIA = {k: f'{k}.jpg' for k in ('zipper', 'runst', 'redline', 'tester', 'darn', 'skeins3', 'skeins4', 'skeins5', 'skeins6')}
MEDIA['c1badge'] = 'c1-badge.jpg'
