# -*- coding: utf-8 -*-
"""Ten more flexible Warm layouts (pages 60–69). Same rules as layouts.py: content in, positions worked out here."""
from warm_core import *
from warm_a import nm, nt, two, twos, put2, shot, WALL
from warm_b import tint, grad, panel, hf, CREAM, MUTED, GOLD
full = lambda z, m, g: f'<div class="wp-full" style="z-index:{z}"{m}>{g}</div>'
def same(c, rows, font, w, big, small, lines=1, h=None, lh=1.4):
    """One size for texts that belong together. rows: [(field, text)]. Returns size and the lines of each."""
    s = min(c.fit(f, t, font(t) if callable(font) else font, w, big, small, lines, h, lh)[0] for f, t in rows); return s, [wrap(t, font(t) if callable(font) else font, s, w) for _, t in rows]

# ---------------------------------------------------------------- 60
@layout('balloons', 'Three to five key numbers, each on its own balloon; the last one flies highest', dict(title='text', sub='text?', items=('list', 3, 5, dict(value='text', name='text', note='text?'))), 'pink')
def balloons(c, d):
    it = d['items']; n = len(it); bw = {3: 366, 4: 322, 5: 286}[n]; bh = bw*1.5; xs = [137+bw/2+i*(1646-bw)/(n-1) for i in range(n)]; tw = min(1180, xs[-1]-bw/2-137-60)
    o, b = head(c, d, tw, lines=1); cw = min((xs[1]-xs[0])-26, 430); rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].note', q.get('note'), cw, 1) for i, q in enumerate(it)], None, (c.z(48, 58), c.z(38, 44))); lab = max(r[6] for r in rs)
    low = 1012-lab-bh; hiy = max(b+20, low-150) if n > 2 else low; tops = [low+(hiy-low)*i/(n-2) for i in range(n-1)]+[min(70, hiy-90)]
    for i in range(1, n):
        if str(it[i]['value']).strip() == str(it[i-1]['value']).strip(): tops[i] = tops[i-1]      # same value, same height
    s = min(c.fit(f'items[{i+1}].value', q['value'], hf(c, q['value']), bw*.80, bw*.36, bw*.17, 1)[0] for i, q in enumerate(it)); kinds = ['sage', 'honey', 'rose', 'moss', 'clay'] if n > 3 else ['sage', 'honey', 'rose']
    g = f'<path d="M0 1010C260 960 520 1010 820 1000S1420 900 1920 880V1100H0Z" fill="#cbd5b7" opacity=".62"/><path d="M0 1062C420 1016 760 1064 1120 1034S1660 960 1920 962V1100H0Z" fill="#b3c09b" opacity=".62"/>'
    o += c.svg(c.rough(g), 1)+im(c, 'n-q-house', 1660, 800, 128, z=2, m=M('fade', 200))+im(c, 'n-cloud', xs[-1]-bw/2-250, 330, 300, z=1, m=M('fade', 200), more='opacity:.95;')+im(c, 'n-cloud', xs[-1]-40, tops[-1]+bh+lab+34, 250, z=1, m=M('fade', 260), more='opacity:.8;')+im(c, 'n-cloud', 1700, 96, 260, z=1, m=M('fade', 260), more='opacity:.9;')
    for i, (q, x, y) in enumerate(zip(it, xs, tops)):
        f = hf(c, q['value']); o += im(c, f'n-balloon-{kinds[i]}', x-bw/2, y, bw, m=M('rise', 200+i*150), z=2, more='filter:drop-shadow(0 14px 16px #7d694a22);')+tx('h3', x-bw/2-slant(q['value'], f, s), y+bh*.368-s*.6, bw, s, q['value'], f, INK, 1.2, 'center', M('fade', 520+i*150), more='font-weight:500')+put2(c, x-cw/2, y+bh+10, cw, rs[i], 'center', m=M('fade', 600+i*150))
    return o

