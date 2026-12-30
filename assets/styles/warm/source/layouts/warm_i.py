# -*- coding: utf-8 -*-
"""The Warm pages 24–39 as flexible layouts. Same look as the originals; content in, positions worked out here."""
from warm_core import *
from warm_a import put2
from warm_b import tint, grad, hf
from warm_c import same
from warm_g import num
from warm_h import layout, twos, samef, samet, soft, edge, loc, washbar, ticks, nice, little, auto, handnote, rule, hero, one_or, LITTLE, PICS, FILL, DARK, WARMSUB, DIM, DASH
import json as _j
from warm_h import commas
CUTS = _j.load(open(f'{HERE}/warm_cuts.json', encoding='utf-8')); B62 = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'      # where a character falls into two parts
def blot(c, k, p, box, col, m='', z=2, sw=1.4):
    """Any closed shape painted like the bars: colour, pale water above, deeper water below, thin rim."""
    x, y, w, h = box; f, e = col[:2]; i = f'{c.pre}-bl{k}'; c.defs[i] = f'<clipPath id="{i}"><path d="{p}"/></clipPath>'; r = soft(c, 7)
    return loc(c, x-6, y-6, w+12, h+12, f'<path d="{p}" fill="{f}" stroke="{e}" stroke-width="{sw}" stroke-opacity=".6"/><g clip-path="url(#{i})" fill="none"><path d="M{x-10:.0f} {y+h*.2:.0f}Q{x+w*.45:.0f} {y+h*.08:.0f} {x+w+10:.0f} {y+h*.24:.0f}" stroke="#!fff8e6" stroke-width="{max(12, h*.16):.0f}" opacity=".34" filter="{r}"/><path d="M{x-10:.0f} {y+h*.88:.0f}Q{x+w*.5:.0f} {y+h*.98:.0f} {x+w+10:.0f} {y+h*.84:.0f}" stroke="{e}" stroke-width="{max(12, h*.17):.0f}" opacity=".24" filter="{r}"/></g>', m, z)
def hug(t): return re.sub('([。，！？])(?=[”」])', r'<span style="letter-spacing:-.42em">\1</span>', t)      # a Chinese full stop and the closing quote share one square
def corner(o, f): return f'<div class="wp-full" style="{f}">{o}</div>'

# ---------------------------------------------------------------- 24
FUN = [('#!b0cb8c', '#!85a95b', '#!3a5c22'), ('#!f4a896', '#!e28a72', '#!7d2c18'), ('#!ffd07e', '#!e6ab4b', '#!63460a'), ('#!e2a27c', '#!c47c53', '#!532a13'), ('#!a9cbdc', '#!6f9bb3', '#!1f4a68'), ('#!d9c09c', '#!ab8c63', '#!5a3c18')]
@layout('funnel', 'Three to six stages that narrow down to one, each with a short note and, if there is one, a figure', dict(title='text', sub='text?', items=('list', 3, 6, dict(name='text', text='text?', value='text?'))), 'cream')
def funnel(c, d):
    o, b = head(c, d); it = d['items']; n = len(it); alone = not any(q.get('text') or q.get('value') for q in it); cx, Y0, TW = (960, 346, 620) if alone else (690, 346, 460); P = min(151, 604/n); h = P-(25 if n < 5 else 18); Y0 += max(0, (604-P*n)/2); last = min(210, max(112, width(it[-1]['name'], c.T, c.z(43, 46))/2+46)); sl = (TW-last)/(P*(n-1)+h/2); hw = lambda y: TW-sl*(y-Y0)
    s = min(c.fit(f'items[{i+1}].name', q['name'], c.T, 2*hw(Y0+P*i+h/2)-56, min(c.z(43, 46), h*.44), c.z(30, 32), 1)[0] for i, q in enumerate(it)); vf = [hf(c, q['value']) if q.get('value') else 'hand' for q in it]; vs = min(72, h*.6); vw = max([width(q['value'], f, vs if f == 'hand' else vs*.72) for q, f in zip(it, vf) if q.get('value')] or [0]); X = 1291 if vw < 200 else 1240; tx0 = X+(vw+34 if vw else 0); W = 1783-tx0; T = [(f'items[{i+1}].text', q['text']) for i, q in enumerate(it) if q.get('text')]
    if vw > 330: c.stop('"value" is a short figure such as 1,200 or 38%; put the words into "text"')
    ts, tl = samef(c, T, c.B, W, c.z(35, 31), c.z(30, 26), 2, h+12, 1.35) if T else (0, []); tl = iter(tl)
    for i, q in enumerate(it):
        y = Y0+P*i; a, z = hw(y), hw(y+h); col = FUN[i]; p = f'M{cx-a:.0f} {y:.0f}Q{cx} {y-13:.0f} {cx+a:.0f} {y:.0f}L{cx+z:.0f} {y+h:.0f}Q{cx} {y+h+11:.0f} {cx-z:.0f} {y+h:.0f}Z'; o += blot(c, i, p, (cx-a, y-10, 2*a, h+20), col, M('down', 240+i*200))+tx('h3', cx-a, y+h/2-s*.66, 2*a, s, q['name'], c.T, col[2], 1.32, 'center', M('fade', 420+i*200), more='z-index:4'); xm = cx+(a+z)/2+16
        if q.get('text') or q.get('value'): o += loc(c, xm, y+h/2-6, X-46-xm, 12, f'<path d="M{xm+2:.0f} {y+h/2:.0f}H{X-60}" stroke="{col[1]}" stroke-width="1.8" stroke-dasharray="4 7" opacity=".7"/><circle cx="{X-52}" cy="{y+h/2:.0f}" r="3.6" fill="{col[1]}"/>', M('wipe', 500+i*200))
        if q.get('value'): v = vs if vf[i] == 'hand' else vs*.72; o += tx('p', X, y+h/2-v*.62, vw+20, v, q['value'], vf[i], col[2], 1.2, m=M('land', 560+i*200))
        if q.get('text'): l = next(tl); o += tx('p', tx0, y+h/2-len(l)*ts*.675, W+10, ts, l, c.B, col[2], 1.35, m=M('rise', 600+i*200))
    return o

# ---------------------------------------------------------------- 25
WALK = [((132, 949), (205, 912), (264, 825), (382, 815)), ((382, 815), (500, 805), (552, 726), (693, 664)), ((693, 664), (834, 602), (899, 702), (1015, 641)), ((1015, 641), (1131, 580), (1131, 485), (1321, 446)), ((1321, 446), (1511, 407), (1663, 435), (1785, 358))]
WPTS = [tuple(sum(k*p[j][a] for j, k in enumerate(((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3))) for a in (0, 1)) for p in WALK for t in [i/24 for i in range(24)]]+[(1785, 358)]
def wy(x): x = max(132, min(1785, x)); i = next((i for i in range(1, len(WPTS)) if WPTS[i][0] >= x), len(WPTS)-1); (a, p), (b, q) = WPTS[i-1], WPTS[i]; return p+(q-p)*(x-a)/((b-a) or 1)
STOPS = ['heartletter', 'cheers', 'bench', 'gift', 'sprout']
@layout('garden-path', 'Three to five moments along a path that climbs from lower left to upper right', dict(title='text', sub='text?', items=('list', 3, 5, dict(name='text', text='text?', **LITTLE))), 'cream', small=1)
def garden_path(c, d):
    o, b = head(c, d, 1240 if len(d['title']) > 9 else 1646); it = auto(d['items'], STOPS); n = len(it); w = 'M132 949C205 912 264 825 382 815S552 726 693 664 899 702 1015 641 1131 485 1321 446 1663 435 1785 358'; e = edge(c, 7, .022); X = {3: (380, 950, 1540), 4: (330, 730, 1130, 1545), 5: (345, 665, 985, 1290, 1590)}[n]; pw = {3: 310, 4: 250, 5: 205}[n]; ph = {3: 205, 4: 172, 5: 146}[n]; cw = {3: 440, 4: 372, 5: 305}[n]
    o = loc(c, 0, 0, 1920, 1080, f'<g fill="none" stroke-linecap="round" filter="{e}"><rect x="20" y="260" width="1880" height="790"/><path d="{w}" stroke="#!b0c88e" stroke-width="84" opacity=".26"/><path d="{w}" stroke="#!f1bb69" stroke-width="44" opacity=".75"/><path d="{w}" stroke="#!f8e7c6" stroke-width="30"/></g><g fill="#!e4b96d" opacity=".6">'+''.join(f'<ellipse cx="{x}" cy="{wy(x)+dy:.0f}" rx="4" ry="2.2"/>' for x, dy in ((250, 5), (520, -4), (560, 5), (805, 3), (1090, -5), (1210, 4), (1430, -3), (1690, 4)))+'</g>', M('wipe', 200), 1)+o
    rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].text', q.get('text'), cw, 2) for i, q in enumerate(it)], None, (c.z(49, 54), c.z(36, 40)))
    for i, (q, r) in enumerate(zip(it, rs)):
        x = X[i]; y = wy(x); bt = max(y+6, b+26+ph); tw = max([width(t, c.T, r[0]) for t in r[1]]+[width(t, c.B, r[3]) for t in r[4]])+8; l = min(max(x-tw/2, 137), 1783-tw)
        for _ in range(60):
            top = max(bt+22, wy(l)+42)
            if top+r[6] <= 1034 or l > x: break
            l += 8
        o += little(c, f'items[{i+1}]', q, x-pw/2, bt-ph, pw, ph, i, STOPS, M('grow', 420+i*260))+put2(c, l, top, tw+16, r, 'center', '#!503418', '#!6f5337', M('rise', 520+i*260))
    return o

