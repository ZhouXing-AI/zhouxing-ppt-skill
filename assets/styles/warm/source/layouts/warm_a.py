# -*- coding: utf-8 -*-
"""The ten flexible Warm layouts. Each takes content only; every position is worked out from the number of items and the length of the text."""
from warm_core import *
import warm_core as W
nm = lambda c: (c.z(46, 56), c.z(38, 46)); nt = lambda c: (c.z(36, 31), c.z(33, 28))      # item name, item note: largest and smallest size
def two(c, f1, a, f2, b, w, lines, h=None, big=None, note=None):
    """A name and an optional note, stacked. Returns sizes, lines and total height."""
    s1, l1 = c.fit(f1, a, c.T, w, *(big or nm(c)), 1); h1 = s1*c.z(1.3, 1.12); r = [s1, l1, h1, 0, [], 0]
    if b: s2, l2 = c.fit(f2, b, c.B, w, *(note or nt(c)), lines, None if h is None else h-h1-6, 1.42); r[3:] = [s2, l2, 6+len(l2)*s2*1.42]
    return r+[r[2]+r[5]]
def twos(c, rows, h=None, big=None, note=None):
    """Several name + note pairs that belong together: every name one size, every note one size."""
    a = [two(c, *r, h, big, note) for r in rows]; s1 = min(r[0] for r in a); s2 = min([r[3] for r in a if r[3]] or [0]); out = []
    for (f1, n, f2, t, w, k), r in zip(rows, a):
        if r[0] != s1 or (r[3] and r[3] != s2): l2 = wrap(t, c.B, s2, w) if r[3] else []; h1 = s1*c.z(1.3, 1.12); h2 = 6+len(l2)*s2*1.42 if l2 else 0; r = [s1, wrap(n, c.T, s1, w), h1, s2 if l2 else 0, l2, h2, h1+h2]
        out.append(r)
    return out
def put2(c, x, y, w, r, align='left', ink=INK, sub=BODY, m=''): return tx('h3', x, y, w, r[0], r[1], c.T, ink, c.z(1.3, 1.12), align, m)+(tx('p', x, y+r[2]+6, w, r[3], r[4], c.B, sub, 1.42, align, m) if r[4] else '')

# ---------------------------------------------------------------- 1
PLANT = dict(daisy=1, leaves=2, berry=3, chamomile=4)
@layout('window-box', 'Goals or projects that are growing: next year’s plans, a team’s seedlings', dict(title='text', sub='text?', items=('list', 3, 6, dict(name='text', note='text?', plant=('one', list(PLANT))))), 'cream')
def window_box(c, d):
    it = d['items']; n = len(it); o, _ = head(c, d, 1180); sw = 1646/n; R = random.Random(n*7+3); g = ''; seq = ['leaves', 'daisy', 'berry', 'chamomile', 'daisy', 'leaves']; top = 762; pl = []; rows = []
    g += f'<path d="M118 {top-14}H1802L1794 {top+30}H126Z" fill="{c.tex("clay")}" stroke="#97705a" stroke-width="1.8"/><path d="M138 {top+30}H1782L1768 1002H152Z" fill="{c.tex("clay")}" stroke="#97705a" stroke-width="1.8"/><path d="M138 {top+36}H1782" stroke="#7a5442" stroke-width="7" opacity=".28"/><path d="M136 {top-4}H1784" stroke="#fff3dd" stroke-width="5" opacity=".45" stroke-linecap="round"/>'
    for i in range(n+1):                                            # low leaves fill the gaps so it reads as one box, not a row of icons
        for k in range(2): w = R.uniform(190, 270); x = 137+sw*i+R.uniform(-60, 60); x = min(1783-w*.62, max(137+w*.42, x)); o += im(c, 'n-sp5' if k else 'n-sp2', x-w/2, top+4-w*1.147, w, m=M('rise', 120+i*60), z=1)
    lab = ''
    for i, q in enumerate(it):
        k = .98+.74*(i/(n-1)); w = 300*k; cx = 137+sw*(i+.5); cx = min(cx, 1783-w*.36)
        o += im(c, f'n-sp{PLANT[q.get("plant") or seq[i%6]]}', cx-w/2, top+4-w*1.147, w, m=M('rise', 260+i*110), z=2)
        x = 137+sw*i+(26 if i == 0 else 13); lw = sw-(26 if i == 0 else 13)-(26 if i == n-1 else 13); rows.append((f'items[{i+1}].name', q['name'], f'items[{i+1}].note', q.get('note'), lw-34, 2))
        g += f'<rect x="{x:.0f}" y="{top+46}" width="{lw:.0f}" height="172" rx="5" fill="#fbf4e4" stroke="#8d6048" stroke-opacity=".45" stroke-width="1.4"/>'; pl.append((x+17, lw-34))
    rs = twos(c, rows, 172); mh = max(r[6] for r in rs)
    for i, ((x, w), r) in enumerate(zip(pl, rs)): lab += put2(c, x, top+46+(172-mh)/2, w, r, 'center', m=M('fade', 420+i*90))
    return o+c.svg(c.rough(g), 2)+lab

