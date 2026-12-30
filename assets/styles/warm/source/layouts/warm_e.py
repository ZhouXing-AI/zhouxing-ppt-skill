# -*- coding: utf-8 -*-
"""Ten more flexible Warm layouts (pages 80–89). Same rules as layouts.py: content in, positions worked out here."""
import calendar as cal
from warm_core import *
from warm_a import two, twos, put2, shot
from warm_b import tint, grad, panel, hf
from warm_c import full, same
from warm_d import samet, rz, lift, CLAY
import warm_core as W_
BASE = {'tea': .858, 'letter': .907, 'bouquet': .938, 'lamplight': .927, 'window': .887, 'kindness': .9, 'reading': .91, 'candle': .877, 'garden': .812, 'breakfast': .887, 'teapot': .863, 'knitting': .833, 'journal': .82, 'picnic': .863, 'radio': .93, 'clock': .965, 'baking': .887, 'fruit': .87, 'parcel': .853, 'winter': .86, 'birdhouse': .792, 'rain': .825, 'wildflowers': .877, 'memories': .902, 'cake': .877, 'telephone': .877, 'soup': .88, 'door': .87, 'cat': .88, 'guitar': .88}      # where each theme picture stands, as a share of its height
def foot(a): return BASE.get(a.replace('warm-', ''), .88)
HILL = '<path d="M0 772C260 690 520 742 860 726S1500 648 1920 716V1080H0Z" fill="#d6dec1"/><path d="M0 912C320 850 700 900 1120 884S1660 852 1920 880V1080H0Z" fill="#bfcaa4"/>'
def turn(z, x, y, a, m, body, sh='0 9px 9px #6b4d3830'): return f'<div class="wp-full" style="z-index:{z};transform-origin:{x:.0f}px {y:.0f}px;transform:rotate({a:g}deg);filter:drop-shadow({sh})"{m}>{body}</div>'
DEEP = {'clay': '#!d6400f', 'moss': '#!2f6a2c'}
def deep(d, f, o=.66): return f'<path d="{d}" fill="{DEEP[f]}" opacity="{o}"/>' if f in DEEP else ''       # white words sit on this: it keeps the watercolour but darkens it enough to read
def dots(d, col='#8d6b45', w=4.6, gap=11): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray=".1 {gap}"/>'

# ---------------------------------------------------------------- 80
@layout('signpost', 'Three to six directions to choose from: who should go where, which choice leads to what', dict(title='text', items=('list', 3, 6, dict(name='text', note='text?'))), 'sage')
def signpost(c, d):
    it = d['items']; n = len(it); px, gy = 1124, 1006; side = {3: 'RLR', 4: 'RLRL', 5: 'RRLRL', 6: 'RRLRLL'}[n]; H = {3: 168, 4: 154, 5: 136, 6: 128}[n]
    s, l = c.fit('title', d['title'], c.T, 760, c.z(100, 118), c.z(66, 78), 3, 400, c.z(1.24, 1.06), -.025, True); lh = c.z(1.24, 1.06); o = tx('h2', 137, 96, 780, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025); b = 96+s*lh*len(l)
    y0, y9 = (112, 862-H) if n < 6 else (92, 892-H); k0 = side.index('L'); ys = [y0+(y9-y0)*i/(n-1) for i in range(n)]
    if ys[k0] < b+36: ys = [y0+(b+36-y0)*i/k0 for i in range(k0)]+[b+36+(y9-b-36)*i/(n-1-k0) for i in range(n-k0)]
    mx = 1783-px; rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].note', q.get('note'), mx-172, 1) for i, q in enumerate(it)], H-(14 if n < 6 else 10), (c.z(56, 66) if n < 5 else c.z(48, 56) if n < 6 else c.z(46, 52), c.z(38, 44)))
    o = c.svg(rz(c, HILL), 0)+im(c, 'n-cot-rose', 196, 612, 190, m=M('fade', 200), z=1)+im(c, 'n-cot-honey', 372, 664, 124, m=M('fade', 260), z=1)+im(c, 'n-post', px-66, 20, 132, 1010, M('fade', 60), 1, 'filter:drop-shadow(0 12px 10px #5f6d5638);')+o; cl = ['honey', 'rose', 'linen', 'sage', 'bread', 'rose']; bird = 0
    for i, (q, r) in enumerate(zip(it, rs)):
        R_ = side[i] == 'R'; f = 1 if R_ else -1; tw = max(width(q['name'], c.T, r[0]), max((width(t, c.B, r[3]) for t in r[4]), default=0)); w = min(max(tw+172, 430), mx); y = ys[i]; x0 = px-54*f; x1 = px+w*f; e = 58; fill = tint(c, cl[i], f'b{i}', min(x0, x1), y, 780, 420)
        g = f'<path d="M{x0+9*f} {y}H{x1-e*f:.0f}L{x1:.0f} {y+H/2}L{x1-e*f:.0f} {y+H}H{x0+9*f}Q{x0} {y+H} {x0} {y+H-9}V{y+9}Q{x0} {y} {x0+9*f} {y}Z" fill="{fill}" stroke="#7d5f3f" stroke-width="2.8" stroke-linejoin="round"/><path d="M{x0+20*f} {y+11}H{x1-(e+14)*f:.0f}" stroke="#fff6e0" stroke-width="5" stroke-linecap="round" opacity=".6"/><path d="M{x0+20*f} {y+H-9}H{x1-(e+12)*f:.0f}" stroke="#7d5f3f" stroke-width="3" stroke-linecap="round" opacity=".2"/>'+''.join(f'<circle cx="{px}" cy="{y+H*t:.0f}" r="7.5" fill="#cdb48c" stroke="#6b4d38" stroke-width="2.4"/>' for t in (.24, .76))
        bird = bird or w-210; tx0 = px+56 if R_ else x1+e+14; tw_ = w-e-70; o += turn(3+i, px, y+H/2, (-1.6, 1.4, 1.1, -1.2, 1.3, -1)[i], M('swing', 240+i*150), c.svg(c.rough(g), 1)+put2(c, tx0, y+(H-r[6])/2-(3 if r[4] else 0), tw_, r, 'left' if R_ else 'right', sub='#5c4634'))
    return o+''.join(im(c, f'n-sp{j}', px+dx, 1052-w*688/600, w, m=M('rise', 500+k*60), z=12) for k, (j, dx, w) in enumerate(((2, -214, 158), (1, -104, 150), (4, 6, 156), (3, 122, 128))))+('' if ys[0] < 106 else im(c, 'n-bird-sage', px+bird, ys[0]-(bird+62)*.028-102, 124, m=M('land', 900), z=12, more='transform:scaleX(-1);'))

