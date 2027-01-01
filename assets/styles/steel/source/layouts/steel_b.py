# -*- coding: utf-8 -*-
"""Steel layouts 11–20: billet, twisted cable, springs, key, pin board, steel rolls, dominoes, tower, telescope, staircase."""
import math
from steel_core import *

@layout('resource-allocation', '一笔总量分成二到六份，各占多少', dict(title='text', items=('list', 2, 6, dict(name='text', text='text?', value='number')), unit='text?', total='text?'), film='u')
def allocation(c, d):
    it = d['items']; n = len(it); V = [q['value'] for q in it]; T = sum(V); u = c.u(d['unit'] if d.get('unit') is not None else '%'); dec = decimals(V)
    if min(V) <= 0: c.stop('every value must be more than 0; leave empty shares out')
    if u in ('%', '％') and abs(T-100) > 1.01: c.stop(f'the shares add up to {T:g}%, not 100%. Correct the values, or set "unit" when they are amounts')
    P = [v/T*100 for v in V]; W = 1712-14*(n-1); w = [W*p/100 for p in P]; red = V.index(max(V)); dark = min((i for i in range(n) if i != red), key=lambda i: (V[i], -i)) if n > 2 else -1
    need = 240; inside = min(w) >= need; cw = [x-(44 if i < n-1 else 0) for i, x in enumerate(w)] if inside else [1712/n-34]*n; tl = c.fit('total', d.get('total') or c.z('合计 ', 'Total ')+fmt(T, dec)+u, 1300, 30, 24, 1, 400)[1][0]
    tiny = [min(206 if i == red else 116, .46*x)*.9 < 30 or width(fmt(v, dec), c.f(700), 30, -.02)+width(u, c.f(700), 15)+1 > x*.9 for i, (v, x) in enumerate(zip(V, w))]; tail = [f' {fmt(v, dec)}{u}' if t and not inside else '' for v, t in zip(V, tiny)]
    nm, s1 = c.group('items[{}].name', [q['name']+t for q, t in zip(it, tail)], cw, 50 if c.zh and inside else 43, 26, 2, ls=c.z(0, -.01), h=132); cap = [min(50 if c.zh else 43, x*(.20 if c.zh else .169)) for x in w]
    if inside and not s1 and any(width(q['name'], c.f(700), k, c.z(0, -.01)) > x for q, k, x in zip(it, cap, w)): s1 = f'font-size:{min(k*x/max(1, width(q["name"], c.f(700), k, c.z(0, -.01))) for q, k, x in zip(it, cap, w)):.0f}px'
    tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], cw, 28, 21, 4, 400, lh=1.55, h=175); o = ''; leg = ''; off = 0; X0 = []; x = 0
    for i in range(n):
        X0.append(x); x += w[i]+14; k = 'pick' if i == red else 'dark' if i == dark else ''; num = fmt(V[i], dec); base = min(206 if i == red else 116, .46*w[i]); f = c.f(700)
        z = base
        while z > 14 and width(num, f, z, -.02)+width(u, f, z*.5)+.03*z > w[i]*.9: z -= 1
        inner = X(num)+(f'<span>{X(u)}</span>' if u else ''); small = bool(tail[i])
        if tail[i]: small = True; nm[i] = nm[i][:-len(X(tail[i]))]+f' <b>{X(tail[i].strip())}</b>' if nm[i].endswith(X(tail[i])) else nm[i]
        use = f'{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}'
        under = f'<div class="st-use">{use}</div>'
        o += f'<div class="st-cut {k}" data-v="{V[i]:.10g}" style="--p:{r2(V[i])};--o:{r2(off)}"><div class="st-metal" aria-hidden="true"><i></i></div>{"" if small else el("strong", "", inner, "" if z >= base-.01 else f"font-size:{z:.0f}px")}{under if inside else ""}</div>'
        leg += '' if inside else f'<div class="st-use lead {k}" style="left:@{i}@px;width:{cw[i]:.0f}px">{use}</div>'; off += P[i]
    if not inside:                                                     # narrow pieces: the words stand in their own columns, a thin line leads up to each piece
        gap = 34; pos = X0[:]
        for i in range(n-1, -1, -1): pos[i] = min(pos[i], (pos[i+1] if i < n-1 else 1712+gap)-gap-cw[i])
        for i in range(n): pos[i] = max(pos[i], 0 if i == 0 else pos[i-1]+cw[i-1]+gap)
        for i in range(n): leg = leg.replace(f'@{i}@', f'{pos[i]:.0f}')
        ln = ''.join(f'<path d="M{X0[i]+min(14, w[i]/2):.1f} 390V{404+5*(i % 3)}H{pos[i]+1:.1f}V438"/>' for i in range(n)); leg = f'<svg class="st-lines" viewBox="0 0 1712 600" aria-hidden="true">{ln}</svg>'+leg
    return head(c, d)+f'<div class="st-total"><i aria-hidden="true"></i>{el("p", "", X(tl))}<i aria-hidden="true"></i></div><div class="st-ingot" style="--n:{n}">{o}{leg}</div>'

