# -*- coding: utf-8 -*-
"""Six Warm layouts for data and planning pages (they replace the plain charts on pages 11–15 and 23). Same rules as layouts.py: content in, positions worked out here."""
from warm_core import *
from warm_b import tint, grad, panel
from warm_c import same
from warm_d import samet, rz, lift
from warm_e import turn, dots
from warm_f import blur
CREAMT = '#!fdf4e0'          # words on dark paper
def num(c, f, v, lo=None, hi=None):
    """A figure such as 4.1, "80%" or "1,284"."""
    try: x = float(re.sub('^([-−+]?)[£$€¥￥]', r'\1', str(v).strip()).replace('−', '-').replace(',', '').replace('，', '').rstrip('%％'))
    except ValueError: c.stop(f'"{f}" must be a number (got "{v}")')
    if lo is not None and x < lo or hi is not None and x > hi: c.stop(f'"{f}" must be '+(f'at least {lo:g}' if hi is None else f'at most {hi:g}' if lo is None else f'between {lo:g} and {hi:g}')+f' (got "{v}")')
    return x
def side(c, d, w, y0, y1, big=(100, 118), small=(60, 72), ink=INK, sub=SUB, x=137):
    """Title in a column at the left, up to three lines, with its note; centred between y0 and y1. Returns (html, bottom)."""
    s, l = c.fit('title', d['title'], c.T, w, c.z(*big), c.z(*small), 3, None, c.z(1.24, 1.06), -.025, True); lh = c.z(1.24, 1.06); h = len(l)*s*lh; q = 0
    if d.get('sub'): q, l2 = c.fit('sub', d['sub'], c.B, w, c.z(38, 34), c.z(33, 29), 4); h2 = 26+len(l2)*q*1.5
    y = y0+max(0, (y1-y0-h-(h2 if q else 0))/2); o = tx('h2', x, y, w+30, s, l, c.T, ink, lh, m=M('rise', 80), ls=-.025, more='z-index:4'); b = y+h
    if q: o += tx('p', x, b+26, w+20, q, l2, c.B, sub, 1.5, m=M('rise', 190), more='z-index:4'); b += h2
    return o, b

# ---------------------------------------------------------------- 11
@layout('sunflowers', 'Scores before and after: three to six sunflowers, each as tall as its score; a tag on the stem shows where it started', dict(title='text', sub='text?', top='text', before='text', now='text', items=('list', 3, 6, dict(name='text', before='text', now='text'))), 'green')
def sunflowers(c, d):
    """`top` is the highest score possible, for example 5. Heights are true to scale, so `now` must be larger than `before`. The words in `before` and `now` at page level explain the tag and the flower."""
    it = d['items']; n = len(it); top = num(c, 'top', d['top'], .001); x0, x1 = (720, 1850) if n < 6 else (660, 1872); cw = (x1-x0)/n; soil, tipy = 872, 176; k = (soil-tipy)/top; R = min(122, cw/2+4); V = []
    for i, q in enumerate(it):
        a, b = num(c, f'items[{i+1}].before', q['before'], 0, top), num(c, f'items[{i+1}].now', q['now'], 0, top)
        if b <= a: c.stop(f'items[{i+1}]: "now" ({q["now"]}) must be larger than "before" ({q["before"]}); this page is about growing. For figures that fall, use the layout kites')
        if b*k < R+70: c.stop(f'items[{i+1}].now is too small for a flower ({q["now"]} of {d["top"]}); use the layout glasses or balloons')
        V.append((a, b))
    o, by = side(c, d, x0-137-34, 96, 640, ink=CREAMT, sub=CREAMT)
    lab = lambda k, lo: samet(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)], min(256, cw*.98)*k, c.z(48, 54), lo, 2 if c.L == 'en' else 1, None, c.z(1.2, 1))
    try: ns, nl = lab(.585, c.z(34, 32))
    except Stop: ns, nl = lab(.65, c.z(30, 28))
    fs = min(74, R*.6)
    g = f'<path d="M0 {soil+66}H1920V1090H0Z" fill="{tint(c, "wood", "tb", -20, soil+40, 1980, 460)}"/><path d="M0 {soil+72}H1920V{soil+84}H0Z" fill="#!ffe2a8" opacity=".55"/>'; o = c.svg(rz(c, g), 1)+o; pw = min(256, cw*.98); st = ''; heads = ''
    for i, (q, (a, b)) in enumerate(zip(it, V)):
        x = x0+cw*(i+.5); y = soil-b*k; ya = soil-a*k; t0 = 260+i*170; bend = (14, -12, 10, -14, 12, -10)[i]
        sx = lambda yy: x+bend*4*(t:=(soil-yy)/(soil-y))*(1-t)
        s = f'<path d="M{x:.0f} {soil+10}Q{x+bend*2:.0f} {(soil+y)/2:.0f} {x:.0f} {y:.0f}" fill="none" stroke="#!2c4a20" stroke-width="21" stroke-linecap="round"/><path d="M{x:.0f} {soil+10}Q{x+bend*2:.0f} {(soil+y)/2:.0f} {x:.0f} {y:.0f}" fill="none" stroke="#!8dbb58" stroke-width="14" stroke-linecap="round"/><path d="M{x-3:.0f} {soil}Q{x+bend*2-3:.0f} {(soil+y)/2:.0f} {x-3:.0f} {y:.0f}" fill="none" stroke="#!d3ea9d" stroke-width="3.4" opacity=".7"/>'
        low = soil-(soil-ya)*.42; lw = min(128, cw*.52); L = lambda yy, f: im(c, 'n-sunleaf', sx(yy)-(lw if f else 0)+(4 if f else -4), yy-lw*.5, lw, z=2, more='transform:scaleX(-1);' if f else '')
        o += f'<div class="wp-full" style="z-index:2;transform-origin:{x:.0f}px {soil}px"{M("grow", t0)}>'+c.svg(c.rough(s), 2)+L(low, 0)+L(low+46, 1)+im(c, 'n-sunflower', x-R, y-R, 2*R, z=3, more='filter:drop-shadow(0 9px 10px #!1c301055);')+'</div>'
        ty = max(ya, y+R+30); tw = max(92, width(str(q['before']), 'hand', 46)+44); tg = f'<path d="M{sx(ya)-9:.0f} {ya:.0f}H{sx(ya)+20:.0f}" stroke="#!fff3cf" stroke-width="7" stroke-linecap="round"/><g transform="rotate(-4 {x+16:.0f} {ty:.0f})"><path d="M{x+18:.0f} {ty:.0f}L{x+38:.0f} {ty-31:.0f}H{x+30+tw:.0f}V{ty+31:.0f}H{x+38:.0f}Z" fill="#!fdf3da" stroke="#!a4803f" stroke-width="2.6" stroke-linejoin="round"/><circle cx="{x+36:.0f}" cy="{ty:.0f}" r="5.4" fill="#!a4803f"/></g>'
        o += turn(4, x+16, ya, 0, M('swing', t0+420), c.svg(c.rough(tg), 1), '0 5px 5px #!1c301066')+tx('p', x+42, ty-34, tw-14, 46, str(q['before']), 'hand', '#!7a4a1c', 1.4, 'center', M('fade', t0+640), more='z-index:5')
        o += tx('p', x-R-slant(str(q['now']), 'hand', fs), y-fs*.7, 2*R, fs, str(q['now']), 'hand', '#!fff6dc', 1.4, 'center', M('fade', t0+420), more='z-index:5;font-weight:500')
        ph = pw*224/280; o += im(c, 'n-namepot', x-pw/2, soil-8, pw, z=4, m=M('rise', 60+i*70), more='filter:drop-shadow(0 9px 9px #!3a201055);'); hh = len(nl[i])*ns*c.z(1.2, 1); o += tx('h3', x-pw/2, soil-8+ph*.6-hh/2, pw, ns, nl[i], c.T, INK, c.z(1.2, 1), 'center', M('fade', 160+i*70), more='z-index:5')
    ly = max(by+70, 700); lg = c.z(40, 42); o += tx('p', 137+118, ly, 420, lg, c.fit('now', d['now'], c.T, x0-300, lg, 30, 1)[1], c.T, CREAMT, 1.4, m=M('fade', 700), more='z-index:4')+im(c, 'n-sunflower', 137, ly-14, 84, m=M('fade', 700), z=4)
    ly += 96; tg = f'<path d="M140 {ly+28}L160 {ly}H222V{ly+56}H160Z" fill="#!fdf3da" stroke="#!a4803f" stroke-width="2.6"/><circle cx="160" cy="{ly+28}" r="5" fill="#!a4803f"/>'; return o+c.svg(c.rough(tg), 4)+tx('p', 137+118, ly, 420, lg, c.fit('before', d['before'], c.T, x0-300, lg, 30, 1)[1], c.T, CREAMT, 1.4, m=M('fade', 760), more='z-index:4')

