# -*- coding: utf-8 -*-
"""The Warm pages 1–10, 16–22 and 100 as flexible layouts. Same look as the originals; content in, positions worked out here."""
import json as _j, warm_core as _w
from warm_core import *
import warm_a as _l
from warm_a import put2
from warm_b import tint, grad, hf
from warm_c import same
from warm_core import seam
from warm_g import num, side
PICS = {k[2:]: v[:2] for k, v in _j.load(open(f'{HERE}/warm_pics.json', encoding='utf-8')).items() if k.startswith('v-')}
PIC = ('one', list(PICS))
BOX = _j.load(open(f'{HERE}/warm_artbox.json', encoding='utf-8'))
def layout(name, use, fields, paper='cream', example=None, small=1):
    def deco(fn): _w.layout(name, use, fields, paper, example)(fn); LAYOUTS[name]['small'] = small; return fn
    return deco
def twos(c, rows, h=None, big=None, gap=None):
    """Name + note pairs with a little more air between the two than on the denser pages. When height is short the names give way first, then the air."""
    G = c.z(12, 4) if gap is None else gap; B = big or _l.nm(c); one = [(*r[:5], 1) for r in rows]; first = None
    for k, g, nt in ((1, G, None), (.9, G, None), (.8, G, None), (.8, G*.3, None), (.8, G*.3, 1), (0, G*.3, 1)):      # notes on one line when they all fit, so no single word is left on a second line
        for rr in (one, rows):
            try: out = _l.twos(c, rr, None if h is None else h-g, (max(B[1], round(B[0]*k)), B[1]), nt and (c.z(33, 28), c.z(28, 24))); break
            except Stop as e: first = first or e; out = None
        if out: break
    if not out: raise first
    for i, r in enumerate(out):
        if r[4]: r = list(r); r[2] += g; r[6] += g; out[i] = r
    return out
def label(t, font, s, w, l):
    """Short Chinese labels on two lines: break between words, two characters may stand on the last line."""
    t = str(t).strip(); n = len(t)
    if len(l) != 2 or n > 8 or not HAN.search(t) or any(p in t for p in '\n，、；,; '): return l
    k = min((k for k in range(2, n-1) if width(t[:k], font, s) <= w and width(t[k:], font, s) <= w), key=lambda k: seam(t[k-1], t[k], True)+abs(n-2*k)*.04, default=0); return [t[:k], t[k:]] if k else l
def samef(c, rows, font, w, big, small, lines, h, lh):
    """Like samet, for the font it is really set in: size and breaks are chosen together, so a word is not cut in the middle when a slightly smaller size avoids it. Two big lines beat one small one."""
    def get(lo): s = int(min(c.fit(f, t, font, w, big, lo, lines, h, lh, 0, True)[0] for f, t in rows)); return s, [label(t, font, s, w, c.fit(f, t, font, w, s, s, lines, None, lh, 0, True)[1]) for f, t in rows]
    def bad(q, t):
        t = str(t)
        if len(q) < 2 or '\n' in t: return 0
        han = bool(HAN.search(t)); x = q[0].rstrip()[-1]; return int(len(q) == 2 and any(p in t[:-1] for p in '，、；,;') and x not in '，、；,;' or len(q) == 2 and seam(q[0], q[1], han) >= .6 or han and min(len(u.strip()) for u in q) == 1)
    cut = lambda r: sum(bad(q, t) for q, (_, t) in zip(r[1], rows)); sizes = [max(small, round(big*.85)), max(small, round(big*.75)), small]; best = None
    for z in sizes:      # break at the comma, and never inside a word or between a number and its unit, even if the letters get a little smaller
        try: r = get(z)
        except Stop:
            if z == small and not best: raise
            continue
        if best is None or cut(r) < cut(best): best = r
        if not cut(best): break
    return best
def rz(c, g): return f'<g transform="translate(-14 -8) scale(1.015)">{c.rough(g)}</g>'      # full-width ground: a touch larger, so no gaps show along the edges
def lift(z, m, g): return f'<div class="wp-lift" style="z-index:{z}"{m}>{g}</div>'
def samet(c, rows, *a): return samef(c, rows, c.B, *a)
def one_or(c, f, t, font, w, big, small, k):
    try: return c.fit(f, t, font, w, big, small, 1)
    except Stop: return c.fit(f, t, font, w, big, small, k)
def mid(r): return (len(r[1])*r[0]*1.25)/2 if len(r[1]) == 1 else r[0]*.62      # where a number beside the name should stand
def hero(c, f, q, x, y, w, h, name, foot=False):
    """A theme picture sized by what is painted, not by its empty margins."""
    a, x0, y0, x1, y1 = BOX.get(q['art']) or canvas(q['art']); W_ = min(w/(x1-x0), h/(y1-y0)*a); H_ = W_/a; return c.pic(f, q, (x+w/2-(x0+x1)/2*W_, (y+h-y1*H_) if foot else (y+h/2-(y0+y1)/2*H_), W_, H_), name)