def crew(c, field, it, w, big, cls, at, small=None, lines=3, pick=False):
    n = len(it); a, s1 = c.group(field+'[{}].name', [q['name'] for q in it], w, big, 32, 2 if n < 4 else 1, lh=1.25, h=110); b, s2 = c.group(field+'[{}].text', [q.get('text') for q in it], w, small or c.z(29, 27), 21, lines if n < 4 else 2, 400, lh=1.55)
    return f'<div class="st-crew{cls}">'+''.join(f'<article{" class=pick" if pick and i == 0 else ""} data-at="{at[0]+i*at[1]}">{el("h3", "", x, s1)}{el("p", "", y, s2) if y else ""}</article>' for i, (x, y) in enumerate(zip(a, b)))+'</div>'

@layout('team-collaboration', '三种角色或力量合成一件事，黑底', dict(title='text', items=('list', 3, 3, dict(name='text', text='text?')), **PIC), tone='dark', film='r')
def team(c, d):
    return head(c, d)+f'<div class="st-art">{c.scene(d, "r", c.z("三股钢缆穿过红色箍环，拧成一根钢绳", "Three steel strands pass through a red collar and twist into one cable"), (660, 240, 1156, 740))}</div>'+crew(c, 'items', d['items'], 470, 54, '', (500, 200))

CW, HM, Y0 = 1712, 428, 560      # the same numbers as in parts/motion.js: width, tallest spring, middle of the base
def coil(h): f = min(range(32), key=lambda k: abs(math.log(h/(152.6*(4.6/1.55)**(k/31))))); return f'background-position:{-(f%8)*220}px {-(f//8)*520}px;transform:scaleY({h/(152.6*(4.6/1.55)**(f/31)):.4f})'
def strip(H):
    """A smooth line through the top of every spring that never overshoots."""
    X_ = [CW*(i+.5)/len(H) for i in range(len(H))]; Y = [Y0-h for h in H]; d = [(Y[i+1]-Y[i])/(X_[i+1]-X_[i]) for i in range(len(H)-1)]; m = [d[0]]+[0 if a*b <= 0 else 2*a*b/(a+b) for a, b in zip(d, d[1:])]+[d[-1]]; L = 108
    P = [(X_[0]-L, Y[0]-m[0]*L*.55)]+list(zip(X_, Y))+[(X_[-1]+L, Y[-1]+m[-1]*L*.55)]; M = [m[0]*.35]+m+[m[-1]*.35]
    return f'M{P[0][0]:.1f} {P[0][1]:.1f}'+''.join(f'C{P[i][0]+(P[i+1][0]-P[i][0])/3:.1f} {P[i][1]+M[i]*(P[i+1][0]-P[i][0])/3:.1f} {P[i+1][0]-(P[i+1][0]-P[i][0])/3:.1f} {P[i+1][1]-M[i+1]*(P[i+1][0]-P[i][0])/3:.1f} {P[i+1][0]:.1f} {P[i+1][1]:.1f}' for i in range(len(P)-1))