# ---------------------------------------------------------------- 81
@layout('magnifier', 'One passage (a letter, a review, an interview) with its most important words under a magnifying glass', dict(title='text', before='text?', focus='text', after='text?', source='text?'), 'pink')
def magnifier(c, d):
    """`before` + `focus` + `after` read as one passage from left to right; `focus` is what the glass enlarges, so keep it to a few words."""
    if not d.get('before') and not d.get('after'): c.stop('"before" or "after" is needed: the glass must have a passage to look at')
    o, b = head(c, d, lines=1); X, Y, W = 104, max(b+44, 270), 1712; HH = 1010-Y; cx, cy, k = 960, Y+HH*.52, min(1.14, HH/2/300); R_ = 262*k; w = 446; lh = c.z(1.72, 1.6); big, small = c.z(54, 43), c.z(37, 30); rmax = lambda s: int((HH-70)/(s*lh))
    for s in range(big, small-1, -1):
        A, Z = (wrap(d.get(f) or '', c.B, s, w) for f in ('before', 'after')); m = rmax(s)-(1 if d.get('source') else 0)
        if A is not None and Z is not None and len(A) <= m-1 and len(Z) <= m-(2 if d.get('before') else 0): break
    else: c.fit('before' if len(A or []) > len(Z or []) else 'after', (d.get('before') if len(A or []) > len(Z or []) else d.get('after')), c.B, w, small, small, m-2, None, lh)
    st = s*lh; m = rmax(s); y0 = Y+(HH-m*st)/2; g = panel(X, Y, W, HH, '#fcf6e8', '#d3c19f', 7, 2)+''.join(f'<path d="M{X+40} {y0+st*(i+.5)+s*.60:.1f}H{X+W-40}" stroke="#d9b9a6" stroke-width="1.8" opacity=".62"/>' for i in range(m))
    o += lift(1, M('rise', 140), c.svg(c.rough(g), 1)); col = '#5c4634'
    if A: o += tx('p', X+66, y0, w+8, s, A, c.B, col, lh, m=M('fade', 320))
    if Z: r0 = m-len(Z)-(1 if d.get('source') else 0); o += tx('p', X+W-66-w, y0+r0*st, w+8, s, Z, c.B, col, lh, m=M('fade', 900))
    if d.get('source'): q, t = c.fit('source', d['source'], hf(c, d['source']), w, c.z(38, 42), c.z(32, 32), 1); o += tx('p', X+W-66-w, y0+(m-1)*st, w, q, t, hf(c, d['source']), CLAY, st/q, 'right', M('fade', 1000))
    f, ln = c.fit('focus', d['focus'], c.T, R_*1.52, c.z(176, 190), c.z(62, 70), 3, R_*1.18, c.z(1.16, 1), -.02, True); lh = c.z(1.16, 1)
    return o+f'<div class="wp-full" style="z-index:5;transform-origin:{cx}px {cy:.0f}px;filter:drop-shadow(0 20px 20px #6b4d3844)"{M("grow", 520)}>'+im(c, 'n-lens', cx-520*k, cy-300*k, 860*k, z=1)+tx('h3', cx-R_, cy-f*lh*len(ln)/2, 2*R_, f, ln, c.T, '#a2583f', lh, 'center', ls=-.02, more='z-index:2')+'</div>'

# ---------------------------------------------------------------- 82
@layout('day-clock', 'One day around a clock: four to eight moments, each beside its own hour', dict(title='text', sub='text?', items=('list', 4, 8, dict(time='text', name='text', note='text?'))), 'cream')
def day_clock(c, d):
    """`time` is like 9:00 or 18:30, or 9:00 am and 6:30 pm, in order. Each moment is placed at its hour; the coloured slices show how long it lasts."""
    it = d['items']; n = len(it); T = []
    for i, q in enumerate(it):
        m = re.fullmatch(r'(\d{1,2})[:：](\d{2})(?:\s*([ap])\.?m\.?)?', q['time'].strip().lower()); hr = int(m[1]) if m else 99; pm = m and m[3]
        if not m or hr > (12 if pm else 24) or int(m[2]) > 59 or (pm and not hr): c.stop(f'"items[{i+1}].time" is "{q["time"]}"; write it like 9:00 or 18:30, or 9:00 am and 6:30 pm')
        T.append((hr % 12+(12 if pm == 'p' else 0) if pm else hr)*60+int(m[2]))
        if i and T[i] <= T[i-1]: c.stop(f'"items[{i+1}].time" ({q["time"]}) is not later than the one before it; keep the day in order')
    k = 1.1; cx, cy = 960, 566; pt = lambda a, q: (cx+q*math.sin(a), cy-q*math.cos(a)); r = 296*k; an = [t/720*2*math.pi for t in T]; cl = ['#cf9b84', '#dcbd76', '#a9b98f', '#c3896c', '#9db4a4', '#d9b9a6', '#c6b08d', '#93a27f']
    s, l = c.fit('title', d['title'], c.T, 500, c.z(100, 118), c.z(62, 74), 3, 380, c.z(1.24, 1.06), -.025, True); lh = c.z(1.24, 1.06); o = tx('h2', 137, 96, 520, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025); b = 96+s*lh*len(l)
    if d.get('sub'): q, m = c.fit('sub', d['sub'], c.B, 440, c.z(37, 32), c.z(33, 28), 2); o += tx('p', 137, b+14, 460, q, m, c.B, SUB, 1.5, m=M('rise', 170)); b += 14+q*1.5*len(m)
    sd = {1: [], -1: []}
    for i, a in enumerate(an): sd[1 if 0 < math.sin(a) or (abs(math.sin(a)) < 1e-9 and len(sd[1]) <= len(sd[-1])) else -1].append(i)
    for s in (1, -1):
        while len(sd[s]) > max(4, math.ceil(n/2)) or len(sd[s])-len(sd[-s]) > 1: q = min(sd[s], key=lambda i: abs(math.sin(an[i]))); sd[s].remove(q); sd[-s].append(q)
    W_ = 352; tops = {-1: b+34, 1: 96}; mr = max(len(v) for v in sd.values()); rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].note', q.get('note'), W_, 2 if mr < 4 else 1) for i, q in enumerate(it)], None, (c.z(58, 66) if mr < 4 else c.z(46, 52), c.z(38, 42))); ts = 66 if mr < 4 else 54
    wh = {i: ts*1.08+rs[i][6] for i in range(n)}
    if any(sum(wh[i] for i in v)+14*(len(v)-1) > 1016-tops[s] for s, v in sd.items()): c.stop('the notes are too long for this many moments; shorten them or leave some out')
    num = ''.join(f'<text x="{pt(h*math.pi/6, r*.75)[0]:.1f}" y="{pt(h*math.pi/6, r*.75)[1]+(28 if h % 3 == 0 else 19):.1f}" text-anchor="middle" font-family="WarmHand" font-size="{80 if h % 3 == 0 else 56}" fill="#6b4d38">{h}</text>' for h in range(1, 13))
    h0, m0 = an[0], (T[0] % 60)/60*2*math.pi; hand = lambda a, q, w, f: f'<path d="M{pt(a+math.pi, 34)[0]:.1f} {pt(a+math.pi, 34)[1]:.1f}L{pt(a, q)[0]:.1f} {pt(a, q)[1]:.1f}" stroke="#4d382c" stroke-width="{w+3}" stroke-linecap="round"/><path d="M{pt(a+math.pi, 34)[0]:.1f} {pt(a+math.pi, 34)[1]:.1f}L{pt(a, q)[0]:.1f} {pt(a, q)[1]:.1f}" stroke="{f}" stroke-width="{w}" stroke-linecap="round"/>'
    g2 = num+hand(m0, r*.62, 12, '#6b4d38')+hand(h0, r*.44, 18, '#6b4d38')+f'<circle cx="{cx}" cy="{cy}" r="17" fill="#c3896c" stroke="#4d382c" stroke-width="3"/>'; o += im(c, 'n-clock', cx-400*k, cy-440*k, 800*k, m=M('fade', 60), z=1, more='filter:drop-shadow(0 18px 20px #6b4d3838);')+im(c, 'n-cot-rose', cx-48, cy+44, 96, m=M('fade', 300), z=2)+c.svg(g2, 3); bead = ''; place = {}
    for s, v in sd.items():
        v.sort(key=lambda i: pt(an[i], 1)[1]); y = []; gap = max(14, min(44, (1016-tops[s]-sum(wh[i] for i in v))/max(1, len(v)-1)))
        for i in v: want = pt(an[i], 328*k)[1]-wh[i]*.36; y.append(max(want, y[-1]+wh[v[len(y)-1]]+gap if y else tops[s]))
        lim = 1016
        for j in range(len(v)-1, -1, -1): y[j] = min(y[j], lim-wh[v[j]]); lim = y[j]-gap
        for i, yy in zip(v, y): place[i] = (s, yy)
    far = any(abs(yy+ts*.56-pt(an[i], 328*k)[1]) > 128 or s*math.sin(an[i]) < -.2 for i, (s, yy) in place.items())      # labels pushed far from their hour: a dot of the same colour instead of a long line
    for i, (s, yy) in place.items():
        t0 = 360+i*130; (dx, dy) = pt(an[i], 328*k); ex = cx+s*(328*k+72); ty = yy+ts*.56; x = ex+s*22 if s > 0 else ex-22-W_; al = 'left' if s > 0 else 'right'; tw = width(q_ := it[i]['time'].replace('：', ':'), 'hand', ts); bead += f'<g{M("fade", t0)}>'+(f'<circle cx="{x+s*(tw+32)+(0 if s > 0 else W_)+s*4:.0f}" cy="{ty:.0f}" r="13" fill="{cl[i]}" stroke="#6b4d38" stroke-width="2.6"/>' if far else dots(f'M{dx:.0f} {dy:.0f}Q{(dx+ex)/2+s*18:.0f} {dy:.0f} {ex:.0f} {ty:.0f}'))+f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="18" fill="{cl[i]}" stroke="#6b4d38" stroke-width="3"/><circle cx="{dx-4:.1f}" cy="{dy-5:.1f}" r="4" fill="#fff8e6" opacity=".8"/></g>'
        o += tx('p', x, yy, W_, ts, q_, 'hand', '#a2583f', 1.08, al, M('fade', t0+80))+put2(c, x, yy+ts*1.08, W_, rs[i], al, m=M('fade', t0+120))
    return o+c.svg(bead, 3)