# ---------------------------------------------------------------- 61
@layout('root', 'What people see, and the work underneath that nobody sees: one big radish, half of it in the ground', dict(title='text', above='text?', below='text?', items=('texts', 2, 5)), 'cream')
def root(c, d):
    """`title` is what everybody sees and stands above the ground; `items` are what lies below it."""
    Y = 452; it = d['items']; n = len(it); so = grad(c, 'soil', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#855845"/><stop offset="1" stop-color="#6a4335"/></linearGradient>')
    e = f'M0 {Y+8}C180 {Y-14} 380 {Y+18} 640 {Y+2}S1120 {Y-12} 1420 {Y+6}S1800 {Y-8} 1920 {Y+4}'; g = f'<path d="{e}V1080H0Z" fill="{so}"/><path d="{e}" fill="none" stroke="#5a382b" stroke-width="7" opacity=".55"/><path d="M0 {Y+30}C260 {Y+12} 520 {Y+40} 900 {Y+24}S1600 {Y+20} 1920 {Y+28}" fill="none" stroke="#a87a62" stroke-width="3" opacity=".4"/>'
    g += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{a*.66:.0f}" fill="#a98570" opacity=".34" transform="rotate({r} {x} {y})"/>' for x, y, a, r in ((1015, 640, 17, 12), (1090, 930, 24, -10), (1812, 610, 20, 20), (1740, 940, 15, -14), (960, 1010, 12, 0), (1850, 830, 11, 8)))
    s, l = c.fit('title', d['title'], c.T, 900, c.z(104, 122), c.z(72, 86), 2, ls=-.025, title=True); lh = c.z(1.24, 1.06); H = s*lh*len(l); ab = 64 if d.get('above') else 0; y = max(70, (Y-34-H-ab)/2+24); o = c.svg(g, 0)
    if ab: q, m = c.fit('above', d['above'], c.B, 860, c.z(38, 33), c.z(34, 29), 1); o += tx('p', 137, y, 860, q, m, c.B, '#8a4f38', 1.4, m=M('rise', 60)); y += ab
    o += tx('h2', 137, y, 900, s, l, c.T, INK, lh, m=M('rise', 120), ls=-.025); y = Y+62; bot = 1010
    if d.get('below'): q, m = c.fit('below', d['below'], c.B, 860, c.z(38, 33), c.z(34, 29), 1); o += tx('p', 137, y, 860, q, m, c.B, GOLD, 1.4, m=M('fade', 420)); y += 74
    h = (bot-y)/n; s, ls_ = same(c, [(f'items[{i+1}]', t) for i, t in enumerate(it)], c.T, 830, min(c.z(68, 80), h*.62), c.z(42, 50)); h = min(h, s*1.95)
    for i, l in enumerate(ls_): o += tx('h3', 137, y+i*h, 880, s, l, c.T, '#fdf3dd', h/s, m=M('fade', 520+i*140))+(line2(137, y+(i+1)*h-12, 420, '#c79a80', .5) if False else '')
    return o+im(c, 'n-radish', 1020, Y-14-392*.945, 720*.945, m=M('rise', 160), z=2, more='filter:drop-shadow(0 16px 18px #3d251b66);')

# ---------------------------------------------------------------- 62
@layout('hoops', 'A plus B equals C: two to four things that add up to one result', dict(title='text', sub='text?', items=('list', 3, 5, dict(name='text', art='art?', image='file?'))), 'sage')
def hoops(c, d):
    """The last item is the result, after the equals sign; it gets the biggest hoop."""
    it = d['items']; n = len(it); sm, big = {3: (400, 556), 4: (330, 484), 5: (268, 404)}[n]; op = (1646-sm*(n-1)-big)/(n-1); o, b = head(c, d)
    s, ls_ = same(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)], c.T, sm+op-24, c.z(54, 64), c.z(38, 44)); lab = s*1.4; r1 = 252*big/540; cy = min((b+1000)/2+6, 1012-lab-18-r1); x = 137
    for i, q in enumerate(it):
        if not (q.get('art') or q.get('image')): c.stop(f'items[{i+1}] needs "image" (your own file) or "art" (a picture from the theme library)')
        w = big if i == n-1 else sm; k = w/540; r = 222*k; cx = x+w/2; y = cy-300*k; t = M('land', 140+i*190); iw = r*2*1.28
        inner = c.pic(f'items[{i+1}]', q, (0, 0, 2*r, 2*r), q['name']) if q.get('image') else c.pic(f'items[{i+1}]', q, (r-iw/2, r-iw/3-r*.10, iw, iw/1.5), q['name'])
        o += im(c, 'n-hoop', x, y, w, m=t, z=2, more='filter:drop-shadow(0 12px 14px #6b5a3c33);')+f'<div style="position:absolute;z-index:3;left:{cx-r:.0f}px;top:{cy-r:.0f}px;width:{2*r:.0f}px;height:{2*r:.0f}px;border-radius:50%;overflow:hidden"{M("fade", 300+i*190)}>{inner}</div>'+tx('h3', cx-(sm+op-24)/2, cy+252*k+18, sm+op-24, s, ls_[i], c.T, '#8a4f38' if i == n-1 else INK, 1.4, 'center', M('fade', 380+i*190))
        if i < n-1: z = min(op*.92, 96); e = i == n-2; o += im(c, 'n-equals' if e else 'n-plus', x+w+op/2-z/2, cy-z*(.38 if e else .5), z, m=M('fade', 260+i*190), z=3)
        x += w+op
    return o