@layout('response-trend', '一项指标在三到八个时期里往下走或往上走', dict(title='text', label='text', unit='text?', items=('list', 3, 8, dict(name='text', value='number')), now='text?', change='text?', versus='text?'), film='s')
def trend(c, d):
    it = d['items']; V = [q['value'] for q in it]; n = len(V); mx = max(V); u = d.get('unit') or ''; dec = decimals(V); f = c.f(700)
    if min(V) < 0 or mx <= 0: c.stop('"items" values must be 0 or more on this page')
    rise = V[-1] > V[0]; cx = lambda i: CW*(i+.5)/n; near = [v for i, v in enumerate(V) if (cx(i) < 582 if rise else cx(i) > 1130)]; k = min(HM/mx, 268/(max(near) or 1) if near else 9e9); H = [max(40, v*k) for v in V]; c.cls = 'rise' if rise else ''; sp = strip(H); pitch = CW/n-10
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], pitch, 28, 18, 1); lab = [fmt(v, dec) for v in V]; hz = next((z for z in range(46, 21, -1) if all(width(t, f, z) <= pitch for t in lab)), 0)
    if not hz: c.stop('the figures are too long; use a larger unit (万, 亿, k, M)')
    lb, s2 = c.one('label', d['label'], 700 if not rise else 640, 28, 23); pct = round((V[-1]/V[0]-1)*100) if V[0] else None; ch = d.get('change') or (fmt(pct, 0, True)+'%' if pct is not None else fmt(V[-1]-V[0], dec, True)); vs = d.get('versus') or c.z('较', 'vs. ')+it[0]['name']
    nw, s3 = c.one('now', d.get('now') or it[-1]['name']+' · '+d['label'], 640, 30, 22, 1, 400); vz = next((z for z in range(30, 20, -1) if width(vs, f, z) <= 250), 0)
    if not vz: c.stop(f'"versus" is too long: "{vs}". Write it short, e.g. "{c.z("较年初", "vs. January")}"')
    w2 = max(width(ch, f, 64), width(vs, f, vz)); num = lab[-1]; uw = width(u, f, 44)+14 if u else 0; z = next((z for z in range(176, 79, -2) if width(num, f, z, -.02)+uw+36+w2 <= 620), 0)
    if not z: c.stop('the last value, its unit and "change" do not fit next to each other; use a shorter unit or a larger one (万, k)')
    o = f'<p class="st-what">{el("b", "", lb, s2)}{" "+el("span", "", X(u)) if u else ""}</p><div class="st-bed" aria-hidden="true"></div>'+''.join(f'<i class="st-coil" aria-hidden="true" style="left:{cx(i):.1f}px;{coil(h)}"></i>' for i, h in enumerate(H))
    o += f'<svg viewBox="0 0 {CW} 640" aria-hidden="true"><g fill="none"><path class="tp" d="{sp}" transform="translate(0 -14)"/><path class="hl" d="{sp}" transform="translate(0 -29)"/><path class="fr" d="{sp}" transform="translate(0 10)"/><path class="ed" d="{sp}" transform="translate(0 2.5)"/></g></svg>'
    o += ''.join(el('strong', 'st-hour'+(' pick' if i == n-1 else ''), X(lab[i]), f'left:{cx(i):.1f}px;top:{Y0-H[i]-48:.1f}px', '' if hz == 46 else f'font-size:{hz}px')+el('span', 'st-wk', nm[i], f'left:{cx(i):.1f}px', s1) for i in range(n))
    return head(c, d)+f'<div class="st-press">{o}</div><div class="st-now">{el("p", "", nw, s3)}{el("div", "st-big", X(num)+(f"<span>{X(u)}</span>" if u else ""), "" if z == 176 else f"font-size:{z}px")}<div class="st-up">{el("strong", "st-cutby", X(ch))}{el("span", "", X(vs), "" if vz == 30 else f"font-size:{vz}px")}</div></div>'