LITTLE = dict(pic=PIC, art='art?', image='file?')      # a small picture: built in, from the theme library, or the user's own
DASH = ' stroke-dasharray="3 10"'
DARK, WARMSUB, DIM = '#!3a2116', '#!5a3724', '#!6b4c2c'
FILL = [('#!d7825e', '#!b35a35', '#!c8512e'), ('#!97b86b', '#!6c8d42', '#!4a8a30'), ('#!eabb5b', '#!c08a25', '#!b07100'), ('#!eba29c', '#!c96a68', '#!c4434f'), ('#!cdb18f', '#!a2845f', '#!84603a'), ('#!8fb6cc', '#!5c8aa6', '#!2f6592')]      # fill, edge, figures
def soft(c, r): c.defs[f'{c.pre}-soft{r}'] = f'<filter id="{c.pre}-soft{r}" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="{r}"/></filter>'; return f'url(#{c.pre}-soft{r})'
def edge(c, r=3, f=.03): c.defs[f'{c.pre}-edge{r}'] = f'<filter id="{c.pre}-edge{r}" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="{f}" numOctaves="2" seed="{c.n+r}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{r}"/></filter>'; return f'url(#{c.pre}-edge{r})'
def loc(c, x, y, w, h, g, m='', z=2, more=''): d = ''.join(c.defs.values()); c.defs = {}; return f'<svg class="wp-i" style="left:{x:.1f}px;top:{y:.1f}px;width:{w:.1f}px;height:{h:.1f}px;z-index:{z};{more}" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" aria-hidden="true"{m}><defs>{d}</defs>{g}</svg>'
def washbar(c, k, x, y, w, h, col, m='', flat=False, z=2):
    """One painted bar: flat colour, two pale strokes of water, a darker rim."""
    if w < 1 or h < 1: return ''
    i = f'{c.pre}-wb{k}'; c.defs[i] = f'<clipPath id="{i}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"/></clipPath>'; f, e = col[:2]
    if flat: s = f'<path d="M{x-10:.0f} {y+h*.3:.0f}C{x+w*.3:.0f} {y+h*.12:.0f} {x+w*.6:.0f} {y+h*.42:.0f} {x+w+10:.0f} {y+h*.2:.0f}" stroke="#!fff4dc" stroke-width="{h*.3:.0f}" opacity=".26" fill="none" filter="{soft(c, 5)}"/><path d="M{x-10:.0f} {y+h*.86:.0f}C{x+w*.35:.0f} {y+h*.72:.0f} {x+w*.7:.0f} {y+h*.98:.0f} {x+w+10:.0f} {y+h*.84:.0f}" stroke="{e}" stroke-width="{h*.22:.0f}" opacity=".22" fill="none" filter="{soft(c, 5)}"/>'
    else: s = f'<path d="M{x+w*.62:.0f} {y-20:.0f}C{x+w*.86:.0f} {y+h*.3:.0f} {x+w*.5:.0f} {y+h*.6:.0f} {x+w*.76:.0f} {y+h+20:.0f}" stroke="#!fff4dc" stroke-width="{w*.24:.0f}" opacity=".3" fill="none" filter="{soft(c, 5)}"/><path d="M{x+w*.1:.0f} {y-20:.0f}C{x+w*.26:.0f} {y+h*.4:.0f} {x+w*.06:.0f} {y+h*.7:.0f} {x+w*.18:.0f} {y+h+20:.0f}" stroke="{e}" stroke-width="{w*.2:.0f}" opacity=".16" fill="none" filter="{soft(c, 5)}"/>'
    return loc(c, x-1, y-1, w+2, h+2, f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}"/><g clip-path="url(#{i})">{s}</g><rect x="{x+.7:.1f}" y="{y+.7:.1f}" width="{w-1.4:.1f}" height="{h-1.4:.1f}" fill="none" stroke="{e}" stroke-width="1.3" opacity=".5"/>', m, z)
def ticks(hi, full=.97):
    """A round top value and three to five steps for an axis from zero."""
    hi = hi or 1; best = None; p = 10**math.floor(math.log10(hi)-1)
    for st in (p, 2*p, 2.5*p, 5*p, 10*p, 20*p, 25*p, 50*p):
        for n in (3, 4, 5):
            if hi <= st*n*full and (best is None or st*n < best[0]*.999 or (abs(st*n-best[0]) < 1e-9*best[0] and str(st/p)[0] != '2' and n >= 4)): best = (st*n, st, n)
    top, st, n = best; return top, [st*i for i in range(n+1)]
def nice(v): return f'{v:,.0f}' if abs(v-round(v)) < 1e-9 else f'{v:g}'
def little(c, f, q, x, y, w, h, i, pool, m='', z=3):
    """The small picture of one entry, standing on the bottom of its box."""
    if q.get('image') or q.get('art'):
        if q.get('image'): return f'<div class="wp-full" style="z-index:{z}"{m}>'+c.pic(f, q, (x+w*.06, y+h*.04, w*.88, h*.92), q.get('name') or '')+'</div>'
        return f'<div class="wp-full" style="z-index:{z}"{m}>'+hero(c, f, q, x, y, w, h, q.get('name') or '', True)+'</div>'
    n = q.get('pic') or pool[i % len(pool)]; a, b = PICS[n]; k = min(w/a, h/b, 1.22); return im(c, 'v-'+n, x+(w-a*k)/2, y+h-b*k, a*k, b*k, m=m, z=z)
HINT = [('phone', '电话 来电 热线 phone calls'), ('calendar', '日历 日程 排期 档期 截止 calendar schedule deadline'), ('clock', '准时 迟到 考勤 闹钟 on-time late'), ('gift', '礼物 礼品 赠品 送礼 gift present'), ('envelope', '邮件 寄信 发票 email invoice'), ('postcard', '明信片 样品 postcard sample'), ('noodles', '午饭 午餐 吃面 食堂 noodles lunch'), ('cup', '咖啡 coffee'), ('sprout', '新品 种子 发芽 育苗 seedling'), ('pot', '种花 养护 盆栽 watering'), ('bag', '采购 购物 买菜 搬家 搬仓 shopping'), ('pad', '清单 单子 记录 登记 checklist'), ('hourglass', '等待 排队 waiting queue'), ('path', '选址 路线 地图 route'), ('cheers', '庆祝 聚餐 庆功 celebrate'), ('night', '睡前 熬夜 关灯 夜里 bedtime')]
def hint(q, used):
    t = f"{q.get('name') or ''} {q.get('text') or ''}".lower(); return next((k for k, w in HINT if k not in used and any((p in t) if HAN.search(p) else re.search(rf'\b{p}\b', t) for p in w.split())), None)
def auto(items, pool):
    """Pictures nobody chose: one that fits the words if there is one, else in order; none appears twice."""
    used = {q.get('pic') for q in items}; items = [dict(q) for q in items]
    for q in items:
        if not (q.get('pic') or q.get('art') or q.get('image')):
            k = hint(q, used)
            if k: q['pic'] = k; used.add(k)
    rest = [p for p in pool+[k for k in PICS if k not in pool] if p not in used]; j = 0; out = []
    for q in items:
        if q.get('pic') or q.get('art') or q.get('image'): out.append(q); continue
        out.append({**q, 'pic': rest[j]}); j += 1
    return out
def handnote(c, d, x, y, w, size=38, col='#!8d6b46', align='left', rot=-3, m=('fade', 1100)):
    if not d.get('hand'): return ''
    f = hf(c, d['hand']); s, l = c.fit('hand', d['hand'], f, w, size if f == 'hand' else size*.86, 26, 1); return tx('p', x, y, w, s, l, f, col, 1.3, align, M(*m), more=f'transform:rotate({rot}deg);transform-origin:{"left" if align == "left" else "center"} center')
def rule(x, y, w, col='#!c9a987', op=.55): return f'<svg class="wp-i" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:12px;z-index:2" viewBox="0 0 {w:.0f} 12" aria-hidden="true"><path d="M3 6Q{w*.3:.0f} 2 {w*.6:.0f} 7T{w-4:.0f} 5" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" opacity="{op}"/></svg>'
def lines(c, f, t, font, w, big, small, k, h=None, lh=1.6): return c.fit(f, t, font, w, big, small, k, h, lh)
def commas(v):
    """Figures get their thousands comma whether or not the writer typed it."""
    return [re.sub(r'^([-−+]?[£$€¥￥]?)(\d{4,})(?=$|\.|%)', lambda m: m[1]+f'{int(m[2]):,}', str(x).strip()) for x in v]
def total100(c, f, vs):
    t = sum(vs)
    if abs(t-100) > .6: c.stop(f'{f} must add up to 100; these add up to {t:g}. For shares that overlap use the layout glasses, for other figures use bars')

# ---------------------------------------------------------------- 1
@layout('cover', 'The cover: a large title, one or two lines below it, one picture', dict(title='text', sub='text?', top='text?', tag='text?', caption='text?', art='art?', image='file?'), 'cream')
def cover(c, d):
    o = im(c, 'n-coverwash', 0, 0, 1920, 1080, z=0) if d.get('paper', 'cream') == 'cream' else ''
    s, l = c.fit('title', d['title'], c.T, 860, c.z(138, 142), c.z(84, 92), 3, 440, c.z(1.27, 1.1), -.03, True); lh = c.z(1.27, 1.1); H = len(l)*s*lh
    q, l2 = c.fit('sub', d['sub'], c.B, 760, c.z(36, 33), c.z(33, 29), 3) if d.get('sub') else (0, []); H2 = 48+len(l2)*q*1.65 if l2 else 0; tg = 118 if d.get('tag') else 0; y = max(190, 610-(H+H2+tg)/2)
    if d.get('top'): f = hf(c, d['top']); a, b = c.fit('top', d['top'], f, 780, 40 if f == 'hand' else 34, 28, 1); o += tx('p', 137, 75, 800, a, b, f, '#!613f26', 1.1, m=M('fade', 80))
    o += tx('h1' if 0 else 'h2', 124, y, 900, s, l, c.T, DARK, lh, m=M('rise', 160), ls=-.03, more='z-index:4')
    w1 = width(l[0], c.T, s, -.03); o += line2(124+w1*.32, y+s*lh-14, max(180, w1*.62), '#!cf6d45', .8) if len(l) == 2 and len(l[0]) <= 4 else line2(130, y+H+c.z(2, 12), min(420, w1*.7), '#!cf6d45', .8)
    if l2: o += tx('p', 144, y+H+48, 800, q, l2, c.B, WARMSUB, 1.65, m=M('rise', 320), more='z-index:4')
    if tg:
        f = hf(c, d['tag']); a, b = c.fit('tag', d['tag'], f, 620, 43 if f == 'hand' else 36, 28, 1); w = width(b[0], f, a)+58; yy = y+H+H2+42
        o += loc(c, 130, yy-10, w+40, 110, f'<g transform="rotate(-2 {144+w/2:.0f} {yy+38:.0f})" fill="none" stroke="#!c4774f"><path d="M146 {yy+4:.0f}L{144+w:.0f} {yy:.0f}L{146+w:.0f} {yy+74:.0f}L143 {yy+78:.0f}Z" stroke-width="2.2" opacity=".62" fill="#!fff9ee"/><path d="M151 {yy+9:.0f}L{139+w:.0f} {yy+5:.0f}L{141+w:.0f} {yy+69:.0f}L149 {yy+73:.0f}Z" stroke-width="1.1" opacity=".42"/></g>', M('fade', 480), 2)+tx('p', 144, yy+38-a*.62, w, a, b, f, '#!923e17', 1.2, 'center', M('fade', 520), more='transform:rotate(-2deg);z-index:4')
    q = d if d.get('art') or d.get('image') else {**d, 'art': 'warm-tea'}
    if q.get('image'): o += f'<div class="wp-full" style="z-index:3"{M("land", 260)}><div style="position:absolute;left:1036px;top:206px;width:748px;height:668px;background:#fcf6e8;border:1.5px solid #d9c9a8;border-radius:6px;box-shadow:0 12px 20px #7d694a30;transform:rotate(1.6deg)">'+c.pic('image', q, (24, 24, 698, 618), d['title'].replace('\n', ''))+'</div></div>'
    else: o += f'<div class="wp-full" style="z-index:3"{M("rise", 260)}>'+hero(c, 'art', q, 1086, 262, 704, 616, d['title'].replace('\n', ''))+'</div>'
    if d.get('caption'): f = 'type' if not HAN.search(d['caption']) else c.B; a, b = c.fit('caption', d['caption'], f, 640, 26 if f == 'type' else 31, 20 if f == 'type' else 27, 1); o += tx('p', 1108, 930, 700, a, b, f, '#!77512c', 1.3, 'center', M('fade', 700), more='transform:rotate(-1.5deg);z-index:4')
    return o

# ---------------------------------------------------------------- 9, 100
@layout('picture-line', 'One quiet sentence beside one large picture on dark paper: a pause, a quotation, the last page', dict(title='text', kicker='text?', sub='text?', picture=('one', ['left', 'right']), art='art?', image='file?'), 'green')
def picture_line(c, d):
    left = d.get('picture') == 'left'; x = 1010 if left else 135; W = 790; y0 = 0; f = None
    bx = (45, 212, 885, 626) if left else (928, 222, 950, 640); cx = bx[0]+bx[2]/2; g = f'<path d="M{cx-430:.0f} 250C{cx-260:.0f} 130 {cx-40:.0f} 190 {cx+110:.0f} 170 {cx+330:.0f} 150 {cx+470:.0f} 330 {cx+420:.0f} 520 {cx+500:.0f} 700 {cx+330:.0f} 900 {cx+120:.0f} 880 {cx-60:.0f} 960 {cx-330:.0f} 900 {cx-400:.0f} 730 {cx-520:.0f} 590 {cx-500:.0f} 380 {cx-430:.0f} 250Z" fill="#!f5c98c" opacity=".07" filter="{edge(c, 14, .016)}"/>' if left else ''; o = c.svg(g, 1) if g else ''
    s, l = c.fit('title', d['title'], c.T, W, c.z(128, 128), c.z(76, 84), 4, 420, c.z(1.28, 1.08), -.025, True); lh = c.z(1.28, 1.08); H = len(l)*s*lh; q, l2 = c.fit('sub', d['sub'], c.B, W, c.z(38, 34), c.z(34, 29), 5) if d.get('sub') else (0, []); H2 = 86+len(l2)*q*1.65 if l2 else 40; K = 112 if d.get('kicker') else 0; y = max(96, 545-(H+H2+K)/2)
    if K: f = hf(c, d['kicker']); a, b = c.fit('kicker', d['kicker'], f, W, 48 if f == 'hand' else 38, 30, 1); o += tx('p', x, y, W, a, b, f, '#!ffd49a' if d.get('paper') == 'brown' else '#!dfcb9e', 1.3, m=M('fade', 120), more='transform:rotate(-2.5deg);transform-origin:left center')
    y += K; o += tx('h2', x, y, W+40, s, l, c.T, '#!fff6e4', lh, m=M('rise', 260), ls=-.025)+line2(x, y+H+18, min(480, W), '#!e0b468', .85)
    if l2: o += tx('p', x, y+H+86, W, q, l2, c.B, '#!f3e4c6', 1.65, m=M('rise', 420))
    qd = d if d.get('art') or d.get('image') else {**d, 'art': 'warm-bouquet' if left else 'warm-lamplight'}; t = d['title'].replace('\n', '')
    if qd.get('image'): return o+f'<div class="wp-full" style="z-index:3"{M("land", 200)}><div style="position:absolute;left:{bx[0]+60:.0f}px;top:190px;width:{bx[2]-110:.0f}px;height:700px;background:#fcf6e8;border-radius:6px;box-shadow:0 14px 24px #1f1c1250;transform:rotate({-1.4 if left else 1.4}deg)">'+c.pic('image', qd, (22, 22, bx[2]-154, 656), t)+'</div></div>'
    return o+f'<div class="wp-full" style="z-index:3"{M("rise", 200)}>'+hero(c, 'art', qd, *((190, 176, 660, 740) if left else (962, 200, 850, 720)), t)+'</div>'

# ---------------------------------------------------------------- 2
@layout('letter-points', 'A short letter at the left, two to four numbered points at the right', dict(title='text', sub='text?', salutation='text?', letter='text', art='art?', image='file?', points=('list', 2, 4, dict(name='text', text='text?'))), 'pink')
def letter_points(c, d):
    o, b = head(c, d); it = d['points']; n = len(it); o += im(c, 'n-sheet', 148, 348, 669, 610, m=M('land', 200), z=2); pic = d.get('art') or d.get('image') or None; y = 400
    if d.get('salutation'): s, l = c.fit('salutation', d['salutation'], c.B, 540, c.z(35, 31), c.z(32, 27), 1); o += tx('p', 205, y, 560, s, l, c.B, '#!b9482a', 1.4, m=M('fade', 420), more='transform:rotate(-1deg);transform-origin:left center;z-index:4'); y += 72
    bot = 690 if pic else 900; s, l = c.fit('letter', d['letter'], c.T, 555, c.z(50, 52), c.z(34, 36), 4 if pic else 7, bot-y+20, c.z(1.75, 1.45)); lh = c.z(1.75, 1.45)
    if not pic and len(l)*s*lh < (bot-y)*.62: s, l = c.fit('letter', d['letter'], c.T, 555, c.z(60, 66), s, 6, (bot-y)*.86, lh); y += (bot-y-len(l)*s*lh)*.4
    o += tx('p', 205, y, 570, s, l, c.T, '#!472a1b', lh, m=M('fade', 520), more='transform:rotate(-1deg);transform-origin:left top;z-index:4')
    if pic: o += f'<div class="wp-full" style="z-index:4"{M("rise", 640)}>'+(hero(c, 'art', d, 440, 716, 330, 196, d['title'].replace('\n', ''), True) if d.get('art') else c.pic('image', d, (470, 700, 300, 200), d['title']))+'</div>'
    P = min(225, 660/n); rs = twos(c, [(f'points[{i+1}].name', q['name'], f'points[{i+1}].text', q.get('text'), 690, 2) for i, q in enumerate(it)], P-26, (c.z(50, 56), c.z(38, 42))); y0 = 345+max(0, (640-P*n)/2)
    for i, (q, r) in enumerate(zip(it, rs)): y = y0+i*P; o += tx('p', 962, y+mid(r)-42, 100, 64, f'{i+1:02d}', 'hand', '#!cc4f2c', 1.25, m=M('fade', 300+i*140))+put2(c, 1070, y, 720, r, m=M('rise', 340+i*140))+(rule(970, y+P-26, 745) if i < n-1 else '')
    return o

# ---------------------------------------------------------------- 3
@layout('columns', 'One series of 3 to 12 figures over time or by group as painted columns; one or two key figures at the right', dict(title='text', sub='text?', axis='text?', unit='text?', hand='text?', items=('list', 3, 12, dict(name='text', value='text')), facts=('list?', 1, 2, dict(value='text', unit='text?', text='text?'))), 'cream')
def columns(c, d):
    o, b = head(c, d); it = d['items']; n = len(it); V = [num(c, f'items[{i+1}].value', q['value'], 0) for i, q in enumerate(it)]; F = d.get('facts') or []; X0, X1 = 205, 1290 if F else 1783; Y0, YT = 850, 384; top, tk = ticks(max(V), .92); Y = lambda v: Y0-(Y0-YT)*v/top; g = ''
    if d.get('axis'): s, l = c.fit('axis', d['axis'], c.B, 700, c.z(31, 27), 25, 1); o += tx('p', X0, 304, 720, s, l, c.B, DIM, 1.3, m=M('fade', 160))
    for t in tk: g += f'<path d="M{X0} {Y(t):.0f}H{X1}" stroke="{"#!a2703f" if t == 0 else "#!c3a26f"}" stroke-width="{2 if t == 0 else 1.2}" opacity="{.7 if t == 0 else .42}"{DASH if t else ""}/>'; o += nat(tx('p', X0-130, Y(t)-19, 104, 28, nice(t), 'type', '#!81623f', 1.36, 'right', M('fade', 120)))
    o += nat(c.svg(g, 1)); cw = (X1-X0-30)/n; bw = min(118, cw*.6); lo, hi = (247, 207, 147), (190, 82, 58); mid = (240, 160, 104); mix = lambda a, b, t: '#!%02x%02x%02x' % tuple(round(p+(q-p)*t) for p, q in zip(a, b)); SV = commas([q['value'] for q in it]); vs, _ = same(c, [(f'items[{i+1}].value', t) for i, t in enumerate(SV)], 'hand', cw-(8 if n > 7 else 0), 50 if n < 9 else 42, 22); ns, nl = samet(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)], cw-8, c.z(35, 31), c.z(25, 22), 2, None, 1.3)
    for i, (q, v) in enumerate(zip(it, V)):
        t = v/(max(V) or 1); col = mix(lo, mid, t*2) if t < .5 else mix(mid, hi, t*2-1); x = X0+22+cw*i+(cw-bw)/2; y = Y(v)
        o += nat(washbar(c, i, x, y, bw, Y0-y, (col, '#!884a1e'), M('up', 240+i*90)), f'0-{i}')+nat(tx('p', x+bw/2-cw/2-10, y-vs*1.18, cw+20, vs, SV[i], 'hand', '#!4a2a12', 1.1, 'center', M('fade', 900+i*90))+tx('p', x+bw/2-cw/2, Y0+18, cw, ns, nl[i], c.B, WARMSUB, 1.3, 'center', M('fade', 200+i*50)))
    o += chart(kind='col', plot=[X0+22, YT, cw*n, Y0-YT], cats=[whole(c, q['name']) for q in it], series=[dict(name=d.get('axis') or c.z('数值', 'Value'), values=V, label=dict(size=vs, color='#!4a2a12', fmt=figures(SV)))], gap=(cw-bw)/bw*100, cat=dict(size=ns, color=WARMSUB), val=dict(size=28, color='#!81623f'), grid=['#!a2703f', '#!c3a26f'])
    if F:
        o += loc(c, 1346, 360, 20, 600, '<path d="M1356 364Q1361 600 1354 760T1357 954" fill="none" stroke="#!c9a987" stroke-width="1.8" opacity=".55"/>', M('fade', 300)); cols = ('#!cb4623', '#!4f8a35'); y = 372 if len(F) > 1 else 470
        for i, q in enumerate(F):
            sz = 173 if i == 0 else 108; un = q.get('unit') or ''; us = c.z(46, 48) if i == 0 else c.z(40, 40); uw = width(un, hf(c, un), us)+22 if un else 0; num_f = hf(c, q['value']); s, l = c.fit(f'facts[{i+1}].value', q['value'], num_f, 395-uw, sz, 48, 1); ww = width(l[0], num_f, s)
            if i == 0: o += loc(c, 1370, y-14, 470, 210, f'<path d="M1384 {y+70}C1420 {y+6} 1520 {y+30} 1590 {y+6} 1690 {y-10} 1800 {y+20} 1816 {y+84} 1840 {y+140} 1760 {y+176} 1680 {y+160} 1590 {y+190} 1470 {y+176} 1410 {y+160} 1370 {y+134} 1372 {y+96} 1384 {y+70}Z" fill="#!ffc48a" opacity=".5" filter="{edge(c, 12, .02)}"/>', M('fade', 500), 1)
            o += tx('p', 1424, y+(sz-s)*.55, 410, s, l, num_f, cols[i], 1.05, m=M('land', 700+i*260), more='z-index:4')+(tx('p', 1424+ww+22, y+(sz-s)*.55+s*.82-us*.98, uw+20, us, un, hf(c, un), cols[i], 1.2, m=M('fade', 800+i*260), more='z-index:4') if un else ''); y += sz*1.06+6
            if q.get('text'): s, l = c.fit(f'facts[{i+1}].text', q['text'], c.B, 370, c.z(35, 31), c.z(31, 27), 3); o += tx('p', 1430, y, 380, s, l, c.B, WARMSUB, 1.45, m=M('fade', 860+i*260), more='z-index:4'); y += len(l)*s*1.45
            if i == 0 and len(F) > 1: o += line2(1430, y+6, 310, '#!cf8a5f', .7)
            y += 62
        o += handnote(c, d, 1430, min(960, y-22), 380, 32)
    return o