# ---------------------------------------------------------------- 2
@layout('letters', 'Two to four quotes: customer feedback, thank-you notes, interview lines', dict(title='text', sub='text?', items=('list', 2, 4, dict(text='text', name='text', role='text?'))), 'beige')
def letters(c, d):
    it = d['items']; n = len(it); o, b = head(c, d); gap = {2: 210, 3: 44, 4: 30}[n]; w = min(570, (1646-gap*(n-1))/n); x0 = 960-(w*n+gap*(n-1))/2 if n > 2 else 137+(1646-w*2-gap)/2; col = ['rose', 'sage', 'honey', 'ceramic']; fh = w*282/460; bh = w*420/460; dy = [0, -30, 8, -22]
    pad, iw = w*.065, w*.87; tw = iw-2*w*.062; size, best = None, None
    room = lambda i: 1000+dy[i]-fh+w*.045-(b+36)-58
    for s in range(c.z(42, 35), c.z(35, 29)-1, -1):                 # one size for all letters
        ls = [wrap(q['text'], c.B, s, tw) for q in it]
        if all(l and len(l)*s*1.55 <= room(i) for i, l in enumerate(ls)): size, best = s, ls; break
    if not size:
        i = max(range(n), key=lambda i: len(it[i]['text'])); c.fit(f'items[{i+1}].text', it[i]['text'], c.B, tw, c.z(35, 29), c.z(35, 29), 99, room(i), 1.55); c.stop('the quotes are too long together; shorten them')
    for i, q in enumerate(it):
        x = x0+i*(w+gap); fy = 1000+dy[i]-fh; k = col[i]; H = len(best[i])*size*1.55; ty = fy+w*.045-H-14; ly = min(ty-44, fy+fh-bh-26); ty = min(ty, (ly+44+ty)/2); a = [-1.1, .9, -.7, 1][i]
        o += im(c, f'n-env-{k}-back', x, fy+fh-bh, w, m=M('rise', 160+i*130), z=1)
        o += f'<div class="wp-sheet"{M("pull", 420+i*150)} style="left:{x+pad:.0f}px;top:{ly:.0f}px;width:{iw:.0f}px;height:{fy+fh*.86-ly:.0f}px;transform:rotate({a}deg)"><i></i>'+tx('p', w*.062, 44, tw, size, best[i], c.B, '#5b4636', 1.55)+'</div>'
        o += im(c, f'n-env-{k}', x, fy, w, m=M('rise', 160+i*130), z=3, more='filter:drop-shadow(0 7px 9px #7d694a26);')
        who = q['name']+((c.z('，', ', ')+q['role']) if q.get('role') else ''); s, l = c.fit(f'items[{i+1}].name + role', who, c.T, w-70, c.z(40, 48), c.z(34, 40), 1); o += tx('h3', x+35, fy+fh*.7, w-70, s, l, c.T, '#4a2f22' if k == 'rose' else '#333d2a' if k in ('sage', 'ceramic') else '#46340f', c.z(1.3, 1.1), 'center', M('fade', 700+i*150), more='z-index:4')
    return o

# ---------------------------------------------------------------- 3
@layout('tear-off', 'One number that matters most, with a sentence and up to three smaller figures', dict(number='text', unit='text?', band='text?', title='text', body='text?', facts=('list?', 1, 3, dict(value='text', label='text'))), 'pink')
def tear_off(c, d):
    o = ''; px, py, pw = 137, 96, 716; k = pw/640; ph = 780*k
    o += im(c, 'n-pad', px, py, pw, m=M('rise', 60), more='filter:drop-shadow(0 10px 14px #7d694a26);')
    if d.get('band'): s, l = c.fit('band', d['band'], c.T, pw-250*k, c.z(54, 66), c.z(38, 46), 1); o += tx('p', px, py+(86*k+88*k)/2-s*.62+18*k, pw, s, l, c.T, '#4a2f22', 1.24, 'center', M('fade', 420), ls=c.z(.06, 0))
    s, l = c.fit('number', d['number'], 'hand' if not HAN.search(d['number']) else c.T, pw-170, 400 if len(d['number']) > 2 else 520, 150, 1); u = d.get('unit'); ub = 96 if u else 0; mid = py+(176+(780-40))*k/2; top = mid-(s*.74+(ub+26 if u else 0))/2
    nf = 'hand' if not HAN.search(d['number']) else c.T; o += tx('h2', px-slant(d['number'], nf, s), top-s*.26, pw, s, l, 'hand' if not HAN.search(d['number']) else c.T, '#9c6247', 1.2, 'center', M('land', 520), more='font-weight:500')
    if u: us, ul = c.fit('unit', u, c.T, pw-280, c.z(62, 76), c.z(42, 50), 1); o += tx('p', px, top+s*.74+26, pw, us, ul, c.T, '#6b5140', 1.2, 'center', M('fade', 760))
    x, w = 960, 823; facts = d.get('facts') or []; ts, tl = c.fit('title', d['title'], c.T, w, c.z(98, 116), c.z(70, 82), 3, ls=-.025, title=True); th = ts*c.z(1.27, 1.1)*len(tl); bs, bl = c.fit('body', d['body'], c.B, w-20, c.z(38, 33), c.z(35, 30), 4) if d.get('body') else (0, []); bh = len(bl)*bs*1.62+40 if bl else 0
    fh = 278 if facts else 0; y = max(96, 540-(th+bh+(96 if facts else 0)+fh)/2-(0 if facts else 10))
    o += tx('h2', x, y, w, ts, tl, c.T, INK, c.z(1.27, 1.1), m=M('rise', 300), ls=-.025); 
    if bl: o += tx('p', x, y+th+34, w, bs, bl, c.B, SUB, 1.62, m=M('rise', 420))
    if facts:
        n = len(facts); cw = (w-40*(n-1))/n; col = [ROSE, SAGE, HONEY]; vs = min(c.fit(f'facts[{i+1}].value', f['value'], 'hand' if not HAN.search(f['value']) else c.T, cw, 116, 60, 1)[0] for i, f in enumerate(facts)); fy = y+th+bh+96+26
        for i, f in enumerate(facts):
            fx = x+i*(cw+40); o += line2(fx, fy-26, cw-14, col[i])+tx('h3', fx-(vs*.1 if not HAN.search(f['value']) else 0), fy+14, cw, vs, f['value'], 'hand' if not HAN.search(f['value']) else c.T, col[i], 1.1, m=M('rise', 620+i*120), more='font-weight:500'); q, l2 = c.fit(f'facts[{i+1}].label', f['label'], c.B, cw-6, *nt(c), 2); o += tx('p', fx, fy+22+vs*1.1, cw, q, l2, c.B, BODY, 1.4, m=M('fade', 700+i*120))
    return o