@layout('reusable-method', '二到四步的方法，最后一步把锁打开', dict(title='text', items=('list', 2, 4, dict(name='text', text='text?')), **PIC), film='y')
def method(c, d):
    it = d['items']; n = len(it); w = (1712-(n-1)*56)/n; a, s1 = c.group('items[{}].name', [q['name'] for q in it], w, c.z(48, 54), 32, 1, ls=c.z(0, -.015)); b, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, c.z(29, 28), 22, 4, 400, lh=1.55, h=172)
    return head(c, d)+f'<div class="st-art">{c.scene(d, "y", c.z("一把红色钥匙插进钢片叠成的挂锁，锁已经弹开", "A red key in a padlock made of stacked steel plates, with the shackle sprung open"), (104, 236, 1712, 490))}</div><div class="st-steps3">'+''.join(f'<article data-at="{700+i*350}">{el("h3", "", x, s1)}{el("p", "", y, s2) if y else ""}</article>' for i, (x, y) in enumerate(zip(a, b)))+'</div>'

@layout('touchpoint-heatmap', '几个对象在几个时期（或几项标准）上的得分，三到七行、三到十列，黑底', dict(title='text', label='text', scale='text?', columns=('texts', 3, 10), rows=('list', 3, 7, dict(name='text', values='numbers')), max='number?'), tone='dark', film='h')
def heatmap(c, d):
    C, R = d['columns'], d['rows']; nc, nr = len(C), len(R)
    for i, r in enumerate(R):
        if len(r['values']) != nc: c.stop(f'"rows[{i+1}].values" has {len(r["values"])} entries; there are {nc} columns')
    A = [v for r in R for v in r['values']]; mx = max(A); full = d.get('max') or next((x for x in (5, 10, 100) if mx <= x), mx); dec = decimals(A)
    if min(A) < 0 or mx > full: c.stop('values must be 0 or more'+(f' and at most "max" ({full:g})' if d.get('max') else ''))
    py = 478/(nr-1); em = min(96, 1396/nc*.45, py*.803); dv = max(max(b-a for a, b in zip(p['values'], q['values'])) for p, q in zip(R, R[1:])); up = min(.92/full, (py/em-.69)/dv if dv > 0 else 9)
    nm, s1 = c.group('rows[{}].name', [r['name'] for r in R], 262 if c.zh else 270, min(42, py*.36), 21, 2, lh=1.15, h=py-20); cn, s2 = c.group('columns[{}]', C, 1396/nc-10, 28, 18, 1); lb, s3 = c.one('label', d['label'], 1100, 28, 23); sc, s4 = c.one('scale', d.get('scale') or c.z(f'0–{full:g} 分', f'0–{full:g} points'), 560, 28, 22, 1, 400)
    if s1 == f'font-size:{int(min(42, py*.36))}px': s1 = ''
    o = ''.join(f'<i class="st-row-line" style="--r:{i}" aria-hidden="true"></i>{el("h3", "", x, f"--r:{i}", s1)}' for i, x in enumerate(nm))+''.join(el('span', 'st-turn', x, f'--c:{j}', s2) for j, x in enumerate(cn)); long = max(len(fmt(v, dec)) for v in A) > 3
    o += ''.join(f'<div class="st-pin{" pick" if v == mx and mx > 0 else ""}" style="--r:{i};--c:{j};--v:{v:g}"><i class="mir" aria-hidden="true"><i></i></i><i class="rim" aria-hidden="true"></i><i class="well" aria-hidden="true"><i></i></i>{el("b", "", fmt(v, dec), "font-size:.42em;--h:calc(var(--v)*var(--up)*2.381em)" if long else "")}</div>' for i, r in enumerate(R) for j, v in enumerate(r['values']))
    return head(c, d)+f'<p class="st-what st-scale">{el("b", "", lb, s3)} {el("span", "", sc, s4)}</p><div class="st-touch" data-full="{full:g}" style="--rows:{nr};--cols:{nc};--up:{up:.4f}"><div class="st-deck" aria-hidden="true"></div>{o}</div>'