# ---------------------------------------------------------------- 4
@layout('bars', 'Three to seven figures ranked as horizontal bars, with the message in large type at the left', dict(title='text', kicker='text?', sub='text?', hand='text?', caption='text?', context='text?', unit='text?', items=('list', 3, 7, dict(name='text', value='text'))), 'cream', small='br')
def bars(c, d):
    it = d['items']; n = len(it); V = [num(c, f'items[{i+1}].value', q['value'], 0) for i, q in enumerate(it)]; un = d.get('unit') or ''; top, tk = ticks(max(V)); o = ''; y = 104
    if d.get('kicker'): f = hf(c, d['kicker']); s, l = c.fit('kicker', d['kicker'], f, 560, 40 if f == 'hand' else 35, 28, 1); o += tx('p', 137, y, 600, s, l, f, '#!8d582f', 1.3, m=M('fade', 80), more='transform:rotate(-2deg);transform-origin:left center')
    s, l = c.fit('title', d['title'], c.T, 600, c.z(88, 92), c.z(58, 64), 4, 460, c.z(1.32, 1.12), -.025, True); lh = c.z(1.32, 1.12); H = len(l)*s*lh; y = 206; o += tx('h2', 137, y, 640, s, l, c.T, DARK, lh, m=M('rise', 120), ls=-.025)+line2(139, y+H+4, 480, '#!cf6d45', .7); y += H+72
    if d.get('sub'): s, l = c.fit('sub', d['sub'], c.B, 580, c.z(35, 32), c.z(32, 28), 5, 330, 1.62); o += tx('p', 137, y, 600, s, l, c.B, '#!634223', 1.62, m=M('rise', 220)); y += len(l)*s*1.62
    o += handnote(c, d, 137, max(y+30, 874), 560, 40, '#!8d5427'); X0 = 816; W = 780; Yb = 896; y0 = 118
    cw = 0
    if d.get('context'): s, l = c.fit('context', d['context'], c.B, 480, c.z(30, 27), c.z(26, 24), 1); cw = width(l[0], c.B, s)+30; o += tx('p', 1283, 122, 500, s, l, c.B, '#!7c5c3c', 1.4, 'right', M('fade', 160))
    if d.get('caption'): s, l = c.fit('caption', d['caption'], c.B, 966-cw, c.z(40, 36), c.z(32, 28), 1); o += tx('p', X0, 114, 966, s, l, c.B, '#!513316', 1.35, m=M('fade', 140))
    if d.get('caption') or d.get('context'): y0 = 205
    P = (Yb-20-y0)/n; hb = min(62, P*.46); ns, nl = same(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)], c.B, 860, min(c.z(37, 34), P*.36), c.z(28, 25), 1); g = ''
    vs = min(56, hb*.95); SV = commas([q['value'] for q in it]); wv = max(width(t, 'hand', vs)+width(un, hf(c, un) if un else 'hand', vs*.62) for t in SV)+40; W = min(780, 1783-X0-wv)
    for t in tk: x = X0+W*t/top; g += f'<path d="M{x:.0f} {Yb}v9" stroke="#!a2703f" stroke-width="1.8" opacity=".6"/>'; o += nat(tx('p', x-70, Yb+14, 140, 27, nice(t), 'type', '#!81623f', 1.3, 'center', M('fade', 120)))
    o += nat(c.svg(g+f'<path d="M{X0} {Yb}H{X0+W:.0f}" stroke="#!a2703f" stroke-width="1.8" opacity=".6"/>', 1)); order = [0, 2, 1, 3, 4, 5, 0]
    for i, (q, v) in enumerate(zip(it, V)):
        y = y0+P*i+(P-hb-ns*1.3)*.4; w = W*v/top; col = FILL[order[i]]; o += tx('p', X0, y, 900, ns, nl[i], c.B, '#!513316', 1.3, m=M('fade', 200+i*110)); yb = y+ns*1.3+4; o += nat(washbar(c, i, X0, yb, w, hb, col, M('wipe', 260+i*110), True), f'0-{i}'); mid_ = yb+hb/2-P*i
        val = SV[i]; xx = X0+w+22; o += nat(tx('p', xx, yb+hb/2-vs*.62, 260, vs, val, 'hand', DARK, 1.2, m=M('fade', 700+i*110), more='font-weight:500'))
        if un: f = hf(c, un); o += nat(tx('p', xx+width(val, 'hand', vs)+(-1 if f == 'hand' else 8), yb+hb/2-vs*.62+vs*.36*(1 if f == 'hand' else .8), 160, vs*.62, un, f, DARK, 1.2, m=M('fade', 720+i*110)))
    return o+chart(kind='bar', plot=[X0, mid_-P/2, W, P*n], foot=Yb, cats=[whole(c, q['name']) for q in it], series=[dict(name=d.get('caption') or c.z('数值', 'Value'), values=V, label=dict(size=vs*.9, color=DARK, weight=500, fmt=figures(SV, un)))], max=top, step=tk[1], gap=(P-hb)/hb*100, val=dict(size=27, color='#!81623f'), grid=['#!a2703f', ''])