# ---------------------------------------------------------------- 83
@layout('wallpaper', 'Before and after: the old wallpaper peels away and shows the new one', dict(title='text', sides=('list', 2, 2, dict(label='text', text='text', art='art?', image='file?'))), 'cream')
def wallpaper(c, d):
    """First side: before. Second side: after. With `image` on both sides it is a photo comparison and the words sit on paper labels."""
    sd = d['sides']; pics = [bool(q.get('image')) for q in sd]
    if any(pics) and not all(pics): c.stop('use "image" on both sides or on neither')
    e0, e1 = 1096, 872; mid = lambda y: e0+(e1-e0)*y/1080; R = random.Random(8); dz = lambda x, y, k, a, p, m: f'<g transform="translate({x:.0f} {y:.0f}) scale({k}) rotate({a:.0f})">'+''.join(f'<path d="M0-5Q-10-22 0-33Q10-22 0-5Z" fill="{p}" transform="rotate({j*45})"/>' for j in range(8))+f'<circle r="7.5" fill="{m}"/></g>'
    old = '<rect width="1920" height="1080" fill="#!f3e6cc"/>'+''.join(f'<rect x="{x}" width="46" height="1080" fill="#!ebdab9" opacity=".7"/>' for x in range(0, 1920, 112)); new = '<rect width="1920" height="1080" fill="#!d3e6b6"/>'+''.join(f'<rect x="{x}" width="46" height="1080" fill="#!c5dca3" opacity=".7"/>' for x in range(20, 1920, 112))
    od_ = ''.join(dz(x+(56 if j % 2 else 0)+79, y, .66, R.uniform(0, 40), '#!e2c596', '#!cfa973') for j, y in enumerate(range(60, 1080, 132)) for x in range(0, 1120, 112)); nd_ = ''.join(dz(x+(56 if j % 2 else 0)+99, y, .82, R.uniform(0, 40), '#!fffdf4', '#!f5bd4f') for j, y in enumerate(range(60, 1080, 132)) for x in range(784, 1920, 112))
    c.defs[f'{c.pre}-mb'] = f'<filter id="{c.pre}-mb" filterUnits="userSpaceOnUse" x="-100" y="-100" width="2120" height="1280"><feGaussianBlur stdDeviation="20"/></filter>'
    def quiet(g, key, boxes): c.defs[f'{c.pre}-{key}'] = f'<mask id="{c.pre}-{key}" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><rect width="1920" height="1080" fill="#!ffffff"/><g filter="url(#{c.pre}-mb)">'+''.join(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="40" fill="#!000000"/>' for x, y, w, h in boxes)+'</g></mask>'; return f'<g mask="url(#{c.pre}-{key})">{g}</g>'       # the pattern fades out behind words
    s, l = c.fit('title', d['title'], c.T, 800, c.z(86, 100), c.z(60, 70), 2, 230, c.z(1.25, 1.08), -.025, True); lt = c.z(1.25, 1.08); lh = c.z(1.3, 1.12); rows = [(f'sides[{i+1}].text', q['text']) for i, q in enumerate(sd)]; xs = ((137, 690), (1118, 665)); q_ = min(c.fit(f'sides[{i+1}].label', q['label'], c.T, 420, c.z(48, 56), c.z(38, 44), 1)[0] for i, q in enumerate(sd))
    fs, fl = samet(c, rows, 660, c.z(92, 106), c.z(56, 66), 3, 380, lh); hh = max(len(t) for t in fl)*fs*lh; y = 944-hh; tb = [(xs[i][0]-34, y-q_*1.5-56, max(max(width(t, c.T, fs) for t in fl[i]), width(q['label'], c.T, q_)+56)+68, hh+q_*1.5+86) for i, q in enumerate(sd)]; old += quiet(od_, 'mk0', [(103, 84, max(width(t, c.T, s, -.025) for t in l)+68, s*lt*len(l)+36), tb[0]]); new += quiet(nd_, 'mk1', [tb[1]])
    poly = lambda dx=0: f'M0 0H{e0+dx}Q{(e0+e1)/2+dx+30:.0f} 540 {e1+dx} 1080H0Z'; o = ''
    if all(pics): o += c.pic('sides[2]', sd[1], (0, 0, 1920, 1080), sd[1]['label']).replace('class="wp-photo" style="', 'class="wp-photo" style="z-index:0;border-radius:0;')
    else: o += c.svg(new, 0)
    sh = f'<path d="M{e0+20} -10Q{(e0+e1)/2+110:.0f} 540 {e1+96} 1090L{e1-60} 1090L{e0-60} -10Z" fill="#!3d4a22" opacity=".34" filter="url(#{c.pre}-soft)"/>'; c.defs[f'{c.pre}-soft'] = f'<filter id="{c.pre}-soft" x="-30%" y="-10%" width="160%" height="120%"><feGaussianBlur stdDeviation="22"/></filter>'; o += c.svg(sh, 0)
    if all(pics): o += f'<div class="wp-full" style="z-index:1;clip-path:path(\'{poly(-30)}\')"{M("wipe", 100)}>'+c.pic('sides[1]', sd[0], (0, 0, 1150, 1080), sd[0]['label']).replace('class="wp-photo" style="', 'class="wp-photo" style="border-radius:0;')+'</div>'
    else: c.defs[f'{c.pre}-old'] = f'<clipPath id="{c.pre}-old"><path d="{poly(-30)}"/></clipPath>'; o += c.svg(f'<g clip-path="url(#{c.pre}-old)">{old}</g>', 1)
    rl = grad(c, 'roll', f'<linearGradient id="ID" gradientUnits="userSpaceOnUse" x1="{(e0+e1)/2-104:.0f}" y1="520" x2="{(e0+e1)/2+42:.0f}" y2="550"><stop offset="0" stop-color="#!d9bd8d"/><stop offset=".16" stop-color="#!f3e2c2"/><stop offset=".46" stop-color="#!fffaf0"/><stop offset=".78" stop-color="#!ecd6b0"/><stop offset="1" stop-color="#!c49f6c"/></linearGradient>')
    o += lift(2, M('fade', 160), c.svg(rz(c, f'<path d="M{e0-74} -20Q{(e0+e1)/2-84:.0f} 540 {e1-118} 1100H{e1+44}Q{(e0+e1)/2+62:.0f} 540 {e0+12} -20Z" fill="{rl}" stroke="#!b08a58" stroke-width="2.4"/>'), 1))
    if all(pics):
        fs, fl = samet(c, rows, 560, c.z(56, 66), c.z(38, 44), 2, None, lh); H = max(len(t) for t in fl)*fs*lh+q_*1.4+62
        for i, (q, t) in enumerate(zip(sd, fl)): w = max(max(width(x, c.T, fs) for x in t), width(q['label'], c.T, q_))+84; x = 96 if i == 0 else 1824-w; y = 1000-H; o += f'<div class="wp-tag" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{H:.0f}px;z-index:4"{M("rise", 400+i*240)}><i></i></div>'+tx('p', x+42, y+26, w-60, q_, q['label'], c.T, CLAY if i == 0 else '#5d7051', 1.4, m=M('fade', 480+i*240), more='z-index:5')+tx('h3', x+42, y+30+q_*1.4, w-60, fs, t, c.T, INK, lh, m=M('fade', 520+i*240), more='z-index:5')
        w = max(width(t, c.T, s, -.025) for t in l)+84; H = s*lt*len(l)+44; return o+f'<div class="wp-tag" style="left:96px;top:80px;width:{w:.0f}px;height:{H:.0f}px;z-index:4"{M("rise", 80)}><i></i></div>'+tx('h2', 138, 100, w-60, s, l, c.T, INK, lt, m=M('rise', 120), ls=-.025, more='z-index:5')
    o += tx('h2', 137, 102, 820, s, l, c.T, INK, lt, m=M('rise', 80), ls=-.025, more='z-index:4')
    for i, (q, t) in enumerate(zip(sd, fl)):
        x, w = xs[i]; t0 = 420+i*420; lw = width(q['label'], c.T, q_)+56; o += f'<div style="position:absolute;z-index:4;left:{x}px;top:{y-q_*1.5-34:.0f}px;width:{lw:.0f}px;height:{q_*1.5:.0f}px;border-radius:{q_:.0f}px;background:{"#!b0643a" if i == 0 else "#!4a8a34"}"{M("fade", t0)}></div>'+tx('p', x+28, y-q_*1.5-34, lw-40, q_, q['label'], c.T, '#fffaf0', 1.5, m=M('fade', t0), more='z-index:5')+tx('h3', x, y, w+10, fs, t, c.T, INK, lh, m=M('rise', t0+60), more='z-index:4')
        if q.get('art'):                                                                # the picture stands on a wall shelf
            sy = y-q_*1.5-34-66; h = min((sy-(70 if i else 102+s*lt*len(l)+30))/.80, 520 if i else 300); w_ = h*1.5
            if h < 190: c.stop(f'there is no room for "sides[{i+1}].art" above the words; use a one-line title and at most two short lines of "text", or leave the picture out')
            sw = min(w_*.92, 620); mx = 1800-sw/2 if i else 137+sw/2; o += lift(4, M('fade', t0), c.svg(c.rough(''.join(f'<path d="M{mx+q2*sw*.34-9:.0f} {sy+20:.0f}h18v26q-9 12-18 0Z" fill="#a5805a" stroke="#6b4d38" stroke-width="2"/>' for q2 in (-1, 1))+f'<rect x="{mx-sw/2:.0f}" y="{sy:.0f}" width="{sw:.0f}" height="24" rx="5" fill="{tint(c, "wood", f"sh{i}", mx-sw/2, sy-100, 640, 300)}" stroke="#7d5f3f" stroke-width="2.4"/>'), 1))+f'<div style="position:absolute;z-index:5;left:{mx-w_/2:.0f}px;top:{sy-h*foot(q["art"])+3:.0f}px;width:{w_:.0f}px;height:{h:.0f}px"{M("rise", t0+160)}>'+c.pic(f'sides[{i+1}]', q, (0, 0, w_, h), q['label'])+'</div>'
    return o

# ---------------------------------------------------------------- 84
@layout('lighthouse', 'A mission or promise in one sentence, written in the beam of a lighthouse', dict(title='text', kicker='text?', sub='text?'), 'green')
def lighthouse(c, d):
    br = d.get('paper') == 'brown'; top, low, sea, deep = ('#!4a2416', '#!a35c3c', '#!5d2f1e', '#!3d1c10') if br else ('#!1f3d2f', '#!4f7a56', '#!24503f', '#!16352a'); sk = grad(c, 'sky', f'<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{low}"/></linearGradient>'); se = grad(c, 'sea', f'<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sea}"/><stop offset="1" stop-color="{deep}"/></linearGradient>')
    k = .97; X, Y = -6, 118; lx, ly = X+300*k, Y+246*k; bm = grad(c, 'beam', f'<linearGradient id="ID" gradientUnits="userSpaceOnUse" x1="{lx:.0f}" y1="0" x2="1920" y2="0"><stop offset="0" stop-color="#!fffbe8"/><stop offset=".45" stop-color="#!fdefc0"/><stop offset="1" stop-color="#!f9dc93"/></linearGradient>'); hl = grad(c, 'halo', f'<radialGradient id="ID" gradientUnits="userSpaceOnUse" cx="{lx:.0f}" cy="{ly:.0f}" r="330"><stop offset="0" stop-color="#!ffe9a8" stop-opacity=".75"/><stop offset=".5" stop-color="#!ffe9a8" stop-opacity=".2"/><stop offset="1" stop-color="#!ffe9a8" stop-opacity="0"/></radialGradient>')
    c.defs[f'{c.pre}-soft'] = f'<filter id="{c.pre}-soft" filterUnits="userSpaceOnUse" x="0" y="-200" width="2100" height="1500"><feGaussianBlur stdDeviation="26"/></filter>'; R = random.Random(12); wave = lambda y, a, p: f'M0 {y}'+''.join(f'q{p/4:.0f} {-a} {p/2:.0f} 0t{p/2:.0f} 0' for _ in range(int(1920/p)+1))+'V1080H0Z'; T_, B_ = 30, 856
    st = ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{q:.1f}" fill="#!fbe7ae" opacity="{p:.2f}"/>' for x, y, q, p in ((R.uniform(30, 1900), R.uniform(24, 800), R.uniform(1.6, 3.6), R.uniform(.5, .95)) for _ in range(74)) if not (y > ly-(ly-T_)*(x-lx)/(1920-lx)-22 and y < ly+(B_-ly)*(x-lx)/(1920-lx)+22 and x > lx))
    o = c.svg(f'<rect width="1920" height="1080" fill="{sk}"/>'+st+f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="330" fill="{hl}"/>', 0); w1 = f'M{lx:.0f} {ly-16:.0f}L1960 {T_-6}V{B_+10}L{lx:.0f} {ly+16:.0f}Z'
    o += f'<div class="wp-full" style="z-index:1"{M("wipe", 380)}>'+c.svg(f'<path d="{w1}" fill="#!fbe2a0" opacity=".6" filter="url(#{c.pre}-soft)"/><path d="{w1}" fill="{bm}"/>', 1)+'</div>'+im(c, 'n-lighthouse', X, Y, 600*k, m=M('fade', 60), z=3)
    ln = ''.join(f'<path d="M{x} {y}q22-10 44 0t44 0" fill="none" stroke="#!fbe7ae" stroke-width="3.6" stroke-linecap="round" opacity="{p}"/>' for x, y, p in ((720, 934, .5), (980, 980, .35), (1240, 930, .6), (1520, 976, .5), (1720, 940, .4), (860, 1030, .3), (1380, 1036, .35), (1660, 1040, .3)))
    o += im(c, 'n-boat', 1480, 722, 178, m=M('sway', 700), z=2, more='transform-origin:50% 90%;')+c.svg(rz(c, f'<path d="{wave(894, 10, 280)}" fill="{se}"/>')+ln, 2)+c.svg(rz(c, f'<path d="{wave(1034, 8, 240)}" fill="{deep}" opacity=".9"/>'), 3)
    rm = lambda q: (B_-T_)*(q-lx)/(1920-lx); lh = c.z(1.3, 1.1); cen = lambda q: ly+((T_+B_)/2-ly)*(q-lx)/(1920-lx); extra = (c.z(46, 48)*1.5+8 if d.get('kicker') else 0)+(c.z(40, 34)*1.5+20 if d.get('sub') else 0); w = 983
    lo, hi = c.z(64, 76), c.z(132, 156); pick = None
    for z in range(hi, lo-1, -2):                                                       # the beam opens to the right: the left edge of the words must still lie inside the light
        for n in range(1, 4):
            if '\n' in d['title']: t = [q.strip() for q in d['title'].split('\n')]; e = (0, t) if n == len(t) and max(width(q, c.T, z, -.025) for q in t) <= w else None
            else: e = W_._even(W_.tokens(d['title']), c.T, z, w, -.025, n, True, True)
            if not e: continue
            m = max(width(t, c.T, z, -.025) for t in e[1]); q = e[0]+1.1*(hi-z)/hi+.05*n
            if z*lh*n+extra <= rm(1783-m)-20 and (pick is None or q < pick[0]-1e-9): pick = (q, z, e[1], m)
    if not pick: c.stop('"title" does not fit into the beam of light; use a shorter sentence, up to three lines')
    _, s, l, tw = pick; x = 1783-tw; H = s*lh*len(l)+extra
    x = max(x-60, lx+(H+20)*(1920-lx)/(B_-T_)); y = cen(x+tw*.4)-H/2
    if d.get('kicker'): q, t = c.fit('kicker', d['kicker'], c.T, w, c.z(46, 48), c.z(38, 40), 1); o += tx('p', x+4, y, w, q, t, c.T, '#a2583f', 1.5, m=M('fade', 900), more='z-index:4'); y += c.z(46, 48)*1.5+8
    o += tx('h2', x, y, w+20, s, l, c.T, INK, lh, m=M('rise', 800), ls=-.025, more='z-index:4'); y += s*lh*len(l)+20
    if d.get('sub'): q, t = c.fit('sub', d['sub'], c.B, w, c.z(40, 34), c.z(34, 28), 1); o += tx('p', x+4, y, w, q, t, c.B, '#5c4634', 1.5, m=M('fade', 1000), more='z-index:4')
    return o

# ---------------------------------------------------------------- 85
@layout('month', 'A month on the wall calendar with one to six marked dates; the days are worked out for you', dict(title='text', year='text', month='text', days=('list', 1, 6, dict(day='text', name='text', note='text?')), week=('one', ('monday', 'sunday')), art='art?', image='file?'), 'beige')
def month(c, d):
    """`year` and `month` are numbers (2027, 1). `day` is one date (9) or a run of dates (9-11). `week` says which day a week starts on."""
    try: yr, mo = int(d['year'].replace(',', '')), int(d['month']); assert 1900 <= yr <= 2200 and 1 <= mo <= 12
    except (ValueError, AssertionError): c.stop(f'"year" and "month" must be numbers like 2027 and 1 (got "{d["year"]}" and "{d["month"]}")')
    sun = (d.get('week') or c.z('monday', 'sunday')) == 'sunday'; last = cal.monthrange(yr, mo)[1]; first = (cal.monthrange(yr, mo)[0]+(1 if sun else 0)) % 7; rows = math.ceil((first+last)/7); dy = d['days']; n = len(dy); span = []
    for i, q in enumerate(dy):
        m = re.fullmatch(r'(\d{1,2})(?:\s*[-–—~]\s*(\d{1,2}))?', q['day'].strip()); a, z = (int(m[1]), int(m[2] or m[1])) if m else (0, 0)
        if not 1 <= a <= z <= last: c.stop(f'"days[{i+1}].day" is "{q["day"]}"; write a date from 1 to {last}, or a run of dates like 9-11')
        if any(a <= z2 and z >= a2 for a2, z2 in span): c.stop(f'"days[{i+1}].day" ({q["day"]}) is already marked by another entry')
        span.append((a, z))
    X, Y, W, H = 137, 104, 850, 892; pic = d.get('art') or d.get('image'); ph = 286 if pic else 0; cl = ['rose', 'honey', 'sage', 'clay', 'bread', 'moss']; g = ''.join(panel(X+q, Y+q, W, H, '#f3e6cd', '#cbb48d', 8, 1.8) for q in (12, 6))+panel(X, Y, W, H, '#fdf8ec', '#cbb48d', 8, 2); o = lift(1, M('rise', 80), c.svg(c.rough(g), 1))
    if pic: o += f'<div style="position:absolute;z-index:2;left:{X+24}px;top:{Y+46}px;width:{W-48}px;height:{ph}px;overflow:hidden;border-radius:4px"{M("fade", 220)}><div style="position:absolute;left:-20px;top:{-20-(0 if d.get("image") else ph*.09):.0f}px">'+shot(c, 'image' if d.get('image') else 'art', {**d, 'name': d['title'].replace('\n', c.z('', ' '))}, W-48, ph if d.get('image') else ph*1.24, 1, 1.1)+'</div></div>'
    rg = ''.join(f'<circle cx="{x}" cy="{Y+19}" r="8.5" fill="#cbb79a"/><path d="M{x-5} {Y+18}C{x-9} {Y-34} {x+13} {Y-34} {x+7} {Y+16}" fill="none" stroke="#7d6b58" stroke-width="7" stroke-linecap="round"/><path d="M{x-5} {Y+18}C{x-9} {Y-34} {x+13} {Y-34} {x+7} {Y+16}" fill="none" stroke="#d9c6a4" stroke-width="3.4" stroke-linecap="round"/>' for x in [X+W*(j+.5)/12 for j in range(12)]); o += c.svg(rg, 5)
    y = Y+46+ph+(14 if pic else 26); name = f'{mo} 月' if c.zh else cal.month_name[mo]; hs = 66 if pic else 104; o += tx('p', X+40, y, 500, hs, name, 'hand' if not c.zh else 'cjk', '#a2583f', 1.2, m=M('fade', 260))+tx('p', X+W-340, y+hs*.36, 300, hs*.6, str(yr), 'hand', '#79614c', 1.2, 'right', M('fade', 300)); y += hs*1.2+8; cw = (W-64)/7; x0 = X+32; wk = ['日', '一', '二', '三', '四', '五', '六'] if c.zh else ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']; wk = wk if sun else wk[1:]+wk[:1]; we = (0, 6) if sun else (5, 6); ws = c.z(30, 28)
    o += ''.join(tx('span', x0+cw*j, y, cw, ws, t, c.B, '#a2583f' if j in we else '#79614c', 1.4, 'center') for j, t in enumerate(wk)); y += ws*1.4+8; rh = (Y+H-26-y)/rows; ns = min(rh*.62, 54); R_ = min(rh*.98, cw*.94)/2; at = lambda t: (x0+cw*(((first+t-1) % 7)+.5), y+rh*((first+t-1)//7+.5)); mk = f'<path d="M{X+32} {y-6:.0f}H{X+W-32}" stroke="#cbb48d" stroke-width="2.4" opacity=".8"/>'
    for i, (a, z) in enumerate(span):
        t = a
        while t <= z:                                                                   # one pill for each week the run touches
            e = min(z, t+6-(first+t-1) % 7); (xa, ya), (xb, _) = at(t), at(e); mk += f'<g{M("land", 460+i*140)} style="transform-box:fill-box;transform-origin:center"><rect x="{xa-R_:.1f}" y="{ya-R_:.1f}" width="{xb-xa+2*R_:.1f}" height="{2*R_:.1f}" rx="{R_:.1f}" fill="{tint(c, cl[i], f"m{i}-{t}", xa-R_, ya-R_, max(330, round(xb-xa+2*R_)), 220)}" stroke="#97705a" stroke-width="1.8" stroke-opacity=".5"/></g>'; t = e+1
    o += c.svg(mk, 2); on = {t for a, z in span for t in range(a, z+1)}
    for t in range(1, last+1): (px, py) = at(t); o += tx('span', px-cw/2-slant(str(t), 'hand', ns), py-ns*.56, cw, ns, str(t), 'hand', INK if t in on else '#a2583f' if (first+t-1) % 7 in we else '#5c4634', 1.2, 'center', more='z-index:4'+(';font-weight:600' if t in on else ''))
    xx, w = 1092, 691; lab = [f'{a}' if a == z else f'{a}–{z}' for a, z in span]; ds = {1: 132, 2: 104}.get(n, 74 if n < 5 else 58); bw = max(width(t, 'hand', ds) for t in lab)+58; bw = max(bw, ds*1.5)
    rs = twos(c, [(f'days[{i+1}].name', q['name'], f'days[{i+1}].note', q.get('note'), w-bw-34, 1) for i, q in enumerate(dy)], None, ({1: c.z(84, 98), 2: c.z(68, 80)}.get(n, c.z(54, 62) if n < 5 else c.z(46, 54)), c.z(38, 44)))
    bot = Y+H; ih = max(max(r[6] for r in rs), ds*1.3); room = bot-Y-34-ih*n-10*(n-1); lh = c.z(1.24, 1.06); s_ = c.z(62, 74) if n < 5 else c.z(54, 64)      # many dates: the title makes room for them
    if room < s_*lh: c.stop('the title and the dates do not fit together; drop some notes or mark fewer dates')
    s, l = c.fit('title', d['title'], c.T, w, c.z(98, 116), s_, 3, min(380, room), lh, -.025, True); o += tx('h2', xx, Y-10, w+10, s, l, c.T, INK, lh, m=M('rise', 120), ls=-.025); ty = Y-10+s*lh*len(l)+44; gp = min((bot-ty-ih*n)/max(1, n-1), 48) if n > 1 else 0
    if gp < 8 and n > 1: c.stop('the title and the dates do not fit together; shorten the title or mark fewer dates')
    ty += max(0, bot-ty-(ih*n+gp*(n-1)))*(.36 if n < 3 else 0)
    for i, r in enumerate(rs):
        yy = ty+i*(ih+gp); t0 = 520+i*140; g = f'<rect x="{xx}" y="{yy+(ih-ds*1.3)/2:.1f}" width="{bw:.0f}" height="{ds*1.3:.0f}" rx="{ds*.65:.0f}" fill="{tint(c, cl[i], f"l{i}", xx, yy, 420, 280)}" stroke="#97705a" stroke-width="1.8" stroke-opacity=".5"/>'; o += lift(2, M('land', t0), c.svg(g, 1)).replace('wp-lift"', f'wp-full"').replace('style="', f'style="transform-origin:{xx+bw/2:.0f}px {yy+ih/2:.0f}px;', 1)+tx('span', xx-slant(lab[i], 'hand', ds), yy+ih/2-ds*.56, bw, ds, lab[i], 'hand', INK, 1.12, 'center', M('fade', t0+60), more='z-index:4;font-weight:600')+put2(c, xx+bw+34, yy+(ih-r[6])/2, w-bw-34, r, m=M('fade', t0+80))
    return o

# ---------------------------------------------------------------- 86
@layout('puzzle', 'Three to eight parts that make one whole, with the piece that is still missing', dict(title='text', sub='text?', pieces=('texts', 3, 8), missing=('one', ('last', 'none'))), 'sage')
def puzzle(c, d):
    """The last piece is the one being put in. `missing`: "none" shows the finished puzzle."""
    it = d['pieces']; n = len(it); gone = (d.get('missing') or 'last') == 'last'; rw = {3: (2, 1), 4: (2, 2), 5: (3, 2), 6: (3, 3), 7: (4, 3), 8: (4, 4)}[n]; W, H = (1020, 700); X, Y = 1783-W-(20 if gone else 0), 190-(20 if gone else -10); rh = H/2; kb = min(rh, W/rw[0])*.125
    s, l = c.fit('title', d['title'], c.T, X-137-70, c.z(104, 122), c.z(62, 74), 4, 560, c.z(1.25, 1.07), -.025, True); lh = c.z(1.25, 1.07); q, m = c.fit('sub', d['sub'], c.B, X-137-80, c.z(37, 32), c.z(33, 28), 3) if d.get('sub') else (0, []); th = s*lh*len(l)+(24+q*1.5*len(m) if m else 0); y = max(150, 540-th/2-10); o = tx('h2', 137, y, X-137-50, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025)+(tx('p', 137, y+s*lh*len(l)+24, X-137-60, q, m, c.B, SUB, 1.5, m=M('rise', 170)) if m else '')
    def knob(x, y, dx, dy, k):                                                          # a tab on the line running along (dx, dy); k: which side it points to
        nx, ny = -dy*k, dx*k; P_ = lambda a, b: f'{x+dx*a*kb+nx*b*kb:.1f} {y+dy*a*kb+ny*b*kb:.1f}'; return f'L{P_(-.62, 0)}C{P_(-.40, .10)} {P_(-.40, .34)} {P_(-.62, .62)}C{P_(-1.08, 1.16)} {P_(-.72, 1.86)} {P_(0, 1.86)}C{P_(.72, 1.86)} {P_(1.08, 1.16)} {P_(.62, .62)}C{P_(.40, .34)} {P_(.40, .10)} {P_(.62, 0)}'
    cuts = [[X+W*j/r for j in range(r+1)] for r in rw]; allx = sorted({round(v, 1) for u in cuts for v in u}); seams = [((a+b)/2, 1 if j % 2 == 0 else -1) for j, (a, b) in enumerate(zip(allx, allx[1:])) if b-a > kb*2.6]; cy = Y+rh; r0 = 20; shapes = []
    for r, u in enumerate(cuts):
        for j in range(rw[r]):
            a, b = u[j], u[j+1]; t, e = Y+r*rh, Y+(r+1)*rh; vs = lambda j_: 1 if (j_+r) % 2 else -1; top = sorted((v for v in seams if a < v[0] < b), key=lambda v: v[0]) if r == 1 else []; bot = sorted((v for v in seams if a < v[0] < b), key=lambda v: -v[0]) if r == 0 else []
            p = f'M{a:.1f} {t+(r0 if j == 0 and r == 0 else 0):.1f}'+(f'Q{a:.1f} {t:.1f} {a+r0:.1f} {t:.1f}' if j == 0 and r == 0 else '')+''.join(knob(x, t, 1, 0, k) for x, k in top)+(f'L{b-r0:.1f} {t:.1f}Q{b:.1f} {t:.1f} {b:.1f} {t+r0:.1f}' if j == rw[r]-1 and r == 0 else f'L{b:.1f} {t:.1f}')
            p += (knob(b, (t+e)/2, 0, 1, vs(j+1)) if j < rw[r]-1 else '')+(f'L{b:.1f} {e-r0:.1f}Q{b:.1f} {e:.1f} {b-r0:.1f} {e:.1f}' if j == rw[r]-1 and r == 1 else f'L{b:.1f} {e:.1f}')+''.join(knob(x, e, -1, 0, -k) for x, k in bot)
            p += (f'L{a+r0:.1f} {e:.1f}Q{a:.1f} {e:.1f} {a:.1f} {e-r0:.1f}' if j == 0 and r == 1 else f'L{a:.1f} {e:.1f}')+(knob(a, (t+e)/2, 0, -1, -vs(j)) if j else '')+'Z'; shapes.append((p, a, t, b, e))
    fr = 30; o += lift(1, M('fade', 60), c.svg(c.rough(f'<rect x="{X-fr}" y="{Y-fr}" width="{W+2*fr}" height="{H+2*fr}" rx="34" fill="{tint(c, "wood", "fr", X-fr, Y-fr, 1100, 760)}" stroke="#7d5f3f" stroke-width="2.8"/><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="{r0}" fill="#a98a66"/><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="{r0}" fill="none" stroke="#6b4d38" stroke-width="3" opacity=".55"/>'), 1)); cl = {3: ('honey', 'sage'), 4: ('honey', 'sage', 'linen'), 5: ('honey', 'sage', 'linen', 'rose'), 6: ('honey', 'linen', 'sage', 'sage', 'honey'), 7: ('honey', 'linen', 'sage', 'bread', 'sage', 'honey'), 8: ('honey', 'linen', 'sage', 'bread', 'sage', 'honey', 'linen')}[n]+('clay',)
    pl = [(r, j) for r in (0, 1) for j in range(rw[r])]; sg_ = lambda j, r: 1 if (j+r) % 2 else -1; gap = [(kb*1.86 if j and sg_(j, r) < 0 else 0, kb*1.86 if j < rw[r]-1 and sg_(j+1, r) > 0 else 0) for r, j in pl]; tw = lambda i: (shapes[i][3]-shapes[i][1])-sum(gap[i])-36; lt = c.z(1.24, 1.06); fs = min(c.fit(f'pieces[{i+1}]', t, c.T, tw(i), c.z(62, 74) if n < 7 else c.z(52, 62), c.z(36, 42), 2, rh*.62, lt, 0, True)[0] for i, t in enumerate(it))
    for i, (t, (p, a, y0, b, y1)) in enumerate(zip(it, shapes)):
        lift_ = gone and i == n-1; ln = c.fit(f'pieces[{i+1}]', t, c.T, tw(i), fs if not lift_ else min(fs*2, c.z(116, 136)), fs, 2, rh*.56, lt, 0, True); z, ln = ln; mx, my = (a+b)/2, (y0+y1)/2; col = '#!fffaf0' if cl[i] == 'clay' else INK; body = c.svg(f'<path d="{p}" fill="{tint(c, cl[i], f"p{i}", a-kb*2, y0-kb*2, max(620, round(b-a+kb*4)), 520)}" stroke="#7d5f3f" stroke-width="2.6" stroke-linejoin="round"/>{deep(p, cl[i])}<path d="{p}" fill="none" stroke="#fff6e0" stroke-width="3" opacity=".34" transform="translate({mx:.0f} {my:.0f}) scale(.975) translate({-mx:.0f} {-my:.0f})"/>', 1)+tx('h3', a+(gap[i][0]-gap[i][1])/2, my-z*lt*len(ln)/2, b-a, z, ln, c.T, col, lt, 'center', more='z-index:2'+(';font-weight:500' if col != INK else ''))
        t0 = 200+i*110; o += f'<div class="wp-full" style="z-index:{8 if lift_ else 2};transform-origin:{mx:.0f}px {my:.0f}px;'+(f'transform:translate(26px,112px) rotate(7deg);filter:drop-shadow(0 26px 22px #4d382c66)"{M("land", 1050)}>' if lift_ else f'"{M("fade", t0)}>')+body+'</div>'
    return o

# ---------------------------------------------------------------- 87
@layout('typewriter', 'An open letter, a statement or an opening speech, coming out of a typewriter', dict(title='text', body=('texts', 1, 3), sign='text?'), 'brown')
def typewriter(c, d):
    """`title` is the first line, for example "Dear neighbours,". `body` is one to three short paragraphs."""
    k = .92; PW = 980; X = 960-PW/2; tw = PW-176; x = X+88; top = 56; o = ''; T0 = 640; bottom = T0+70*k; lh = c.z(1.5, 1.36); s, l = c.fit('title', d['title'], c.T, tw, c.z(72, 86), c.z(54, 64), 1); hs = s*1.3; sg = c.fit('sign', d['sign'], hf(c, d['sign']), tw, c.z(42, 46), c.z(34, 36), 1) if d.get('sign') else (0, []); room = bottom-top-78-hs-26-(sg[0]*1.5+26 if sg[1] else 0)-34; ps = d['body']
    for z in range(c.z(66, 76), c.z(39, 45)-1, -1):
        r = [wrap(p, c.T, z, tw) for p in ps]
        if all(r) and sum(len(q) for q in r)*z*lh+(len(r)-1)*z*.4 <= room: break
    else: c.stop(f'"body" is too long; about {int(room/(39*lh))*int(tw/39) if c.zh else int(room/(45*lh))*int(tw/20)} characters fit in all. Shorten it, or split the letter over two pages.')
    used = sum(len(q) for q in r)*z*lh+(len(r)-1)*z*.4; y = top+66+max(0, (room-used)*.42); g = f'<path d="M{X} {top+8}Q{X+PW*.3} {top-7} {X+PW*.62} {top+3}T{X+PW} {top}V{bottom+30}H{X}Z" fill="#fdf8ec" stroke="#cbb48d" stroke-width="2"/><path d="M{X+44} {top+30}V{bottom+30}" stroke="#b9806a" stroke-width="2.2" opacity=".4"/>'
    pg = c.svg(c.rough(g), 1)+tx('h2', x, y, tw, s, l, c.T, '#a2583f', 1.3, more='z-index:2'); y += hs+26
    for q in r: pg += tx('p', x, y, tw+8, z, q, c.T, INK, lh, more='z-index:2'); y += len(q)*z*lh+z*.4
    if sg[1]: pg += tx('p', x, bottom-34-sg[0]*1.5, tw, sg[0], sg[1], hf(c, d['sign']), '#79614c', 1.5, 'right', more='z-index:2')
    return f'<div class="wp-full" style="z-index:1;filter:drop-shadow(0 10px 18px #2b170d55)"{M("pull", 260)}>{pg}</div>'+im(c, 'n-typewriter', 960-640*k, T0, 1280*k, m=M('fade', 60), z=2, more='filter:drop-shadow(0 -4px 14px #2b170d55);')

# ---------------------------------------------------------------- 88
@layout('dominoes', 'A chain reaction in three to six steps: one small thing pushes over the next', dict(title='text', sub='text?', items=('list', 3, 6, dict(name='text', note='text?'))), 'pink')
def dominoes(c, d):
    it = d['items']; n = len(it); o, b = head(c, d); cw = 1646/n; sp = min(cw, 430); w = sp-(22 if n > 4 else 34); ns, nl = samet(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)], w, c.z(58, 68) if n < 6 else c.z(50, 58), c.z(38, 44), 2, None, c.z(1.26, 1.08)); nt_ = [(f'items[{i+1}].note', q['note']) for i, q in enumerate(it) if q.get('note')]; qs = same(c, nt_, c.B, w, c.z(35, 31), c.z(32, 27), 2, None, 1.42)[0] if nt_ else 0; lh = c.z(1.26, 1.08); lab = max(len(t) for t in nl)*ns*lh+(max(len(wrap(t, c.B, qs, w)) for _, t in nt_)*qs*1.42+8 if nt_ else 0)
    gy = min(1014-lab-50, 846); H_ = min(gy-b-50, 540); T_ = H_*.27; lc = [(137+cw/2 if sp == cw else 960-sp*(n-1)/2)+sp*i for i in range(n)]; px = [lc[0]-56+(sp+(T_/2+56)/(n-1))*i for i in range(n)]; an = [0]*n      # px: the corner each block turns on
    for i in range(n-2, -1, -1):                                                        # how far each block falls before it rests on the next
        t = an[i+1]; bx, by = px[i+1]-T_*math.cos(t), -T_*math.sin(t); a = 0
        while a < 1.42:
            cx, cy = px[i]+H_*math.sin(a), H_*math.cos(a); u = (cx-bx)*math.cos(t)-(cy-by)*math.sin(t)      # distance past the left face of the next block
            if u >= 0: break
            a += .004
        an[i] = a
    tb = '<path d="M0 %.0f H1920V1080H0Z" fill="#e2cdb4"/><path d="M0 %.0f H1920" stroke="#a78c68" stroke-width="3" opacity=".7"/>' % (gy, gy); o = c.svg(tb, 0)+o; cl = ['rose', 'honey', 'sage', 'bread', 'linen']; blocks = ''
    for i in range(n):
        x = px[i]; f = 'clay' if i == n-1 else cl[i % 5]; e = 15; t0 = 260+i*200; g = f'<path d="M{x-T_} {gy-H_}l{e} {-e}H{x+e}V{gy-e}L{x} {gy}Z" fill="{tint(c, f, f"s{i}", x-T_, gy-H_-20, 300, 520)}" stroke="#6b4d38" stroke-width="2.4" stroke-linejoin="round"/><path d="M{x} {gy-H_}l{e} {-e}V{gy-e}L{x} {gy}Z" fill="#6b4d38" opacity=".2"/><rect x="{x-T_}" y="{gy-H_}" width="{T_}" height="{H_}" rx="7" fill="{tint(c, f, f"d{i}", x-T_, gy-H_, 420, 560)}" stroke="#6b4d38" stroke-width="2.6"/>{deep(f"M{x-T_+2} {gy-H_+2}H{x-2}V{gy-2}H{x-T_+2}Z", f, .5)}<path d="M{x-T_+12} {gy-H_+18}V{gy-24}" stroke="#fff6e0" stroke-width="6" stroke-linecap="round" opacity=".5"/>'
        lit = f == 'clay'; e2 = T_*.24; pips = {1: ((0, 0),), 2: ((-1, -1), (1, 1)), 3: ((-1, -1), (0, 0), (1, 1)), 4: ((-1, -1), (1, -1), (-1, 1), (1, 1)), 5: ((-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)), 6: ((-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1))}[i+1]; g += f'<path d="M{x-T_+16} {gy-H_/2:.0f}H{x-16}" stroke="{"#!fffaf0" if lit else "#6b4d38"}" stroke-width="4" stroke-linecap="round" opacity=".6"/>'+''.join(f'<circle cx="{x-T_/2+a_*e2:.1f}" cy="{gy-H_*q2+b_*e2*1.25:.1f}" r="{T_*.085:.1f}" fill="{"#!fffaf0" if lit else "#6b4d38"}"/>' for q2 in (.75, .25) for a_, b_ in pips)
        o += f'<div class="wp-full" style="z-index:{3+n-i};transform-origin:{x:.1f}px {gy:.1f}px;transform:rotate({math.degrees(an[i]):.2f}deg)"><div class="wp-full" style="transform-origin:{x:.1f}px {gy:.1f}px"{M("tip" if an[i] else "fade", 420+i*170)}>'+c.svg(g, 1)+'</div></div>'
    for i, q in enumerate(it):
        mx = lc[i]; t0 = 520+i*170; o += tx('h3', mx-w/2-6, gy+34, w+12, ns, nl[i], c.T, INK, lh, 'center', M('fade', t0), more='z-index:12')
        if q.get('note'): o += tx('p', mx-w/2, gy+42+len(nl[i])*ns*lh, w, qs, wrap(q['note'], c.B, qs, w), c.B, '#5c4634', 1.42, 'center', M('fade', t0+60), more='z-index:12')
    bw = min(210, px[0]-44); return o+im(c, 'n-bird-rose', px[0]-bw-14, gy-bw*400/472+8, bw, m=M('rise', 120), z=3, more='filter:drop-shadow(0 8px 7px #6b4d3830);')

# ---------------------------------------------------------------- 89
@layout('bunting', 'A celebration: a birthday, an opening, a thank-you, spelled out on a string of flags', dict(title='text', sub='text?', pictures=('list', 1, 3, dict(name='text?', art='art?', image='file?'))), 'cream')
def bunting(c, d):
    """`title` goes on the flags, one character each: up to 8 on a row, two rows with \\n. `pictures` stand on the table; the middle one is the biggest."""
    rows = [t.strip() for t in d['title'].split('\n')]; mx = max(len(t) for t in rows); span = lambda t: len(t)-t.count(' ')*.55
    if len(rows) > 2 or mx > c.z(8, 10): c.stop(f'"title" is spelled out on flags: one or two rows of up to {c.z(8, 10)} characters each (use \\n to start the second row). Yours has {len(rows)} row(s), the longest with {mx} characters')
    if len(rows[0]) < 2: c.stop('"title" needs at least 2 characters')
    pc = d['pictures']; m = len(pc); two_ = len(rows) == 2; cl = ['rose', 'honey', 'sage', 'linen', 'clay', 'bread', 'moss']; o = ''; k0 = 0; ty = 1000; g = f'<path d="M0 {ty}H1920V1080H0Z" fill="{tint(c, "rose", "tb", 0, ty-20, 1920, 200)}"/><path d="M0 {ty}H1920V{ty+16}H0Z" fill="#fff6e6" opacity=".5"/>'+''.join(f'<path d="M{x} {ty+16}v64" stroke="#fdf3dd" stroke-width="26" opacity=".34"/>' for x in range(30, 1920, 84)); o += c.svg(g, 1)
    q, sl = c.fit('sub', d['sub'], c.T, 1500, c.z(54, 64), c.z(38, 44), 1) if d.get('sub') else (0, []); top = 46; fw0 = min(282, 1560/max(max(span(t) for t in rows), 4)) if not two_ else min(206, 1560/max(max(span(t) for t in rows), 4)); fh = fw0*1.22; sag = 84 if not two_ else 62
    for r, t in enumerate(rows):
        cnt = span(t); fw = fw0; pit = min(fw*1.09, 1700/cnt); y0 = top+r*(fh+40); rp = lambda x: y0+sag*(1-((x-960)/980)**2); o += lift(2, M('wipe', 60+r*200), c.svg(f'<path d="M-20 {rp(-20):.0f}Q960 {2*rp(960)-rp(-20):.0f} 1940 {rp(1940):.0f}" fill="none" stroke="#8d6b45" stroke-width="8"/><path d="M-20 {rp(-20):.0f}Q960 {2*rp(960)-rp(-20):.0f} 1940 {rp(1940):.0f}" fill="none" stroke="#dcbf8c" stroke-width="4.6" stroke-dasharray="12 5"/>', 1))
        for j, a in enumerate(t):
            if a == ' ': continue
            x = 960+(span(t[:j])-(cnt-1)/2)*pit; y = rp(x)-3; sl_ = math.degrees(math.atan(-2*sag*(x-960)/980**2)); f = cl[k0 % len(cl)]; lit = f in ('clay', 'moss'); k0 += 1; w = fw; h = fh; in_ = f'M{x-w/2+13:.1f} {y+15:.1f}H{x+w/2-13:.1f}V{y+h*.76:.1f}L{x:.1f} {y+h*.955:.1f}L{x-w/2+13:.1f} {y+h*.76:.1f}Z'
            g = f'<path d="M{x-w/2:.1f} {y:.1f}H{x+w/2:.1f}V{y+h*.80:.1f}L{x:.1f} {y+h:.1f}L{x-w/2:.1f} {y+h*.80:.1f}Z" fill="{tint(c, f, f"f{r}{j}", x-w/2, y, 520, 420)}" stroke="#97705a" stroke-width="2.4" stroke-linejoin="round"/>{deep(f"M{x-w/2:.1f} {y:.1f}H{x+w/2:.1f}V{y+h*.80:.1f}L{x:.1f} {y+h:.1f}L{x-w/2:.1f} {y+h*.80:.1f}Z", f)}<path d="{in_}" fill="none" stroke="#fff8e6" stroke-width="3.4" stroke-dasharray="13 9" stroke-linecap="round" opacity=".85"/>'; fs = min(w*(.66 if HAN.match(a) else .98), h*.7); a_ = a if c.zh else a.upper(); fo = 'cjk' if HAN.match(a) else 'hand'
            o += turn(3, x, y, sl_, M('swing', 220+k0*90), c.svg(c.rough(g), 1)+tx('span', x-w/2-slant(a_, fo, fs), y+h*.44-fs*.6, w, fs, a_, fo, '#!fffaf0' if lit else INK, 1.2, 'center', more='z-index:2;font-weight:500'), '0 9px 8px #6b4d382b')
    yb = top+len(rows)*(fh+40)+sag-28
    if sl: o += tx('h3', 960-760, yb, 1520, q, sl, c.T, '#5a3a28', 1.4, 'center', M('rise', 900)); yb += q*1.4+10
    rm = ty-yb; hs = [min(rm*(1.0 if i == (0 if m == 1 else 1 if m == 3 else -1) else .80 if m == 3 else .92), 480) for i in range(m)]; ws = [h*1.5*.92 for h in hs]; xs = {1: (960,), 2: (690, 1230), 3: (450, 960, 1470)}[m]
    for i, q in enumerate(pc):
        if not (q.get('art') or q.get('image')): c.stop(f'pictures[{i+1}] needs "image" (your own file) or "art" (a picture from the theme library)')
        nm_ = q.get('name') or d['title'].replace('\n', ' '); h, w = hs[i], ws[i]; t0 = 700+i*140
        if q.get('image'): ih = h*.86; iw = ih*1.3; o += f'<div style="position:absolute;z-index:4;left:{xs[i]-iw/2:.0f}px;top:{ty-ih+6:.0f}px;width:{iw:.0f}px;height:{ih:.0f}px;box-sizing:border-box;background:#fdf8ec;border:2px solid #b9a27f;border-radius:6px;box-shadow:0 10px 14px #6b4d3838"{M("rise", t0)}>'+c.pic(f'pictures[{i+1}]', q, (12, 12, iw-28, ih-28), nm_)+'</div>'
        else: H = h*1.32; W_ = H*1.5; o += f'<div style="position:absolute;z-index:4;left:{xs[i]-W_/2:.0f}px;top:{ty-H*foot(q["art"])+8:.0f}px;width:{W_:.0f}px;height:{H:.0f}px"{M("rise", t0)}>'+c.pic(f'pictures[{i+1}]', q, (0, 0, W_, H), nm_)+'</div>'
    return o