# ---------------------------------------------------------------- 26, 29
def side_number(c, f, v, x, y, w, big, ink, unit=None, m=''):
    fo = hf(c, v); us = c.z(37, 33) if big > 150 else c.z(36, 32); uw = width(unit, c.B, us)+16 if unit else 0; s, l = c.fit(f, v, fo, w-uw, big, 58, 1); ww = width(l[0], fo, s); return tx('p', x, y+(big-s)*.6, w+30, s, l, fo, ink, 1.05, m=m)+(tx('p', x+ww+16, y+(big-s)*.6+s*.84-us*1.02, uw+20, us, unit, c.B, WARMSUB, 1.2, m=m) if unit else '')
@layout('waterfall', 'How two to eight gains and losses add up to a total; the total column and the big number are worked out from the values', dict(title='text', sub='text?', total='text?', unit='text?', note='text?', axis='text?', explain='text?', items=('list', 2, 8, dict(name='text', value='text'))), 'cream')
def waterfall(c, d):
    o, b = head(c, d); it = d['items']; n = len(it)+1; V = [num(c, f'items[{i+1}].value', q['value'].replace('−', '-').replace('+', '')) for i, q in enumerate(it)]; R = [0]
    for i, v in enumerate(V):
        R.append(round(R[-1]+v, 6))
        if R[-1] < 0: c.stop(f'the running sum falls below zero at items[{i+1}]; this layout starts from zero and stays above it')
    if R[-1] <= 0: c.stop('the values add up to zero, so there is no total to show')
    tn = d.get('total') or c.z('合计', 'Total'); cur = next((m[1] for q in it for m in [re.match('[-−+]?([£$€¥￥])', q['value'].strip())] if m), ''); tot = cur+nice(R[-1]); s, l = c.fit('total', tn, c.B, 370, c.z(36, 32), c.z(30, 26), 1); o += tx('p', 137, 385, 390, s, l, c.B, '#!6f5636', 1.4, m=M('fade', 200)); o += side_number(c, 'the total', tot, 137, 430, 366, 204, '#!4d740e', m=M('land', 900)); y = 654
    for f, big, lo, col, k in (('unit', c.z(37, 33), c.z(31, 27), '#!513a1e', 1), ('note', c.z(32, 28), c.z(29, 25), '#!745937', 2)):
        if d.get(f): s, l = one_or(c, f, d[f], c.B, 392, big, lo, k); o += tx('p', 137, y, 410, s, l, c.B, col, 1.4, m=M('fade', 960)); y += len(l)*s*1.4+16
    if y < 830: o += im(c, 'v-openletter', 150, min(812, y+14), 312, 160, m=M('rise', 1040))
    X0, X1, Y0, YT = 650, 1783, 860, 384; top, tk = ticks(max(R), .93); Y = lambda v: Y0-(Y0-YT)*v/top; g = ''
    for f, x, w, al in (('axis', X0, 380, 'left'), ('explain', 1060, 723, 'right')):
        if d.get(f): s, l = c.fit(f, d[f], c.B, w, c.z(30, 26), c.z(27, 24), 1); o += tx('p', x, 312, w, s, l, c.B, '#!735d3d', 1.4, al, M('fade', 180))
    for t in tk: g += f'<path d="M{X0} {Y(t):.0f}H{X1}" stroke="{"#!c3a26f" if t else "#!a2703f"}" stroke-width="{1.2 if t else 2}" opacity="{.42 if t else .7}"{DASH if t else ""}/>'; o += nat(tx('p', X0-130, Y(t)-19, 104, 28, nice(t), 'type', '#!7b6545', 1.36, 'right', M('fade', 120)))
    cw = (X1-X0)/n; bw = min(140, cw*.62); xs = [X0+cw*i+(cw-bw)/2 for i in range(n)]
    for i in range(n-1): g += f'<path d="M{xs[i]+bw:.0f} {Y(R[i+1]):.0f}H{xs[i+1]:.0f}" stroke="#!a2835a" stroke-width="1.6" stroke-dasharray="4 6" opacity=".7"/>'
    o += nat(c.svg(g, 1)); up = [FILL[1], FILL[2], ('#!e2a27c', '#!c47c53')]; lab = [('+' if v > 0 and (i or not cur) else '−' if v < 0 else '')+cur+nice(abs(v)) for i, v in enumerate(V)]; vs, _ = same(c, [(f'items[{i+1}].value', t) for i, t in enumerate(lab)], 'hand', cw+4, 53 if n < 8 else 44, 27); ns, nl = samet(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)]+[('total', tn)], cw-10, c.z(33, 30), c.z(25, 22), 2, None, 1.3); k = 0
    for i, v in enumerate(V):
        a, z = max(R[i], R[i+1]), min(R[i], R[i+1]); col = FILL[5] if v < 0 else up[k % 3]; k += v >= 0; h = max(3, Y(z)-Y(a)); o += nat(washbar(c, i, xs[i], Y(a), bw, h, col, M('up' if v >= 0 else 'down', 260+i*170)), f'{2 if v < 0 else 1}-{i}')+nat(tx('p', xs[i]+bw/2-cw/2-10, Y(a)-vs*1.2, cw+20, vs, lab[i], 'hand', '#!2f6592' if v < 0 else '#!5f5a1c', 1.1, 'center', M('fade', 620+i*170)))
    vb = min(68, 68*cw/(width(tot, 'hand', 68)+8)); o += nat(washbar(c, 't', xs[-1], Y(R[-1]), bw, Y0-Y(R[-1]), ('#!7ea653', '#!567c2d'), M('up', 300+n*170)), f'3-{n-1}')+nat(tx('p', xs[-1]+bw/2-cw/2-10, Y(R[-1])-vb*1.18, cw+20, vb, tot, 'hand', '#!3f7719', 1.1, 'center', M('fade', 800+n*170)))
    return o+nat(''.join(tx('p', X0+cw*i, Y0+20, cw, ns, l, c.B, '#!60492b', 1.3, 'center', M('fade', 240+i*60)) for i, l in enumerate(nl)))+chart(kind='steps', plot=[X0, YT, X1-X0, Y0-YT], cats=[whole(c, q['name']) for q in it]+[tn], values=V, colors=[FILL[1][0], FILL[5][0], '#!7ea653'], names=[c.z('增减（只改这一列）', 'Change (edit this column only)'), c.z('起点', 'Start'), c.z('增加', 'Up'), c.z('减少', 'Down'), tn], label=dict(size=vs, up='#!5f5a1c', down='#!2f6592', total='#!3f7719', big=vb, fmt=figures(lab), first=0 if cur else 1), max=top, step=tk[1], gap=(cw-bw)/bw*100, cat=dict(size=ns, color='#!60492b'), val=dict(size=28, color='#!7b6545'), grid=['#!a2703f', '#!c3a26f'])
@layout('grouped-columns', 'Two or three series side by side over two to eight periods or groups', dict(title='text', sub='text?', axis='text?', note='text?', summary='text?', series=('list', 2, 3, dict(name='text', total='text?', unit='text?')), rows=('list', 2, 8, dict(name='text', values=('texts', 2, 3)))), 'sage')
def grouped(c, d):
    o, b = head(c, d); S, R = d['series'], d['rows']; k, n = len(S), len(R); V = []
    for i, r in enumerate(R):
        if len(r['values']) != k: c.stop(f'rows[{i+1}] has {len(r["values"])} values for {k} series; give one value per series')
        V.append([num(c, f'rows[{i+1}].values[{j+1}]', v, 0) for j, v in enumerate(r['values'])])
    cl = [('#!97b86b', '#!6c8d42', '#!4a7423'), ('#!ea9a7c', '#!cb7352', '#!a34a24'), ('#!eabb5b', '#!c08a25', '#!8a5c06')]; tot = [q for q in S if q.get('total')]; X0, X1, Y0, YT = (650 if tot else 205), 1783, 870, 428; top, tk = ticks(max(map(max, V)), .93); Y = lambda v: Y0-(Y0-YT)*v/top; g = ''
    if tot:
        y = 328
        if d.get('summary'): s, l = c.fit('summary', d['summary'], c.B, 370, c.z(31, 27), 25, 1); o += tx('p', 137, y, 390, s, l, c.B, '#!75623f', 1.4, m=M('fade', 180)); y += 72
        P = min(270, (960-y)/len(tot)); big = 137 if len(tot) < 3 else 104
        for i, q in enumerate(tot): j = S.index(q); s, l = c.fit(f'series[{j+1}].name', q['name'], c.B, 370, c.z(36, 32), c.z(29, 25), 1); o += tx('p', 137, y+P*i, 390, s, l, c.B, cl[j][2], 1.4, m=M('fade', 260+i*180))+side_number(c, f'series[{j+1}].total', q['total'], 137, y+P*i+s*1.4+6, 400, big, cl[j][2], q.get('unit'), M('land', 420+i*220))+(rule(137, y+P*i+P-22, 360, '#!a9b98a', .7) if i < len(tot)-1 else '')
    ls, _ = same(c, [(f'series[{j+1}].name', q['name']) for j, q in enumerate(S)], c.B, 330, c.z(31, 28), 25); x = X1
    for j in range(k-1, -1, -1): w = width(S[j]['name'], c.B, ls); x -= w; o += tx('p', x, 330, w+30, ls, S[j]['name'], c.B, '#!5f4c2a', 1.4, m=M('fade', 200)); x -= 46; o += washbar(c, f'k{j}', x, 340, 28, 24, cl[j], M('fade', 200), True); x -= 46
    if d.get('axis'): s, l = c.fit('axis', d['axis'], c.B, max(120, x-X0), c.z(30, 26), 24, 1); o += tx('p', X0, 330, max(140, x-X0), s, l, c.B, '#!725f3e', 1.4, m=M('fade', 180))
    for t in tk: g += f'<path d="M{X0} {Y(t):.0f}H{X1}" stroke="{"#!b9b27e" if t else "#!8c7f4f"}" stroke-width="{1.2 if t else 2}" opacity="{.5 if t else .7}"{DASH if t else ""}/>'; o += nat(tx('p', X0-130, Y(t)-19, 104, 28, nice(t), 'type', '#!786645', 1.36, 'right', M('fade', 120)))
    o += nat(c.svg(g, 1)); cw = (X1-X0-20)/n; bw = min(78 if k == 2 else 64, cw*.8/k-8); ga = min(18, bw*.24); gw = bw*k+ga*(k-1); SV = commas([v for r in R for v in r['values']]); SV = [SV[i*k:i*k+k] for i in range(n)]; vs = min(50, 50*(bw+ga-(3 if n > 5 else 0))/max(width(v, 'hand', 50) for q in SV for v in q)); ns, nl = samet(c, [(f'rows[{i+1}].name', r['name']) for i, r in enumerate(R)], cw-14, c.z(33, 30), c.z(25, 22), 2, None, 1.3)
    if vs < 22: c.stop('too many columns for figures this long; use fewer rows or series, leave out "total" and "summary" to give the chart the whole width, or write 1.2M instead of 1,200,000')
    for i, r in enumerate(R):
        x = X0+10+cw*i+(cw-gw)/2
        for j, v in enumerate(V[i]): xx = x+j*(bw+ga); o += nat(washbar(c, f'{i}-{j}', xx, Y(v), bw, Y0-Y(v), cl[j], M('up', 240+i*140+j*90)), f'{j}-{i}')+nat(tx('p', xx-ga/2-14, Y(v)-vs*1.2, bw+ga+28, vs, SV[i][j], 'hand', cl[j][2], 1.1, 'center', M('fade', 800+i*140+j*90)))
        o += nat(tx('p', X0+10+cw*i, Y0+18, cw, ns, nl[i], c.B, '#!5c4929', 1.3, 'center', M('fade', 240+i*60)))
    o += chart(kind='col', plot=[X0+10, YT, cw*n, Y0-YT], cats=[whole(c, r['name']) for r in R], series=[dict(name=S[j]['name'], values=[v[j] for v in V], label=dict(size=vs, color=cl[j][2], fmt=figures([q[j] for q in SV]))) for j in range(k)], gap=(cw-gw)/bw*100, overlap=-ga/bw*100, cat=dict(size=ns, color='#!5c4929'), val=dict(size=28, color='#!786645'), grid=['#!8c7f4f', '#!b9b27e'])
    if d.get('note'): s, l = c.fit('note', d['note'], c.B, 900, c.z(29, 26), c.z(26, 23), 1); o += tx('p', X1-920, Y0+18+max(map(len, nl))*ns*1.3+14, 920, s, l, c.B, '#!736040', 1.4, 'right', M('fade', 900))
    return o