# ---------------------------------------------------------------- 5
STEPS = ['note', 'tea', 'envelope', 'daisies', 'gift']
def centred(c, d, y=112):
    s, l = c.fit('title', d['title'], c.T, 1660, c.z(88, 98), c.z(60, 70), 1 if '\n' not in d['title'] and width(d['title'], c.T, c.z(60, 70), -.025) < 1660 else 2, None, c.z(1.25, 1.1), -.025, True); lh = c.z(1.25, 1.1); o = tx('h2', 110, y, 1700, s, l, c.T, DARK, lh, 'center', M('rise', 80), -.025); b = y+len(l)*s*lh
    if d.get('sub'): q, l2 = c.fit('sub', d['sub'], c.B, 1600, c.z(35, 32), c.z(32, 28), 1); o += tx('p', 110, b+24, 1700, q, l2, c.B, '#!5d4826', 1.5, 'center', M('rise', 170)); b += 24+q*1.5
    return o, b
@layout('steps', 'Three to five steps in a row, each with a small picture and a number', dict(title='text', sub='text?', items=('list', 3, 5, dict(name='text', text='text?', **LITTLE))), 'sage')
def steps(c, d):
    o, b = centred(c, d); it = auto(d['items'], STEPS); n = len(it); P = {3: 540, 4: 450, 5: 356}[n]; cx = [960+(i-(n-1)/2)*P for i in range(n)]; pw = min(330, P-104); ph = pw*.86; y0 = max(b+30, 645-ph) if n < 5 else 380; g = ''
    rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].text', q.get('text'), P-(54 if n < 5 else 30), 3) for i, q in enumerate(it)], 250, (c.z(48, 54), c.z(36, 40)))
    for i in range(n-1): a, z = cx[i]+pw/2+6, cx[i+1]-pw/2-12; ym = y0+ph*.55; g += f'<path d="M{a:.0f} {ym:.0f}q{(z-a)/2:.0f} {-13 if i % 2 == 0 else 12} {z-a-6:.0f} 0" stroke-dasharray="2 10"/><path d="m{z-13:.0f} {ym-8:.0f} 13 8-13 8"/>'
    o += loc(c, 0, 0, 1920, 1080, f'<g fill="none" stroke="#!a8783a" stroke-width="2.8" stroke-linecap="round" opacity=".8">{g}</g>', M('wipe', 420), 1)
    for i, (q, r) in enumerate(zip(it, rs)): o += little(c, f'items[{i+1}]', q, cx[i]-pw/2, y0, pw, ph, i, STEPS, M('grow', 200+i*180))+tx('p', cx[i]-P/2, y0+ph+8, P, 57, f'{i+1:02d}', 'hand', '#!c8512e', 1.35, 'center', M('fade', 420+i*180))+put2(c, cx[i]-P/2+10, y0+ph+86, P-20, r, 'center', m=M('rise', 460+i*180))
    return o

# ---------------------------------------------------------------- 6
@layout('ripples', 'Three or four rings from the heart outwards: why, how, what', dict(title='text', sub='text?', rings=('list', 3, 4, dict(word='text?', name='text', text='text?'))), 'cream')
def ripples(c, d):
    it = d['rings']; n = len(it); o, b = head(c, d, 1010 if n == 3 else 1120); cy = 670; cx, r = (404, 251) if n == 3 else (346, 209); e = edge(c, 8, .021)
    clay = grad(c, 'clay', '<radialGradient id="ID" cx=".37" cy=".3" r=".78"><stop stop-color="#!fcd9b0"/><stop offset=".45" stop-color="#!f8bf95"/><stop offset=".82" stop-color="#!f2a17c"/><stop offset="1" stop-color="#!e4805c"/></radialGradient>'); sage = grad(c, 'sage', '<linearGradient id="ID" x1=".05" y1=".1" x2=".95" y2=".85"><stop stop-color="#!bbca9a"/><stop offset=".28" stop-color="#!a9be84"/><stop offset=".66" stop-color="#!bacd9b"/><stop offset="1" stop-color="#!a5bd7e"/></linearGradient>')
    band = lambda k, x0, x1, hh: grad(c, f'bd{k}', '<radialGradient id="ID" cx=".6" cy=".45" r=".75">'+(['<stop stop-color="#!f7eedb" stop-opacity=".25"/><stop offset=".72" stop-color="#!e9c078" stop-opacity=".26"/><stop offset="1" stop-color="#!dfa550" stop-opacity=".36"/>', '<stop stop-color="#!f9dfb0" stop-opacity=".7"/><stop offset=".72" stop-color="#!f1c777" stop-opacity=".72"/><stop offset="1" stop-color="#!e3ab4c" stop-opacity=".8"/>'][k])+'</radialGradient>')
    XS = [(741, 1262, 360)] if n == 3 else [(612, 960, 330), (1010, 1376, 390)]; last = 1315 if n == 3 else 1432; mids = [404, 980, 1605] if n == 3 else [346, 828, 1230, 1662]; ws = [390, 350, 400] if n == 3 else [330, 250, 264, 360]; tm = c.z(40, 12) if n == 3 else 6; o0 = ''
    for k, (a, z, hh) in enumerate(XS): fl = band(k, a, z, hh); o0 += loc(c, 0, 0, 1920, 1080, f'<path d="M{a-(0 if k == 0 else 30)} {cy-hh}C{a+(z-a)*.35:.0f} {cy-hh-52} {a+(z-a)*.7:.0f} {cy-hh+30} {z-120:.0f} {cy-hh*.66:.0f} {z+8} {cy-hh*.28:.0f} {z+18} {cy+hh*.3:.0f} {z-62} {cy+hh*.78:.0f} {z-(z-a)*.4:.0f} {cy+hh*.99:.0f} {a+(z-a)*.4:.0f} {cy+hh*.97:.0f} {a+51-(0 if k == 0 else 30)} {cy+hh*.76:.0f} {a+130:.0f} {cy+hh*.2:.0f} {a+80:.0f} {cy-hh*.44:.0f} {a-(0 if k == 0 else 30)} {cy-hh}Z" fill="{fl}" filter="{edge(c, 8, .021)}"/>', M('swell', 380+k*300), 1)
    o0 += loc(c, 0, 0, 1920, 1080, f'<path d="M{last-222} -40C{last-50} 200 {last+2} 430 {last} 670 {last+2} 840 {last-26} 1010 {last-70} 1130H1960V-40Z" fill="{sage}" opacity=".92" filter="{edge(c, 8, .021)}"/><path d="M{last+118} -40C{last+330} 240 {last+440} 500 {last+430} 760 {last+420} 900 {last+390} 1010 {last+340} 1130" fill="none" stroke="#!eef3da" stroke-width="42" opacity=".2" filter="{soft(c, 9)}"/><path d="M{last-198} -40C{last-26} 200 {last+22} 430 {last+20} 670 {last+22} 840 {last-6} 1010 {last-50} 1130" fill="none" stroke="#!7e9d52" stroke-width="2.4" opacity=".34"/>', M('swell', 380+(n-2)*300), 1)
    k = r/251; o0 += loc(c, 0, 0, 1920, 1080, f'<g transform="translate({cx-404*k:.1f} {cy-670*k:.1f}) scale({k:.3f})"><path d="M404 424C538 423 649 527 654 666 661 808 554 924 415 929 276 934 155 827 152 688 147 543 261 430 404 424Z" fill="{clay}" filter="{edge(c, 8, .021)}"/><path d="M176 610C230 470 420 430 560 520M205 840C300 930 480 930 590 830" fill="none" stroke="#!fff0d8" stroke-width="16" opacity=".28" filter="{soft(c, 7)}"/></g>', M('swell', 120), 1)
    edges = [cx+r]+[z for _, z, _ in XS]; nxt = [a for a, _, _ in XS]+[last]; g = ''
    for a, z in zip(edges, nxt):
        if z-a > 40: m1, m2 = a+(z-a)*.05+8, z-6; m1 = min(m1, m2-60); g += f'<path d="M{m1:.0f} {cy-6}Q{(m1+m2)/2:.0f} {cy-12} {m2:.0f} {cy-6}m-15 -9 15 9-14 9"/>'
        else: g += f'<path d="M{a-46:.0f} {cy-6}Q{a:.0f} {cy-12} {z+36:.0f} {cy-6}m-15 -9 15 9-14 9"/>'
    o = o0+loc(c, 0, 0, 1920, 1080, f'<g fill="none" stroke="#!b98a50" stroke-width="2.6" stroke-linecap="round" opacity=".8">{g}</g>', M('fade', 900), 2)+o
    nz = min(c.fit(f'rings[{i+1}].name', q['name'], c.T, ws[i]-(26 if n == 3 else 6), c.z(68, 72), c.z(38, 38), 1)[0] for i, q in enumerate(it)); nl = [[q['name']] for q in it]; T = [(f'rings[{i+1}].text', q['text'], ws[i]) for i, q in enumerate(it) if q.get('text')]; ts = min([c.fit(f, t, c.B, w-tm, c.z(36, 32), c.z(31, 27), 3)[0] for f, t, w in T] or [0]); wc, tc = ('#!7f450f', '#!83663a', '#!6d4a12', '#!3e5a25'), ('#!592600', '#!503314', '#!4a3208', '#!2d3e1e')
    W4 = [(f'rings[{i+1}].word', q['word']) for i, q in enumerate(it) if q.get('word')]; wf = hf(c, ''.join(t for _, t in W4)) if W4 else 'hand'; wz = same(c, W4, wf, min(ws)-60, 52 if wf == 'hand' else 40, 28)[0] if W4 else 0
    for i, q in enumerate(it):
        j = i if i < n-1 else 3; x, w = mids[i]-ws[i]/2, ws[i]; tl = wrap(q['text'], c.B, ts, w-tm) if q.get('text') else []; y = 512 if wz else 556
        if q.get('word'): o += tx('p', x, y, w, wz, q['word'], wf, wc[j], 1.4, 'center', M('fade', 300+i*300), more='transform:rotate(-2deg);z-index:4')
        o += tx('h3', x, y+82 if wz else y, w, nz, nl[i], c.T, DARK, 1.25, 'center', M('rise', 360+i*300), more='z-index:4')
        if tl: o += tx('p', x, (y+82 if wz else y)+nz*1.25+24, w, ts, tl, c.B, tc[j], 1.6, 'center', M('rise', 420+i*300), more='z-index:4')
    return o