# ---------------------------------------------------------------- 12
@layout('river', 'Several small things add up, and reach many people: streams run together into one river and fan out again', dict(title='text', sub='text?', sources=('texts', 3, 6), middle='text', results=('texts', 2, 6)), 'beige')
def river(c, d):
    A, B = d['sources'], d['results']; na, nb = len(A), len(B); o, b = head(c, d); top, bot = b+66, 1052; cy = (top+bot)/2+6; W0 = 250; R = random.Random(na*7+nb); xa, xb = 850, 1070; f = 250
    def lanes(n): g = min(158, (bot-top)/n); return [cy+(i-(n-1)/2)*g for i in range(n)], min(98, g*.64)
    ya, wa = lanes(na); yb, wb = lanes(nb)
    def lane(y, w, n, i, left):                                   # from the edge of the page, where the word sits, in one long bend to its own share of the river
        q = W0/n*1.4; e = cy+(W0-q)/2*(2*i/(n-1)-1); L = xa if left else 1920-xb; ph = i*2.1+(0 if left else 1.3); X = (lambda v: v) if left else (lambda v: 1920-v)
        def at(x): t = min(1, max(0, (x-f)/(L+40-f))); u = t*t*(3-2*t); wv = (12*math.sin(x/118+ph))*(1-u); return y*(1-u)+e*u+wv, w*(.86+.14*min(1, max(0, x+40)/300))*(1-u)+q*u
        P = [(-40+k*42, *at(-40+k*42)) for k in range(int((L+110)/42)+1)]; up, dn = [(X(x), v-g/2) for x, v, g in P], [(X(x), v+g/2) for x, v, g in P][::-1]; return curve(up)+'L'+curve(dn)[1:]+'Z', curve([(X(x), v) for x, v, _ in P]), at
    G = [lane(y, wa, na, i, 1) for i, y in enumerate(ya)]+[lane(y, wb, nb, i, 0) for i, y in enumerate(yb)]
    core = f'M{xa+20} {cy-W0/2:.1f}H{xb-20}V{cy+W0/2:.1f}H{xa+20}Z'; al = [g[0] for g in G]+[core]
    wt = grad(c, 'wt', '<linearGradient id="ID" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1920" y2="0"><stop offset="0" stop-color="#!b9e7ee"/><stop offset=".3" stop-color="#!8fd3e3"/><stop offset=".5" stop-color="#!58b7d3"/><stop offset=".7" stop-color="#!8fd3e3"/><stop offset="1" stop-color="#!b9e7ee"/></linearGradient>')      # deeper where more has come together
    ld = grad(c, 'ld', f'<linearGradient id="ID" gradientUnits="userSpaceOnUse" x1="0" y1="{top}" x2="0" y2="1080"><stop offset="0" stop-color="#!dcebab"/><stop offset="1" stop-color="#!b5d47c"/></linearGradient>')
    hill = lambda y0, a, col, op: f'<path d="M-20 {y0:.0f}C300 {y0-a:.0f} 620 {y0+a*.6:.0f} 960 {y0-a*.3:.0f}S1600 {y0-a:.0f} 1940 {y0:.0f}V1100H-20Z" fill="{col}" opacity="{op}"/>'
    land = hill(top-6, 74, ld, 1)+f'<ellipse cx="960" cy="1100" rx="360" ry="170" fill="#!a3c766" opacity=".5"/>'
    o = c.svg(rz(c, land), 1)+c.svg(c.rough(''.join(f'<path d="{p}" fill="#!fff6d6" stroke="#!fff6d6" stroke-width="24" stroke-linejoin="round"/>' for p in al)+''.join(f'<path d="{p}" fill="#!3f97b2" stroke="#!3f97b2" stroke-width="5.4" stroke-linejoin="round"/>' for p in al)+''.join(f'<path d="{p}" fill="{wt}"/>' for p in al)), 1).replace('<svg', f'<svg{M("wipe", 160)}', 1)+o
    rip = ''.join(f'<path d="{g[1]}" fill="none" stroke="#!ffffff" stroke-width="3.6" stroke-linecap="round" stroke-dasharray="52 170 26 230" stroke-dashoffset="{R.randint(0, 400)}" opacity=".75" transform="translate(0 {R.choice((-32, 32))})"/>' for g in G)+''.join(f'<path d="M{x} {cy+dy:.0f}q22 -11 44 0t44 0" fill="none" stroke="#!ffffff" stroke-width="4.4" stroke-linecap="round" opacity=".8"/>' for x, dy in ((812, -80), (1000, -92), (1090, 86), (880, 92))); o += c.svg(rip, 2).replace('<svg', f'<svg{M("fade", 900)}', 1)
    for left, ys, w, key, col, gg in ((1, ya, wa, 'sources', A, G[:na]), (0, yb, wb, 'results', B, G[na:])):
        s, l = same(c, [(f'{key}[{i+1}]', t) for i, t in enumerate(col)], c.T, 330, min(c.z(60, 68), w*.7), c.z(36, 40))
        for i in range(len(ys)): y = gg[i][2](112+width(l[i][0], c.T, s)/2)[0]; o += tx('h3', 112 if left else 1478, y-s*c.z(.66, .64), 330, s, l[i], c.T, '#!0f3441', c.z(1.3, 1.24), 'left' if left else 'right', M('fade', (240 if left else 1100)+i*90), more='z-index:4')
    s, l = c.fit('middle', d['middle'], c.T, 420, c.z(100, 112), c.z(48, 54), 2, W0-36, c.z(1.18, 1), -.01, True); lh = c.z(1.18, 1); o += tx('h3', 960-240, cy-len(l)*s*lh/2, 480, s, l, c.T, '#!0a2833', lh, 'center', M('rise', 760), ls=-.01, more='z-index:4')
    def bank(x, up):                                              # where the outermost stream meets the land
        lf_ = x < 960; g = G[0 if lf_ else na] if up else G[na-1 if lf_ else -1]; v, q = g[2](x if lf_ else 1920-x); e = v-q/2 if up else v+q/2; m = cy-W0/2 if up else cy+W0/2; return (min(e, m)-20 if up else max(e, m)+16)
    AR = {'n-treeround-sage': 230/180, 'n-treeround-moss': 230/180, 'n-treeround-honey': 230/180, 'n-treepine': 2, 'n-cot-rose': 1, 'n-cot-honey': 1}
    for nm, x, w, up, dy in (('n-treepine', 800, 76, 1, 0), ('n-treeround-moss', 872, 104, 1, -4), ('n-treeround-sage', 1078, 118, 1, 0), ('n-treepine', 1150, 70, 1, 0), ('n-cot-rose', 974, 150, 1, 4), ('n-treeround-honey', 810, 112, 0, 0), ('n-treepine', 884, 80, 0, 10), ('n-treeround-sage', 1068, 112, 0, 6), ('n-treeround-moss', 1140, 98, 0, 0), ('n-cot-honey', 978, 160, 0, 26)):
        h = w*AR[nm]; y = bank(x, up); y = y-h+dy if up else min(y+dy, 1070-h)
        if up and y < top-70: continue                             # no room above the river
        o += im(c, nm, x-w/2, y, w, z=3, m=M('rise', 700+abs(x-960)), more='filter:drop-shadow(0 7px 5px #!5d7b2a45);')
    k = na//2; bx = 690; o += im(c, 'n-paperboat', bx-52, G[k][2](bx)[0]-54, 104, z=3, m=M('inl', 900), more='filter:drop-shadow(0 6px 4px #!1d5a7055);'); return o