# ---------------------------------------------------------------- 27
@layout('leaves', 'Three or four leaves around one centre: the parts that make it whole', dict(title='text', sub='text?', lead='text', hand='text?', center='text', items=('list', 3, 4, dict(name='text', text='text?'))), 'green')
def leaves(c, d):
    o, b = head(c, d, ink='#!fff5df', sub='#!e8e3c8'); it = d['items']; n = len(it); f = lambda i, a, z: grad(c, f'lf{i}', f'<linearGradient id="ID" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{z}"/></linearGradient>'); G = [('#!e3eac8', '#!bdd290', '#!84a44f'), ('#!fccb79', '#!e6b75d', '#!bd8426'), ('#!c7d9a2', '#!a5c386', '#!699447'), ('#!f6cdb4', '#!e79f7e', '#!b9603a')]
    if n == 3:
        cx, cy = 1246, 684; L = [('M1250 670C1050 656 928 483 974 349 1202 305 1462 390 1424 543 1410 626 1330 674 1250 670Z', 'M1233 644C1156 575 1057 462 985 364', 0, (1205, 495, 330)), ('M1250 670C1318 476 1641 513 1740 723 1680 917 1411 955 1283 803 1250 765 1240 719 1250 670Z', 'M1277 688C1434 697 1587 707 1724 724', 1, (1532, 738, 318)), ('M1250 670C1366 847 1168 1009 950 936 818 768 920 540 1116 583 1182 598 1220 632 1250 670Z', 'M1229 693C1125 762 1021 863 959 923', 2, (1078, 836, 300))]
        wash = 'M830 420C860 250 1080 210 1290 270 1500 200 1740 330 1800 520 1900 700 1800 930 1600 960 1420 1040 1200 1000 1060 980 880 1000 780 860 800 700 760 600 790 500 830 420Z'
    else:
        cx, cy = 1290, 655; L = []
        for sx, sy, k in ((-1, -1, 0), (1, -1, 1), (1, 1, 2), (-1, 1, 3)): q = lambda x, y: f'{cx+sx*x:.0f} {cy+sy*y:.0f}'; L.append((f'M{q(8, 6)}C{q(-8, 200)} {q(150, 330)} {q(462, 304)} {q(500, 120)} {q(300, -12)} {q(8, 6)}Z', f'M{q(60, 42)}C{q(180, 130)} {q(330, 230)} {q(440, 290)}', k, (cx+sx*250, cy+sy*170, 292)))
        wash = 'M760 420C780 260 1010 240 1260 270 1500 230 1790 270 1830 450 1900 640 1850 900 1660 970 1450 1040 1160 1020 960 980 780 960 720 800 740 660 700 580 730 490 760 420Z'
    o = loc(c, 0, 0, 1920, 1080, f'<path d="{wash}" fill="#!9dbb7a" opacity=".13" filter="{edge(c, 13, .017)}"/>', M('fade', 120), 1)+o
    rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].text', q.get('text'), L[i][3][2], 2) for i, q in enumerate(it)], 170, (c.z(47, 52), c.z(34, 38)), c.z(10, 2)); inks = ('#!2d3919', '#!4a2f08', '#!2d3919', '#!5a2410')
    for i, ((p, v, k, (x, y, w)), q, r) in enumerate(zip(L, it, rs)):
        if n == 3 and i == 2: y = max(y, 750+r[6]/2)
        g = G[k]; kk = f'{c.pre}-lc{i}'; c.defs[kk] = f'<clipPath id="{kk}"><path d="{p}"/></clipPath>'; o += loc(c, 760, 280, 1100, 760, f'<path d="{p}" fill="{f(i, g[0], g[1])}" stroke="{g[2]}" stroke-opacity=".45" stroke-width="1.6"/><g clip-path="url(#{kk})"><path d="{v}" stroke="{g[2]}" stroke-width="2.2" opacity=".2" fill="none"/><path d="{p}" fill="none" stroke="#!fffbe8" stroke-width="26" opacity=".2" filter="{soft(c, 9)}"/></g>', M('swell', 240+i*220))+put2(c, x-w/2-10, y-r[6]/2, w+20, r, 'center', inks[k], inks[k], M('fade', 560+i*220)).replace('style="', 'style="z-index:4;')
    cw = 150 if n == 3 else 156; s, l = c.fit('center', d['center'], c.T, cw, c.z(45, 48), c.z(32, 34), 2, None, 1.18, 0, True); rr = max(98, max(width(t, c.T, s) for t in l)/2+28); o += loc(c, cx-rr-20, cy-108, 2*rr+40, 216, f'<path d="M{cx-rr*.82:.0f} {cy-58}C{cx-rr*.4:.0f} {cy-96} {cx+rr*.4:.0f} {cy-92} {cx+rr*.8:.0f} {cy-54} {cx+rr*1.1:.0f} {cy-14} {cx+rr:.0f} {cy+44} {cx+rr*.62:.0f} {cy+66} {cx+rr*.1:.0f} {cy+96} {cx-rr*.6:.0f} {cy+76} {cx-rr*.9:.0f} {cy+34} {cx-rr*1.1:.0f} {cy} {cx-rr*1.1:.0f} {cy-36} {cx-rr*.82:.0f} {cy-58}Z" fill="#!f6ebca" stroke="#!f0d496" stroke-width="1.4"/>', M('swell', 200), 4)+tx('h3', cx-rr, cy-len(l)*s*.59, 2*rr, s, l, c.T, '#!3f6120', 1.18, 'center', M('fade', 420), more='z-index:5')
    s, l = c.fit('lead', d['lead'], c.B, 600, c.z(49, 42), c.z(36, 32), 5, 400, c.z(1.65, 1.55)); lh = c.z(1.65, 1.55); h = len(l)*s*lh; hh = 116 if d.get('hand') else 30; y = 665-(h+hh)/2; o += tx('h3', 137, y, 630, s, l, c.B, '#!fcf1d7', lh, m=M('rise', 300))+line2(137, y+h+14, 510, '#!d8c98e', .8)
    return o+handnote(c, d, 137, y+h+52, 600, 48, '#!dfd1a7')