# ---------------------------------------------------------------- 7
@layout('rephrase', 'Two to five pairs, the old wording and the better one, or the problem and what to do instead', dict(title='text', sub='text?', labels=('texts?', 2, 2), items=('list', 2, 5, {'from': 'text', 'to': 'text'})), 'pink')
def rephrase(c, d):
    o, b = head(c, d); it = d['items']; n = len(it); lb = d.get('labels') or c.z(['以前这样说', '现在这样说'], ['Instead of', 'Say']); y0 = 345
    ls, ll = same(c, [(f'labels[{i+1}]', t) for i, t in enumerate(lb)], c.B, 560, c.z(33, 30), c.z(29, 26)); o += tx('p', 237, y0-4, 560, ls, ll[0], c.B, '#!724a2f', 1.35, m=M('fade', 160))+tx('p', 1085, y0-4, 640, ls, ll[1], c.B, '#!8a3e0c', 1.35, m=M('fade', 160)); o += rule(235, y0+44, 505)+rule(1083, y0+44, 660); top = y0+72; P = min(190, (1010-top)/n); L2 = 2 if P > 120 else 1
    fs, fl = samet(c, [(f'items[{i+1}].from', q['from']) for i, q in enumerate(it)], 530, c.z(41, 36), c.z(32, 28), L2, P-20, 1.45); ts, tl = samet(c, [(f'items[{i+1}].to', q['to']) for i, q in enumerate(it)], 690, c.z(47, 42), c.z(35, 30), L2, P-14, 1.5); y1 = top+max(0, (1010-top-P*n)/2)
    for i in range(n):
        y = y1+P*i+P/2; h1, h2 = len(fl[i])*fs*1.45, len(tl[i])*ts*1.5; o += tx('p', 146, y-46, 80, 96, '“', 'hand', '#!d79172', 1, m=M('fade', 220+i*180))+tx('p', 237, y-h1/2, 580, fs, fl[i], c.B, '#!6f472c', 1.45, m=M('fade', 240+i*180))+tx('h3', 1085, y-h2/2, 710, ts, tl[i], c.B, DARK, 1.5, m=M('rise', 420+i*180))
        o += loc(c, 815, y-20, 190, 40, f'<path d="M821 {y:.0f}Q900 {y-6:.0f} 984 {y-1:.0f}m-17 -10 18 10-16 11" fill="none" stroke="#!c4774f" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>', M('wipe', 340+i*180), 2)
        if i % 2 == 0: o += line2(1086, y+h2/2-6, min(660, width(tl[i][-1], c.B, ts)+20), '#!d98a62', .7)
    return o

# ---------------------------------------------------------------- 8
@layout('hundred-squares', 'Two to five shares of a whole, drawn as one hundred squares', dict(title='text', sub='text?', axis='text?', hand='text?', items=('list', 2, 5, dict(name='text', value='text', text='text?'))), 'cream')
def hundred(c, d):
    o, b = head(c, d); it = d['items']; n = len(it); V = [num(c, f'items[{i+1}].value', q['value'], 0, 100) for i, q in enumerate(it)]; total100(c, '"items" values', V)
    if any(abs(v-round(v)) > 1e-9 for v in V): c.stop('one square is one percent, so every value must be a whole number; use the layout ring for decimals')
    V = [round(v) for v in V]; X, Y, S = 217, 366, 61.4; k = 0
    if d.get('axis'): s, l = c.fit('axis', d['axis'], c.B, 640, c.z(31, 27), c.z(27, 24), 1); o += tx('p', X, 308, 700, s, l, c.B, '#!74502d', 1.35, m=M('fade', 160))
    for i, v in enumerate(V):
        g = ''.join(f'<rect x="{X+(q % 10)*S+5:.1f}" y="{Y+(q//10)*S+5:.1f}" width="{S-11:.1f}" height="{S-11:.1f}" rx="2"/>' for q in range(k, k+v)); hi = ''.join(f'M{X+(q % 10)*S+10:.0f} {Y+(q//10)*S+13:.0f}q18 -4 {S-21:.0f} 1' for q in range(k, k+v)); k += v; f, e, _ = FILL[i]
        o += loc(c, X, Y, S*10, S*10, f'<g fill="{f}" stroke="{e}" stroke-width="1.5" stroke-opacity=".55">{g}</g><path d="{hi}" stroke="#!fff6e0" stroke-width="8" opacity=".17" fill="none"/>', M('down', 260+i*420), 2)
    P = min(209, (606 if d.get('hand') and n > 4 else 640)/n); rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].text', q.get('text'), 480, 2 if n < 4 else 1) for i, q in enumerate(it)], P-(24 if n < 5 else 16), (c.z(51, 56), c.z(38, 42))); y0 = 350+(0 if d.get('hand') and n > 4 else max(0, (640-P*n)/2)); vs = min(133, P*.72)
    for i, (q, r) in enumerate(zip(it, rs)):
        y = y0+P*i+P/2-6; val = str(V[i]); o += tx('p', 1073, y-vs*.6, 230, vs, val, 'hand', FILL[i][2], 1.1, m=M('land', 420+i*420))+tx('p', 1073+width(val, 'hand', vs)-5, y-vs*.6+vs*.98-vs*.5, 90, vs*.5, '%', 'hand', FILL[i][2], 1.1, m=M('fade', 460+i*420))+put2(c, 1300, y-r[6]/2, 500, r, m=M('rise', 460+i*420))+(rule(1073, y+P/2-4, 690) if i < n-1 else '')
    return o+handnote(c, d, 1078, 984, 660, 33, '#!856134')

# ---------------------------------------------------------------- 10
@layout('notebook', 'An open notebook: a question on the left page, two to four choices on the right', dict(title='text', sub='text?', kicker='text?', question='text', note='text?', options=('list', 2, 4, dict(name='text', text='text?'))), 'sage')
def notebook(c, d):
    o, b = head(c, d); it = d['options']; n = len(it); o += im(c, 'n-notebook', 161, 327, 1579, 649, m=M('land', 160), z=2)+im(c, 'n-pencil', 1752, 475, 89, 347, m=M('rise', 560), z=3); R = 'transform:rotate(.6deg);transform-origin:left top;z-index:4'
    if d.get('kicker'): f = hf(c, d['kicker']); s, l = c.fit('kicker', d['kicker'], f, 500, 36 if f == 'hand' else 33, 27, 1); o += tx('p', 322, 398, 520, s, l, f, '#!64743a', 1.3, m=M('fade', 380), more='transform:rotate(-2deg);transform-origin:left center;z-index:4')
    s, l = c.fit('question', d['question'], c.T, 530, c.z(84, 88), c.z(52, 58), 4, 340, c.z(1.26, 1.1), -.02, True); lh = c.z(1.26, 1.1); y = 474 if len(l) > 2 else 510; o += tx('h3', 322, y, 560, s, l, c.T, '#!4a3011', lh, m=M('rise', 420), ls=-.02, more='z-index:4')
    if d.get('note'): q, m2 = one_or(c, 'note', d['note'], c.B, 530, c.z(33, 29), c.z(29, 26), 2); o += tx('p', 326, max(y+len(l)*s*lh+20, 860-len(m2)*q*1.5), 550, q, m2, c.B, '#!7c5931', 1.5, m=M('fade', 560), more='z-index:4')
    P = {2: 200, 3: 164, 4: 122}[n]; rs = twos(c, [(f'options[{i+1}].name', q['name'], f'options[{i+1}].text', q.get('text'), 505, 2 if n < 3 else 1) for i, q in enumerate(it)], P-8, (c.z(48, 52), c.z(36, 40))); y0 = 638-P*n/2; cl = ('#!cf6040', '#!7f9d50', '#!d39b2f', '#!5c8aa6')
    for i, (q, r) in enumerate(zip(it, rs)):
        y = y0+P*i+(P-r[6])/2; yc = y+mid(r); o += loc(c, 1050, yc-28, 58, 56, f'<path d="M1079 {yc-22:.0f}C1096 {yc-23:.0f} 1102 {yc-6:.0f} 1100 {yc+4:.0f} 1097 {yc+20:.0f} 1082 {yc+23:.0f} 1072 {yc+20:.0f} 1056 {yc+15:.0f} 1054 {yc-6:.0f} 1062 {yc-15:.0f}Q1068 {yc-22:.0f} 1082 {yc-21:.0f}" fill="#!fffdf4" stroke="{cl[i]}" stroke-width="3" stroke-linecap="round"/>', M('land', 480+i*170), 4)+put2(c, 1132, y, 540, r, ink='#!4c2f10', sub='#!70512e', m=M('rise', 520+i*170)).replace('style="', 'style="z-index:4;')
        if i < n-1 and n < 4: o += rule(1060, y0+P*(i+1)-(2 if n == 3 else 5), 570, '#!c9b592', .5).replace('z-index:2', 'z-index:3')
    return o