# ---------------------------------------------------------------- 13
JAM = [('rose', '#!fff6e4'), ('honey', '#!4a2408'), ('sage', '#!fffbe8')]
@layout('toast', 'A week with a few plans in it: one slice of toast per day, jam on the days that matter, the rest left plain', dict(title='text', sub='text?', days=('list', 4, 7, dict(name='text', event='text?'))), 'pink')
def toast(c, d):
    """Days without `event` stay plain. It looks best when a few days have a plan; a full week works too."""
    it = d['days']; n = len(it); E = [i for i, q in enumerate(it) if q.get('event')]
    if not E: c.stop('give at least one of "days" an "event"')
    o, b = head(c, d); board = 784; a = 1.72; W = 1730; u = min((W+n*14)/(len(E)*a+(n-len(E))), 330); W1 = u*a; tot = len(E)*W1+(n-len(E))*u-14*(n-1); k = min(1, (board-b-30)/(W1*1.1)); u *= k; W1 *= k; tot = len(E)*W1+(n-len(E))*u-14*(n-1); x = 960-tot/2
    gc = ''.join(f'<path d="M{q} 850V1100" stroke="#!e4694e" stroke-width="42" opacity=".26"/>' for q in range(20, 1940, 96))+''.join(f'<path d="M-10 {q}H1930" stroke="#!e4694e" stroke-width="38" opacity=".24"/>' for q in (884, 972, 1060))
    g = f'<path d="M-10 852H1930V1100H-10Z" fill="#!fff8ec"/>{gc}<path d="M-10 852H1930" stroke="#!d98a72" stroke-width="4" opacity=".7"/>'; o = c.svg(rz(c, g), 1)+o
    bx, bw = 960-tot/2-34, tot+68; o += c.svg(f'<ellipse cx="960" cy="918" rx="{bw/2:.0f}" ry="18" fill="#!8a3f2a" opacity=".3" filter="{blur(c, "bs", 10)}"/>'+c.rough(f'<rect x="{bx:.0f}" y="{board-14}" width="{bw:.0f}" height="112" rx="26" fill="{tint(c, "wood", "bd", bx, board-20, bw, 140)}" stroke="#!8a5a2c" stroke-width="3.4"/><path d="M{bx+30:.0f} {board+2}H{bx+bw-30:.0f}" stroke="#!ffe9bd" stroke-width="7" stroke-linecap="round" opacity=".6"/>'), 2)
    ds, dl = same(c, [(f'days[{i+1}].name', q['name']) for i, q in enumerate(it)], c.T, u-26, c.z(52, 58), c.z(34, 36)); es, el = samet(c, [(f'days[{i+1}].event', it[i]['event']) for i in E], W1*.45, c.z(88, 92), c.z(38, 40), 2, W1*.62, c.z(1.2, 1.02)); ev3 = [str(it[i]['event']) for i in E]
    if c.L == 'zh' and all(len(t) <= 3 and '\n' not in t for t in ev3) and any(len(L) > 1 for L in el):
        try: es = int(min(c.fit(f'days[{i+1}].event', it[i]['event'], c.T, W1*.45, 88, 46, 1)[0] for i in E)); el = [[t] for t in ev3]
        except Stop: pass
    lh = c.z(1.2, 1.02); j = 0
    for i, q in enumerate(it):
        ev = i in E; w = W1 if ev else u; h = w*1.1; y = board+4-h; t0 = 200+i*110; tilt = (-1.6, 1.2, -.8, 1.6, -1.2, .9, -1.4)[i]*(.35 if ev and (i-1 in E or i+1 in E) else 1)
        body = im(c, 'n-toast', x, y, w, z=3, more='filter:drop-shadow(0 9px 8px #!8a3f2a55);')
        if ev:
            f, col = JAM[j % 3]; body += im(c, f'n-jam-{f}', x, y, w, z=4, m=M('down', t0+420)); L = el[j]; hh = len(L)*es*lh; body += tx('h3', x, y+h*.51-hh/2, w, es, L, c.T, col, lh, 'center', M('fade', t0+760), more='z-index:5'); j += 1
        o += f'<div class="wp-full" style="z-index:3;transform-origin:{x+w/2:.0f}px {board}px;transform:rotate({tilt}deg)"{M("pull", t0)}>{body}</div>'
        o += tx('p', x, board+10, w, ds, dl[i], c.T, '#!4a2408' if ev else '#!8a5a2c', 1.36, 'center', M('fade', t0+120), more='z-index:5'); x += w-14
    return o+im(c, 'n-jamjar', 1610, 884, 148, z=6, m=M('rise', 900), more='filter:drop-shadow(0 12px 9px #!8a3f2a55);')+im(c, 'n-jamknife', 176, 962, 420, z=6, m=M('inl', 1000), more='transform:rotate(-5deg);filter:drop-shadow(0 9px 6px #!8a3f2a55);')