# ---------------------------------------------------------------- 28
NOTE = [('#!fdf5e2', '#!e0c896', '#!4e371a', '#!6a4d2e'), ('#!dce9cd', '#!b3cb96', '#!44691f', '#!4b6f2b'), ('#!f6d0c0', '#!e2a68f', '#!7f3218', '#!834a33'), ('#!f1dd9c', '#!d9bb63', '#!644608', '#!6c5218'), ('#!d3e2ea', '#!a3c0cf', '#!214e6c', '#!3c6279')]
@layout('mosaic', 'Three to five things to do or remember on paper cards of different sizes; the first one is the main one', dict(title='text', sub='text?', items=('list', 3, 5, dict(name='text', text='text?', **LITTLE))), 'beige')
def mosaic(c, d):
    o, b = head(c, d); pool = ['writing', 'hourglass', 'bag', 'calendar', 'postcard']; it = auto(d['items'], pool); n = len(it); X, Y, H = (137, 895, 928, 1783), 346, 600; m = (X[2]+X[3])/2; B = [(X[0], Y, X[1]-X[0], H)]+{3: [(X[2], Y, X[3]-X[2], 283), (X[2], Y+317, X[3]-X[2], 283)], 4: [(X[2], Y, X[3]-X[2], 258), (X[2], Y+292, m-X[2]-17, 308), (m+17, Y+292, X[3]-m-17, 308)], 5: [(X[2], Y, m-X[2]-17, 283), (m+17, Y, X[3]-m-17, 283), (X[2], Y+317, m-X[2]-17, 283), (m+17, Y+317, X[3]-m-17, 283)]}[n]
    small = [i for i in range(1, n) if B[i][2] < 500]; wide = [i for i in range(1, n) if B[i][2] > 500]; row = lambda i, w, k: (f'items[{i+1}].name', it[i]['name'], f'items[{i+1}].text', it[i].get('text'), w, k); R = {0: twos(c, [row(0, 640, 2)], None, (c.z(63, 72), c.z(44, 50)))[0]}
    if wide: R.update(zip(wide, twos(c, [row(i, 530, 2) for i in wide], 210, (c.z(47, 54), c.z(36, 40)))))
    if small: R.update(zip(small, twos(c, [row(i, 356, 1) for i in small], None, (c.z(43, 48), c.z(32, 36)), c.z(8, 2))))
    for i, (q, (x, y, w, h)) in enumerate(zip(it, B)):
        k = NOTE[i]; r = R[i]; j = 3*(i % 2); p = f'M{x+j} {y+4-j}Q{x+w/2:.0f} {y-3} {x+w-2} {y+j}L{x+w:.0f} {y+h-4}Q{x+w/2:.0f} {y+h+4} {x+2} {y+h-j}Z'; o += loc(c, x-14, y-14, w+34, h+40, f'<path d="{p}" transform="translate(5 9)" fill="#!b98f50" opacity=".17" filter="{soft(c, 6)}"/><path d="{p}" fill="{k[0]}" stroke="{k[1]}" stroke-width="1.5"/><path d="M{x+16} {y+13}Q{x+w/2:.0f} {y+7} {x+w-18:.0f} {y+14}" stroke="#!fffaf0" stroke-width="2" opacity=".7" fill="none"/>', M('land', 200+i*170), 1); mm = M('rise', 340+i*170); pp = M('grow', 420+i*170)
        if i == 0: o += put2(c, x+52, y+44, w-90, r, 'left', k[2], k[3], mm)+little(c, 'items[1]', q, x+60, y+66+r[6], w-120, h-104-r[6], 0, pool, pp)
        elif w > 500: o += put2(c, x+44, y+h/2-r[6]/2-4, 560, r, 'left', k[2], k[3], mm)+little(c, f'items[{i+1}]', q, x+w-262, y+24, 224, h-52, i, pool, pp)
        else: o += put2(c, x+32, y+22, w-50, r, 'left', k[2], k[3], mm)+little(c, f'items[{i+1}]', q, x+60, y+30+r[6], w-120, h-44-r[6], i, pool, pp)
    return o

# ---------------------------------------------------------------- 30
SPW, SPH = [168, 146, 178, 150, 170, 156, 160, 148], [690, 610, 660, 570, 684, 600, 648, 622]; SPC = ['#4d2f22', '#33402a', '#4b3816', '#6b4c39', '#fbf3dc', '#4d3820']; NOC = ['#a66e51', '#6a8058', '#94783c', '#a17a5f', '#5d7051', '#8c6f51']
def vert(c, f, t, h, big, small, ls=.12):
    """One line set from top to bottom. Chinese stands upright, Latin letters lie on their side."""
    if HAN.search(t):
        k = len(t); s = min(big, h/(k*(1+ls)))
        if s < small: c.stop(f'"{f}" is too long to stand upright: {k} characters, room for about {int(h/small/(1+ls))}')
        return s, ls, 'cjk'
    s, _ = c.fit(f, t, 'hand' if not c.zh else c.T, h, big*1.06, small, 1); return s, 0, 'hand' if not c.zh else c.T
def vt(tag, x, y, w, h, t, r, col, m='', al='center', more=''): s, ls, f = r; return f'<{tag} class="wp-t" data-edit="true"{m} style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;writing-mode:vertical-rl;display:flex;flex-direction:column;align-items:{"center" if al == "center" else "flex-start"};justify-content:center;font:{500 if f == "hand" else 400} {s:.1f}px/1.2 {FF[f]};letter-spacing:{ls}em;color:{col};{more}">{html.escape(t, quote=False)}</{tag}>'
@layout('bookshelf', 'The contents page: three to eight chapters as books on a shelf', dict(title='text', sub='text?', hand='text?', items=('list', 3, 8, dict(name='text', number='text?'))), 'cream')
def bookshelf(c, d):
    it = d['items']; n = len(it); o = im(c, 'n-plank', 90, 868, 1740, 100, z=1); s, l = c.fit('title', d['title'], c.T, 310 if len(d['title']) < 4 or not c.zh else 284, c.z(88, 84), c.z(50, 52), 2, 150, 1.15, c.z(.1, 0) if len(d['title']) < 4 else 0, True); q, l2 = c.fit('sub', d['sub'], c.B, 306, c.z(32, 29), c.z(28, 25), 3) if d.get('sub') else (0, []); h = len(l)*s*1.15+(16+len(l2)*q*1.45 if l2 else 0); y = 403-h/2; ls = .1 if c.zh and len(d['title']) < 4 else 0
    o += f'<div class="wp-full" style="z-index:2"{M("rise", 80)}>'+im(c, 'n-cover', 137, 176, 520, 700, more='filter:drop-shadow(9px 7px 8px #7d694a24);')+tx('h2', 253, y, 338, s, l, c.T, INK, 1.15, 'center', ls=ls, more=f'text-indent:{ls}em')+(tx('p', 253, y+len(l)*s*1.15+16, 338, q, l2, c.B, SUB, 1.45, 'center') if l2 else '')+'</div>'
    tot = 880 if n > 4 else {3: 660, 4: 800}[n]; W = [SPW[i] for i in range(n)]; k = (tot-2*(n-1))/sum(W); W = [w*k for w in W]; x = 676; lim = min(W); g = min(58, lim*.44); R = [vert(c, f'items[{i+1}].name', q['name'], SPH[i]-200, g, c.z(30, 34)) for i, q in enumerate(it)]; m = min(r[0] for r in R); R = [(min(r[0], m*1.18), *r[1:]) for r in R]
    for i, (q, w, r) in enumerate(zip(it, W, R)):
        H = SPH[i]; j = i % 6; o += f'<div class="wp-full" style="z-index:3"{M("pull", 220+i*90)}><div style="position:absolute;left:{x:.0f}px;top:{876-H}px;width:{w:.0f}px;height:{H}px;background:url({c.art(f"n-spine{j+1}")}) 0 0/100% 100%"></div>'+vt('h3', x, 876-H+58, w, H-200, q['name'], r, SPC[j])+'</div>'
        if q.get('number'): f = hf(c, q['number']); a, z = c.fit(f'items[{i+1}].number', q['number'], f, w+6, 50, 26, 1); o += tx('p', x-10, 914+(50-a)/2, w+20, a, z, f, NOC[j], 1, 'center', M('fade', 420+i*90), more='font-weight:500')
        x += w+2
    vx = 1583 if n > 4 else (x+1830-236)/2; o += im(c, 'n-vase', vx, 396, 236, 480, m=M('rise', 820))
    if d.get('hand'): f = hf(c, d['hand']); a, z = c.fit('hand', d['hand'], f, 700, 40 if f == 'hand' else 33, 27, 1); o += tx('p', 1083, 980, 700, a, z, f, '#a17a5f', 1.2, 'right', M('fade', 1000), more='transform:rotate(-3deg);transform-origin:right center')
    return o

# ---------------------------------------------------------------- 31
@layout('hills', 'A chapter opener: pale hills, a small house, and the title standing at the right (English lies flat)', dict(title='text', chapter='text?', note='text?'), 'cream', small='br')
def hills(c, d):
    o = im(c, 'n-sun', 910 if c.zh else 1040, 370 if c.zh else 530, 200, 200, z=1)+im(c, 'n-hills', 0, 0, 1920, 1080, z=1, m=M('fade', 60))+im(c, 'n-birds', (1190 if d['title'].count('\n') < 2 and len(d['title']) < 20 else 620) if c.zh else 330, 330, 200, 120, z=1); t = d['title']
    if d.get('note'): q, l = c.fit('note', d['note'], c.B, 720 if c.zh else 560, c.z(36, 32), c.z(31, 27), 4); o += tx('p', 137, 108, 760, q, l, c.B, SUB, 1.65, m=M('fade', 1100))
    if c.zh:
        s, l = c.fit('title', t, c.T, 716, 92, 60, 3, ls=.05, title=True); x = 1783-s*1.3-(98 if d.get('chapter') else 0)
        for i, u in enumerate(l): o += f'<{"h2" if i == 0 else "h3"} class="wp-t" data-edit="true"{M("down", 420+i*260)} style="left:{x:.0f}px;top:104px;width:{s*1.22:.0f}px;height:790px;writing-mode:vertical-rl;font:400 {s:g}px/1.22 {FF[c.T]};letter-spacing:.05em;color:{INK};z-index:4">{html.escape(u, quote=False)}</{"h2" if i == 0 else "h3"}>'; x -= s*1.22+30
        if d.get('chapter'):
            u = d['chapter']; k = len(u); v = min(34, 400/(k*1.16)) if HAN.search(u) else c.fit('chapter', u, c.T, 380, 34, 26, 1)[0]; h = k*v*1.16 if HAN.search(u) else width(u, c.T, v)
            if v < 25: c.stop(f'"chapter" is too long: {k} characters, room for about 13')
            o += f'<div class="wp-full" style="z-index:4"{M("fade", 200)}><div style="position:absolute;left:1725px;top:112px;width:58px;height:{h+36:.0f}px;background:#ead3c5;border-radius:5px 7px 5px 8px"></div>'+vt('p', 1725, 130, 58, h, u, (v, .16 if HAN.search(u) else 0, c.T), '#885e4c')+'</div>'
        return o
    y = 96
    if d.get('chapter'): v, l = c.fit('chapter', d['chapter'], c.B, 520, 29, 25, 1); w = width(l[0], c.B, v)*1.03+46; o += f'<div class="wp-full" style="z-index:4"{M("fade", 200)}><div style="position:absolute;left:{1783-w:.0f}px;top:{y}px;width:{w:.0f}px;height:60px;background:#ead3c5;border-radius:5px 7px 5px 8px"></div>'+tx('p', 1783-w, y+30-v*.66, w, v, l, c.B, '#885e4c', 1.3, 'center')+'</div>'; y += 80
    s, l = c.fit('title', t, c.T, 1160 if d.get('note') else 1500, 124, 78, 3, 400, 1.1, -.025, True); return o+tx('h2', 583, y, 1200, s, l, c.T, INK, 1.1, 'right', M('rise', 420), -.025, more='z-index:4')