@layout('demand-ranking', '三到八项按多少排名，第一名最大', dict(title='text', label='text', note='text?', items=('list', 3, 8, dict(name='text', value='number')), unit='text?'), film='c0')
def ranking(c, d):
    it = sorted(d['items'], key=lambda q: -q['value']); V = [q['value'] for q in it]; n = len(it); u = c.u(d.get('unit') or ''); dec = decimals(V); f, ls = c.f(700), c.z(0, -.01)
    if min(V) < 0 or V[0] <= 0: c.stop('"items" values must be 0 or more')
    pc = u in ('%', '％') and V[0] <= 100; per = 1 if pc and V[0] >= 60 else V[0]/86; N = [v/per for v in V]; py = min(200, 536/(n-1)); em = min(116, py*.7463); full = min(14.6, 1256/N[0]); rad = lambda v: math.sqrt(.36**2+14.6*.1/math.pi*(1-v/100))
    free = 1712-N[0]*full-rad(N[0])*em-34; num = lambda v: X(fmt(v, dec))+(f'<span>{X(u)}</span>' if u else ''); wid = lambda v, z: width(fmt(v, dec), f, z, -.02)+(width(u, f, z*.5, -.02)+.04*z if u else 0); big = min(220, math.floor(220*free/wid(V[0], 220)))
    if big < 84: c.stop('the top figure is too long; use a larger unit (万, 亿, k, M)')
    lb, s1 = c.one('label', d['label'], 700, 28, 23); nt, s2 = c.one('note', d['note'], 800, 28, 22, 1, 400) if d.get('note') else ('', ''); hz = em*c.z(.42, .37); o = ''
    small = min(80, max(40, math.floor(py*.62))); reel = lambda v: (lambda k: f'background-position:{-(k % 8)*2.85:.2f}em {-(k//8)*2.64:.2f}em')(round(max(0, min(100, v))/100*39))
    for i, q in enumerate(it):
        tip = N[i]*full; left = lambda j: N[j]*full-rad(N[j])*em-14; w = width(q['name'], f, hz, ls); out = min(left(i), left(i+1) if i < n-1 else 9e9) < 36+w; nw = wid(V[i], small if i else big)
        if out and tip+rad(N[i])*em+34+nw+24+w > 1770 or not out and w > 1100: c.stop(f'"items" name "{q["name"]}" is too long for this page; shorten it')
        o += f'<div class="st-run{" pick" if i == 0 else ""}{" out" if out else ""}" style="--r:{i};--v:{r2(N[i])};--ro:{rad(N[i]):.3f}{f";--nw:{nw:.0f}px" if out else ""}"><i class="tape" aria-hidden="true"></i><i class="reel" aria-hidden="true" style="{reel(N[i])}"></i>{el("h3", "", X(q["name"]))}{el("strong", "", num(V[i]), f"--big:{big}px" if i == 0 else "" if small == 80 else f"font-size:{small}px")}</div>'
    return head(c, d)+f'<p class="st-what st-scale">{el("b", "", lb, s1)}{" "+el("span", "", nt, s2) if nt else ""}</p><div class="st-rolls" data-per="{per:.6g}" style="--rows:{n};--full:{full:.3f}px">{o}</div>'