# ---------------------------------------------------------------- 63
@layout('moon', 'One sentence worth remembering, written on the moon over a sleeping street', dict(title='text', who='text?'), 'green')
def moon(c, d):
    D = 800; cx, cy = 960, 446; gl = grad(c, 'glow', f'<radialGradient id="ID" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="900"><stop offset="0" stop-color="#f7e6ad" stop-opacity=".62"/><stop offset=".45" stop-color="#f7e6ad" stop-opacity=".34"/><stop offset=".72" stop-color="#f7e6ad" stop-opacity=".09"/><stop offset="1" stop-color="#f7e6ad" stop-opacity="0"/></radialGradient>')
    sky = grad(c, 'sky', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d4b3a"/><stop offset="1" stop-color="#5f6f57"/></linearGradient>'); R = random.Random(12); st = ''
    for x, y, r in ((150, 150, 9), (330, 330, 6), (262, 92, 5), (468, 210, 7), (120, 470, 6), (400, 520, 5), (1480, 170, 8), (1650, 96, 6), (1780, 250, 9), (1560, 390, 6), (1830, 470, 5), (1420, 560, 5), (60, 300, 4), (1720, 420, 4), (560, 80, 5), (1380, 70, 5)): st += f'<path d="M{x} {y-r*1.7:.1f}Q{x+r*.2:.1f} {y-r*.2:.1f} {x+r*1.7:.1f} {y}Q{x+r*.2:.1f} {y+r*.2:.1f} {x} {y+r*1.7:.1f}Q{x-r*.2:.1f} {y+r*.2:.1f} {x-r*1.7:.1f} {y}Q{x-r*.2:.1f} {y-r*.2:.1f} {x} {y-r*1.7:.1f}Z" fill="#f6e3ae" opacity=".85"/>'
    s, l = c.fit('title', d['title'], c.T, 640, c.z(100, 118), c.z(56, 66), 4, 420, c.z(1.36, 1.12), -.02, True); lh = c.z(1.36, 1.12); H = s*lh*len(l); wh = 84 if d.get('who') else 0; y = cy-22-(H+wh)/2
    o = c.svg(f'<rect width="1920" height="1080" fill="{sky}"/>', 0)+full(1, M('light', 60), c.svg(f'<rect width="1920" height="1080" fill="{gl}"/>{st}', 1))+im(c, 'n-moon', cx-D/2, cy-D/2, D, m=M('rise', 60), z=1)+im(c, 'n-roofs', 0, 1080-452, 1920, 460, z=2)+im(c, 'n-roofcat', 1246, 1080-452+62, 104, z=2, m=M('fade', 700))
    o += tx('h2', cx-350, y, 700, s, l, c.T, INK, lh, 'center', M('fade', 420), ls=-.02)
    if wh: q, m = c.fit('who', d['who'], c.B, 520, c.z(38, 32), c.z(34, 28), 1); o += tx('p', cx-280, y+H+26, 560, q, m, c.B, '#80604a', 1.5, 'center', M('fade', 620))
    return o

# ---------------------------------------------------------------- 64
@layout('mobile', 'Who belongs to what: one top name, two to four groups, up to four names under each', dict(title='text', root='text', groups=('list', 2, 4, dict(name='text', items=('texts', 1, 4)))), 'beige')
def mobile(c, d):
    gs = d['groups']; n = len(gs); xs = {2: [560, 1360], 3: [330, 935, 1540], 4: [292, 734, 1176, 1618]}[n]; col = min(xs[1]-xs[0]-40, 470); arms = []; R_ = xs[-1]; yy = {2: 340, 3: 326, 4: 290}[n]; stepy = {2: 0, 3: 92, 4: 74}[n]
    for k in range(n-2, -1, -1): a, b = xs[k], R_; f = .5 if k == n-2 else .70 if n == 3 else .66; p = a+(b-a)*f; arms.insert(0, (a, b, p)); R_ = p
    top = arms[0][2]; st = {}; g = ''; o = ''
    wire = lambda p: f'<path d="{p}" fill="none" stroke="#8d6b45" stroke-width="10" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#dcc49a" stroke-width="5.4" stroke-linecap="round"/>'; line = lambda x, a, b: f'<path d="M{x:.0f} {a:.0f}V{b:.0f}" stroke="#8f7a5c" stroke-width="2.6"/>'
    rs, rl = c.fit('root', d['root'], c.T, 330, c.z(58, 68), c.z(42, 48), 1); rw = max(230, width(d['root'], c.T, rs)+92); ry = 74; rh = 112; g += line(top-rw*.32, -10, ry+8)+line(top+rw*.32, -10, ry+8)+line(top, ry+rh-6, yy+2)
    for k, (a, b, p) in enumerate(arms):
        y = yy+k*stepy; f = (p-a)/(b-a); g += wire(f'M{a} {y+34}Q{(a+p)/2:.0f} {y} {p:.0f} {y}Q{(p+b)/2:.0f} {y} {b:.0f} {y+34}'); st[k] = y+34
        if k < len(arms)-1: g += line(b, y+34, yy+(k+1)*stepy+2)
    dd = {2: 236, 3: 222, 4: 200}[n]; dh = dd*270/260; tops = [st[min(k, n-2)]+(34 if k < n-1 else 66) for k in range(n)]; m = max(len(q['items']) for q in gs); th = min(84, (1020-max(tops)-dh+14)/m-22); kinds = ['rose', 'sage', 'honey', 'clay']
    if th < 56: c.stop('too many names under one group for this title; use up to 3 per group, or split the page')
    half = lambda t: t[:(len(t)+1)//2]+'\n'+t[(len(t)+1)//2:] if c.zh and 4 <= len(t) <= 6 and t.isalpha() else t
    s1 = min(c.fit(f'groups[{i+1}].name', half(q['name']), c.T, dd*.74, c.z(54, 62), c.z(38, 42), 2, dd*.6, c.z(1.2, 1.02), title=True)[0] for i, q in enumerate(gs)); its = [(f'groups[{i+1}].items[{j+1}]', t) for i, q in enumerate(gs) for j, t in enumerate(q['items'])]; s2, _ = same(c, its, c.T, col-56, min(c.z(48, 56), th*.68), c.z(36, 40))
    tw = max(width(t, c.T, s2) for _, t in its)+64; t_ = ''
    for i, q in enumerate(gs):
        x = xs[i]; y = tops[i]; t0 = 260+i*150; thr = lambda a, b, t: f'<div style="position:absolute;z-index:1;left:{x-1.3:.1f}px;top:{a:.0f}px;width:2.6px;height:{b-a:.0f}px;background:#8f7a5c"{M("fade", t)}></div>'; o += thr(st[min(i, n-2)], y+12, t0); l = c.fit(f'groups[{i+1}].name', half(q['name']), c.T, dd*.74, s1, s1, 2, dd*.7, c.z(1.2, 1.02), title=True)[1]; lh = c.z(1.2, 1.02)
        o += im(c, f'n-mb-{kinds[i]}', x-dd/2, y, dd, m=M('fade', t0), z=3, more='filter:drop-shadow(0 10px 12px #7d694a33);'); t_ += tx('h3', x-dd/2, y+dh*.541-s1*lh*len(l)/2, dd, s1, l, c.T, '#46291c' if i != 1 else '#2f3a2b', lh, 'center', M('fade', t0+80), more='z-index:4;font-weight:500'); y += dh-10
        for j, t in enumerate(q['items']): o += thr(y-4, y+24, t0+140+j*70); y += 22; o += f'<div class="wp-tag" style="left:{x-tw/2:.0f}px;top:{y:.0f}px;width:{tw:.0f}px;height:{th:.0f}px;z-index:2"{M("fade", t0+140+j*70)}><i></i></div>'; t_ += tx('p', x-tw/2, y, tw, s2, t, c.T, INK, th/s2, 'center', M('fade', t0+140+j*70), more='z-index:4'); y += th
    w = top-rw/2-137-60; s, l = c.fit('title', d['title'], c.T, w, c.z(86, 100), c.z(58, 70), 3, {2: 250, 3: 226, 4: 172}[n], c.z(1.25, 1.08), -.025, True); lh = c.z(1.25, 1.08)
    g += line(1690, -10, 118)+line(1572, -10, 66); o += im(c, 'n-mb-moon', 1632, 104, 112, m=M('fade', 300))+im(c, 'n-mb-star', 1534, 48, 76, m=M('fade', 380))
    pl = panel(top-rw/2, ry, rw, rh, grad(c, 'pl', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ead7ae"/><stop offset="1" stop-color="#d9be8c"/></linearGradient>'), '#8d6b45', 12, 2.2); return tx('h2', 137, 84, w+10, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025)+c.svg(g, 1)+f'<div class="wp-lift" style="z-index:2"{M("fade", 120)}>'+c.svg(c.rough(pl), 2)+'</div>'+tx('h3', top-rw/2, ry, rw, rs, rl, c.T, '#46291c', rh/rs, 'center', M('fade', 160), more='z-index:4;font-weight:500')+o+t_

# ---------------------------------------------------------------- 65
@layout('shopfront', 'Two to four products, services or plans in a shop window, with a price tag on each', dict(title='text', items=('list', 2, 4, dict(name='text', price='text?', art='art?', image='file?'))), 'sage')
def shopfront(c, d):
    it = d['items']; n = len(it); gap = {2: 96, 3: 72, 4: 52}[n]; w = (1500-gap*(n-1))/n; x0 = 210; y0, y1 = 372, 838; g = f'<rect width="1920" height="1080" fill="#dde4cf"/>'+''.join(f'<path d="M{x} 0V1010" stroke="#b9c5a4" stroke-width="2.4" opacity=".55"/>' for x in range(60, 1920, 120))
    g += f'<path d="M0 1006H1920V1080H0Z" fill="#dccbb0"/><path d="M0 1006H1920" stroke="#a88c64" stroke-width="4" opacity=".7"/>'+''.join(f'<path d="M{x} 1010L{x-26} 1080" stroke="#b9a27f" stroke-width="2.4" opacity=".6"/>' for x in range(120, 1990, 210))
    g += panel(210, 46, 1500, 168, grad(c, 'sg', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#66775c"/><stop offset="1" stop-color="#54644c"/></linearGradient>'), '#46533f', 14, 3)+'<rect x="226" y="62" width="1468" height="136" rx="8" fill="none" stroke="#e9ddb9" stroke-width="2.4" opacity=".7"/>'
    s, l = c.fit('title', d['title'].replace('\n', c.z('', ' ')), c.T, 1360, c.z(92, 108), c.z(56, 66), 1, ls=c.z(.02, 0)); o = tx('h2', 230, 46, 1460, s, l, c.T, '#fdf3dd', 168/s, 'center', M('fade', 160), ls=c.z(.02, 0)); lit = grad(c, 'lit', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdf0c4"/><stop offset="1" stop-color="#f8ecd2"/></linearGradient>')
    ns, nl = same(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)], c.T, w+gap*.5, c.z(58, 68), c.z(40, 46)); pr = [(f'items[{i+1}].price', q['price']) for i, q in enumerate(it) if q.get('price')]; ps = same(c, pr, lambda t: hf(c, t), 176, c.z(46, 50), c.z(34, 34))[0] if pr else 0; pics = ''
    for i, q in enumerate(it):
        if not (q.get('art') or q.get('image')): c.stop(f'items[{i+1}] needs "image" (your own file) or "art" (a picture from the theme library)')
        x = x0+i*(w+gap); sh = y1-64; g += panel(x-16, y0-16, w+32, y1-y0+32, tint(c, 'wood', f'fr{i}', x-16, y0-16, w+32, y1-y0+32), '#8d6b45', 8, 2.4)+panel(x, y0, w, y1-y0, lit, '#8d6b45', 3, 2)+f'<path d="M{x+2:.0f} {sh}H{x+w-2:.0f}V{y1-2}H{x+2:.0f}Z" fill="#dcbf8c"/><path d="M{x+2:.0f} {sh}H{x+w-2:.0f}" stroke="#fff6e0" stroke-width="4" opacity=".8"/>'+panel(x-30, y1+14, w+60, 22, tint(c, 'wood', f'si{i}', x-30, y1+14, w+60, 22), '#8d6b45', 6, 2)
        if q.get('image'): o += c.pic(f'items[{i+1}]', q, (x+26, y0+104, w-52, sh-y0-112), q['name'])
        else: iw = min(w*1.12, (sh-y0-70)*1.62); o += f'<div style="position:absolute;z-index:3;left:{x:.0f}px;top:{y0}px;width:{w:.0f}px;height:{y1-y0}px;overflow:hidden"{M("fade", 260+i*140)}>'+c.pic(f'items[{i+1}]', q, (w/2-iw/2, sh-y0-iw/1.5*.885, iw, iw/1.5), q['name'])+'</div>'
        o += f'<svg class="wp-i" style="left:{x:.0f}px;top:{y0}px;width:{w:.0f}px;height:{y1-y0}px;z-index:4" viewBox="0 0 {w:.0f} {y1-y0}" aria-hidden="true"><path d="M{w*.70:.0f} 0L{w*.44:.0f} {y1-y0}H{w*.54:.0f}L{w*.80:.0f} 0ZM{w*.85:.0f} 0L{w*.59:.0f} {y1-y0}H{w*.62:.0f}L{w*.88:.0f} 0Z" fill="#fff" opacity=".16"/></svg>'
        o += tx('h3', x-gap*.25, y1+48, w+gap*.5, ns, nl[i], c.T, INK, 1.4, 'center', M('fade', 420+i*140))
        if q.get('price'): f = hf(c, q['price']); tw = max(150, width(q['price'], f, ps)+76); o += im(c, 'n-pricetag', x+w-tw-14, y1-124, tw, 92, m=M('swing', 520+i*140), z=5, more='filter:drop-shadow(0 6px 8px #6b5a3c44);')+tx('p', x+w-tw-14+36, y1-124, tw-44, ps, q['price'], f, '#8a4f38', 92/ps, 'center', M('fade', 640+i*140), more='z-index:6;font-weight:500')
    return c.svg(g, 1)+im(c, 'n-awning', 130, 208, 1660, 236, m=M('down', 60), z=5, more='filter:drop-shadow(0 12px 12px #5a4a3240);')+o+im(c, 'n-flowerpot', -24, 770, 212, m=M('rise', 300), z=5)+im(c, 'n-flowerpot', 1732, 770, 212, m=M('rise', 380), z=5, more='transform:scaleX(-1);')

# ---------------------------------------------------------------- 66
@layout('stage', 'Announcing one thing: a launch, an award, a date. The curtain opens on it', dict(title='text', sub='text?', art='art?', image='file?'), 'brown')
def stage(c, d):
    if not (d.get('art') or d.get('image')):                      # nothing given: flowers on the stand, as after a show; a long title keeps the stage to itself
        try: c.fit('title', d['title'], c.T, 920, c.z(112, 132), c.z(68, 80), 2, 300, c.z(1.26, 1.06), -.02, True); d.get('sub') and c.fit('sub', d['sub'], c.B, 860, c.z(38, 33), c.z(34, 28), 1); d['art'] = 'warm-bouquet'
        except Stop: pass
    has = d.get('art') or d.get('image'); fl = 862; bk = grad(c, 'bk', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a392c"/><stop offset="1" stop-color="#7c5140"/></linearGradient>'); sp = grad(c, 'sp', '<linearGradient id="ID" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="960"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".10"/><stop offset=".55" stop-color="#ffe9b0" stop-opacity=".30"/><stop offset="1" stop-color="#ffe9b0" stop-opacity=".46"/></linearGradient>')
    bl = f'{c.pre}-bl'; c.defs[bl] = f'<filter id="{bl}" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="16"/></filter>'; wd = grad(c, 'wd', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a87f5c"/><stop offset="1" stop-color="#8b6446"/></linearGradient>')
    g = f'<rect width="1920" height="1080" fill="{bk}"/><path d="M0 {fl}H1920V1080H0Z" fill="{wd}"/><path d="M0 {fl}H1920" stroke="#5a392c" stroke-width="6" opacity=".6"/>'+''.join(f'<path d="M{960+q*150} {fl}L{960+q*262} 1080" stroke="#6b4634" stroke-width="2.6" opacity=".5"/>' for q in range(-6, 7)); lg = f'<g filter="url(#{bl})"><path d="M820 0H1100L1420 {fl+80}H500Z" fill="{sp}"/><ellipse cx="960" cy="{fl+76}" rx="470" ry="62" fill="#ffe9b0" opacity=".42"/></g>'
    s, l = c.fit('title', d['title'], c.T, 920, c.z(112, 132), c.z(68, 80), 2 if has else 4, 300 if has else 520, c.z(1.26, 1.06), -.02, True); lh = c.z(1.26, 1.06); H = s*lh*len(l); q, m = c.fit('sub', d['sub'], c.B, 860, c.z(38, 33), c.z(34, 28), 1 if has else 2) if d.get('sub') else (0, []); sb = 18+q*1.5*len(m) if m else 0
    y = 196 if has else max(220, (fl+130)/2-(H+sb)/2); o = c.svg(g, 0)+full(1, M('light', 300), c.svg(lg, 1))+tx('h2', 460, y, 1000, s, l, c.T, '#fdf3dd', lh, 'center', M('fade', 760), ls=-.02)
    if m: o += tx('p', 500, y+H+18, 920, q, m, c.B, '#!fff4de', 1.5, 'center', M('fade', 900))
    if has:
        t = y+H+sb+6; pw = 520; py = 846; ah = min((py+50-t)/.885, 520); aw = ah*1.5; t = py+62-ah*.885; ha = grad(c, 'ha', f'<radialGradient id="ID"><stop offset="0" stop-color="#fdf0cd" stop-opacity=".9"/><stop offset=".5" stop-color="#f9e2ae" stop-opacity=".55"/><stop offset="1" stop-color="#f9e2ae" stop-opacity="0"/></radialGradient>'); o += full(1, M('light', 380), c.svg(f'<ellipse cx="960" cy="{t+ah*.52:.0f}" rx="{aw*.62:.0f}" ry="{ah*.62:.0f}" fill="{ha}"/>', 1))
        ph = bool(d.get('image')); pw = 640 if ph else pw; py = 830 if ph else py; o += im(c, 'n-podium', 960-pw/2, py, pw, m=M('rise', 420), z=2, more='filter:drop-shadow(0 16px 16px #2f1a1166);'); nmx = d['title'].replace('\n', c.z('', ' '))
        if ph: h = min(py+58-(y+H+sb+22), 372); w = h*1.5; e = 16; o += f'<div style="position:absolute;z-index:3;left:{960-w/2:.0f}px;top:{py+58-h:.0f}px;width:{w:.0f}px;height:{h:.0f}px;box-sizing:border-box;background:#fdf8ec;border:2px solid #b9a27f;border-radius:6px;box-shadow:0 12px 18px #2f1a1155"{M("rise", 560)}>'+c.pic('image', d, (e-2, e-2, w-2*e, h-2*e), nmx)+'</div>'
        else: o += f'<div style="position:absolute;z-index:3;left:{960-aw/2:.0f}px;top:{t:.0f}px;width:{aw:.0f}px;height:{ah:.0f}px"{M("rise", 560)}>'+c.pic('art', d, (0, 0, aw, ah), nmx)+'</div>'
    return o+im(c, 'n-curtain', -8, 0, 468, 1084, m=M('open', 60), z=4, more='transform-origin:0 50%;filter:drop-shadow(10px 0 16px #2f1a1155);')+f'<div class="wp-flip" style="z-index:4;left:1460px;top:0;width:468px;height:1084px"><img class="wp-i" src="{c.art("n-curtain")}" alt="" draggable="false"{M("open", 60)} style="left:0;top:0;width:468px;height:1084px;transform-origin:0 50%;filter:drop-shadow(10px 0 16px #2f1a1155)"></div>'+im(c, 'n-valance', 0, 0, 1920, 190, z=5, more='filter:drop-shadow(0 12px 14px #2f1a1155);')

# ---------------------------------------------------------------- 67
@layout('stamp-card', 'A progress list of 4 to 10 things: the finished ones are stamped, the open ones are empty circles', dict(title='text', sub='text?', items=('list', 4, 10, dict(name='text', status=('one', ('done', 'todo'))))), 'sage')
def stamp_card(c, d):
    """`status` is `done` or `todo`; without it the item counts as todo."""
    it = d['items']; n = len(it); rows = 1 if n <= 4 else 2; a = math.ceil(n/rows); o, b = head(c, d); X, Y, W_ = 137, b+38, 1400; H = 1004-Y; dy = 0
    if rows == 1: h1 = min(H, 520); Y += (H-h1)*.42; H = h1; dy = Y+H-1004
    g = panel(X, Y, W_, H, '#fdf7e9', '#cdb48c', 22, 2.4)+f'<rect x="{X+18}" y="{Y+18}" width="{W_-36}" height="{H-36:.0f}" rx="12" fill="none" stroke="#b9806a" stroke-width="2.6" stroke-dasharray="3 11" stroke-linecap="round" opacity=".8"/>'
    cw = (W_-100)/a; rh = (H-76)/rows; s, ls_ = same(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)], c.T, cw-20, c.z(48, 56), c.z(36, 40)); D = min(cw*(.72 if rows > 1 else .84), rh-s*1.4-24, 300); ic = ['house', 'heart', 'cup', 'leaf', 'bloom']; R = random.Random(8); t_ = ''
    for i, q in enumerate(it):
        r, k = divmod(i, a); m = a if r < rows-1 else n-a*(rows-1); cx = X+50+cw*(k+.5)+(a-m)*cw/2; y = Y+38+r*rh+(rh-D-s*1.4-10)/2; dn = q.get('status') == 'done'
        g += f'<circle cx="{cx:.0f}" cy="{y+D/2:.0f}" r="{D/2:.0f}" fill="none" stroke="#bfa888" stroke-width="3" stroke-dasharray="10 9" opacity="{0 if dn else .95}"/>'
        if dn: o += im(c, f'n-seal-{ic[i % 5]}', cx-D*.54+R.randint(-5, 5), y-D*.04+R.randint(-4, 4), D*1.08, m=M('land', 260+i*90), z=3, more=f'transform:rotate({R.randint(-14, 14)}deg);')
        else: f = D*.40; t_ += tx('span', cx-D/2-slant(str(i+1), 'hand', f), y+D/2-f*.62, D, f, str(i+1), 'hand', '#c7b190', 1.2, 'center', M('fade', 260+i*90))
        t_ += tx('h3', cx-cw/2, y+D+10, cw, s, ls_[i], c.T, INK if dn else '#8d7762', 1.4, 'center', M('fade', 320+i*90))
    return o+f'<div class="wp-lift" style="z-index:1"{M("rise", 100)}>'+c.svg(c.rough(g), 1)+'</div>'+t_+im(c, 'n-inkpad', 1490, 800+dy, 300, m=M('rise', 240), z=4, more='filter:drop-shadow(0 12px 12px #6b5a3c40);')+im(c, 'n-stamper', 1566, 520+dy, 214, m=M('land', 420), z=5, more='transform:rotate(12deg);filter:drop-shadow(0 12px 12px #6b5a3c44);')

# ---------------------------------------------------------------- 68
WALLS = {3: ((640, 84, 640, 500), (1340, 84, 443, 300), (1340, 444, 443, 262)), 4: ((640, 84, 640, 480), (1340, 84, 443, 300), (1340, 440, 443, 266), (137, 430, 430, 290)), 5: ((640, 84, 640, 480), (1340, 84, 443, 300), (1340, 440, 200, 266), (1583, 440, 200, 266), (137, 430, 430, 290)), 6: ((640, 84, 560, 440), (1254, 84, 246, 300), (1553, 84, 230, 300), (1254, 440, 246, 266), (1553, 440, 230, 266), (137, 430, 430, 290))}
@layout('gallery-wall', 'Three to six pictures of work, places or events hung over a sofa, one of them big', dict(title='text', sub='text?', photos=('list', 3, 6, dict(name='text?', art='art?', image='file?'))), 'pink')
def gallery_wall(c, d):
    """The first picture gets the big frame. Names are optional: give one to every picture or to none."""
    ph = d['photos']; n = len(ph); B = WALLS[n]; nmd = [q for q in ph if q.get('name')]
    if nmd and len(nmd) < n: c.stop('give a "name" to every photo or to none of them')
    g = '<path d="M0 946H1920V1080H0Z" fill="#c8a987"/><path d="M0 946H1920" stroke="#8d6b45" stroke-width="3" opacity=".6"/><path d="M0 912H1920V946H0Z" fill="#faf3e4"/><path d="M0 912H1920" stroke="#cdb48c" stroke-width="2.4"/>'+''.join(f'<path d="M{x} 948L{x-60} 1080" stroke="#a07a5c" stroke-width="2.4" opacity=".5"/>' for x in range(80, 2000, 230)); o = ''; fk = ['wood', 'moss', 'clay', 'wood', 'moss', 'clay']; cp = 44 if nmd else 0
    if nmd: s, ls_ = zip(*[c.fit(f'photos[{i+1}].name', q['name'], c.B, b[2]+30, c.z(35, 30), c.z(30, 25), 1) for i, (q, b) in enumerate(zip(ph, B))]); s = min(s)
    for i, (q, (x, y, w, h)) in enumerate(zip(ph, B)):
        if not (q.get('art') or q.get('image')): c.stop(f'photos[{i+1}] needs "image" (your own file) or "art" (a picture from the theme library)')
        h -= cp; e = 17 if i == 0 else 13; mt = 30 if i == 0 else 20 if w > 300 else 13; k = fk[i]; f = panel(0, 0, w, h, tint(c, k, f'f{i}', 0, 0, w, h), '#6b4d38', 5, 2)+panel(e, e, w-2*e, h-2*e, '#fdf8ec', '#b9a27f', 2, 1.6); iw, ih = w-2*e-2*mt, h-2*e-2*mt; t = q.get('name') or d['title'].replace('\n', c.z('', ' '))
        o += f'<div style="position:absolute;z-index:2;left:{x}px;top:{y}px;width:{w}px;height:{h}px;filter:drop-shadow(0 12px 12px #5a3d2d38)"{M("land", 160+i*120)}><svg viewBox="0 0 {w} {h}" style="position:absolute;inset:0;width:100%;height:100%;overflow:visible" aria-hidden="true"><defs>{"".join(c.defs.values())}</defs>{f}</svg><div style="position:absolute;left:{e+mt-20}px;top:{e+mt-20}px">'+shot(c, f'photos[{i+1}]', q | {'name': t}, iw, ih, (2, 1, 3, 0, 4, 1)[i], 1.75 if iw < ih else 1.28)+'</div></div>'; c.defs = {}
        if nmd: o += tx('p', x-15, y+h+8, w+30, s, q['name'], c.B, '#6f5744', 1.4, 'center', M('fade', 420+i*120))
    w = B[0][0]-137-50; s, l = c.fit('title', d['title'], c.T, w, c.z(84, 98), c.z(56, 66), 3, 300, c.z(1.25, 1.08), -.025, True); lh = c.z(1.25, 1.08); y = 92; hd = tx('h2', 137, y, w+10, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025); y += s*lh*len(l)+14
    if d.get('sub'):
        if y > 372: c.stop('"sub" has no room under this title; shorten the title to two lines or drop "sub"')
        q, m = c.fit('sub', d['sub'], c.B, w, c.z(35, 31), c.z(32, 28), 1 if n > 3 else 2); hd += tx('p', 137, y, w, q, m, c.B, SUB, 1.5, m=M('rise', 170))
    return c.svg(g, 0)+hd+o+im(c, 'n-sofa', 430, 742, 1060, m=M('rise', 60), z=3, more='filter:drop-shadow(0 16px 16px #4a30224d);')

# ---------------------------------------------------------------- 69
@layout('yarn-question', 'One question for the room, with a question mark made of wool', dict(title='text', sub='text?', prompts=('texts?', 1, 3)), 'cream')
def yarn_question(c, d):
    k = 1.02; X, Y = 1068, 44; cx = X+358*k; bd = 226; by = Y+740*k+4; po = d.get('prompts') or []
    s, l = c.fit('title', d['title'], c.T, 930, c.z(118, 138), c.z(72, 86), 4, 600 if po else 720, c.z(1.28, 1.08), -.025, True); lh = c.z(1.28, 1.08); H = s*lh*len(l); q, m = c.fit('sub', d['sub'], c.B, 860, c.z(40, 34), c.z(35, 29), 2) if d.get('sub') else (0, []); sb = 30+q*1.5*len(m) if m else 0; ps, pl = same(c, [(f'prompts[{i+1}]', t) for i, t in enumerate(po)], c.B, 800, c.z(42, 36), c.z(35, 29)) if po else (0, []); pb = 30+len(po)*ps*1.75 if po else 0
    y = max(80, 500-(H+sb+pb)/2); o = tx('h2', 137, y, 940, s, l, c.T, INK, lh, m=M('rise', 120), ls=-.025); y += H
    if m: o += tx('p', 137, y+30, 880, q, m, c.B, SUB, 1.5, m=M('rise', 260)); y += sb
    for i, t in enumerate(pl): o += im(c, 'n-q-bloom', 137, y+30+i*ps*1.75+ps*.38, ps*.98, m=M('fade', 380+i*90))+tx('p', 137+ps*1.5, y+30+i*ps*1.75, 820, ps, t, c.B, '#5b4636', 1.75, m=M('fade', 380+i*90))
    p = f'M{cx-60:.0f} {by+bd*.86:.0f}C{cx-300:.0f} 1052 {cx-420:.0f} 1000 {cx-560:.0f} 1006S{cx-820:.0f} 1062 {cx-960:.0f} 1024S{cx-1200:.0f} 960 {cx-1290:.0f} 1010S{cx-1420:.0f} 1050 -20 1016'; g = f'<path d="{p}" fill="none" stroke="#8d5f47" stroke-width="10" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#c79c86" stroke-width="7.4" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#f3e0d0" stroke-width="6" stroke-dasharray="2.4 9" opacity=".7"/>'
    return o+f'<div class="wp-lift" style="z-index:1"{M("wipe", 260)}>'+c.svg(g, 1)+'</div>'+im(c, 'n-yarnq', X, Y, 720*k, m=M('down', 160), z=2, more='filter:drop-shadow(0 14px 14px #7d694a3d);')+im(c, 'n-ball', cx-bd/2, by, bd, m=M('land', 760), z=3, more='filter:drop-shadow(0 14px 12px #7d694a4d);')