# ---------------------------------------------------------------- 32
BOXG = '<svg style="position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 8px 10px #7d694a1f)" viewBox="0 0 900 900" aria-hidden="true"><path d="M8 7 893 3 897 894 4 897Z" fill="#fcf6e8"/><g fill="none" stroke="#b98f78" stroke-linecap="round"><path d="M4 6Q450 1 896 5M896 5Q900 450 895 896M895 896Q450 900 5 895M5 895Q1 450 4 6" stroke-width="2" opacity=".6"/><path d="M450 8V892M8 450H892M10 10L890 890M890 10L10 890" stroke-width="1.5" stroke-dasharray="11 12" opacity=".34"/></g></svg>'
def halves(c, d):
    """The texture of a character in two colours. "auto" follows the gap between its two parts; "36" or "39/29" (percent at the top and at the bottom) cuts along a straight line."""
    top = d.get('cut') == 'top'; v = (d.get('split') or 'auto').replace('%', '').replace('％', '').strip(); ch = d['big'][0]
    if v == 'auto':
        t = CUTS.get(ch)
        if not t: c.stop(f'"{ch}" does not fall into two parts that can be painted apart; leave out "split" and "marks", or give "split" as a percentage')
        top = t[0] == '-'; q = [B62.index(x)+19 for x in t.lstrip('-')]
    else:
        a = v.split('/')
        if len(a) > 2: c.stop('"split" is "auto", one number such as "36", or two such as "39/29"')
        a = [num(c, 'split', x, 3, 97) for x in a]; q = a if len(a) == 2 else a*2
    k = 100/(len(q)-1); p = '0,0 '+(' '.join(f'{i*k:g},{x:g}' for i, x in enumerate(q))+' 100,0' if top else ' '.join(f'{x:g},{i*k:g}' for i, x in enumerate(q))+' 0,100')
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><clipPath id="a"><polygon points="{p}"/></clipPath><image href="{c.art("n-tex-sage")}" width="100" height="100" preserveAspectRatio="none"/><image href="{c.art("n-tex-rose")}" width="100" height="100" preserveAspectRatio="none" clip-path="url(#a)"/></svg>'; return f'url(data:image/svg+xml;base64,{base64.b64encode(s.encode()).decode()}) 0 0/100% 100% no-repeat', sum(q)/len(q)/100, top
def painted(c, t, x, y, w, h, size, lh, font, bgs, m, more=''): return f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:{bgs};-webkit-background-clip:text;background-clip:text;color:transparent;z-index:3"{m}><p data-edit="true" style="margin:0;font:{500 if font == "hand" else 400} {size:.0f}px/{lh:.0f}px {FF[font]};text-align:center;color:transparent;-webkit-text-fill-color:transparent;white-space:nowrap;{more}">{html.escape(t, quote=False)}</p></div>'
@layout('big-word', 'One idea as a dictionary entry: a giant character (or one or two short words) and what it means', dict(title='text', big=('texts', 1, 2), split='text?', cut=('one', ['left', 'top']), marks=('texts?', 2, 2), sound='text?', kind='text?', rows=('list', 1, 3, dict(key='text', name='text', text='text?')), example='text?'), 'cream', small='br')
def big_word(c, d):
    """`split`: "auto" paints the two parts of the character in two colours (most common characters fall apart cleanly; if not, the program says so). A number such as "36" cuts at 36 % from the left, "39/29" along a slanted line, with `cut`: `top` from the top. Leave it out and the character has one colour. `marks` name the two parts (left and right, or upper and lower)."""
    B = d['big']; rose, sage = f'url({c.art("n-tex-rose")})', f'url({c.art("n-tex-sage")})'; o = ''; han = all(HAN.search(t) for t in B)
    if han:
        if any(len(t) > 1 for t in B): c.stop('"big" takes one Chinese character per entry, for example ["慢"] or ["从", "容"]')
        S = 820 if len(B) == 1 else 432; EX, EW = (1090, 693) if len(B) == 1 else (690, 1093)
        for i, t in enumerate(B):
            y = 92+i*(S+24); bgs = (rose if i == 0 else sage)+' 0 0/100% 100% no-repeat'
            if (d.get('split') or d.get('marks')) and len(B) == 1: bgs = halves(c, d)[0]
            o += f'<div style="position:absolute;left:137px;top:{y}px;width:{S}px;height:{S}px;z-index:2">{BOXG}</div>'+painted(c, t, 137, y, S, S, S*.972, S, 'cjk', bgs, M('wipe', 200+i*400))
        if d.get('marks'):
            if len(B) == 2: c.stop('"marks" name the two parts of one character; leave them out when "big" has two')
            q, top = halves(c, d)[1:]; q = .5 if top else q; ms, ml = same(c, [(f'marks[{i+1}]', t) for i, t in enumerate(d['marks'])], c.B, 760*min(q, 1-q), 33, 24); w1 = 792*q-13; w2 = 792*(1-q)-13; o += c.svg(f'<path d="M151 935H{151+w1:.0f}" stroke="#c39a84" stroke-width="3"/><path d="M{177+w1:.0f} 935H{177+w1+w2:.0f}" stroke="#93a37f" stroke-width="3"/>', 2)+tx('p', 151, 950, w1, ms, ml[0], c.B, '#a66e51', 1.2, 'center', M('fade', 1300))+tx('p', 177+w1, 950, w2, ms, ml[1], c.B, '#5d7051', 1.2, 'center', M('fade', 1300))
    else:
        EX, EW = 1090, 693; f = 'hand' if not any(HAN.search(t) for t in B) else 'cjk'; s = min(c.fit(f'big[{i+1}]', t, f, 760, 396, 130, 1)[0] for i, t in enumerate(B)); y0 = 92 if len(B) == 2 else 306
        for i, t in enumerate(B):
            y = y0+i*430; o += f'<svg class="wp-i" style="left:137px;top:{y+52}px;width:820px;height:316px;z-index:2" viewBox="0 0 880 330" preserveAspectRatio="none" aria-hidden="true"><g fill="none" stroke="#b98f78"><path d="M2 42Q440 38 878 43M2 268Q440 272 878 267" stroke-width="2" opacity=".55"/><path d="M2 155H878" stroke-width="1.5" stroke-dasharray="11 12" opacity=".4"/></g></svg>'+painted(c, t, 137, y, 820, 400, s, 400+(396-s)*.28, f, (rose if i == 0 else sage)+' 0 0/100% 100% no-repeat', M('wipe', 200+i*500), 'letter-spacing:-.01em;padding-right:20px')
    R = d['rows']; kf = [hf(c, r['key']) if not HAN.search(r['key']) else 'cjk' for r in R]; ks = min(c.fit(f'rows[{i+1}].key', r['key'], f, 170, 88 if f == 'cjk' else 60, 34, 1)[0] for i, (r, f) in enumerate(zip(R, kf))); kw = max(100, max(width(r['key'], f, ks) for r, f in zip(R, kf))+14); rs = twos(c, [(f'rows[{i+1}].name', r['name'], f'rows[{i+1}].text', r.get('text'), EW-kw-36, 2) for i, r in enumerate(R)], 150 if len(R) < 3 else 116, (c.z(47, 52), c.z(36, 40)), c.z(6, 0)); pad = 52 if len(R) < 3 else 34; RH = sum(r[6]+pad for r in rs); hh = 88 if d.get('sound') or d.get('kind') else 0; eh = 96 if d.get('example') else 0
    s, l = c.fit('title', d['title'], c.T, EW, c.z(104, 112), c.z(56, 64), 3, 960-RH-hh-eh-72, c.z(1.27, 1.12), -.03, True); lh = c.z(1.27, 1.12); H = hh+len(l)*s*lh+72+RH+eh; y = max(56, (1040-H)/2)
    if hh:
        x = EX
        if d.get('sound'): f = 'hand'; a, z = c.fit('sound', d['sound'], f, EW*.6, 66, 40, 1); o += tx('p', x, y, EW, a, z, f, '#a66e51', 1, m=M('rise', 500)); x += width(z[0], f, a)+24
        if d.get('kind'): a, z = c.fit('kind', d['kind'], c.B, EX+EW-x, c.z(32, 29), 25, 1); o += tx('p', x, y+26, 400, a, z, c.B, '#8c7158', 1, m=M('rise', 520))
        y += hh
    o += tx('h2', EX, y, EW+30, s, l, c.T, INK, lh, m=M('rise', 600), ls=-.03); y += len(l)*s*lh; o += line2(EX, y+16, 430, '#b98f78'); y += 60; g = ''
    for i, (r, q) in enumerate(zip(R, rs)):
        h = q[6]+pad; o += tx('p', EX, y+h/2-ks*.55, kw, ks, r['key'], kf[i], ('#b98469', '#768360', '#94783c')[i], 1.1, 'center' if kf[i] == 'cjk' else 'left', M('rise', 800+i*130))+put2(c, EX+kw+36, y+pad/2, EW-kw-20, q, m=M('rise', 820+i*130)); y += h; g += f'<path d="M{EX} {y:.0f}H{EX+EW}" stroke="#baa98f" stroke-width="1.5" opacity=".45"/>'
    o += c.svg(g, 1)
    if eh: f = hf(c, d['example']); a, z = c.fit('example', d['example'], f, EW, 42 if f == 'hand' else 36, 28, 1); o += tx('p', EX, y+42, EW+20, a, z, f, '#a17a5f', 1.3, m=M('fade', 1200), more='transform:rotate(-2deg);transform-origin:left center')
    return o