@layout('risk-register', '二到五项风险或常见问题：信号、应对、负责人，黑底', dict(title='text', items=('list', 2, 5, dict(name='text', signal='text?', action='text', owner='text?')), heads=('texts?', 2, 4), **PIC), tone='dark', film='o')
def risks(c, d):
    it = d['items']; n = len(it); has = {k: [bool(q.get(k)) for q in it] for k in ('signal', 'owner')}; keys = ['name']+[k for k in ('signal', 'action', 'owner') if k == 'action' or any(has[k])]; m = len(keys)
    for k, v in has.items():
        if any(v) and not all(v): c.stop(f'give every item "{k}", or none of them')
    H = d.get('heads') or [dict(name=c.z('关注风险', 'Risk'), signal=c.z('触发信号', 'Signals'), action=c.z('应对动作', 'Response'), owner=c.z('牵头角色', 'Owner'))[k] for k in keys]
    if len(H) < m: c.stop(f'"heads" needs {m} entries, one for each row: {", ".join(keys)}')
    big = m == 2 or n == 2 and m == 3; own = 'owner' in keys; w = 1536/n-36; base = min(38 if m == 2 else 34, w/10) if big else min(c.z(28, 26), (1536/n-34)/c.z(10.4, 12.6)); lines = 4 if m == 2 else 2 if own or big else 3; hd, s0 = c.group('heads[{}]', H[:m], 164, 28 if big else 26, 19, 1, 400); o = ''
    if s0 == 'font-size:26px' or not big: s0 = '' if s0 == 'font-size:26px' else s0
    else: s0 = s0 or 'font-size:28px'
    nb = c.z(58, 54) if big else c.z(44, 40); nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, nb, 27, 1, ls=c.z(0, -.01), lh=1.27); s1 = f'font-size:{nb}px' if big and not s1 else s1
    mid = [k for k in keys if k in ('signal', 'action')]; b, s2 = c.group([f'items[{i+1}].{k}' for k in mid for i in range(n)], [q[k] for k in mid for q in it], w, base, 20, lines, 400, lh=1.5)
    s2 = (s2 or f'font-size:{int(base)}px') if big else '' if s2 == f'font-size:{int(base)}px' else s2
    ow, s3 = c.group('items[{}].owner', [q.get('owner') for q in it], w, base, 19, 1, 400)
    if s3 == f'font-size:{int(base)}px': s3 = ''
    cells = dict(zip(mid, (b[i:i+n] for i in range(0, len(b), n)))); cells.update(name=nm, owner=ow); size = dict(name=s1, signal=s2, action=s2, owner=s3)
    for j, k in enumerate(keys): t = 'h3' if j == 0 else 'p'; o += f'<div class="st-rk r{dict(name=0, signal=1, action=2, owner=3)[k]}" role="row" data-at="{500+j*170}">{el("span", "", hd[j], s0, more=" role=rowheader")}'+''.join(el(t, '', x, size[k], more=' role="cell"') for x in cells[k])+'</div>'
    return head(c, d)+f'<div class="st-art">{c.scene(d, "o", c.z("一排正在倒下的钢骨牌，被一块红色的挡住，后面的都还站着", "A row of falling steel dominoes stopped by a red one; those behind it still stand"), (104, 214, 1712, 390))}</div><div class="st-risk" style="--cols:{n}{";top:690px" if m == 2 else ";top:650px" if big else ""}" role="table">{o}</div>'

@layout('capability-hierarchy', '三到六层，上面的靠下面的撑着', dict(title='text', items=('list', 3, 6, dict(name='text', text='text?'))), film='l')
def tower(c, d):
    it = d['items']; n = len(it); em = min(106, 738/(3.27+1.5497*(n-1))); b1, b2 = min(56, .62*em), min(c.z(31, 29), c.z(.40, .38)*em); has = any(q.get('text') for q in it); nm, s1 = c.group('items[{}].name', [q['name'] for q in it], 688, b1, 26, 1, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], 688, b2, 20, 2, 400, lh=1.22, h=em*1.5497-b1*1.5)
    s1, s2 = ('' if s == f'font-size:{int(b)}px' else s for s, b in ((s1, b1), (s2, b2))); up = '<i class="fl up" aria-hidden="true"></i>'
    return head(c, d)+f'<div class="st-tower" style="--n:{n}">'+''.join(f'<article class="st-tier{" top" if i == 0 else " base" if i == n-1 else ""}" style="--i:{n-1-i}"><i class="fl cv" aria-hidden="true"></i>{up*(i > 0)}<i class="ln" aria-hidden="true"></i><div>{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>' for i in range(n))+'</div>'