# ---------------------------------------------------------------- 16
CELLS = ['postcard', 'phone', 'cup', 'path', 'heartletter', 'gift', 'cheers', 'bag', 'calendar']
@layout('matrix', 'Choices sorted by two questions: two or three columns by two or three rows, one small picture in each cell', dict(title='text', sub='text?', columns=('texts', 2, 3), rows=('list', 2, 3, dict(name='text', cells=('list', 2, 3, dict(name='text', text='text?', **LITTLE))))), 'sage')
def matrix(c, d):
    o, b = head(c, d); C, R = d['columns'], d['rows']; nc, nr = len(C), len(R)
    for i, r in enumerate(R):
        if len(r['cells']) != nc: c.stop(f'rows[{i+1}].cells has {len(r["cells"])} entries for {nc} columns; give one cell per column')
    X0, X1, Y0, Y1 = 425, 1775, 407, 955; cw, rh = (X1-X0)/nc, (Y1-Y0)/nr; g = ''; flat = iter(auto([q for r in R for q in r['cells']], CELLS))
    for i in range(nr+1): y = Y0+rh*i; g += f'<path d="M{X0} {y+2:.0f}C{X0+cw:.0f} {y-3:.0f} {X1-cw*.6:.0f} {y+6:.0f} {X1} {y-1:.0f}" stroke-width="{1.8 if i < nr else 1.3}" opacity="{.62 if i < nr else .4}"/>'
    for j in range(1, nc): x = X0+cw*j; g += f'<path d="M{x:.0f} 333C{x-5:.0f} 521 {x+5:.0f} 738 {x:.0f} 959" stroke-width="1.6" opacity=".55"/>'
    blot = lambda i, j, col, op: f'<path d="M{X0+cw*j+50:.0f} {Y0+rh*i+52:.0f}C{X0+cw*j+cw*.3:.0f} {Y0+rh*i+4:.0f} {X0+cw*j+cw*.66:.0f} {Y0+rh*i+22:.0f} {X0+cw*(j+1)-70:.0f} {Y0+rh*i+66:.0f}L{X0+cw*(j+1)-62:.0f} {Y0+rh*(i+1)-66:.0f}C{X0+cw*j+cw*.66:.0f} {Y0+rh*(i+1)-20:.0f} {X0+cw*j+cw*.3:.0f} {Y0+rh*(i+1)-30:.0f} {X0+cw*j+36:.0f} {Y0+rh*(i+1)-48:.0f}Z" fill="{col}" opacity="{op}" filter="{edge(c, 17, .017)}"/>'
    o = c.svg(blot(0, 0, '#!f3bf98', .2)+blot(nr-1, nc-1, '#!a4c877', .2)+f'<g fill="none" stroke="#!b9975a" stroke-linecap="round">{g}</g>', 1)+o
    cs, cl = same(c, [(f'columns[{i+1}]', t) for i, t in enumerate(C)], c.B, cw-40, c.z(39, 35), c.z(32, 28)); rs_, rl = samet(c, [(f'rows[{i+1}].name', r['name']) for i, r in enumerate(R)], 255, c.z(39, 35), c.z(32, 28), 2, None, 1.35)
    for j in range(nc): o += tx('p', X0+cw*j, 336, cw, cs, cl[j], c.B, '#!72532e', 1.35, 'center', M('fade', 180+j*80))
    pw = min(205, cw*.31, rh*.8); tw = cw-pw-62; rows = [(f'rows[{i+1}].cells[{j+1}].name', q['name'], f'rows[{i+1}].cells[{j+1}].text', q.get('text'), tw, 2) for i, r in enumerate(R) for j, q in enumerate(r['cells'])]; T = twos(c, rows, rh-30, (c.z(48, 52), c.z(34, 36))); k = 0
    for i in range(nr):
        y = Y0+rh*i+rh/2; h = len(rl[i])*rs_*1.35; o += tx('p', 137, y-h/2, 270, rs_, rl[i], c.B, '#!624524', 1.35, m=M('fade', 200+i*100))+line2(137, y+h/2+2, 172, FILL[i][0], .8)
        for j in range(nc): x = X0+cw*j; q, r = next(flat), T[k]; o += little(c, rows[k][0][:-5], q, x+20, y-pw*.45, pw, pw*.9, k, CELLS, M('grow', 260+k*130))+put2(c, x+pw+44, y-r[6]/2, tw+10, r, ink='#!4b3016', sub='#!6b4c2c', m=M('rise', 300+k*130)); k += 1
    return o

# ---------------------------------------------------------------- 17
@layout('ring', 'Two to six shares of a whole as a painted ring with its legend', dict(title='text', sub='text?', axis='text?', center='text?', hand='text?', items=('list', 2, 6, dict(name='text', value='text', text='text?'))), 'cream')
def ring(c, d):
    o, b = head(c, d); it = d['items']; n = len(it); V = [num(c, f'items[{i+1}].value', q['value'], 0, 100) for i, q in enumerate(it)]; total100(c, '"items" values', V); cx, cy, R, r = 497, 672, 284, 182; a = -90; sw = f'<path d="M{cx-190} {cy-170}A255 255 0 0 1 {cx+190} {cy-170}" stroke="#!fff4dc" stroke-width="46" opacity=".3"/><path d="M{cx-205} {cy+130}A243 243 0 0 0 {cx+205} {cy+130}" stroke="#!6a4a14" stroke-width="40" opacity=".08"/>'; pt = lambda rr, t: f'{cx+rr*math.cos(math.radians(t)):.1f} {cy+rr*math.sin(math.radians(t)):.1f}'
    if d.get('axis'): s, l = c.fit('axis', d['axis'], c.B, 640, c.z(31, 27), c.z(27, 24), 1); o += tx('p', 177, 312, 700, s, l, c.B, '#!735333', 1.35, m=M('fade', 160))
    for i, v in enumerate(V):
        if v <= 0: continue
        t = a+v*3.6; big = 1 if v > 50 else 0; p = f'M{pt(R, a)}A{R} {R} 0 {big} 1 {pt(R, t-.001)}L{pt(r, t-.001)}A{r} {r} 0 {big} 0 {pt(r, a)}Z'; k = f'{c.pre}-rg{i}'; c.defs[k] = f'<clipPath id="{k}"><path d="{p}"/></clipPath>'
        o += loc(c, cx-300, cy-300, 600, 600, f'<path d="{p}" fill="{FILL[i][0]}" stroke="#!fcf7ec" stroke-width="3"/><g clip-path="url(#{k})" fill="none"><g filter="{soft(c, 9)}">{sw}</g><circle cx="{cx}" cy="{cy}" r="{R-1.5}" stroke="{FILL[i][1]}" stroke-width="2.4" opacity=".5"/><circle cx="{cx}" cy="{cy}" r="{r+1.5}" stroke="{FILL[i][1]}" stroke-width="2" opacity=".35"/></g>', M('light', 240+i*220), 2).replace('<svg ', '<svg data-n="" ', 1); a = t
    o += chart(kind='ring', plot=[cx-R, cy-R, R*2, R*2], hole=r/R*100, cats=[whole(c, q['name']) for q in it], series=[dict(name=d.get('axis') or c.z('占比', 'Share'), values=V, colors=[f[:2] for f in FILL[:n]])], edge='#!fcf7ec')
    if d.get('center'):
        ps = d['center'].split('\n'); f = hf(c, ps[0]) if len(ps) > 1 else c.T; s, l = c.fit('center', ps[0], f, 300, 132 if f == 'hand' else c.z(64, 72), c.z(38, 42), 1 if len(ps) > 1 else 2); s2, l2 = c.fit('center', ps[1], c.B, 290, c.z(38, 34), c.z(30, 27), 1) if len(ps) > 1 else (0, []); h = len(l)*s*1.12+(s2*1.5 if s2 else 0); o += tx('p', cx-175-slant(l[0], f, s), cy-h/2, 350, s, l, f, '#!693e1a', 1.12, 'center', M('land', 700))+(tx('p', cx-175, cy-h/2+len(l)*s*1.12, 350, s2, l2, c.B, '#!7c5730', 1.5, 'center', M('fade', 800)) if s2 else '')
    P = min(160, (612 if d.get('hand') and n > 4 else 650)/n); rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].text', q.get('text'), 540, 1) for i, q in enumerate(it)], P-(10 if n < 6 else 4), (c.z(48, 52), c.z(36, 40))); y0 = (640 if d.get('hand') and n > 4 else 655)-P*n/2; vs = min(108, P*.72)
    for i, (q, r2) in enumerate(zip(it, rs)):
        y = y0+P*i+P/2; val = str(q['value']).strip().rstrip('%％'); o += tx('p', 1003, y-vs*.58, 230, vs, val, 'hand', FILL[i][2], 1.1, m=M('fade', 340+i*220))+tx('p', 1003+width(val, 'hand', vs)-4, y-vs*.58+vs*.52, 80, vs*.5, '%', 'hand', FILL[i][2], 1.1, m=M('fade', 360+i*220))+put2(c, 1222, y-r2[6]/2, 560, r2, m=M('rise', 380+i*220))+(rule(1003, y+P/2-6, 720) if i < n-1 else '')
    return o+handnote(c, d, 1006, 988, 660, 33, '#!886a46')