# ---------------------------------------------------------------- 33
ROOMS = ['warm-memories', 'warm-soup', 'warm-kindness', 'warm-journal', 'warm-clock', 'warm-garden', 'warm-door']; ROOMC = ['#f3e6c8', '#edd9cc', '#e0e5d0', '#ece0d2', '#e4e7d6', '#f1e4cd']
@layout('house', 'A house cut open: the attic and four to six rooms, one thing in each', dict(title='text', sub='text?', hand='text?', rooms=('list', 5, 7, dict(label='text?', name='text', **LITTLE))), 'green')
def house(c, d):
    """The first entry of `rooms` is the attic under the roof, the others are the rooms below."""
    A = d['rooms']; used = {q.get('art') for q in A}; pool = [a for a in ROOMS if a not in used]
    for i, q in enumerate(A):
        if not (q.get('art') or q.get('image') or q.get('pic')): q['art'] = ROOMS[i] if ROOMS[i] in pool else pool[0]; pool.remove(q['art'])
    o = im(c, 'n-house', 0, 0, 1920, 1080, z=1); n = len(A)-1; s, l = c.fit('title', d['title'], c.T, 396, c.z(78, 80), c.z(52, 56), 5, 430, c.z(1.32, 1.14), -.025, True); lh = c.z(1.32, 1.14); H = len(l)*s*lh; q, l2 = c.fit('sub', d['sub'], c.B, 396, c.z(35, 30), c.z(31, 26), 4) if d.get('sub') else (0, []); hh = 74 if d.get('hand') else 0; T = hh+H+52+len(l2)*q*1.6; y = max(120, min(398, 690-T/2)) if T > 520 else 398
    o += handnote(c, d, 137, y, 430, 40, '#d8c6a0', m=('fade', 60)); y += hh; o += tx('h2', 137, y, 450, s, l, c.T, '#fbf1da', lh, m=M('rise', 150), ls=-.025)+line2(137, y+H+14, 330, '#d8c6a0'); o += tx('p', 137, y+H+62, 440, q, l2, c.B, '#e3dfc8', 1.6, m=M('rise', 320)) if l2 else ''
    C = {4: [2, 2], 5: [3, 2], 6: [3, 3]}[n]; cells = []; k = 0
    for r, m in enumerate(C): w = (1188-14*(m-1))/m; cells += [(592+j*(w+14), 424+r*287, w, 273) for j in range(m)]
    W = min(x[2] for x in cells)-48; ns, nl = same(c, [(f'rooms[{i+1}].name', r['name']) for i, r in enumerate(A)], c.T, W, c.z(41, 46), c.z(31, 34)); LB = [(f'rooms[{i+1}].label', r['label']) for i, r in enumerate(A) if r.get('label')]; ls, _ = same(c, LB, c.B, W, c.z(29, 25), c.z(26, 23)) if LB else (0, 0); lab = lambda x, y, t, m: (tx('p', x, y, W+30, ls, t, c.B, '#!a8401c', 1.2, m=m) if t else ''); dy = ls*1.2+c.z(0, -4) if LB else 0
    a = A[0]; w = max(width(nl[0][0], c.T, ns), width(a.get('label') or '', c.B, ls or 20)); x = 1186-(w+264)/2; o += f'<div class="wp-full" style="z-index:3"{M("light", 420)}>'+lab(x, 252-dy/2-ns*.3, a.get('label'), '')+tx('h3', x, 252+dy/2-ns*.3, w+30, ns, nl[0], c.T, INK, 1.2)+little(c, 'rooms[1]', a, x+w+34, 190, 230, 172, 0, STOPS)+'</div>'
    for i, (r, (x, y, w, h)) in enumerate(zip(A[1:], cells)):
        o += f'<div class="wp-full" style="z-index:2"{M("light", 560+i*150)}><div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h}px;background:{ROOMC[i % 6]};box-shadow:inset 0 0 0 1.3px #c9bca080"></div>'+lab(x+24, y+16, r.get('label'), '')+tx('h3', x+24, y+18+dy, w-30, ns, nl[i+1], c.T, INK, 1.2)+little(c, f'rooms[{i+2}]', r, x+w-(236 if n > 4 else 286), y+h-(148 if n > 4 else 164), 216 if n > 4 else 262, 134 if n > 4 else 150, i, STOPS)+'</div>'
    return o

# ---------------------------------------------------------------- 34
COATS = ['yellow-raincoat', 'red-duffle', 'green-apron', 'cream-cardigan', 'overalls', 'hat-and-bag']
@layout('coats', 'Three to six people, each with a coat on the rail', dict(title='text', sub='text?', people=('list', 3, 6, dict(name='text', role='text?', text='text?', coat=('one', COATS)))), 'pink', small=1)
def coats(c, d):
    o, b = head(c, d); A = d['people']; n = len(A); P = min(450 if n < 4 else 412, 1696/n); x0 = 960-P*n/2; o += im(c, 'n-rail', 137, 366, 1646, 48, z=1, more='filter:drop-shadow(0 6px 5px #7d694a24);'); rest = [k for k in range(6) if COATS[k] not in {q.get('coat') for q in A}]
    ns, nl = same(c, [(f'people[{i+1}].name', q['name']) for i, q in enumerate(A)], c.T, P-24, c.z(47, 56), c.z(34, 40)); RO = [(f'people[{i+1}].role', q['role']) for i, q in enumerate(A) if q.get('role')]; rs, _ = same(c, RO, c.B, P-24, c.z(31, 28), c.z(27, 24)) if RO else (0, 0); one = RO and all(width(q['name'], c.T, ns)+12+width(q.get('role') or '', c.B, rs) <= P-16 for q in A); T = [(f'people[{i+1}].text', q['text']) for i, q in enumerate(A) if q.get('text')]; ns = min(ns, c.z(41, 46)) if RO and not one else ns; ts, tl = samef(c, T, c.B, P-26, c.z(32, 28), c.z(27, 24), 2, None, 1.35) if T else (0, []); tl = iter(tl); lh = c.z(1.2, 1.1)
    for i, q in enumerate(A):
        cx = x0+P*(i+.5); k = COATS.index(q['coat']) if q.get('coat') else rest.pop(0); y = 872; o += im(c, 'n-peg', cx-29, 362, 58, z=3)+f'<div class="wp-full" style="z-index:2;transform-origin:{cx:.0f}px 394px"{M("swing", 260+i*90)}>'+im(c, f'n-coat{k+1}', cx-126, 384, 252, 470, more='filter:drop-shadow(8px 9px 7px #7d694a26);')+'</div>'
        if one: w = width(q['name'], c.T, ns); r = width(q.get('role') or '', c.B, rs); x = cx-(w+(12+r if r else 0))/2; o += tx('h3', x, y, w+20, ns, nl[i], c.T, INK, lh, m=M('fade', 640+i*90))+(tx('p', x+w+12, y+ns*lh*.8-rs*1.02, r+20, rs, q['role'], c.B, '#a66e51', 1.2, m=M('fade', 660+i*90)) if r else ''); y += ns*lh
        else:
            o += tx('h3', cx-P/2, y, P, ns, nl[i], c.T, INK, lh, 'center', M('fade', 640+i*90)); y += ns*lh
            if q.get('role'): o += tx('p', cx-P/2, y+2, P, rs, q['role'], c.B, '#a66e51', 1.25, 'center', M('fade', 660+i*90))
            y += rs*1.25+2 if RO else 0
        if q.get('text'): o += tx('p', cx-P/2, y+8, P, ts, next(tl), c.B, '#7f6551', 1.35, 'center', M('fade', 760+i*90))
    return o

# ---------------------------------------------------------------- 35
def guess(A, key, words):
    """Pick the picture that the name asks for; every picture once."""
    used = {q.get(key) for q in A}
    for q in A:
        if q.get(key) or q.get('art') or q.get('image'): continue
        t = q['name'].lower(); k = next((k for k, w in words if k not in used and any((p in t) if HAN.search(p) else re.search(rf'\b{p}s?\b', t) for p in w.split())), None)
        if k: q[key] = k; used.add(k)