@layout('cohort-funnel', '三到六步的转化漏斗，一步比一步少', dict(title='text', items=('list', 3, 6, dict(name='text', value='number')), label='text?', headline='text?', text='text?', unit='text?'), film='t0')
def funnel(c, d):
    it = d['items']; V = [q['value'] for q in it]; n = len(it); mx = max(V); u = d.get('unit') or ''; w = 966/n; f = c.f(700); dec = decimals(V)
    if min(V) < 0 or V[0] <= 0: c.stop('"items" values must be 0 or more, and the first one more than 0')
    if any(b > a for a, b in zip(V, V[1:])): c.stop('each step must be no larger than the one before; for values that go up use results-chart')
    rat = lambda i: f'{max(.12, V[i]/mx):.4f}'; b1, b2 = min(c.z(40, 36), w*c.z(.166, .149)), min(76, w*.33); nm, s1 = c.group('items[{}].name', [q['name'] for q in it], [w+185]+[w-10]*(n-1), b1, 18, 2, ls=c.z(0, -.01), h=b1*2.7); s1 = '' if s1 == f'font-size:{int(b1)}px' else s1
    lab = [fmt(v, dec) for v in V]; z = b2
    while z > 22 and any(width(t, f, z, -.02) > w-12 for t in lab[1:]): z -= 1
    if any(width(t, f, z, -.02) > w-6 for t in lab[1:]): c.stop('the figures are too long; use a larger unit (万, k, M)')
    lb, s2 = c.one('label', d.get('label') or c.z(f'从{it[0]["name"]}到{it[-1]["name"]}', f'{it[0]["name"]} to {it[-1]["name"].lower()}'), 390, 30, 22, 2, 400, lh=1.4, h=84); pc = V[-1]/V[0]*100; num, s3 = c.big('share', f'{pc:.0f}' if pc >= 1 or pc == 0 else f'{pc:.1f}' if pc >= .1 else f'{float(f"{pc:.1g}"):f}'.rstrip('0'), '%', 430, 208, 120)
    loss = [a-b for a, b in zip(V, V[1:])]; k = loss.index(max(loss)); auto = c.z(f'最大{"人数" if u == "人" else ""}流失：\n{it[k]["name"]} → {it[k+1]["name"]}，{fmt(loss[k], dec)} {u}', f'Largest drop-off:\n{it[k]["name"]} → {it[k+1]["name"]}: {fmt(loss[k], dec)} {u}').rstrip(); hl, s4 = c.one('headline', d['headline'], 390, 35, 26, 2, lh=1.4, h=98) if d.get('headline') else ('', '')
    t2, s5 = c.one('text', d.get('text') or auto, 390, c.z(28, 25), 20, 4, 400, lh=1.5, h=128 if '<br>' in hl else 170); two = any('<br>' in x for x in nm); mt = f'min-height:{(int(s1[10:-2]) if s1 else b1)*2.6:.0f}px' if two else ''
    return head(c, d)+f'<div class="st-scope" style="--n:{n}" aria-hidden="true"><div class="st-tubes">'+''.join(f'<i class="sh" style="--i:{i};--d:{rat(i)}"></i>' for i in range(n))+''.join(f'<div class="st-tube{" bell" if i == 0 else ""}{" pick" if i == n-1 else ""}" style="--i:{i};--d:{rat(i)};--pd:{rat(max(0, i-1))}"><i class="bd"><i></i></i>{"<i class=bl><i></i></i>" if i == 0 else ""}<i class="rg"></i></div>' for i in range(n))+f'</div></div><div class="st-stages" style="--n:{n}">'+''.join(f'<div class="st-stage{" pick" if i == n-1 else ""}" style="--i:{i}">{el("h3", "", nm[i], s1, mt)}{el("strong", "", X(lab[i]), "" if z == b2 else f"font-size:{z:.0f}px")}</div>' for i in range(n))+f'</div><div class="st-keep">{el("p", "", lb, s2)}{el("div", "st-big", num, s3)}</div><div class="st-then" data-unit="{html.escape(u)}"{"" if d.get("text") else " data-auto=1"}>{el("h3", "", hl, s4) if hl else ""}{el("p", "", t2, s5)}</div>'