# ---------------------------------------------------------------- 4
@layout('layer-cake', 'How something is built up, layer by layer: foundation at the bottom, visible part on top', dict(title='text', sub='text?', layers=('list', 2, 5, dict(name='text', note='text?'))), 'sage')
def layer_cake(c, d):
    """layers are written top to bottom; the last one is the foundation."""
    it = d['layers']; n = len(it); o, b = head(c, d, 800, lines=2); W0, cx = 740, 1362; H = min(186, 560/n); base = 884; top = base-H*n; tone = ['bread', 'rose', 'honey', 'sage', 'clay'][:n] if n != 4 else ['bread', 'rose', 'honey', 'sage']; g = ''; ink = dict(bread='#4b3816', rose='#4a2f22', honey='#46340f', sage='#333d2a', clay='#46291a'); xl, xr = cx-W0/2, cx+W0/2; lab = cream = ''; big = (min(c.z(54, 64), H*.56), min(c.z(40, 46), H*.5))
    rs = [two(c, f'layers[{i+1}].name', q['name'], f'layers[{i+1}].note', None, W0-200, 1, big=big) for i, q in enumerate(it)]
    for i, q in enumerate(it):
        y = top+i*H; r = 13; g += f'<path d="M{xl+r} {y+3:.0f}H{xr-r}Q{xr+4} {y+3:.0f} {xr+3} {y+H/2:.0f}T{xr-r} {y+H-3:.0f}H{xl+r}Q{xl-4} {y+H-3:.0f} {xl-3} {y+H/2:.0f}T{xl+r} {y+3:.0f}Z" fill="{c.tex(tone[i])}" stroke="#a88c64" stroke-width="1.6"/>'
        if i:                                                      # cream squeezed out between two layers
            k = max(9, W0//62); q_ = f'M{xl-2} {y:.0f}'+''.join(f'q{W0/k/2:.1f} {[15, 11, 17, 12][m_ % 4]} {W0/k:.1f} 0' for m_ in range(k)); g2 = f'<path d="{q_}Q{xr+13} {y-11:.0f} {xr-4} {y-12:.0f}H{xl+4}Q{xl-13} {y-11:.0f} {xl-2} {y:.0f}Z" fill="#fbf4e4" stroke="#cdb88f" stroke-width="1.5" stroke-linejoin="round"/><path d="M{xl+16} {y-6:.0f}H{xr-22}" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity=".7"/>'; cream += g2
        s, l, h = rs[i][:3]; off = min(24, H*.19) if i == 0 else 0; lab += tx('h3', xl, y+H/2-h/2+off, W0, s, l, c.T, ink[tone[i]], c.z(1.3, 1.12), 'center', M('fade', 520+(n-i)*150))
        if q.get('note'):
            w = 610; s2, l2 = c.fit(f'layers[{i+1}].note', q['note'], c.B, w, c.z(40, 34), c.z(35, 29), 2 if H > 104 else 1, H-8, 1.36); hh = s2*1.36*len(l2); my = y+H/2+off; tw = max(width(z, c.B, s2) for z in l2)
            lab += tx('p', 137, my-hh/2, w, s2, l2, c.B, '#6b5442', 1.36, m=M('fade', 620+(n-i)*150)); g += f'<path d="M{137+tw+26:.0f} {my:.0f}Q{(137+tw+xl)/2:.0f} {my-5:.0f} {xl-22} {my:.0f}" stroke="#b79a78" stroke-width="2.4" fill="none" stroke-dasharray="1 11" stroke-linecap="round"/><circle cx="{xl-16}" cy="{my:.0f}" r="5" fill="#a66e51"/>'
    k = (W0+36)/900; o += im(c, 'n-cake-stand', cx-470, base-31, 940, m=M('fade', 80), z=1, more='filter:drop-shadow(0 8px 10px #7d694a24);')
    return o+f'<div class="wp-full" style="z-index:2"{M("rise", 180)}>'+c.svg(c.rough(g+cream), 2)+'</div>'+im(c, 'n-cake-top', cx-450*k, top-142*k, 900*k, m=M('land', 760), z=3)+lab.replace('class="wp-t', 'class="wp-t wp-up')

# ---------------------------------------------------------------- 5
WALL = [('#efdcd0', '#d9b9a6'), ('#e1e7d3', '#b9c5a3'), ('#f4e8cd', '#dcc394'), ('#e9e0d4', '#c9b49b'), ('#dfe6df', '#b4c2b1')]
def shot(c, f, q, w, h, i, z=1.28):
    if q.get('image'): return c.pic(f, q, (20, 20, w, h), q['name'])
    a, t = WALL[i % 5]; k = z if w < h*1.05 else min(1.28, h*1.12*1.5/w); iw = w*k; ih = iw/1.5; ty = h*.68     # a wall, a table top and light from a window; the picture stands on the table
    return f'<div class="wp-frame" style="left:20px;top:20px;width:{w:.0f}px;height:{h:.0f}px;background:{a}"><svg viewBox="0 0 {w:.0f} {h:.0f}" aria-hidden="true"><path d="M{w*.1:.0f} {h*.1:.0f}L{w*.62:.0f} {-h*.04:.0f}V{h*.5:.0f}L{w*.1:.0f} {h*.62:.0f}Z" fill="#fffaf0" opacity=".42"/><path d="M{w*.36:.0f} {-h*.05:.0f}V{h*.6:.0f}M0 {h*.36:.0f}L{w*.7:.0f} {h*.2:.0f}" stroke="{a}" stroke-width="9"/><path d="M0 {ty:.0f}Q{w*.5:.0f} {ty-5:.0f} {w:.0f} {ty+2:.0f}V{h:.0f}H0Z" fill="{t}" opacity=".62"/><path d="M0 {ty:.0f}Q{w*.5:.0f} {ty-5:.0f} {w:.0f} {ty+2:.0f}" stroke="#fff6e6" stroke-width="3" opacity=".6" fill="none"/></svg>'+c.pic(f, q, (w/2-iw*.5, h*.9-ih*.89, iw, ih), q['name'])+'</div>'
@layout('photo-line', 'A small gallery: photos, screenshots or pictures of events, each with a caption', dict(title='text', sub='text?', photos=('list', 3, 5, dict(name='text', note='text?', art='art?', image='file?'))), 'cream')
def photo_line(c, d):
    it = d['photos']; n = len(it); o, b = head(c, d); wt = {3: [1, 1.18, 1], 4: [1, 1.22, .92, 1.1], 5: [1, 1.16, .92, 1.12, .96]}[n]; gap = {3: 74, 4: 48, 5: 36}[n]; un = (1646-gap*(n-1))/sum(wt); x = 137; g = ''; sag = lambda q: b+34+92*(1-((q-960)/960)**2)
    pts = [(-30+i*66, sag(-30+i*66)) for i in range(31)]; g = f'<path d="{curve(pts)}" fill="none" stroke="#a88c64" stroke-width="5"/><path d="{curve(pts)}" fill="none" stroke="#dcc49a" stroke-width="2.4" stroke-dasharray="9 7"/>'; o += c.svg(g, 1)
    caps = twos(c, [(f'photos[{i+1}].name', q['name'], f'photos[{i+1}].note', q.get('note'), un*wt[i]-40, 2) for i, q in enumerate(it)]); ch = max(r[6] for r in caps)
    for i, q in enumerate(it):
        w = un*wt[i]; cx = x+w/2; y = sag(cx)+14; hang = [0, 26, 6, 32, 12][i] if n > 3 else [0, 22, 4][i]; lim = 1006-y-hang-ch-56; ph = min(lim, (w-40)*((1.16 if wt[i] <= 1 else .98) if n < 5 else (1.62 if wt[i] <= 1 else 1.42))); H = 20+ph+18+ch+22; a = [-1.4, 1, -.8, 1.3, -1][i]
        if not (q.get('art') or q.get('image')): c.stop(f'photos[{i+1}] needs "image" (your own file) or "art" (a picture from the theme library)')
        o += f'<div class="wp-card" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{H+hang:.0f}px;transform:rotate({a}deg);transform-origin:50% 0"{M("swing", 180+i*130)}><i></i>'+shot(c, f'photos[{i+1}]', q, w-40, ph+hang, i)+put2(c, 20, 20+ph+hang+16, w-40, caps[i], 'center')+im(c, 'n-clip', w/2-19, -44, 38, z=4)+'</div>'; x += w+gap
    return o

# ---------------------------------------------------------------- 6
@layout('menu-card', 'A programme, agenda or price list: names on the left, times or prices on the right', dict(title='text', sub='text?', sections=('list', 1, 3, dict(name='text', items=('list', 2, 5, dict(name='text', value='text', note='text?'))))), 'green')
def menu_card(c, d):
    se = d['sections']; n = len(se); cr, mu = '#f5ecd6', '#d9d3b6'; g = f'<rect x="92" y="62" width="1736" height="956" rx="14" fill="none" stroke="#c6cda9" stroke-width="2.6" opacity=".75"/><rect x="108" y="78" width="1704" height="924" rx="9" fill="none" stroke="#c6cda9" stroke-width="1.5" opacity=".6"/>'; o = ''
    for i, (x, y, t) in enumerate(((66, 36, ''), (1474, 36, 'scale(-1,1)'), (66, 664, 'scale(1,-1)'), (1474, 664, 'scale(-1,-1)'))): 
        if i == 0: o += im(c, 'n-corner', x, y, 380, m=M('fade', 120))
        if i == 3: o += im(c, 'n-corner', 1588, 778, 266, m=M('fade', 120+i*80), more=f'transform:{t or "none"};')
    s, l = c.fit('title', d['title'], c.T, 1000, c.z(98, 116), c.z(72, 84), 1, ls=c.z(.06, 0)); o += tx('h2', 460, 132, 1000, s, l, c.T, cr, c.z(1.25, 1.1), 'center', M('rise', 160), ls=c.z(.06, 0)); y = 132+s*c.z(1.25, 1.1)
    if d.get('sub'): q, l2 = c.fit('sub', d['sub'], c.B, 1000, c.z(36, 32), c.z(33, 28), 1); o += tx('p', 460, y+8, 1000, q, l2, c.B, mu, 1.4, 'center', M('rise', 260)); y += 8+q*1.4
    o += im(c, 'n-divider', 720, y+16, 480, m=M('fade', 340)); y0 = y+16+81+22; y1 = 946; gap = 96; cw = min(980, (1530-gap*(n-1))/n); x0 = 960-(cw*n+gap*(n-1))/2; most = max(len(q['items']) for q in se); note = any(i.get('note') for q in se for i in q['items'])
    hs = c.z(48, 60); row = min(140 if note else 122, (y1-y0-hs*1.5-14)/most); need = (c.z(42, 48)*1.3+c.z(33, 28)*1.35) if note else c.z(42, 48)*1.3
    if row < need: c.stop(f'"sections" has too many rows{" with notes" if note else ""} ({most} in one section). Drop the notes, move rows to another section, or split the page.')
    fs = [(f'sections[{i+1}].items[{j+1}]', it, 'hand' if not HAN.search(it['value']) else c.T) for i, q in enumerate(se) for j, it in enumerate(q['items'])]; vs = min(c.fit(f+'.value', it['value'], vf, cw*.45, 54, 40, 1)[0] for f, it, vf in fs); ns = min(c.fit(f+'.name', it['name'], c.T, cw-width(it['value'], vf, vs)-54, c.z(46, 56), c.z(37, 44), 1)[0] for f, it, vf in fs)
    y0 += max(0, (y1-y0-hs*1.5-14-row*most)/2+(row-(need if note else ns*1.3))/2)
    for i, q in enumerate(se):
        x = x0+i*(cw+gap); s, l = c.fit(f'sections[{i+1}].name', q['name'], c.T, cw, hs, c.z(38, 46), 1); o += tx('h3', x, y0, cw, s, l, c.T, '#e6c9a2', c.z(1.3, 1.12), 'left' if n > 1 else 'center', M('fade', 420+i*140))
        if i: g += f'<path d="M{x-gap/2:.0f} {y0+10:.0f}V{y0+hs*1.5+14+row*most-10:.0f}" stroke="#c6cda9" stroke-width="1.6" opacity=".45"/>'
        for j, it in enumerate(q['items']):
            yy = y0+hs*1.5+14+j*row; f = f'sections[{i+1}].items[{j+1}]'; vf = 'hand' if not HAN.search(it['value']) else c.T; vl = it['value']; vw = width(it['value'], vf, vs)
            nl = it['name']; nw = width(it['name'], c.T, ns); lh = c.z(1.3, 1.12); by = yy+ns*(.5*lh+.36)
            o += tx('h4', x, yy, cw-vw-40, ns, nl, c.T, cr, lh, m=M('fade', 520+i*140+j*60))+tx('p', x+cw-vw-10, by-vs*.93, vw+10, vs, vl, vf, '#e6c9a2', 1.2, 'right', M('fade', 560+i*140+j*60)); g += f'<path d="M{x+nw+18:.0f} {by-6:.0f}H{x+cw-vw-18:.0f}" stroke="#d9d3b6" stroke-width="3.4" stroke-dasharray=".1 12" stroke-linecap="round" opacity=".6"/>'
            if it.get('note'): s2, l2 = c.fit(f+'.note', it['note'], c.B, cw-20, c.z(35, 30), c.z(32, 27), 1); o += tx('p', x, yy+ns*lh+2, cw, s2, l2, c.B, mu, 1.35, m=M('fade', 560+i*140+j*60))
    return c.svg(c.rough(g), 1)+o

# ---------------------------------------------------------------- 7
YARN = [('#9d6f5a', '#cba18c', '#f7ead6'), ('#74846a', '#a9b894', '#f6efd8'), ('#a5813f', '#d8ba78', '#fbf1d8'), ('#c4ad84', '#f0e3c8', '#b98469'), ('#8d6a4d', '#bf9d78', '#f7ead6'), ('#5f7058', '#8b9c79', '#f3dfae')]     # gap between stitches, stitch, pattern colour
HEART = ['.xx.xx.', 'xxxxxxx', 'xxxxxxx', '.xxxxx.', '..xxx..', '...x...']
KNIT = [lambda i, j: (abs(i)+1) % 7 <= 2, lambda i, j: (j+abs((i+6) % 12-6)) % 7 in (0, 1), lambda i, j: abs((i+7) % 14-7)+abs((j+7) % 14-7) in (0, 1, 6, 7), lambda i, j: -9 < j < 8 and 2 <= j % 10 <= 7 and 2 <= i % 10 <= 8 and HEART[j % 10-2][i % 10-2] == 'x', lambda i, j: ((i+1)//3+(j+1)//3) % 2 == 0, lambda i, j: (i % 8 in (3, 4, 5) and (j-4) % 8 == 0) or (i % 8 == 4 and (j-4) % 8 in (1, 7))]   # patterns, measured from the middle of a stage
def stitch_path(x, y, s, a=1.22): return f'M{x:.1f} {y:.1f}q{s*.62:.1f} {-s*.02:.1f} {s*a:.1f} {s*.5:.1f}q{-s*.8:.1f} {s*.1:.1f} {-s*a:.1f} {-s*.5:.1f}m0 {s:.1f}q{s*.62:.1f} {s*.02:.1f} {s*a:.1f} {-s*.5:.1f}q{-s*.8:.1f} {-s*.1:.1f} {-s*a:.1f} {s*.5:.1f}'
@layout('scarf-timeline', 'A year or a project in 3 to 6 stages: one long scarf, each stage its own pattern', dict(title='text', sub='text?', steps=('list', 3, 6, dict(when='text?', name='text', note='text?'))), 'pink')
def scarf_timeline(c, d):
    it = d['steps']; n = len(it); o, b = head(c, d, 1230); k = int(1548/14.4/n); k -= 1-k % 2; cols = k*n; S = 1548/cols; bare = not any(q.get('note') for q in it); rows = (21 if S < 14.9 else 19)+(4 if bare else 0); X = 190; H = rows*S; W0 = cols*S; Y = (b+88 if b < 300 else b+66)+(26 if bare else 0); sw = k*S; g = ''; ang = -1
    for i in range(n):
        a, l, p = YARN[i]; x = X+i*sw; key = f'{c.pre}-knit{i}'; c.defs[key] = f'<pattern id="{key}" x="{x:.1f}" y="{Y:.1f}" width="{S:.3f}" height="{S:.3f}" patternUnits="userSpaceOnUse"><path d="{stitch_path(0, 0, S)}{stitch_path(-S, 0, S)}" fill="{l}"/></pattern>'
        g += f'<rect x="{x:.1f}" y="{Y:.1f}" width="{sw+.5:.1f}" height="{H:.1f}" fill="{a}"/><rect x="{x:.1f}" y="{Y:.1f}" width="{sw+.5:.1f}" height="{H:.1f}" fill="url(#{key})"/><path d="'+''.join(stitch_path(x+u*S, Y+v*S, S) for u in range(1, k-1) for v in range(rows) if KNIT[i](u-k//2, v-rows//2))+f'" fill="{p}"/>'
        if i: g += f'<path d="M{x:.1f} {Y+2:.1f}V{Y+H-2:.1f}" stroke="#6b4c39" stroke-width="3" opacity=".2"/>'
    sh = f'{c.pre}-sh'; c.defs[sh] = f'<linearGradient id="{sh}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff8e8" stop-opacity=".34"/><stop offset=".3" stop-color="#fff8e8" stop-opacity="0"/><stop offset=".72" stop-color="#6b4c39" stop-opacity="0"/><stop offset="1" stop-color="#6b4c39" stop-opacity=".2"/></linearGradient>'
    g += f'<rect x="{X}" y="{Y:.1f}" width="{W0:.1f}" height="{H:.1f}" fill="url(#{sh})"/>'
    fr = ''.join(f'<path d="M{X+4} {Y+9+q*(H-18)/12:.0f}q-26 {(-1)**q*5} -52 {(-1)**q*3-2}" stroke="{YARN[0][q % 2]}" stroke-width="7" fill="none" stroke-linecap="round"/>' for q in range(13)); e = X+W0
    loops = ''.join(f'<path d="M{e-6:.0f} {Y+q*S*1.5+4:.0f}q22 {-2} 24 {S*.75:.0f}t-24 {S*.7:.0f}" stroke="{YARN[n-1][1]}" stroke-width="7" fill="none"/>' for q in range(int(rows/1.5)))
    nd = lambda x1, y1, x2, y2: f'<path d="M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}" stroke="#a88c64" stroke-width="17" stroke-linecap="round"/><path d="M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}" stroke="#e0c99f" stroke-width="12" stroke-linecap="round"/><path d="M{x1-2:.0f} {y1:.0f}L{x2-2:.0f} {y2:.0f}" stroke="#fbf1da" stroke-width="3" stroke-linecap="round" opacity=".7"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="14" fill="#c9a97a" stroke="#a88c64" stroke-width="1.8"/>'
    yarn = f'<path d="M{e+8:.0f} {Y+30:.0f}C{e+70:.0f} {Y-20:.0f} {e-10:.0f} {Y-60:.0f} {e-60:.0f} {Y-52:.0f}" stroke="{YARN[n-1][0]}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M{e+8:.0f} {Y+30:.0f}C{e+70:.0f} {Y-20:.0f} {e-10:.0f} {Y-60:.0f} {e-60:.0f} {Y-52:.0f}" stroke="{YARN[n-1][1]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    body = f'<g transform="rotate({ang} 960 {Y+H/2:.0f})">{fr}{g}{yarn}{nd(e+10, Y+H+34, e+16, Y-46)}{loops}</g>'; o += f'<div class="wp-lift"{M("wipe", 260)}>'+c.svg(c.rough(body), 1)+'</div>'
    gap = 30; tw = sw-gap+4; rs = twos(c, [(f'steps[{i+1}].name', q['name'], f'steps[{i+1}].note', q.get('note'), tw, 3) for i, q in enumerate(it)], None, (c.z(50, 60), c.z(38, 44))); col = ['#a66e51', '#5d7051', '#94783c', '#a17a5f', '#8c6f51', '#5d7051']; wh = 0
    ws = [c.fit(f'steps[{i+1}].when', q['when'], 'hand' if not HAN.search(q['when']) else c.T, tw, c.z(40, 52), c.z(34, 42), 1)[0] for i, q in enumerate(it) if q.get('when')]
    if ws: wh = min(ws)*1.25+4
    for i, q in enumerate(it):
        x = X+i*sw+(4 if i else -53); ty = Y+H+48
        if ty+wh+rs[i][6] > 1040: c.stop(f'"steps[{i+1}].note" runs off the bottom; shorten it or drop "sub"')
        if q.get('when'): f = 'hand' if not HAN.search(q['when']) else c.T; o += tx('p', x, ty, tw, min(ws), q['when'], f, col[i], 1.25, m=M('fade', 620+i*130))
        o += put2(c, x, ty+wh, tw, rs[i], m=M('fade', 680+i*130))
    return o+im(c, 'n-ball', 1532, max(30, Y-293), 250, m=M('sway', 80), z=2, more='filter:drop-shadow(0 9px 10px #7d694a26);')

# ---------------------------------------------------------------- 8
@layout('specimen', 'One person or one case in depth: a longer text next to a mounted picture with a fact label', dict(title='text', body=('texts', 1, 3), facts=('list', 2, 4, dict(label='text', value='text')), art='art?', image='file?', note='text?'), 'beige')
def specimen(c, d):
    X, Y, WW, HH = 137, 74, 660, 932; f = d['facts']; n = len(f); lk = max(width(q['label'], c.B, c.z(33, 28)) for q in f)+24; lw = 470; rows = []; h = 0
    for i, q in enumerate(f): s, l = c.fit(f'facts[{i+1}].value', q['value'], c.T, lw-52-lk, c.z(38, 46), c.z(33, 38), 1); c.fit(f'facts[{i+1}].label', q['label'], c.B, 190, c.z(33, 28), c.z(33, 28), 1); rows.append((q['label'], s, l)); 
    rh = c.z(54, 54); lh_ = 40+n*rh; ly = Y+HH-34-lh_; lx = X+WW-30-lw+64
    g = f'<rect x="{X}" y="{Y}" width="{WW}" height="{HH}" rx="5" fill="#fcf6e8" stroke="#d3c19f" stroke-width="1.5"/><rect x="{X+34}" y="{Y+34}" width="{WW-68}" height="{HH-68}" rx="3" fill="#d3dac1" stroke="#aeb996" stroke-width="1.4"/><ellipse cx="{X+WW/2-40}" cy="{Y+HH*.42}" rx="250" ry="330" fill="#e2e7d3" opacity=".5" filter="url(#wx{1000+c.n}-wash)"/>'; o = f'<div class="wp-lift"{M("rise", 60)}>'+c.svg(c.rough(g), 1)+'</div>'
    if d.get('art') or d.get('image'): o += c.pic('image', d, (X+34, Y+34, WW-68, HH-68), d['title'].replace('\n', ' ')) if d.get('image') else f'<div class="wp-frame" style="left:{X+34}px;top:{Y+34}px;width:{WW-68}px;height:{HH-68}px;background:none">'+c.pic('art', d, ((WW-68)/2-405, (ly-Y-34)/2-302+20, 810, 540), d['title'].replace('\n', ' '))+'</div>'
    else: k = .86; o += im(c, 'n-press', X+(WW-400*k)/2-20, Y+48, 400*k, m=M('fade', 380), z=2)
    o += f'<div class="wp-tag" style="left:{lx:.0f}px;top:{ly:.0f}px;width:{lw}px;height:{lh_}px"{M("land", 720)}><i></i>'
    for i, (a, s, l) in enumerate(rows): o += tx('p', 26, 20+i*rh, lk, c.z(33, 28), a, c.B, '#8c6f51', rh/c.z(33, 28))+tx('h4', 26+lk, 20+i*rh, lw-52-lk, s, l, c.T, INK, rh/s)
    o += '</div>'; x, w = 930, 853; ts, tl = c.fit('title', d['title'], c.T, w, c.z(90, 108), c.z(72, 84), 3, ls=-.025, title=True); th = ts*c.z(1.27, 1.08)*len(tl); ps = d['body']; nh = c.z(58, 58)+34 if d.get('note') else 0
    for s in range(c.z(40, 35), c.z(35, 29)-1, -1):
        ls = [wrap(p, c.B, s, w) for p in ps]
        if all(ls) and sum(len(l) for l in ls)*s*1.66+(len(ps)-1)*s*.62+th+52+nh <= 900: break
    else: room = int((900-th-52-nh)/(c.z(35, 29)*1.7)*w/(c.z(35, 29)*(1 if c.zh else .53))*.92); c.stop(f'"body" is too long; about {room} characters fit with this title. Shorten it or split the page.')
    bh = sum(len(l) for l in ls)*s*1.66+(len(ps)-1)*s*.62; y = max(92, 540-(th+52+bh+nh)/2); o += tx('h2', x, y, w, ts, tl, c.T, INK, c.z(1.27, 1.08), m=M('rise', 200), ls=-.025)+line2(x, y+th+12, 300, '#c39a84'); y += th+52
    for i, l in enumerate(ls): o += tx('p', x, y, w, s, l, c.B, '#6b5442', 1.66, m=M('rise', 340+i*120)); y += len(l)*s*1.66+s*.62
    if d.get('note'): ff = 'hand' if not HAN.search(d['note']) else c.T; q, l = c.fit('note', d['note'], ff, w-20, 50 if ff == 'hand' else 40, 38 if ff == 'hand' else 34, 1); o += tx('p', x, y+16, w, q, l, ff, '#a17a5f', 1.2, m=M('fade', 800), more='transform:rotate(-2deg);transform-origin:left center')
    return o

# ---------------------------------------------------------------- 9
WEA = ['rain', 'sun', 'night', 'snow']
@layout('windows', 'The same place at different times: before and after (2), or 3 to 4 situations', dict(title='text', sub='text?', link='text?', items=('list', 2, 4, dict(name='text', note='text?', weather=('one', WEA)))), 'brown')
def windows(c, d):
    it = d['items']; n = len(it); ink, sub = '#fbf1da', '#e6d2b8'; o, b = head(c, d, ink=ink, sub=sub); seq = {2: ['rain', 'sun'], 3: ['rain', 'sun', 'night'], 4: ['rain', 'sun', 'night', 'snow']}[n]
    if d.get('link') and n != 2: c.stop('"link" (the words between two windows) only works with exactly 2 items; remove it')
    if n == 2:                                                      # two big windows left and right, the title between them
        w, y = 556, 74; h = w*570/440; mw = 1646-2*w-96; mx = 960-mw/2; s, l = c.fit('title', d['title'], c.T, mw, c.z(84, 104), c.z(60, 74), 4, ls=-.025, title=True); lh = c.z(1.3, 1.08); H = s*lh*len(l); sb = c.fit('sub', d['sub'], c.B, mw, c.z(36, 31), c.z(33, 28), 3) if d.get('sub') else (0, []); H2 = sb[0]*1.5*len(sb[1])+20 if sb[1] else 0; ln = 150 if d.get('link') else 0; yy = y+h/2-(H+H2+ln)/2+10
        o = tx('h2', mx, yy, mw, s, l, c.T, ink, lh, 'center', M('rise', 80), ls=-.025)+(tx('p', mx, yy+H+20, mw, *sb, c.B, sub, 1.5, 'center', M('rise', 180)) if sb[1] else ''); yy += H+H2+38
        if d.get('link'): ff = 'hand' if not HAN.search(d['link']) else c.T; q, l = c.fit('link', d['link'], ff, mw, 54 if ff == 'hand' else 40, 34, 1); o += tx('p', mx, yy, mw, q, l, ff, '#e6c9a2', 1.25, 'center', M('fade', 620))+f'<svg class="wp-i" style="left:845px;top:{yy+q*1.25+10:.0f}px;width:230px;height:60px;z-index:3"{M("wipe", 700)} viewBox="0 0 230 60" aria-hidden="true"><path d="M6 34C60 14 130 46 218 26M194 8 220 26 198 48" fill="none" stroke="#e6c9a2" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].note', q.get('note'), w+30, 2) for i, q in enumerate(it)], None, (c.z(58, 72), c.z(44, 52)))
        for i, q in enumerate(it): x = 137+i*(1646-w); o += im(c, f'n-win-{q.get("weather") or seq[i]}', x, y, w, m=M('light', 200+i*420), more='filter:drop-shadow(0 12px 16px #3b221859);')+put2(c, x-15, y+h+18, w+30, rs[i], 'center', ink, sub, M('rise', 420+i*420))
        return o
    gap = {3: 90, 4: 48}[n]; w = min(418, (1646-gap*(n-1))/n); rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].note', q.get('note'), (1646-gap*(n-1))/n-10, 2) for i, q in enumerate(it)], None, (c.z(50, 62), c.z(40, 48))); th = max(r[6] for r in rs); h = min(w*570/440, 1004-th-24-b-30); w = h*440/570; sl = (1646-gap*(n-1))/n; y = b+30+(1004-th-24-b-30-h)/2
    for i, q in enumerate(it): x = 137+i*(sl+gap); o += im(c, f'n-win-{q.get("weather") or seq[i]}', x+(sl-w)/2, y, w, m=M('light', 200+i*200), more='filter:drop-shadow(0 12px 16px #3b221859);')+put2(c, x, y+h+24, sl, rs[i], 'center', ink, sub, M('rise', 340+i*200))
    return o

# ---------------------------------------------------------------- 10
MOT = dict(heart=['.xx.xx.', 'xxxxxxx', 'xxxxxxx', '.xxxxx.', '..xxx..', '...x...'], tree=['....x....', '...xxx...', '..xxxxx..', '...xxx...', '..xxxxx..', '.xxxxxxx.', '...xxx...', '..xxxxx..', '.xxxxxxx.', 'xxxxxxxxx', '....w....', '....w....'], house=['.....x.....', '....xxx....', '...xxxxx...', '..xxxxxxx..', '.xxxxxxxxx.', '.wwwwwwwww.', '.ww.www.ww.', '.ww.www.ww.', '.wwwwwwwww.', '.wwww.wwww.', '.wwww.wwww.', '.wwww.wwww.'],
 flower=['..x.x..', '.xxxxx.', '..xhx..', '.xxxxx.', '..x.x..', '...g...', '.g.g...', '..gg.g.', '...gg..', '...g...', '...g...', '...g...'], bird=['..xx.....', '.xxxx....', 'hxxxxx...', '..xxxxxx.', '..xxxxxxx', '...xxxx..', '....w....', '....w....'])
CC = dict(rose='#a9684f', sage='#6d8060', honey='#b48f4a', wood='#8f6f4e', faint='#cbb793')
def stitch(m, x, y, s, main, alt='#8f6f4e'):
    out = {}
    for j, row in enumerate(MOT[m]):
        for i, ch in enumerate(row):
            if ch != '.': out.setdefault(dict(x=main, w=alt, h=CC['honey'], g=CC['sage'])[ch], []).append((x+i*s, y+j*s))
    return ''.join(f'<path d="'+''.join(f'M{a+s*.12:.1f} {b+s*.12:.1f}l{s*.76:.1f} {s*.76:.1f}m0 {-s*.76:.1f}l{-s*.76:.1f} {s*.76:.1f}' for a, b in v)+f'" stroke="{col}" stroke-width="{s*.27:.1f}" stroke-linecap="round" fill="none"/>' for col, v in out.items())
@layout('sampler-table', 'A comparison table or skills matrix: ticks are stitched hearts, cells may also hold short text', dict(title='text', sub='text?', columns=('texts', 2, 6), rows=('list', 2, 7, dict(name='text', cells='cells')), corner='text?', highlight='text?'), 'sage')
def sampler_table(c, d):
    """cells: true = stitched heart, false = a small dash, or a short text."""
    co, ro = d['columns'], d['rows']; m, n = len(co), len(ro); o, b = head(c, d); X, Y, WW = 137, b+38, 1646; HH = 1010-Y; band = 118; s = 7.6; names = [q['name'] for q in ro]
    for i, q in enumerate(ro):
        if len(q['cells']) != m: c.stop(f'rows[{i+1}] ("{q["name"]}") has {len(q["cells"])} cells but there are {m} columns; they must match')
    hl = [x.strip() for x in co].index(d['highlight'].strip()) if d.get('highlight') and d['highlight'].strip() in [x.strip() for x in co] else -1
    if d.get('highlight') and hl < 0: c.stop(f'"highlight" is "{d["highlight"]}"; write one of the column names: '+', '.join(co))
    big = m <= 4 and n <= 4 and all(isinstance(x, str) for q in ro for x in q['cells'])      # a small table of figures: larger type
    ns = min(c.fit(f'rows[{i+1}].name', x, c.T, 380, c.z(46, 56), c.z(38, 46), 1)[0] for i, x in enumerate(names)); nw = max(230, max(width(x, c.T, ns) for x in names)+50); tx0 = X+74; cw = (WW-148-nw)/m; top = Y+band+26; hh = 74; rh = (Y+HH-44-top-hh)/n
    if rh < 58: c.stop(f'"rows" has {n} entries; with this title about {int((Y+HH-44-top-hh)/58)} fit. Drop "sub", merge rows or split the page.')
    fr = ''.join(f'M{X+8+i*9} {Y+2}v-13M{X+8+i*9} {Y+HH-2}v13' for i in range(int((WW-8)/9))); cl = c.tex('linen')
    g = f'<path d="{fr}" stroke="#cfbb96" stroke-width="2.4" fill="none"/><rect x="{X}" y="{Y}" width="{WW}" height="{HH}" rx="3" fill="#f8f0de" stroke="#c9b48d" stroke-width="1.6" filter="{c.wob()}"/><rect x="{X+2}" y="{Y+2}" width="{WW-4}" height="{HH-4}" fill="{cl}" opacity=".3"/>'; i_ = f'{c.pre}-weave'; c.defs[i_] = f'<pattern id="{i_}" width="7.6" height="7.6" patternUnits="userSpaceOnUse"><path d="M0 0H7.6M0 0V7.6" stroke="#b99f74" stroke-width="1" opacity=".2"/></pattern>'; g += f'<rect x="{X}" y="{Y}" width="{WW}" height="{HH}" fill="url(#{i_})"/>'
    seq = ['tree', 'house', 'flower', 'bird', 'heart', 'house', 'tree', 'flower', 'heart', 'bird', 'house', 'tree']; cols = [CC['sage'], CC['rose'], CC['rose'], CC['honey'], CC['rose'], CC['honey'], CC['sage'], CC['honey'], CC['rose'], CC['sage'], CC['rose'], CC['sage']]; alts = ['#8f6f4e', '#b48f4a', '', '', '', '#a9684f', '#8f6f4e', '', '', '', '#8f6f4e', '#8f6f4e']; total = sum(len(MOT[q][0]) for q in seq)*s; sp = (WW-148-total)/(len(seq)-1); x = tx0
    for q, col, al in zip(seq, cols, alts): w = len(MOT[q][0])*s; h = len(MOT[q])*s; g += stitch(q, x, Y+20+(12*s-h if q in ('bird', 'heart') and 0 else (12*s-h)*(.42 if q in ('bird', 'heart') else 1)), s, col, al or '#8f6f4e'); x += w+sp
    run = ''.join(f'M{tx0+i*15.2:.1f} {Y+band}l5.6 5.6m0-5.6l-5.6 5.6' for i in range(int((WW-148)/15.2)+1)); g += f'<path d="{run}" stroke="#6d8060" stroke-width="2.2" stroke-linecap="round" fill="none"/>'
    hs = min(c.fit(f'columns[{j+1}]', q, c.T, cw-20, c.z(42, 50), c.z(34, 40), 1)[0] for j, q in enumerate(co)); t = ''
    if d.get('corner'): q, l = c.fit('corner', d['corner'], c.B, nw-30, c.z(33, 28), c.z(30, 26), 1); t += tx('p', tx0, top, nw, q, l, c.B, '#8c6f51', hh/q)
    for j, q in enumerate(co): t += tx('h4', tx0+nw+j*cw, top, cw, hs, q, c.T, '#5d7051', hh/hs, 'center', M('fade', 260+j*60))
    if hl >= 0: g += f'<rect x="{tx0+nw+hl*cw+8:.0f}" y="{top-6:.0f}" width="{cw-16:.0f}" height="{hh+n*rh+8:.0f}" rx="16" fill="#e9b58f" opacity=".34"/><rect x="{tx0+nw+hl*cw+8:.0f}" y="{top-6:.0f}" width="{cw-16:.0f}" height="{hh+n*rh+8:.0f}" rx="16" fill="none" stroke="#c8785a" stroke-width="3" stroke-dasharray="11 8" opacity=".8"/>'
    hk = max(5.2, min(8.4, rh*.62/6)); cs = [x for q in ro for x in q['cells'] if isinstance(x, str)]; csz = min([c.fit(f'rows[].cells "{x}"', x, c.T if big else c.B, cw-24, (c.z(56, 62) if big else c.z(38, 32)), c.z(33, 27), 1)[0] for x in cs] or [0])
    for i, q in enumerate(ro):
        y = top+hh+i*rh; g += f'<path d="M{tx0} {y:.0f}H{X+WW-74}" stroke="#b79a78" stroke-width="2.2" stroke-dasharray="11 7" opacity=".62"/>'; t += tx('h3', tx0, y, nw, ns, q['name'], c.T, INK, rh/ns, m=M('fade', 340+i*80))
        for j, v in enumerate(q['cells']):
            cx, cy = tx0+nw+j*cw+cw/2, y+rh/2
            if v is True: g += f'<g{M("land", 460+i*80+j*50)} style="transform-box:fill-box;transform-origin:center">'+stitch('heart', cx-3.5*hk, cy-2.8*hk, hk, [CC['rose'], CC['honey'], CC['sage']][0])+'</g>'
            elif v is False: g += f'<path d="M{cx-13:.0f} {cy:.0f}h26" stroke="{CC["faint"]}" stroke-width="3.6" stroke-linecap="round"/>'
            else: t += tx('p', tx0+nw+j*cw, y, cw, csz*(1.12 if j == hl and width(v, c.T if big else c.B, csz*1.12) < cw-20 else 1), v, c.T if big else c.B, '#a2482c' if j == hl else BODY, rh/csz/(1.12 if j == hl and width(v, c.T if big else c.B, csz*1.12) < cw-20 else 1), 'center', M('fade', 460+i*80+j*50))
    return o+f'<div class="wp-lift"{M("rise", 120)}>'+c.svg(g, 1)+'</div>'+t