DISHW = [('fish', '鱼 虾 蟹 fish bass salmon shrimp'), ('dumplings', '饺 包子 馄饨 点心 春卷 dumpling bun roll'), ('soup', '汤 锅 粥 煲 炖 soup stew pot'), ('eggs', '蛋 egg omelet'), ('oranges', '橙 橘 果 瓜 甜品 orange fruit dessert'), ('greens', '菜 蔬 菇 豆 沙拉 green salad vegetable mushroom')]
THINGW = [('blanket', '毯 被子 围巾 blanket towel'), ('thermos', '壶 保温杯 水杯 热水 汤 thermos bottle'), ('letter', '信 邀请函 贺卡 行程单 文件 letter card plan'), ('flowers', '花 flower'), ('biscuits', '饼 点心 零食 cookie biscuit snack'), ('oranges', '橘 橙 水果 orange fruit'), ('book', '书 本子 手册 教材 book notebook'), ('twocups', '杯 cup'), ('bag', '袋 包 bag'), ('calendar', '日历 calendar'), ('phone', '电话 手机 phone'), ('clock', '闹钟 时钟 clock'), ('gift', '礼物 礼品 gift present'), ('pad', '清单 便签 list note')]
DISH = dict(soup='soup', fish='fish', dumplings='dump', greens='green', eggs='egg', oranges='orange')
@layout('shared-table', 'Everyone brings something: four to six people, one dish each, around one long table', dict(title='text', items=('list', 4, 6, dict(who='text?', name='text', dish=('one', list(DISH))))), 'sage', small='br')
def shared_table(c, d):
    A = d['items']; n = len(A); guess(A, 'dish', DISHW); rest = [k for k in DISH if k not in {q.get('dish') for q in A}]; u = (n+1)//2; o = im(c, 'n-runner', 0, 398, 1920, 300, z=1); s, l = c.fit('title', d['title'], c.T, 1500, c.z(88, 110), c.z(60, 72), 1, ls=-.02); o += tx('h2', 100, 548-s*c.z(.625, .54), 1720, s, l, c.T, INK, c.z(1.25, 1.08), 'center', M('rise', 700), -.02, more='z-index:4')
    P = 1646/u; f = lambda q: (width(q['who'], c.B, 100)/100+.55 if q.get('who') else 0)+width(q['name'], c.B, 100)/100; ts = min([c.z(35, 31)]+[(1646/(u if i < u else n-u)-40)/f(q) for i, q in enumerate(A)])
    if ts < c.z(26, 23): c.stop('the names of the dishes are too long for one line each; shorten "who" or "name"')
    for i, q in enumerate(A):
        up = i < u; m = u if up else n-u; j = i if up else i-u; P = 1646/m; cx = 137+P*(j+.5); k = q.get('dish') or rest.pop(0); w = 418 if k == 'fish' else 322; h = w*800/(1040 if k == 'fish' else 800); x = cx-f(q)*ts/2; y = 432 if up else 622; o += f'<div class="wp-full" style="z-index:2"{M("land", 200+i*130)}>'+im(c, 'n-dish-'+DISH[k], cx-w/2, 58 if up else 1038-h, w, h, more='filter:drop-shadow(0 8px 8px #6f6a4a26);')+'</div>'
        if q.get('who'): ww = width(q['who'], c.B, ts); o += tx('p', x, y, ww+16, ts, q['who'], c.B, '#a66e51', 1.2, m=M('fade', 500+i*130), more='z-index:4'); x += ww+.55*ts
        o += tx('p', x, y, width(q['name'], c.B, ts)+20, ts, q['name'], c.B, '#6e5742', 1.2, m=M('fade', 500+i*130), more='z-index:4')
        if j < m-1: xx = cx+P/2-32; o += im(c, 'n-chop', xx, 56 if up else 704, 64, 326, m=M('fade', 120), more=f'rotate:{2 if (i+j) % 2 == 0 else -2}deg;')
    return o

# ---------------------------------------------------------------- 36
THING = dict(book=(330, 430, -14), oranges=(424, 196, -12), letter=(404, 244, -16), blanket=(520, 252, -18), flowers=(580, 290, -14), thermos=(190, 502, -20), biscuits=(200, 200, -8)); TF = dict(book='book', oranges='orange', letter='card', blanket='blanket', flowers='flower', thermos='thermos', biscuits='tin')
@layout('flat-lay', 'Four to eight things to bring or prepare, laid out on the table and seen from above', dict(title='text', items=('list', 4, 8, dict(name='text', text='text?', thing=('one', list(THING)+list(PICS)), art='art?', image='file?'))), 'beige', small='no')
def flat_lay(c, d):
    A = d['items']; n = len(A); s, l = c.fit('title', d['title'], c.T, 800, c.z(86, 100), c.z(60, 70), 2, None, c.z(1.3, 1.1), -.025, True); lh = c.z(1.3, 1.1); y0 = 92+len(l)*s*lh; o = tx('h2', 137, 92, 860, s, l, c.T, INK, lh, m=M('rise', 100), ls=-.025, more='z-index:4'); t = max(340, y0+34); F = 1002; C = {4: [(137, t, 400), (572, t, 400), (1024, 96, 759, 2)], 5: [(137, t, 400), (572, t, 400), (1024, 96, 430, 2), (1490, 96, 293)], 6: [(137, t, 400), (572, t, 400), (1024, 96, 430, 2), (1490, 96, 293, 2)], 7: [(137, t, 372), (560, t, 410, 2), (1024, 96, 520, 2), (1590, 96, 193, 2)], 8: [(137, t, 372, 2), (560, t, 400, 2), (1024, 96, 500, 2), (1560, 96, 223, 2)]}[n]
    cells = [(x, y+(F-y+26)/(k[0] if k else 1)*j, w, (F-y+26)/(k[0] if k else 1)-26, j) for x, y, w, *k in C for j in range(k[0] if k else 1)]; guess(A, 'thing', THINGW); used = {q.get('thing') for q in A}; rest = [k for k in list(THING)+['pad', 'cup'] if k not in used]
    for q in A:
        if not (q.get('thing') or q.get('art') or q.get('image')): q['thing'] = rest.pop(0)
    size = lambda q: (300, 240) if q.get('image') else (330, 230) if q.get('art') else THING[q['thing']][:2] if q['thing'] in THING else tuple(PICS[q['thing']]); nt = 82 if not any(q.get('text') for q in A) else c.z(112, 104)
    fit_ = lambda q, e: min(({4: 1.3, 5: 1.16}.get(n, 1.05)) if q.get('thing') in THING else 1.4, e[2]/size(q)[0], (e[3]-nt)/size(q)[1]); best = {0: (0, [])}      # which thing goes where: tall ones into tall places
    for i in range(n):
        new = {}
        for mask, (v, p) in best.items():
            for j in range(n):
                if mask >> j & 1: continue
                g = v+min(1, fit_(A[i], cells[j])); m = mask | 1 << j
                if m not in new or g > new[m][0]+1e-9: new[m] = (g, p+[j])
        best = new
    place = best[(1 << n)-1][1]; ns = min(c.fit(f'items[{i+1}].name', q['name'], c.T, cells[place[i]][2]+30, c.z(42, 47), c.z(31, 34), 1)[0] for i, q in enumerate(A)); T = [c.fit(f'items[{i+1}].text', q['text'], c.B, cells[place[i]][2]+30, c.z(31, 28), c.z(26, 23), 1 if n > 5 else 2)[0] for i, q in enumerate(A) if q.get('text')]; ts = min(T or [0])
    col = {}
    for i, q in enumerate(A): e = cells[place[i]]; col.setdefault(e[0], []).append((e[4], i, min(({4: 1.3, 5: 1.16}.get(n, 1.05)) if q.get('thing') in THING else 1.4, e[2]/size(q)[0])))
    KK = {}
    for e in col.values():
        room = max(cells[place[i]][1]+cells[place[i]][3] for _, i, _ in e)-min(cells[place[i]][1] for _, i, _ in e)-len(e)*nt-46*(len(e)-1); need_ = sum(size(A[i])[1]*k for _, i, k in e)
        for _, i, k in e: KK[i] = k*min(1, room/need_)
    for i, q in enumerate(A):
        x, y, w, h, j = cells[place[i]]; k = KK[i]; a, b = (v*k for v in size(q)); tl = wrap(q['text'], c.B, ts, w+30) if q.get('text') else []; H = ns*c.z(1.25, 1.15)+(len(tl)*ts*1.4+3 if tl else 0); bottom = j or (y > 300 and len(col[x]) == 1); yy = y+h-H-b-14 if bottom else y; dx = THING[q['thing']][2]*k if q.get('thing') in THING else 0; m = M('land', 260+i*110)
        if q.get('image') or q.get('art'): o += f'<div class="wp-full" style="z-index:3"{m}>'+(c.pic('image', q, (x, yy, a, b), q['name']) if q.get('image') else hero(c, 'art', q, x, yy, a, b, q['name'], True))+'</div>'
        else: o += im(c, ('n-k-'+TF[q['thing']]) if q['thing'] in THING else 'v-'+q['thing'], x+dx, yy, a, b, m=m, z=3, more='filter:drop-shadow(5px 8px 7px #7d694a26);' if q['thing'] in THING else '')
        o += tx('h3', x, yy+b+14, w+50, ns, q['name'], c.T, INK, c.z(1.25, 1.15), m=M('fade', 380+i*110))+(tx('p', x, yy+b+14+ns*c.z(1.25, 1.15)+3, w+50, ts, tl, c.B, BODY, 1.4, m=M('fade', 420+i*110)) if tl else '')
    return o