# ---------------------------------------------------------------- 18
CYC = ['leafnote', 'gift', 'twocups', 'heartletter']
@layout('cycle', 'Three or four steps that lead back to the first one', dict(title='text', sub='text?', center='text?', hand='text?', items=('list', 3, 4, dict(name='text', text='text?', **LITTLE))), 'sage')
def cycle(c, d):
    o, b = head(c, d); it = auto(d['items'], CYC); n = len(it); g = ''; ar = lambda p, tip, col: f'<path d="{p}" stroke="{col}" stroke-width="3" opacity=".85"/><path d="{tip}" stroke="{col}" stroke-width="3" opacity=".9"/>'; k1, k2, k3, k4 = '#!ce8748', '#!7f9f55', '#!c48a5b', '#!c8962f'
    if n == 3: N = [(495, 342, 200), (1425, 342, 200)]; g = ar('M704 455C856 338 1077 343 1216 455', 'm1195 448 23 8-5-23', k1)+ar('M1572 706C1612 825 1486 884 1400 868', 'm1417 885-19-18 24-6', k2)+ar('M570 862C440 885 315 817 349 708', 'm332 724 18-18 7 24', k3)
    else: N = [(480, 322, 165), (1440, 322, 165), (1440, 672, 165), (480, 672, 165)]; g = ar('M690 420C850 340 1080 342 1226 418', 'm1204 412 23 7-6-23', k1)+ar('M1668 500C1748 590 1748 690 1676 770', 'm1679 747-4 24 23-9', k2)+ar('M1228 880C1080 962 850 962 694 882', 'm716 886-23-5 8 22', k3)+ar('M252 776C176 690 176 590 246 506', 'm243 529 4-24-23 9', k4)
    o += loc(c, 0, 0, 1920, 1080, f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{g}</g>', M('fade', 500), 1)
    rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].text', q.get('text'), 420 if n == 4 else 440, 1) for i, q in enumerate(it)], None, (c.z(58, 62), c.z(42, 46)) if n == 3 else (c.z(50, 54), c.z(38, 42)))
    for i, (q, r) in enumerate(zip(it, rs)):
        if n == 3 and i == 2: tw = max([width(t, c.T, r[0]) for t in r[1]]+[width(t, c.B, r[3]) for t in r[4]]); x = 960-(tw+270)/2; o += little(c, f'items[{i+1}]', q, x, 800, 240, 175, i, CYC, M('grow', 620))+put2(c, x+270, 888-r[6]/2, tw+30, r, ink='#!4d3415', sub='#!6b5236', m=M('rise', 680)); continue
        x, y, h = N[i]; o += little(c, f'items[{i+1}]', q, x-150, y, 300, h, i, CYC, M('grow', 220+i*200))+put2(c, x-240, y+h+12, 480, r, 'center', ink='#!4d3415', sub='#!6b5236', m=M('rise', 280+i*200))
    if d.get('center'): s, l = c.fit('center', d['center'], c.T, 500 if n == 3 else 560, c.z(62, 66), c.z(42, 46), 2, None, c.z(1.3, 1.12), title=True); y = (627 if n == 3 else 646)-len(l)*s*c.z(1.3, 1.12)/2; o += tx('h3', 680, y, 560, s, l, c.T, '#!527223', c.z(1.3, 1.12), 'center', M('swell', 760)); y += len(l)*s*c.z(1.3, 1.12); o += line2(790, y+2, 340, '#!a5bd7f', .9)+handnote(c, d, 700, y+26, 520, 38, '#!7a5f3c', 'center')
    return o

# ---------------------------------------------------------------- 19
@layout('bookmarks', 'Two to four rules worth keeping: a fan of bookmarks with a short word on each, and what it means at the right', dict(title='text', sub='text?', hand='text?', items=('list', 2, 4, dict(tag='text', name='text', text='text?'))), 'pink')
def bookmarks(c, d):
    o, b = head(c, d); it = d['items']; n = len(it); A = {2: (-13, 11), 3: (-21, 0, 21), 4: (-27, -9, 9, 27)}[n]; px, py = 252, 640; H = 139 if n < 4 else 120; col = [('#!b9d094', '#!90ad65', '#!446734'), ('#!ffd088', '#!e5ae57', '#!6c450c'), ('#!f5b3a2', '#!d98a78', '#!7a3426'), ('#!a9cbdc', '#!6f9bb3', '#!214e6c')]; ts, tl = same(c, [(f'items[{i+1}].tag', q['tag']) for i, q in enumerate(it)], c.T, 264, c.z(58, 60), c.z(38, 42)); free = min(330, (H/2+ts*.62)/math.sin(math.radians(A[1]-A[0])))
    for i, a in enumerate(A):
        f, e, k = col[i]; x0, y0 = px-68, py-H/2; w = 648; p = f'M{x0+18:.0f} {y0}L{x0+w-18:.0f} {y0-1}Q{x0+w:.0f} {y0} {x0+w:.0f} {y0+20}L{x0+w-1:.0f} {y0+H-20}Q{x0+w-2:.0f} {y0+H} {x0+w-20:.0f} {y0+H}L{x0+18:.0f} {y0+H}Q{x0:.0f} {y0+H} {x0:.0f} {y0+H-20}L{x0} {y0+20}Q{x0} {y0} {x0+18} {y0}Z'; kk = f'{c.pre}-tg{i}'; c.defs[kk] = f'<clipPath id="{kk}"><path d="{p}"/></clipPath>'
        g = f'<path d="{p}" transform="translate(5 7)" fill="#!a5603a" opacity=".16"/><path d="{p}" fill="{f}" stroke="{e}" stroke-width="1.8" filter="{edge(c, 2, .03)}"/><g clip-path="url(#{kk})"><path d="M{x0-10} {y0+24}C{x0+200} {y0+34} {x0+400} {y0+8} {x0+w+10} {y0+22}" stroke="#!fff6e2" stroke-width="30" opacity=".34" fill="none" filter="{soft(c, 6)}"/><path d="M{x0-10} {y0+H-14}C{x0+200} {y0+H-30} {x0+430} {y0+H-6} {x0+w+10} {y0+H-20}" stroke="{e}" stroke-width="26" opacity=".3" fill="none" filter="{soft(c, 6)}"/></g><path d="M{x0+112} {y0+12}V{y0+H-12}" stroke="{e}" stroke-width="1.4" opacity=".5"/>'
        if i == n-1: g += f'<g fill="none" stroke="#!b98146" stroke-width="3.4" stroke-linecap="round"><path d="M{px} {py}C{px-46} {py-46} {px-52} {py+6} {px} {py}C{px+40} {py-52} {px+56} {py-8} {px} {py}M{px} {py}C{px-10} {py+22} {px-26} {py+34} {px-34} {py+44}M{px} {py}C{px+14} {py+20} {px+16} {py+36} {px+30} {py+46}"/></g><circle cx="{px}" cy="{py}" r="8" fill="#!f0d9b0" stroke="#!b98146" stroke-width="2.4"/>'
        else: g += f'<circle cx="{px}" cy="{py}" r="16" fill="#!f3dcb4" stroke="{e}" stroke-width="2"/>'
        R = f'transform:rotate({a}deg);transform-origin:{px}px {py}px'; o += f'<div class="wp-full" style="z-index:{2+i};{R}"><div class="wp-full"{M("fade", 160+i*200)}>'+loc(c, x0-14, y0-14, w+34, H+34, g)+tx('h3', px+free, py-ts*.66, 562-free, ts, tl[i], c.T, k, 1.3, 'center')+'</div></div>'
    P = min(188, 640/n); rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].text', q.get('text'), 600, 2 if n < 4 else 1) for i, q in enumerate(it)], P-30, (c.z(51, 56), c.z(40, 44))); y0 = 640-P*n/2
    for i, r in enumerate(rs): y = y0+P*i; o += tx('p', 1040, y+mid(r)-42, 110, 68, f'{i+1:02d}', 'hand', '#!c8512e', 1.2, m=M('fade', 420+i*170))+put2(c, 1172, y, 620, r, ink='#!4f321a', sub='#!6b4b2f', m=M('rise', 460+i*170))+(rule(1040, y+P-24, 720) if i < n-1 else '')
    return o+handnote(c, d, 407, 960, 562, 39, '#!8a623a')

# ---------------------------------------------------------------- 20
@layout('stacked-bars', 'Two to seven rows, each made of two to four parts: shares of 100, or real amounts with the total at the end', dict(title='text', sub='text?', axis='text?', series=('texts', 2, 4), rows=('list', 2, 7, dict(name='text', values=('texts', 2, 4)))), 'cream')
def stacked(c, d):
    """When every row adds up to 100 the bars are all the same length and show percent. Otherwise they are drawn to scale and the total of each row stands at its end."""
    o, b = head(c, d); S, R = d['series'], d['rows']; n, k = len(R), len(S); VV = []
    for i, r in enumerate(R):
        if len(r['values']) != k: c.stop(f'rows[{i+1}] has {len(r["values"])} values for {k} series; give one value per series')
        VV.append([num(c, f'rows[{i+1}].values[{j+1}]', v, 0) for j, v in enumerate(r['values'])])
    T = [sum(v) for v in VV]; pc = any('%' in str(v) or '％' in str(v) for r in R for v in r['values']) or all(90 <= t <= 110 for t in T)
    if pc:
        for i, v in enumerate(VV): total100(c, f'rows[{i+1}].values', v)
    top, tk = (100, [0, 25, 50, 75, 100]) if pc else ticks(max(T), .9); X, W = 427, 1320; cl = [FILL[1], FILL[0], FILL[2], FILL[5]]; ss, _ = same(c, [(f'series[{i+1}]', t) for i, t in enumerate(S)], c.B, 330, c.z(33, 30), c.z(28, 25)); x = 1747; o2 = ''
    for i in range(k-1, -1, -1): w = width(S[i], c.B, ss); x -= w; o2 = tx('p', x, 328, w+30, ss, S[i], c.B, '#!65492c', 1.4, m=M('fade', 200))+o2; x -= 49; o2 = washbar(c, f'k{i}', x, 339, 34, 23, cl[i], M('fade', 200), True)+o2; x -= 52
    o += o2
    if d.get('axis'): s, l = c.fit('axis', d['axis'], c.B, max(200, x-120), c.z(30, 27), c.z(26, 24), 1); o += tx('p', 137, 329, max(200, x-100), s, l, c.B, '#!735333', 1.4, m=M('fade', 160))
    P = min(123, 494/n); h = P*.67; Y0 = 420+max(0, (494-P*n)/2); big = min(c.z(41, 36), h*.66); ns, nl = samet(c, [(f'rows[{i+1}].name', r['name']) for i, r in enumerate(R)], 268, big, min(big, c.z(28, 26)), 2 if h > 72 else 1, None, 1.2); g = ''.join(f'<path d="M{X+W*t/top:.0f} {Y0-8:.0f}V{Y0+P*n-6:.0f}" stroke="#!c3a26f" stroke-width="1.2" stroke-dasharray="3 9" opacity=".5"/>' for t in tk); yb = Y0+P*n-4
    o = nat(c.svg(g+f'<path d="M{X} {yb:.0f}H{X+W}" stroke="#!a2703f" stroke-width="1.6" opacity=".55"/>', 1))+o+nat(''.join(tx('p', X+W*t/top-80, yb+12, 160, 28, nice(t), 'type', '#!81623f', 1.3, 'center', M('fade', 140)) for t in tk)); SZ = {}; FS = min(54, h*.66); lab = lambda v: str(v).strip().rstrip('%％'); need_ = lambda t, fs: width(t, 'hand', fs)+(width('%', 'hand', fs*.56)+14 if pc else 12)
    fs = min([FS]+[max(24, FS*(W*v/top)/need_(lab(q), FS)) for r, vv in zip(R, VV) for q, v in zip(r['values'], vv) if v]) if not pc else FS      # amounts are read against each other, so they share one size
    for i, (r, V) in enumerate(zip(R, VV)):
        y = Y0+P*i; x = X; o += tx('p', 137, y+h/2-len(nl[i])*ns*.6, 280, ns, nl[i], c.B, '#!563a1e', 1.2, m=M('fade', 200+i*110)); bar = ''
        for j, v in enumerate(V):
            w = W*v/top; t = lab(r['values'][j]); bar += nat(washbar(c, f'{i}-{j}', x, y, w, h, cl[j], '', True), f'{j}-{i}'); f = fs if not pc else max(22, FS*min(1, w/need_(t, FS))) if v else FS; SZ[j, i] = round(f, 1) if v and (pc or width(t, 'hand', f) < w-2) else 0; pw = width('%', 'hand', f*.56)+3 if pc else 0; tw = width(t, 'hand', f)+pw; xx = x+w/2-tw/2-3
            if v and (pc or tw < w-2): bar += nat(tx('p', xx, y+h/2-f*.6, 160, f, t, 'hand', DARK, 1.2, more='font-weight:500')+(tx('p', xx+width(t, 'hand', f)-1, y+h/2-f*.6+f*.42, 70, f*.56, '%', 'hand', DARK, 1.2) if pc else ''))
            x += w
        if not pc: f = min(46, h*.72); o += nat(tx('p', x+16, y+h/2-f*.6, 200, f, nice(T[i]), 'hand', '#!7a5a2c', 1.2, m=M('fade', 700+i*160)))
        o += f'<div class="wp-full" style="z-index:3"{M("wipe", 260+i*160)}>{bar}</div>'
    return o+chart(kind='bar', stack=1, plot=[X, Y0+h/2-P/2, W, P*n], foot=yb, cats=[whole(c, r['name']) for r in R], series=[dict(name=S[j], values=[v[j] for v in VV], label=dict(sizes=[SZ[j, i] for i in range(n)], color=DARK, weight=500, fmt=figures([lab(r['values'][j]) for r in R], '%' if pc else ''))) for j in range(k)], total=None if pc else dict(name=c.z('合计', 'Total'), size=min(46, h*.72), color='#!7a5a2c', fmt=figures([nice(t) for t in T])), max=top, step=tk[1], gap=(P-h)/h*100, val=dict(size=28, color='#!81623f'), grid=['#!a2703f', '#!c3a26f'])