@layout('improvement-waterfall', '从起点到结果，三到六项各推了多少（也可以往下掉）', dict(title='text', label='text', start=('obj', dict(name='text?', value='number')), items=('list', 3, 6, dict(name='text', value='number')), end='text?', unit='text?', total_label='text?', total_unit='text?'), film='z0')
def waterfall(c, d):
    it = d['items']; S = d['start']; n = len(it); u = d.get('unit') or ''; V = [q['value'] for q in it]; dec = decimals([S['value']]+V); lv = [S['value']]; f = c.f(700); w = min(340, 1619/(n+2))
    for v in V: lv.append(round(lv[-1]+v, 4))
    if min(lv) < 0 or max(lv) <= 0: c.stop('the running total may not drop below 0')
    mx = max(lv); U = min(8.2, 607/mx) if mx >= 30 else 500/mx; tight = [i == n-1 or V[i+1] < 0 for i in range(n)]; nm, s1 = c.group('items[{}].name', [q['name'] for q in it], [w-100 if t else w+30 for t in tight], min(30, w*.114), 19, 2, h=60); s1 = '' if s1 == f'font-size:{int(min(30, w*.114))}px' else s1; ends, s2 = c.group('{}', [S.get('name') or c.z('起点', 'Baseline'), d.get('end') or c.z('最终结果', 'Final result')], w-16, 32, 20, 1)
    short = u if u in ('%', '％', '‰') or len(u) == 1 else ''; b1 = min(92, w*.34)
    def post(i, x, l, cls):
        num = fmt(l, dec); z = b1
        hid = not i and l*U < 190 and V[0] > 0          # the first step rises right in front of this post: its words stay left of it
        while z > 26 and width(num, f, z, -.02)+width(short, f, z*.5)+.03*z > w-(50 if hid else 20): z -= 1
        if width(num, f, z, -.02) > w-16: c.stop(f'the figures are too long ({num}); use a larger unit (万, 亿, k, M)')
        if l*U < 190: cls += ' short'+(' hid' if hid else '')
        return f'<div class="st-post{cls}" style="--c:{i};--l:{r2(l)}"><i aria-hidden="true"></i><div>{el("strong", "", X(num)+(f"<span>{X(short)}</span>" if short else ""), "" if z == b1 else f"font-size:{z:.0f}px")}{el("h3", "", x, s2)}</div></div>'
    o = post(0, ends[0], lv[0], ' fall' if V[0] < 0 else '')+post(n+1, ends[1], lv[-1], ' end')
    for i, v in enumerate(V):
        z = 10+sum(1 if q > 0 else -1 for q in V[:i+1]); low = lv[i+1]*U < 118; num = fmt(v, dec, True); b = min(72, w*.28); q = b
        while q > 24 and width(num, f, q, -.02) > (w-108 if tight[i] else w+20): q -= 1
        sh = max(0, width(num, f, q, -.02)/2-(w-93)/2+22, max(width(t, f, float(s1[10:-2]) if s1 else min(30, w*.114)) for t in nm[i].split('<br>'))/2-(w-93)/2+8) if not tight[i] else 0      # wide words move right, clear of the step before
        o += f'<div class="st-rise{" down" if v < 0 else ""}{" low" if low else ""}" style="--c:{i+1};--b:{r2(lv[i])};--v:{r2(v)};--z:{z}"><i class="wl" aria-hidden="true"></i><i class="fl" aria-hidden="true"></i><div{f" style=left:{110+sh:.0f}px;right:{93-sh:.0f}px" if sh > .5 else ""}>{el("strong", "", X(num), "" if q == b else f"font-size:{q:.0f}px")}{el("h3", "", nm[i], s1)}</div></div>'
    lb, s3 = c.one('label', d['label'], 900, 28, 23); g = lv[-1]-lv[0]; tl, s4 = c.one('total_label', d.get('total_label') or c.z(f'{n} 项合计', f'All {n} together'), 620, 30, 22, 1, 400); ut = d['total_unit'] if d.get('total_unit') is not None else c.z('个百分点', 'percentage\npoints') if u == '%' else u; tu, s5 = c.one('total_unit', ut, 260, 40, 24, 2) if ut else ('', '')
    return head(c, d)+f'<p class="st-what st-scale">{el("b", "", lb, s3)}</p><div class="st-climb" data-dec="{dec}" style="--n:{n};--u:{U:.6g}px">{o}<i class="st-bead" style="--c:{n+1};--l:{r2(lv[-1])}" aria-hidden="true"><i></i></i></div><div class="st-total20">{el("p", "", tl, s4)}<div>{el("strong", "", X(fmt(g, dec, True)))}{el("span", "", tu, s5) if tu else ""}</div></div>'