# ---------------------------------------------------------------- 37
def qb(p, q, r, t): return tuple((1-t)**2*p[k]+2*t*(1-t)*q[k]+t*t*r[k] for k in (0, 1))
ROAD = [qb((222, 955), (216, 880), (204, 842), t/10) for t in range(10)]+[qb((204, 842), (900, 700), (1610, 566), t/40) for t in range(40)]+[qb((1610, 566), (1582, 420), (1557, 281), t/12) for t in range(13)]
@layout('town-map', 'How to get there: three to five stops along one road on a hand-drawn map, the last one is the destination', dict(title='text', sub='text?', stops=('list', 3, 5, dict(name='text', text='text?'))), 'cream', small='no')
def town_map(c, d):
    S = d['stops']; n = len(S); o = im(c, 'n-map', 0, 0, 1920, 1080, z=1); s, l = c.fit('title', d['title'], c.T, 740, c.z(86, 100), c.z(58, 66), 3, 330, c.z(1.25, 1.1), -.025, True); lh = c.z(1.25, 1.1); H = len(l)*s*lh; o += tx('h2', 137, 102, 780, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025, more='z-index:4')
    if d.get('sub'): q, l2 = c.fit('sub', d['sub'], c.B, 720, c.z(35, 31), c.z(31, 27), 2); o += tx('p', 137, 102+H+24, 760, q, l2, c.B, SUB, 1.5, m=M('rise', 170), more='z-index:4')
    ry = lambda x: min(ROAD[10:51], key=lambda p: abs(p[0]-x))[1]; X = {3: [960], 4: [873, 1382], 5: [560, 960, 1382]}[n]; P = [(222, 955, 'r')]+[(x, ry(x), 'b') for x in X]+[(1557, 281, 'h')]; o += c.svg('<path d="M222 955Q216 880 204 842Q900 700 1610 566Q1582 420 1557 281" fill="none" stroke="#b07a60" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="1 19"/>', 2)+im(c, 'n-home', 1580, 102, 230, m=M('land', 1500))
    W = {'r': 520 if n < 5 else 300, 'b': {3: 560, 4: 440, 5: 320}[n], 'h': 240}; R = twos(c, [(f'stops[{i+1}].name', q['name'], f'stops[{i+1}].text', q.get('text'), W[P[i][2]], 2) for i, q in enumerate(S)], None, (c.z(42, 47), c.z(32, 36)), c.z(2, 0))
    for i, (q, (x, y, k), r) in enumerate(zip(S, P, R)):
        tw = max([width(t, c.T, r[0]) for t in r[1]]+[width(t, c.B, r[3]) for t in r[4]])+52; th = r[6]+26; a, b = dict(r=(x+52, y-th/2-6), b=(x-tw/2, y-52-th if n == 5 and i == 1 else y+50), h=(min(x+44, 1862-tw), y+54))[k]; o += f'<div class="wp-full" style="z-index:3"{M("fade", 620+i*320)}><div style="position:absolute;left:{a:.0f}px;top:{b:.0f}px;width:{tw:.0f}px;height:{th:.0f}px;background:#fbf5e6;border:1.2px solid #cbbd9e;border-radius:4px 6px 5px 7px;box-shadow:0 5px 8px #7d694a1f"></div>'+put2(c, a+24, b+12, tw-20, r, ink=INK, sub=BODY)+'</div>'
        o += f'<div class="wp-full" style="z-index:4"{M("land", 500+i*320)}><div style="position:absolute;left:{x-31:.0f}px;top:{y-31:.0f}px;width:62px;height:62px;border-radius:52% 48% 50% 50%;background:#b07a60;box-shadow:0 0 0 6px #f8f1e1"></div>'+tx('p', x-31, y-25, 60, 42, str(i+1), 'hand', '#fffaf0', 1, 'center', more='font-weight:600')+'</div>'
    return o

# ---------------------------------------------------------------- 38
RAIN = [(96, 150), (150, 330), (236, 60), (300, 250), (70, 480), (196, 520), (1640, 90), (1700, 300), (1790, 170), (1846, 380), (1584, 40), (1760, 520), (1838, 640), (1660, 610), (110, 700), (60, 900), (1730, 820), (1828, 960), (1540, 1010), (1660, 930)]
@layout('umbrella', 'One quotation under a big umbrella, with who said it', dict(title='text', by='text?', source='text?'), 'sage')
def umbrella(c, d):
    o = c.svg('<path d="'+''.join(f'M{x} {y}l-9 {44+i % 3*12}' for i, (x, y) in enumerate(RAIN))+'" fill="none" stroke="#a9b698" stroke-width="3" stroke-linecap="round" opacity=".55"/>', 1)+f'<div class="wp-full" style="z-index:2;transform-origin:976px 956px"{M("sway", 60)}>'+im(c, 'n-umb', 296, 20, 1360, 1040)+'</div>'
    s, l = c.fit('title', d['title'], c.T, c.z(640, 620), c.z(80, 88), c.z(50, 56), 5, 410, c.z(1.36, 1.1), -.02, True); lh = c.z(1.36, 1.1); H = len(l)*s*lh; y = max(556, min(600, 786-H/2)); q = l[0][0] in '“「"'; x = 276; o += hug(tx('h2', x-(s*c.z(.42, .3) if q else 0), y, 760, s, l, c.T, INK, lh, m=M('rise', 300), ls=-.02, more='z-index:4'+(f';padding-left:{s*c.z(.42, .3):.0f}px;text-indent:-{s*c.z(.42, .3):.0f}px' if q else '')))
    if d.get('by') or d.get('source'):
        y = 726; o += line2(1150, y, 210, '#a87860'); y += 44
        if d.get('by'): a, z = c.fit('by', d['by'], c.T, 560, c.z(47, 56), c.z(34, 38), 2); o += tx('h3', 1150, y, 600, a, z, c.T, INK, c.z(1.3, 1.15), m=M('rise', 620), more='z-index:4'); y += len(z)*a*c.z(1.3, 1.15)+8
        if d.get('source'): a, z = c.fit('source', d['source'], c.B, 560, c.z(33, 29), c.z(29, 25), 2); o += tx('p', 1150, y, 600, a, z, c.B, BODY, 1.5, m=M('rise', 680), more='z-index:4')
    return o

# ---------------------------------------------------------------- 39
@layout('postcard', 'How to reach us: a postcard with a short invitation, a stamp and two to five lines of details', dict(title='text', text='text?', sign='text?', postmark=('texts?', 1, 3), art='art?', image='file?', rows=('list', 2, 5, dict(label='text', value='text'))), 'pink', small=1)
def postcard(c, d):
    o = im(c, 'n-card', 137, 110, 1646, 860, more='filter:drop-shadow(0 14px 16px #7d694a2b);'); s, l = c.fit('title', d['title'], c.T, 660, c.z(104, 120), c.z(60, 70), 3, 400, c.z(1.29, 1.1), -.03, True); lh = c.z(1.29, 1.1); y = 206; o += tx('h2', 236, y, 700, s, l, c.T, INK, lh, m=M('rise', 200), ls=-.03); y += len(l)*s*lh; o += line2(236, y+18, 400, '#b98f78')
    if d.get('text'): q, l2 = c.fit('text', d['text'], c.B, 660, c.z(36, 31), c.z(31, 27), 5, 760-y-62 if d.get('sign') else 850-y-62, 1.7); o += tx('p', 236, y+62, 690, q, l2, c.B, BODY, 1.7, m=M('rise', 340))
    if d.get('sign'): f = c.T; q, l2 = c.fit('sign', d['sign'], f, 620, c.z(47, 60), c.z(36, 42), 1); o += tx('p', 236, 796, 640, q, l2, f, '#a66e51', 1.2, m=M('rise', 480), more='transform:rotate(-3deg);transform-origin:left center')
    o += loc(c, 954, 206, 16, 668, '<path d="M962 212Q965 410 961 550T962 868" fill="none" stroke="#baa98f" stroke-width="1.8" opacity=".6"/>'); q = d if d.get('art') or d.get('image') else {**d, 'art': 'warm-bouquet'}
    o += f'<div class="wp-full" style="z-index:3;transform:rotate(2deg);transform-origin:1555px 334px"><div class="wp-full"{M("land", 500)}>'+im(c, 'n-stamp', 1430, 186, 250, 297, more='filter:drop-shadow(0 4px 4px #7d694a26);')+f'<div style="position:absolute;inset:0;z-index:3">'+(c.pic('image', q, (1466, 224, 178, 218), d['title'].replace('\n', '')) if q.get('image') else hero(c, 'art', q, 1472, 236, 166, 194, d['title'].replace('\n', '')))+'</div></div></div>'
    if d.get('postmark'):
        T = d['postmark']; ys = {1: (0,), 2: (-26, 22), 3: (-44, 0, 44)}[len(T)]; big = 1 if len(T) == 3 else 0; g = '<g fill="none" stroke="#7f8f6d" stroke-width="3.2" opacity=".8"><circle cx="1207" cy="316" r="90"/><circle cx="1207" cy="316" r="77" stroke-width="1.7"/><path d="M1307 276q22 -13 43 0t43 0t43 0t40 0M1310 303q22 -13 43 0t43 0t43 0t36 0M1310 330q22 -13 43 0t43 0t43 0t36 0M1307 357q22 -13 43 0t43 0t43 0t40 0"/></g>'; t = ''
        for i, u in enumerate(T): f = 'hand' if i == big and not HAN.search(u) else ('type' if u.isdigit() else c.B); b = 52 if f == 'hand' else 30 if i == big else 24; a, z = c.fit(f'postmark[{i+1}]', u, f, 128 if i == big else 112, b, 19, 1); t += tx('p', 1117, 316+ys[i]-a*.55, 180, a, z, f, '#6a7a58', 1.1, 'center')
        o += f'<div class="wp-full" style="z-index:4;transform:rotate(-9deg);transform-origin:1207px 316px"><div class="wp-full"{M("land", 820)}>'+loc(c, 1100, 210, 400, 212, g)+t+'</div></div>'
    R = d['rows']; n = len(R); P = min(88, 332/n+(8 if n < 5 else 0)); y0 = 872-P*n; ks, kl = same(c, [(f'rows[{i+1}].label', r['label']) for i, r in enumerate(R)], c.B, 180, c.z(32, 27), c.z(27, 23)); kw = max(width(r['label'], c.B, ks) for r in R)+30; vs, vl = same(c, [(f'rows[{i+1}].value', r['value']) for i, r in enumerate(R)], c.B, 650-kw, c.z(40, 35), c.z(27, 24)); g = ''
    for i in range(n): y = y0+P*(i+1); b = y-16; o += tx('p', 1030, b-ks*1.06, kw, ks, kl[i], c.B, '#a66e51', 1.3, m=M('fade', 620+i*110))+tx('p', 1030+kw, b-vs*1.04, 660-kw, vs, vl[i], c.B, INK, 1.3, m=M('fade', 620+i*110)); g += f'<path d="M1030 {y:.0f}Q1200 {y+3:.0f} 1370 {y-1:.0f}T1680 {y:.0f}" fill="none" stroke="#baa98f" stroke-width="1.8" opacity=".6"/>'
    return corner(o+loc(c, 1020, y0, 670, 880-y0, g), 'z-index:2;transform:rotate(-1.2deg);transform-origin:960px 540px')