# ---------------------------------------------------------------- 21
BRA = ['clock', 'pad', 'sprout', 'pot', 'calendar', 'cup']
@layout('branches', 'Two to six causes or parts that grow into one result, drawn as a branch', dict(title='text', sub='text?', result='text', hand='text?', items=('list', 2, 6, dict(name='text', text='text?', **LITTLE))), 'brown')
def branches(c, d):
    o, b = head(c, d, ink='#!fff7e9', sub='#!f0d6b8'); it = auto(d['items'], BRA); n = len(it); k = (n+1)//2; X0, XE = 180, 1484; ys = 652; P = {1: 900, 2: 645, 3: 428}[k]; e = edge(c, 2, .03); g = f'<path d="M140 520C220 380 420 400 620 372 860 340 1180 350 1330 470 1450 560 1400 760 1280 860 1080 960 800 900 560 936 330 950 170 900 120 760 90 660 100 590 140 520Z" fill="#!e0935c" opacity=".15" filter="{edge(c, 14, .016)}"/><path d="M{X0-6} {ys}C500 {ys+10} 900 {ys-10} {XE} {ys-5}" stroke="#!f3c36d" stroke-width="4" fill="none" stroke-linecap="round"/><path d="m{XE-20} {ys-16} 21 11-20 12" fill="none" stroke="#!f3c36d" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'; leaf = lambda x, y, a, s, col: f'<g transform="translate({x:.0f} {y:.0f}) rotate({a}) scale({s})"><path d="M0 0C-20 -22 -17 -48 0 -62 18 -46 20 -20 0 0Z" fill="{col}"/><path d="M0 -4V-46" stroke="#!e6f0c0" stroke-width="1.6" opacity=".6"/></g>'
    for i in range(n):
        x = X0+20+P*(i//2); up = i % 2 == 0; yy = 505 if up else 784; ex = min(x+P*.76+30, 1400); g += f'<path d="M{x+86:.0f} {yy}C{x+P*.3:.0f} {yy+(50 if up else -48):.0f} {x+P*.52:.0f} {ys+(-42 if up else 42):.0f} {ex:.0f} {ys}" stroke="{"#!eed284" if i % 4 in (1, 2) else "#!bcd07d"}" stroke-width="3.4" fill="none" stroke-linecap="round" opacity=".85"/>'
        lx = lambda t: x+86+(ex-x-86)*t; ly = lambda t: yy+(ys-yy)*(t*1.12-.12*t*t); g += leaf(lx(.42), ly(.42)+4, -14 if up else -166, .95, '#!a3c277')+leaf(lx(.6), ly(.6)+2, 24 if up else 156, .85, '#!c4d987')
    o = loc(c, 0, 0, 1920, 1080, g, M('wipe', 260), 1)+o; tw = P-164 if k < 3 else P-138; pw = 118 if k < 3 else 100
    rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].text', q.get('text'), min(tw, 470), 1 if k < 3 else 2) for i, q in enumerate(it)], 136, (c.z(50, 54), c.z(34, 38)))
    for i, (q, r) in enumerate(zip(it, rs)): x = X0+20+P*(i//2); up = i % 2 == 0; y = (497 if up else 916)-120; o += little(c, f'items[{i+1}]', q, x, y, pw, 120, i, BRA, M('grow', 420+i*170))+put2(c, x+pw+22, y+60-r[6]/2, min(tw, 470)+20, r, ink='#!fff5e4', sub='#!ecd2b3', m=M('rise', 480+i*170))
    s, l = c.fit('result', d['result'], c.T, 320, c.z(68, 74), c.z(42, 48), 3, 250, c.z(1.28, 1.1), title=True); lh = c.z(1.28, 1.1); h = len(l)*s*lh; y = ys-h/2-(18 if d.get('hand') else 0); o += tx('h3', 1506, y, 332, s, l, c.T, '#!fff5e1', lh, 'center', M('swell', 1100))+line2(1532, y+h+8, 280, '#!f3c36d', .8)
    return o+handnote(c, d, 1506, y+h+38, 332, 38, '#!f0cd9f', 'center')

# ---------------------------------------------------------------- 22
DAY = ['morning', 'noodles', 'sunset', 'night', 'cheers']
def clocked(items):
    """When the big word is a time of day, the picture follows the hour."""
    out, used = [], {q.get('pic') for q in items}
    for q in items:
        m = re.match(r'\s*(\d{1,2})[:：点]?\d*\s*([ap]m)?', str(q['mark']).lower()); h = int(m.group(1))+(12 if m.group(2) == 'pm' and int(m.group(1)) < 12 else 0) if m else None
        if h is not None and not (q.get('pic') or q.get('art') or q.get('image')):
            w = [k for k in (('morning', 'cup', 'daisies') if h < 11 else ('noodles', 'cup', 'pad') if h < 14 else ('twocups', 'pad', 'sunset') if h < 17 else ('sunset', 'night', 'cheers') if h < 19 else ('night', 'clock', 'cheers')) if k not in used]
            if w: q = {**q, 'pic': w[0]}; used.add(w[0])
        out.append(q)
    return out
@layout('dayparts', 'Three to five tall coloured panels side by side, each with one big character or short word: parts of a day, seasons, stages', dict(title='text', sub='text?', items=('list', 3, 5, dict(mark='text', name='text', text='text?', **LITTLE))), 'cream')
def dayparts(c, d):
    o, b = head(c, d); it = auto(clocked(d['items']), DAY if len(d['items']) != 3 else ['morning', 'noodles', 'night']); n = len(it); W = 1646/n; Y0, Y1 = 344, 962; col = [('#!d2e1ae', '#!4a7d2c'), ('#!f9dfa8', '#!a85c06'), ('#!f4c6b7', '#!b83a26'), ('#!c9d9e8', '#!2a5f8c'), ('#!ead7c0', '#!84542a')]; col = col if n != 3 else [col[0], col[1], col[3]]
    ms, ml = same(c, [(f'items[{i+1}].mark', q['mark']) for i, q in enumerate(it)], lambda t: hf(c, t), W-50, c.z(156, 122), 56); rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].text', q.get('text'), W-44, 2) for i, q in enumerate(it)], 160, (c.z(46, 52), c.z(34, 38)))
    for i, (q, r) in enumerate(zip(it, rs)):
        x = 137+W*i; a, z = x+4, x+W-4; f, k = col[i]; g = f'<path d="M{a:.0f} {Y0+6}Q{(a+z)/2:.0f} {Y0-3} {z:.0f} {Y0+4}L{z-1:.0f} {Y1-3}Q{(a+z)/2:.0f} {Y1+5} {a+1:.0f} {Y1}Z" fill="{f}" filter="{edge(c, 9, .035)}"/><path d="M{a+30:.0f} {Y0+60}C{a+W*.3:.0f} {Y0+20} {a+W*.6:.0f} {Y0+90} {z-24:.0f} {Y0+40}" stroke="#!fffaf0" stroke-width="54" opacity=".3" fill="none" filter="{soft(c, 14)}"/>'
        o += loc(c, x-8, Y0-14, W+16, Y1-Y0+30, g, M('down', 180+i*170), 1); ft = hf(c, q['mark']); o += tx('p', x+8, Y0+106-ms*.6, W-16, ms, q['mark'], ft, k, 1.2, 'center', M('fade', 420+i*170)); ph = min(200, W*.52); o += little(c, f'items[{i+1}]', q, x+30, 772-ph, W-60, ph, i, DAY, M('grow', 480+i*170))+put2(c, x+12, min(800, Y1-34-max(k_[6] for k_ in rs)), W-24, r, 'center', ink='#!4f341c', sub='#!63452a', m=M('rise', 540+i*170))
    return o