# ---------------------------------------------------------------- 14
@layout('kites', 'One or two trends over time: the tail of a kite is the line, every bow is one value, the latest value is on the kite', dict(title='text', sub='text?', labels=('texts', 4, 12), series=('list', 1, 2, dict(name='text', values=('texts', 4, 12), unit='text?')), mark='text?', mark_at='text?'), 'cream')
def kites(c, d):
    """Give every series as many values as there are labels. `mark` is one remark about the lines, `mark_at` the label it belongs to."""
    lb, S = d['labels'], d['series']; n = len(lb); V = []
    for i, q in enumerate(S):
        if len(q['values']) != n: c.stop(f'series[{i+1}] has {len(q["values"])} values for {n} labels; give one value per label')
        V.append([num(c, f'series[{i+1}].values[{j+1}]', v, 0) for j, v in enumerate(q['values'])])
    hi_ = max(map(max, V)) or 1; x0, x1, y0, yt = 190, 1292, 858, 478; X = lambda j: x0+(x1-x0)*j/(n-1); Y = lambda v: y0-(y0-yt)*v/hi_; o, b = head(c, d, 1330)
    sky = grad(c, 'sk', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#!a9dcea"/><stop offset=".6" stop-color="#!d8f0f1"/><stop offset="1" stop-color="#!f6f8e4"/></linearGradient>')
    hl = f'<path d="M-20 912C300 858 620 936 980 900S1640 846 1940 900V1100H-20Z" fill="{tint(c, "sage", "h1", -10, 850, 1960, 300)}"/><path d="M-20 1010C420 960 860 1030 1300 994S1780 980 1940 996V1100H-20Z" fill="#!7da653" opacity=".5"/>'
    o = c.svg(f'<rect width="1920" height="1080" fill="{sky}"/>', 0)+im(c, 'n-puffcloud', 1180, 250, 220, m=M('fade', 100), z=1, more='opacity:.9;')+im(c, 'n-puffcloud', 300, 366, 190, m=M('fade', 100), z=1, more='opacity:.75;')+im(c, 'n-puffcloud', 1640, 690, 230, m=M('fade', 100), z=1, more='opacity:.9;')+c.svg(rz(c, hl), 1)+o
    order = sorted(range(len(S)), key=lambda i: -V[i][-1]); col = [('sage', '#!4a7628', '#!2f5418', '#!86b352'), ('rose', '#!d9482f', '#!7e2415', '#!f27a5a')]; KW, KH = 372, 535; down = [v[-1] < .92*v[0] or v[-1] < .85*max(v) for v in V]
    yl = [Y(v[-1]) for v in V]
    if len(S) > 1 and abs(yl[0]-yl[1]) < 96: m_ = sum(yl)/2; yl[order[0]], yl[order[1]] = m_-48, m_+48                 # the kites need room; the last bow keeps its true height
    nose = lambda y, t: min(t, 90+math.degrees(math.asin(max(0, min(.9, (905-y)/KH)))))                            # a falling kite dives, but not into the hill
    tilt = {order[0]: 41 if not down[order[0]] else nose(yl[order[0]], 118) if len(S) < 2 else 72}
    if len(S) > 1: tilt[order[1]] = nose(yl[order[1]], 116) if down[order[1]] else 80
    for r, i in enumerate(order[::-1]):
        nm, cl, dk, lt = col[i]; P = [(X(j), Y(v)) for j, v in enumerate(V[i])]; ax, ay = x1+46, yl[i]-(26 if tilt[i] < 60 else 4 if tilt[i] < 90 else -10); a = math.radians(tilt[i]); ln = curve(P+[(ax, ay)]); t0 = 260+r*260
        o += c.svg(f'<path d="{ln}" fill="none" stroke="#!ffffff" stroke-width="13" stroke-linecap="round" opacity=".75"/><path d="{ln}" fill="none" stroke="{cl}" stroke-width="6.4" stroke-linecap="round"/>', 2).replace('<svg', f'<svg{M("wipe", t0)}', 1)
        for j, (x, y) in enumerate(P):
            nx = (P+[(ax, ay)])[j+1]; an = math.degrees(math.atan2(nx[1]-y, nx[0]-x))
            bow = f'<g transform="translate({x:.0f} {y:.0f}) rotate({an:.0f})"><path d="M0 0L-9 -31Q2 -38 13 -29ZM0 0L-13 29Q-2 38 9 31Z" fill="{lt}" stroke="{dk}" stroke-width="2.6" stroke-linejoin="round"/><circle r="8.5" fill="#!fff6dc" stroke="{dk}" stroke-width="2.8"/></g>'; o += turn(3, x, y, 0, M('land', t0+160+j*100), c.svg(c.rough(bow), 1), '0 4px 4px #!3c6b7a30')
        above = len(S) < 2 or V[i][0] >= V[1-i][0]; vz = 52 if n < 9 else 44
        if len(S) < 2: vz = c.fit('series[1].values', max(map(str, S[i]['values'][:-1]), key=lambda t: width(t, 'hand', 40)), 'hand', (x1-x0)/(n-1)-10, vz, 24, 1)[0]
        for j in range(n-1 if len(S) < 2 else 1): o += tx('p', P[j][0]-90, P[j][1]-(44+vz if above else -30), 180, vz, str(S[i]['values'][j]), 'hand', dk, 1.3, 'center', M('fade', t0+220+j*100), more='z-index:4;font-weight:500')
        kf = .53 if tilt[i] < 60 else .575; bx, by_ = ax+math.sin(a)*KH*kf, ay-math.cos(a)*KH*kf; o += turn(4, ax, ay, tilt[i], M('swing', t0+700), im(c, f'n-kite-{nm}', ax-KW/2, ay-448*KW/320, KW, z=1), '0 12px 11px #!3c6b7a38')
        val = str(S[i]['values'][-1]); ux = S[i].get('unit') or ''; ws = 164; ns, nl = c.fit(f'series[{i+1}].name', S[i]['name'], c.T, ws, c.z(42, 46), c.z(30, 30), 1); vs = c.fit(f'series[{i+1}].values[{n}]', val, 'hand', ws-(46 if ux else 0), 100, 48, 1)[0]; us = c.z(38, 34); uw = width(ux, c.B, us)+12 if ux else 0; vw = width(val, 'hand', vs); h = ns*1.24+vs*1.02; y = by_-h/2+(2 if tilt[i] < 60 else 12)
        o += tx('h3', bx-130, y, 260, ns, nl, c.T, INK, 1.24, 'center', M('fade', t0+1300), more='z-index:5')+tx('p', bx-(vw+uw)/2-30, y+ns*1.2, vw+60, vs, val, 'hand', cl, 1.06, 'center', M('fade', t0+1340), more='z-index:5;font-weight:500')
        if ux: o += tx('p', bx-(vw+uw)/2+vw+12, y+ns*1.2+vs*.86-us*.92, uw+20, us, c.fit(f'series[{i+1}].unit', ux, c.B, 90, us, 24, 1)[1], c.B, INK, 1.2, m=M('fade', t0+1340), more='z-index:5')
    ls, ll = same(c, [(f'labels[{j+1}]', t) for j, t in enumerate(lb)], c.B, (x1-x0)/(n-1)-14, c.z(40, 36), c.z(28, 24))
    for j in range(n): o += tx('p', X(j)-120, 930, 240, ls, ll[j], c.B, '#!24400f', 1.4, 'center', M('fade', 300+j*60), more='z-index:4')
    if d.get('mark'):
        if d.get('mark_at') not in lb: c.stop(f'"mark_at" must be one of the labels ({", ".join(lb)})')
        j = lb.index(d['mark_at']); lo = max(Y(v[j]) for v in V); right = X(j)+520 < x1+60; w = 440; s, l = c.fit('mark', d['mark'], c.T, w, c.z(50, 58), c.z(36, 42), 2, None, 1.24, 0, True); h = len(l)*s*1.24; y = lo+92; y = min(y, 890-h); x = X(j)+26 if right else X(j)-26-w
        o += c.svg(dots(f'M{X(j):.0f} {lo+46:.0f}V{y+h-6:.0f}', '#!2f5418', 6, 13), 3).replace('<svg', f'<svg{M("fade", 1500)}', 1)+tx('p', x, y, w, s, l, c.T, INK, 1.24, 'left' if right else 'right', M('rise', 1560), more='z-index:4')
    return o

# ---------------------------------------------------------------- 15
@layout('fortune', 'Four sides of one question (SWOT, four quadrants): a folded paper fortune teller, one side on each flap', dict(title='text', sub='text?', items=('list', 4, 4, dict(name='text', text='text'))), 'brown')
def fortune(c, d):
    """Order of `items`: top left, top right, bottom left, bottom right. Up to three short lines on each flap."""
    it = d['items']; cx, cy, S = 1330, 540, 424; o, _ = side(c, d, 660, 120, 960, big=(104, 120), ink=CREAMT, sub=CREAMT); F = (('#!cfe5a6', '#!9dc46a', '#!456a22'), ('#!ffc2ab', '#!f3927a', '#!a03a26'), ('#!ffe39a', '#!f7be4b', '#!a56a12'), ('#!c3e8f1', '#!82c9dc', '#!2f7f9b')); q, e, z = 9, 62, S+16; D = ((0, -1), (1, 0), (0, 1), (-1, 0))
    dk = grad(c, 'dk', f'<radialGradient id="ID" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{S}"><stop offset="0" stop-color="#!4a2410"/><stop offset=".5" stop-color="#!a9804e"/><stop offset="1" stop-color="#!f3e3bd"/></radialGradient>'); P2 = lambda a, b, u, v: f'{cx+a*u-b*v:.0f} {cy+b*u+a*v:.0f}'      # u: away from the centre, v: sideways
    inner = ''.join(f'<path d="M{cx} {cy}L{P2(a, b, S-34, -e-8)}Q{P2(a, b, S-88, 0)} {P2(a, b, S-34, e+8)}Z" fill="{dk}" stroke="#!7a4a1c" stroke-width="2.4"/><path d="M{cx} {cy}L{P2(a, b, S-62, 0)}" stroke="#!6b3a14" stroke-width="3" opacity=".55"/><path d="M{cx} {cy}L{P2(a, b, S-62, 0)}L{P2(a, b, S-34, e+8)}Z" fill="#!4a2410" opacity=".2"/>' for a, b in D)
    body = c.svg(c.rough(inner), 1); T = ''; W = 318; lh = c.z(1.32, 1.12)
    ns, nl = same(c, [(f'items[{i+1}].name', t['name']) for i, t in enumerate(it)], c.T, W, c.z(88, 92), c.z(50, 54)); ts, tl = samet(c, [(f'items[{i+1}].text', t['text']) for i, t in enumerate(it)], W, c.z(52, 58), c.z(36, 40), 3, 200, lh)
    for i, (t, (a, b)) in enumerate(zip(it, ((-1, -1), (1, -1), (-1, 1), (1, 1)))):
        f0, f1, st = F[i]; gf = grad(c, f'f{i}', f'<linearGradient id="ID" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{f0}"/><stop offset="1" stop-color="{f1}"/></linearGradient>'); pt = lambda x, y: f'{cx+a*x:.0f} {cy+b*y:.0f}'; A_ = f'M{pt(q, q)}Q{pt(S*.5, q+8)} {pt(S-26, e)}Q{pt(S-4, S*.5)} {pt(z, z)}Z'; B_ = f'M{pt(q, q)}Q{pt(q+8, S*.5)} {pt(e, S-26)}Q{pt(S*.5, S-4)} {pt(z, z)}Z'      # each flap is a peak: two faces that meet in a fold from the centre to the corner
        lit = lambda up: f'<path d="{A_ if up else B_}" fill="#!ffffff" opacity=".22"/><path d="{B_ if up else A_}" fill="#!5a2408" opacity=".13"/>'; whole_ = f'M{pt(q, q)}Q{pt(S*.5, q+8)} {pt(S-26, e)}Q{pt(S-4, S*.5)} {pt(z, z)}Q{pt(S*.5, S-4)} {pt(e, S-26)}Q{pt(q+8, S*.5)} {pt(q, q)}Z'
        body += turn(2, cx, cy, 0, M('grow', 260+i*170), c.svg(c.rough(f'<path d="{whole_}" fill="{gf}" stroke="{st}" stroke-width="3.8" stroke-linejoin="round"/>{lit(b > 0 if a < 0 else b < 0)}<path d="M{pt(q+3, q+3)}L{pt(z-3, z-3)}" stroke="#!ffffff" stroke-width="3.4" opacity=".5"/>'), 1), '0 9px 8px #!2a100850')
        mx, my = cx+a*(S*.53), cy+b*(S*.53); h = ns*c.z(1.2, 1.06)+12+len(tl[i])*ts*lh; y = my-h/2; ink = '#!2c1408'
        T += tx('h3', mx-W/2-10, y, W+20, ns, nl[i], c.T, ink, c.z(1.2, 1.06), 'center', M('fade', 620+i*170), more='z-index:4')+tx('p', mx-W/2-10, y+ns*c.z(1.2, 1.06)+12, W+20, ts, tl[i], c.T, ink, lh, 'center', M('fade', 680+i*170), more='z-index:4')
    return o+turn(2, cx, cy, -6, '', body+T, '0 26px 26px #!2a100866')

# ---------------------------------------------------------------- 23
TEA = [('#!a9cc6c', '#!7ba844', '#!54802a', '#!24400f', 'n-mint', '#!fffbe8'), ('#!f59a7f', '#!e2604a', '#!bf4331', '#!7e2415', 'n-strawberry', '#!fff6e4'), ('#!ffdc7c', '#!f9bf44', '#!e79f28', '#!8a520c', 'n-lemon', '#!3f2008'), ('#!a9dfe9', '#!7cc4d6', '#!58a9c2', '#!1d5a70', 'n-mint', '#!123c4a'), ('#!f8c08a', '#!f09a4c', '#!d67a2c', '#!8a4210', 'n-lemon', '#!3f1c06')]
@layout('glasses', 'One to five percentages: every glass is filled exactly as far as its share', dict(title='text', sub='text?', items=('list', 1, 5, dict(value='text', name='text', note='text?'))), 'beige')
def glasses(c, d):
    """`value` is a percentage, written "80%" or "80". Above 100 the glass runs over."""
    it = d['items']; n = len(it); V = [num(c, f'items[{i+1}].value', q['value'], 0, 999) for i, q in enumerate(it)]; o, b = head(c, d); cw = 1690/n; gw = min(368, cw*.74); note = any(q.get('note') for q in it); base = 822 if note else 880; y0 = b+(112 if n < 5 else 88); lone = n == 1
    if lone: o, _ = side(c, d, 780, 200, 800, (118, 140), (70, 84)); cw, gw, y0, b = 760, 520, 210, 100
    H = base-y0; ry = gw*.075
    g = f'<path d="M-10 {base-54}H1930V1100H-10Z" fill="{tint(c, "bread", "tb", -20, base-70, 1980, 480)}"/><path d="M-10 {base-54}H1930V{base-42}H-10Z" fill="#!fff3cf" opacity=".7"/>'; o = c.svg(f'<path d="M1500 {base-330}H1930V{base}H1500Z" fill="#!fbf0d8"/>'+rz(c, g), 1)+o
    ns, nl = samet(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)], cw-50, c.z(60, 68), c.z(38, 42), 1 if n < 4 else 2, None, 1.24); qs, ql = same(c, [(f'items[{i+1}].note', q['note']) for i, q in enumerate(it) if q.get('note')], c.B, cw-50, c.z(38, 34), c.z(32, 28), 2, None, 1.42) if note else (0, []); ql = iter(ql); vs = min(210 if lone else 156, gw*.42, 156*(gw-74)/max(width(str(q['value']).strip().rstrip('%％'), 'hand', 156)+width('%', 'hand', 87)+6 for q in it))
    for i, (q, v) in enumerate(zip(it, V)):
        x = 1380 if lone else 115+cw*(i+.5); l, r = x-gw/2, x+gw/2; m = 17; a, bb = l+m, r-m; fl = base-22; full = y0+34; y = fl-(fl-full)*v/100 if v <= 100 else y0+4; c0, c1, c2, st, gar, tc = TEA[2 if lone else i % 5]; t0 = 240+i*200
        lq = grad(c, f'lq{i}', f'<linearGradient id="ID" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset=".5" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'); sh = f'<ellipse cx="{x+26:.0f}" cy="{base+10}" rx="{gw*.62:.0f}" ry="17" fill="#!8a4d1c" opacity=".32" filter="{blur(c, "gs", 9)}"/>'
        back = f'<path d="M{l:.0f} {y0}V{base-8}Q{l:.0f} {base+16} {l+30:.0f} {base+16}H{r-30:.0f}Q{r:.0f} {base+16} {r:.0f} {base-8}V{y0}" fill="#!ffffff" opacity=".42"/><ellipse cx="{x:.0f}" cy="{y0}" rx="{gw/2:.0f}" ry="{ry:.0f}" fill="#!ffffff" opacity=".6" stroke="#!8fb4b8" stroke-width="3.4"/>'
        o += c.svg(sh+c.rough(back), 2)
        inside = fl-y > vs*.98+ry; over = v > 100
        if v > 0:
            gh = gw*.56*214/220; o += im(c, gar, x-gw*.02, max(y-gh+18, b+22), gw*.56, z=2, m=M('land', t0+900)) if gar == 'n-mint' and inside else '' if gar == 'n-mint' else im(c, gar, r-gw*(.30 if gar == 'n-lemon' else .33), y0-gw*.27, gw*(.45 if gar == 'n-lemon' else .42), z=5, m=M('land', t0+900), more='filter:drop-shadow(0 6px 5px #!8a4d1c44);')
            o += c.svg(c.rough(f'<path d="M{a:.0f} {y:.0f}V{fl-14}Q{a:.0f} {fl+8} {a+24:.0f} {fl+8}H{bb-24:.0f}Q{bb:.0f} {fl+8} {bb:.0f} {fl-14}V{y:.0f}Z" fill="{lq}"/><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{(bb-a)/2:.0f}" ry="{ry*.86:.0f}" fill="{c0}" stroke="{c2}" stroke-width="2.6"/><ellipse cx="{x-gw*.1:.0f}" cy="{y-2:.0f}" rx="{gw*.24:.0f}" ry="{ry*.3:.0f}" fill="#!ffffff" opacity=".5"/>'), 3).replace('<svg', f'<svg{M("up", t0)}', 1)
        mk = ''.join(f'<path d="M{l+4:.0f} {fl-(fl-full)*p/100:.0f}h{34 if p in (50, 100) else 22}" stroke="#!ffffff" stroke-width="6" opacity=".9" stroke-linecap="round"/><path d="M{l+4:.0f} {fl-(fl-full)*p/100:.0f}h{34 if p in (50, 100) else 22}" stroke="{st}" stroke-width="2.6" opacity=".75" stroke-linecap="round"/>' for p in (25, 50, 75, 100))
        front = f'<path d="M{l:.0f} {y0}V{base-8}Q{l:.0f} {base+16} {l+30:.0f} {base+16}H{r-30:.0f}Q{r:.0f} {base+16} {r:.0f} {base-8}V{y0}" fill="none" stroke="#!7fa6ab" stroke-width="4.4"/><path d="M{l:.0f} {y0}A{gw/2:.0f} {ry:.0f} 0 0 0 {r:.0f} {y0}" fill="none" stroke="#!7fa6ab" stroke-width="3.6"/><path d="M{r-34:.0f} {y0+60}V{base-90}" stroke="#!ffffff" stroke-width="15" stroke-linecap="round" opacity=".55"/><path d="M{r-34:.0f} {base-64}V{base-46}" stroke="#!ffffff" stroke-width="15" stroke-linecap="round" opacity=".55"/>'
        o += c.svg(c.rough(front)+mk, 4); val = str(q['value']).strip().rstrip('%％'); ty = (y+fl)/2-vs*.62+ry*.4 if inside else y-ry-vs*1.12; ps = vs*.56; vw = width(val, 'hand', vs); pw = width('%', 'hand', ps)+6; col = tc if inside else INK; lx = x-(vw+pw)/2-slant(val, 'hand', vs)*.8
        o += tx('p', lx-20, ty, vw+40, vs, val, 'hand', col, 1.2, 'center', M('fade', t0+760), more='z-index:5;font-weight:500')+tx('p', lx+vw+6, ty+vs*.92-ps*.92, pw+20, ps, '%', 'hand', col, 1.2, m=M('fade', t0+800), more='z-index:5;font-weight:500')
        if over:
            dr = lambda q, w, h: f'<path d="M{q-w*1.5:.0f} {y0+ry*.9:.0f}Q{q-w*.62:.0f} {y0+ry+8:.0f} {q-w/2:.0f} {y0+46:.0f}V{y0+h-w/2:.0f}A{w/2:.1f} {w/2:.1f} 0 0 0 {q+w/2:.1f} {y0+h-w/2:.0f}V{y0+52:.0f}Q{q+w*.62:.0f} {y0+ry+10:.0f} {q+w*1.5:.0f} {y0+ry*.9:.0f}Z" fill="{lq}" stroke="{c2}" stroke-width="2.2"/><path d="M{q-w*.16:.0f} {y0+60}V{y0+h-w}" stroke="#!ffffff" stroke-width="4" stroke-linecap="round" opacity=".6"/>'
            o += c.svg(c.rough(f'<ellipse cx="{x:.0f}" cy="{base+15}" rx="{gw*.66:.0f}" ry="19" fill="{c1}" stroke="{c2}" stroke-width="2.4"/><ellipse cx="{x-gw*.4:.0f}" cy="{base+12}" rx="{gw*.12:.0f}" ry="4.5" fill="#!ffffff" opacity=".6"/>'), 2).replace('<svg', f'<svg{M("fade", t0+1100)}', 1)+c.svg(c.rough(dr(l+gw*.16, gw*.10, min(H*.52, ty-y0-10))+dr(r-gw*.10, gw*.085, min(H*.34, (ty-y0)*.66))), 4).replace('<svg', f'<svg{M("down", t0+900)}', 1)
        ny = base+40; o += tx('h3', x-cw/2+15, ny, cw-30, ns, nl[i], c.T, INK, 1.24, 'center', M('rise', t0+200), more='z-index:4')
        if q.get('note'): L = next(ql); o += tx('p', x-cw/2+15, ny+len(nl[i])*ns*1.24+8, cw-30, qs, L, c.B, '#!5a2d10', 1.42, 'center', M('fade', t0+260), more='z-index:4')
    return o
