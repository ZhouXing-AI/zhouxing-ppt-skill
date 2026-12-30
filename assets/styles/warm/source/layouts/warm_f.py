# -*- coding: utf-8 -*-
"""Ten more flexible Warm layouts (pages 90–99). Same rules as layouts.py: content in, positions worked out here."""
from warm_core import *
from warm_a import two, twos, put2, shot
from warm_b import tint, grad, panel, hf
from warm_c import same
from warm_d import samet, rz, lift, CLAY
from warm_e import foot, turn, deep, dots
import warm_qr as qr,  functools
def whole(c, d, k, lo, hi):
    """A field that must be a whole number."""
    try: v = int(str(d[k]).replace(',', '')); assert lo <= v <= hi; return v
    except (ValueError, AssertionError): c.stop(f'"{k}" must be a whole number from {lo} to {hi} (got "{d[k]}")')
def blur(c, key, r): c.defs[f'{c.pre}-{key}'] = f'<filter id="{c.pre}-{key}" filterUnits="userSpaceOnUse" x="-200" y="-200" width="2320" height="1480"><feGaussianBlur stdDeviation="{r}"/></filter>'; return f'url(#{c.pre}-{key})'
def quiet(c, g, key, boxes):
    """The pattern g fades out behind words."""
    blur(c, 'mb', 22); c.defs[f'{c.pre}-{key}'] = f'<mask id="{c.pre}-{key}" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><rect width="1920" height="1080" fill="#!ffffff"/><g filter="url(#{c.pre}-mb)">'+''.join(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="40" fill="#!000000"/>' for x, y, w, h in boxes)+'</g></mask>'; return f'<g mask="url(#{c.pre}-{key})">{g}</g>'

# ---------------------------------------------------------------- 90
@layout('orange', 'Three to seven parts of one good thing: half an orange rises like the sun, one point in each slice', dict(title='text', sub='text?', items=('list', 3, 7, dict(name='text', note='text?'))), 'sage')
def orange(c, d):
    it = d['items']; n = len(it); cx, cy, R0 = 960, 1112, 806; R1 = R0-66; m = 8.5; pt = lambda a, r: (cx+r*math.cos(a), cy-r*math.sin(a)); R = random.Random(n*5+1)
    lt = c.z(1.25, 1.1); s, l = c.fit('title', d['title'], c.T, 1500, c.z(100, 118), c.z(68, 80), 1); o = tx('h2', 160, 74, 1600, s, l, c.T, INK, lt, 'center', M('rise', 80), ls=-.025); y = 74+s*lt
    if d.get('sub'): q, t = c.fit('sub', d['sub'], c.B, 1100, c.z(37, 32), c.z(33, 28), 1); o += tx('p', 360, y+10, 1200, q, t, c.B, SUB, 1.5, 'center', M('rise', 170))
    e0 = .012; w = (math.pi-2*e0)/n; seg = []
    for i in range(n):                                                                  # slices from left to right; every slice is kept off its neighbour by the same white skin
        a1 = math.pi-e0-i*w; a0 = a1-w; ri = max(m/math.sin(w/2), 74); ga = math.asin(m/R1); seg.append((a0, a1, ri, ga))
    def inside(i, x, y, pad=20):
        a0, a1, ri, _ = seg[i]; dx, dy = x-cx, cy-y; r = math.hypot(dx, dy); return r < R1-pad and r*math.sin(max(-1.5, min(1.5, math.atan2(dy, dx)-a0))) > pad+m and r*math.sin(max(-1.5, min(1.5, a1-math.atan2(dy, dx)))) > pad+m and y < 1046
    def spot(i, bw, bh):                                                                # the best place for a block of words: on the middle line of the slice, as far out as it fits
        am = (seg[i][0]+seg[i][1])/2
        for r in range(int(R1-40), 200, -6):
            x, y = pt(am, r)
            for sh in (0, -14, 14, -28, 28, -44, 44, -60, 60):
                if all(inside(i, x+u*bw/2, y+sh+v*bh/2) for u in (-1, 0, 1) for v in (-1, 0, 1)): return x, y+sh
    lh = c.z(1.2, 1.04); pick = None
    big, small = c.z(92, 108), c.z(46, 52)
    for z in [small]+list(range(big, small-1, -2)):                                     # the smallest size first: if that fails there is no need to try the others
        got = []
        for i, q in enumerate(it):
            best = None
            for k in ((1, 2) if '\n' not in q['name'] else (0,)):
                ln = [t.strip() for t in q['name'].split('\n')] if k == 0 else [q['name']] if k == 1 else W_even(q['name'], c.T, z)
                if not ln: continue
                ns = max(c.z(32, 28), min(c.z(37, 33), z*.52)); nl = []
                if q.get('note'):
                    nw = max(max(width(t, c.T, z) for t in ln), ns*c.z(6.2, 7)); nl = wrap(q['note'], c.B, ns, nw)
                    if nl is None or len(nl) > 2: continue
                bw = max([width(t, c.T, z) for t in ln]+[width(t, c.B, ns) for t in nl]); bh = len(ln)*z*lh+(len(nl)*ns*1.36+8 if nl else 0); p = spot(i, bw, bh)
                if p: best = (p, bw, bh, ln, nl, ns); break
            if not best: got = None; break
            got.append(best)
        if got: pick = (z, got)
        if (got and z != small) or not pick: break
    if not pick: c.stop('the words do not fit into the slices; shorten the names (about '+c.z('4–5 characters', '8–10 letters')+' each with this many slices), or leave the notes out')
    z, got = pick; fl = tint(c, 'orange', 'fl', 100, 250, 1720, 1000); rays = ''.join(f'<path d="M{cx} {cy}L{pt(a-.034, 1500)[0]:.0f} {pt(a-.034, 1500)[1]:.0f}L{pt(a+.034, 1500)[0]:.0f} {pt(a+.034, 1500)[1]:.0f}Z" fill="#!fff6cf" opacity=".55"/>' for a in [math.pi*(k+.5)/19 for k in range(19)])
    o = c.svg(rays, 0)+o; rind = f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="{tint(c, "orange", "rd", 90, 240, 1740, 1020)}" stroke="#!c9661c" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{R0-13}" fill="none" stroke="#!ffd493" stroke-width="6" opacity=".7" stroke-dasharray="900 60 300 40"/>'+''.join(f'<circle cx="{pt(a, R0-14+R.uniform(-6, 6))[0]:.0f}" cy="{pt(a, R0-14)[1]:.0f}" r="{R.uniform(1.4, 2.8):.1f}" fill="#!c9661c" opacity=".5"/>' for a in [R.uniform(.02, 3.12) for _ in range(120)])+f'<circle cx="{cx}" cy="{cy}" r="{R0-28}" fill="#!fff3d3"/><circle cx="{cx}" cy="{cy}" r="{R0-34}" fill="none" stroke="#!fbdd9d" stroke-width="7" opacity=".8"/>'
    o += lift(1, M('rise', 60), c.svg(c.rough(rind), 1))
    for i, (a0, a1, ri, ga) in enumerate(seg):
        am = (a0+a1)/2; A, B = a1-ga, a0+ga; r_ = min(46, w*R1*.12); p = lambda a, r: '%.1f %.1f' % pt(a, r); edge = lambda k, r: p((a1-math.asin(min(1, m/r))) if k else (a0+math.asin(min(1, m/r))), r); t0 = 200+i*110
        body = f'M{edge(1, ri+34)}L{edge(1, R1-r_)}Q{p(A, R1)} {p(A-r_/R1, R1)}A{R1} {R1} 0 0 1 {p(B+r_/R1, R1)}Q{p(B, R1)} {edge(0, R1-r_)}L{edge(0, ri+34)}Q{p(am, max(30, ri-16))} {edge(1, ri+34)}Z'; sacs = ''; (px, py), bw, bh, ln, nl, ns = got[i]
        for _ in range(int(150*w)):                                                     # the juicy threads, all pointing to the middle; none behind the words
            r = 170+(R1-250)*math.sqrt(R.random()); a = R.uniform(a0+.05, a1-.05); L = R.uniform(46, 104); x, y = pt(a, r); u = (math.cos(a), -math.sin(a)); v = (-u[1], u[0]); h = L*.13
            if not all(inside(i, x+u[0]*L*t, y+u[1]*L*t, 6) for t in (0, 1)) or abs(x+u[0]*L/2-px) < bw/2+L*.4+8 and abs(y+u[1]*L/2-py) < bh/2+L*.4+4: continue
            q = lambda t, k: f'{x+u[0]*L*t+v[0]*h*k:.1f} {y+u[1]*L*t+v[1]*h*k:.1f}'; lite = R.random() < .62; sacs += f'<path d="M{q(0, 0)}C{q(.4, .5)} {q(.8, 1.1)} {q(1, .3)}Q{q(1.06, 0)} {q(1, -.3)}C{q(.8, -1.1)} {q(.4, -.5)} {q(0, 0)}Z" fill="{"#!ffe0a3" if lite else "#!ee7626"}" opacity="{R.uniform(.45, .8) if lite else R.uniform(.22, .42):.2f}"/>'
        g = f'<path d="{body}" fill="{fl}" stroke="#!e98c34" stroke-width="2.6" stroke-linejoin="round"/>{sacs}<path d="M{p(A-r_*1.5/R1, R1-13)}A{R1-13} {R1-13} 0 0 1 {p(am+.02, R1-13)}" fill="none" stroke="#!fff0cd" stroke-width="7" stroke-linecap="round" opacity=".75"/>'
        by = py-bh/2; o += turn(2, cx, cy, 0, M('fade', t0), c.svg(c.rough(g), 1), '0 0 0 #0000')+tx('h3', px-bw/2-16, by, bw+32, z, ln, c.T, '#!4a1f08', lh, 'center', M('rise', t0+140))
        if nl: o += tx('p', px-bw/2-16, by+len(ln)*z*lh+8, bw+32, ns, nl, c.B, '#!5e2a0c', 1.36, 'center', M('rise', t0+180))
    return o
def W_even(s, f, z):
    """Two lines of a name, broken where the words allow it; nothing when it cannot be cut well."""
    import warm_core as W
    tk = W.tokens(s); q = W._even(tk, f, z, 1e4, 0, 2, True, True) if len(tk) > 1 else None; return q[1] if q and q[0] < (.75 if HAN.search(s) else 9) and min(len(t) for t in q[1]) > 1 else None

# ---------------------------------------------------------------- 91
@layout('zipper', 'Two sides brought together (two groups, two teams, online and offline), with the thing that joins them on the zip tag', dict(title='text', sides=('list', 2, 2, dict(name='text', note='text?')), tag='text'), 'cream')
def zipper(c, d):
    """`sides`: left cloth, right cloth. `tag` is what pulls them together: one word or a short phrase."""
    sd = d['sides']; Y, W0 = 588, 620; off = lambda y: W0*(1-(max(0, y)/Y)**2.1)**.72 if y < Y else 0; ys = [Y*t/60 for t in range(61)]; ys += [Y-2.5, Y]; ys.sort(); L_ = [(960-off(y)-6, y) for y in ys]; R_ = [(960+off(y)+6, y) for y in ys]
    lh = c.z(1.24, 1.08); top = 84; pick = None
    for z in range(c.z(118, 138), c.z(60, 72)-1, -2):                                   # the opening narrows downwards, so every line is checked at its own height
        for n in ((len(d['title'].split('\n')),) if '\n' in d['title'] else (1, 2, 3)):
            ln = [t.strip() for t in d['title'].split('\n')] if '\n' in d['title'] else [d['title']] if n == 1 else None
            if ln is None:
                import warm_core as W; q = W._even(W.tokens(d['title']),  c.T,  z,  1100,  -.025,  n,  True,  True); ln = q[1] if q and q[0] < 1.2 else None
            if ln and all(width(t, c.T, z, -.025) <= 2*off(top+(i+1)*z*lh)-170 for i, t in enumerate(ln)) and top+n*z*lh < 470: pick = (z, ln); break
        if pick: break
    if not pick: c.stop('"title" does not fit into the opening of the zip; use two short lines, the first one longer than the second')
    s, l = pick; h = s*lh*len(l); y0 = top+max(0, (404-top-h)*.30); o = tx('h2', 300, y0, 1320, s, l, c.T, INK, lh, 'center', M('rise', 200), ls=-.025, more='z-index:2')
    nl = [(f'sides[{i+1}].name', q['name']) for i, q in enumerate(sd)]; ns, nm_ = samet(c, nl, 590, c.z(112, 128), c.z(54, 64), 2, None, c.z(1.2, 1.04)); lk = c.z(1.2, 1.04); nt_ = [(f'sides[{i+1}].note', q['note']) for i, q in enumerate(sd) if q.get('note')]; qs, _ = same(c, nt_, c.B, 590, c.z(44, 38), c.z(35, 30), 2, None, 1.45) if nt_ else (0, 0)
    for i, q in enumerate(sd):
        k = nm_[i]; nn = wrap(q['note'], c.B, qs, 590) if q.get('note') else []; H = len(k)*ns*lk+(len(nn)*qs*1.45+14 if nn else 0); tw = max([width(t, c.T, ns) for t in k]+[width(t, c.B, qs) for t in nn]); x = 137 if i == 0 else 1783-600; al = 'left' if i == 0 else 'right'; yb = 962-H; bx = (137 if i == 0 else 1783-tw)-34
        E = L_ if i == 0 else R_; side = 0 if i == 0 else 1920; edge = 'L'.join(f'{a:.1f} {b:.1f}' for a, b in E); path = f'M{side} -10L{E[0][0]:.1f} -10L{edge}L{960+(-6 if i == 0 else 6)} 1090H{side}Z'; key = f'cl{i}'; c.defs[f'{c.pre}-{key}'] = f'<clipPath id="{c.pre}-{key}"><path d="{path}"/></clipPath>'
        if i == 0: pat = ''.join(f'<rect x="{v}" y="-20" width="46" height="1120" fill="#!fff0dc" opacity=".20"/>' for v in range(-20, 1000, 118))+''.join(f'<rect x="-20" y="{v}" width="1000" height="46" fill="#!fff0dc" opacity=".20"/>' for v in range(-30, 1090, 118))+''.join(f'<path d="M{v} -20V1100" stroke="#!b8402a" stroke-width="3" opacity=".30"/>' for v in range(61, 1000, 118))+''.join(f'<path d="M-20 {v}H980" stroke="#!b8402a" stroke-width="3" opacity=".30"/>' for v in range(51, 1090, 118))
        else: R = random.Random(4); pat = ''.join(f'<g transform="translate({x_+(54 if j % 2 else 0)} {y_}) scale(.84) rotate({R.uniform(0, 40):.0f})">'+''.join(f'<path d="M0-5Q-10-22 0-33Q10-22 0-5Z" fill="#!fffdf4" transform="rotate({a*45})"/>' for a in range(8))+'<circle r="7.5" fill="#!f5bd4f"/></g>' for j, y_ in enumerate(range(30, 1090, 116)) for x_ in range(980, 1940, 108))
        base = f'<path d="{path}" fill="{tint(c, "rose" if i == 0 else "sage", f"cb{i}", 0 if i == 0 else 900, -40, 1040, 1160)}"/>'; seam = 'L'.join(f'{a+(-64 if i == 0 else 64):.1f} {b:.1f}' for a, b in E[:-1])+f'L{960+(-70 if i == 0 else 70)} {Y+50}V1090'
        g = f'<g clip-path="url(#{c.pre}-{key})">{base}{quiet(c, pat, f"mk{i}", [(bx, yb-24, tw+68, H+48)])}<path d="M{seam}" fill="none" stroke="#!fff6e6" stroke-width="5" stroke-dasharray="17 12" stroke-linecap="round" opacity=".9"/></g>'
        tape = f'M{E[0][0]:.1f} -10L{edge}'; tp = f'<path d="{tape}V1090" fill="none" stroke="#!b98a4a" stroke-width="39"/><path d="{tape}V1090" fill="none" stroke="#!f6e6c4" stroke-width="34"/>'
        o += f'<div class="wp-full" style="z-index:1;filter:drop-shadow({"7px" if i == 0 else "-7px"} 6px 13px #5b3a2255)"{M("inl" if i == 0 else "inr", 60)}>'+c.svg(g+tp, 1)+'</div>'
        o += tx('h3', x, yb, 600, ns, k, c.T, INK, lk, al, M('rise', 620+i*160), more='z-index:4')+(tx('p', x, yb+len(k)*ns*lk+14, 600, qs, nn, c.B, '#!4a2a18', 1.45, al, M('rise', 680+i*160), more='z-index:4') if nn else '')
    tooth = lambda x, y, a, k: f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})"><rect x="{-6 if k > 0 else -27}" y="-7.5" width="33" height="15" rx="6" fill="#!f1c75e" stroke="#!94681f" stroke-width="2.4"/><path d="M{0 if k > 0 else -21} -3h18" stroke="#!fff0c0" stroke-width="3" stroke-linecap="round"/></g>'; te = ''
    for k, E in ((1, L_), (-1, R_)):                                                    # the teeth follow the open edge at even steps
        acc = 0; pts = [(x, y) for x, y in E if y <= Y-36]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            L = math.hypot(x2-x1, y2-y1); a = math.degrees(math.atan2(y2-y1, x2-x1)); t = 26-acc
            while t <= L: te += tooth(x1+(x2-x1)*t/L, y1+(y2-y1)*t/L, a-90, k); t += 26
            acc = (acc+L) % 26
    te += ''.join(tooth(960-(11 if j % 2 else -11), y, 0, 1 if j % 2 else -1) for j, y in enumerate(range(Y+70, 1090, 15))); o += c.svg(te, 2)
    f, t = c.fit('tag', d['tag'], c.T, 330, c.z(82, 96), c.z(44, 52), 2, None, c.z(1.18, 1.02), 0, True); lk = c.z(1.18, 1.02); tw = max(width(q, c.T, f) for q in t); w = max(tw+76, 210); h = f*lk*len(t)+58; ty = Y+178
    tag = f'<path d="M960 {Y+120}V{ty+30}" stroke="#!94681f" stroke-width="15" stroke-linecap="round"/><path d="M960 {Y+120}V{ty+30}" stroke="#!e9bd55" stroke-width="9" stroke-linecap="round"/><rect x="{960-w/2:.0f}" y="{ty}" width="{w:.0f}" height="{h:.0f}" rx="26" fill="{tint(c, "linen", "tg", 960-w/2, ty, 620, 420)}" stroke="#!94681f" stroke-width="3"/><rect x="{960-w/2+11:.0f}" y="{ty+11}" width="{w-22:.0f}" height="{h-22:.0f}" rx="17" fill="none" stroke="#!d9543a" stroke-width="3.4" stroke-dasharray="11 8" stroke-linecap="round"/><circle cx="960" cy="{ty+24}" r="10" fill="#!f1c75e" stroke="#!94681f" stroke-width="2.6"/>'
    return o+im(c, 'n-zipslider', 960-100, Y-62, 200, m=M('down', 380), z=5, more='filter:drop-shadow(0 9px 9px #3d241755);')+turn(6, 960, Y+110, 0, M('swing', 900), c.svg(c.rough(tag), 1)+tx('h3', 960-w/2, ty+36, w, f, t, c.T, '#a2583f', lk, 'center', more='z-index:2'), '0 12px 12px #3d241755')

# ---------------------------------------------------------------- 92
@layout('melody', 'How a feeling rises and falls over four to eight moments (a visit, an event, a user’s journey), written as a tune', dict(title='text', sub='text?', items=('list', 4, 8, dict(name='text', note='text?', level=('one', ('5', '4', '3', '2', '1'))))), 'cream')
def melody(c, d):
    """`level` is how good that moment felt: 5 is the best, 1 the worst. The notes climb and fall with it."""
    it = d['items']; n = len(it); lv = [int(q.get('level') or 3) for q in it]; o, b = head(c, d); rows = [(f'items[{i+1}].name', q['name'], f'items[{i+1}].note', q.get('note')) for i, q in enumerate(it)]; x0, x1 = 470, 1783; cw = (x1-x0)/n; w = cw-(20 if n > 6 else 28)
    ns, nl = samet(c, [r[:2] for r in rows], w, c.z(54, 64), c.z(38, 44), 2, None, c.z(1.24, 1.06)); nt_ = [r[2:] for r in rows if r[3]]; qs = same(c, nt_, c.B, w, c.z(35, 31), c.z(31, 27), 2, None, 1.42)[0] if nt_ else 0; qs = min(range(c.z(31, 27), int(qs)+1), key=lambda s: (sum(len(wrap(t, c.B, s, w)) for _, t in nt_), -s)) if nt_ else 0; lh = c.z(1.24, 1.06); mx = max(len(t) for t in nl); hh = mx*ns*lh+(max(len(wrap(t, c.B, qs, w)) for _, t in nt_)*qs*1.42+8 if nt_ else 0)
    ly = min(1016-hh, 860); g = 52; cy = (b+60+ly-10)/2+4; wave = lambda x: 40*math.sin((x-300)/1920*2*math.pi*1.12); yy = lambda x, k: cy+wave(x)+k*g; xs = [x0+cw*(i+.5) for i in range(n)]; line = lambda k: curve([(-40+i*100, yy(-40+i*100, k)) for i in range(21)])
    band = line(-2)+'L'+' '.join(f'{x:.0f} {yy(x, 2):.0f}' for x in range(1960, -60, -100))+'Z'; sg = f'<path d="{band}" fill="{tint(c, "rose", "bn", -10, cy-200, 1960, 460)}" opacity=".20"/>'+''.join(f'<path d="{line(k)}" fill="none" stroke="#6b4d38" stroke-width="4.6" stroke-linecap="round"/>' for k in range(-2, 3))
    u = g; gx = 262; gy = yy(gx, 1); P_ = [(.12, .52), (-.46, .28), (-.42, -.44), (.22, -.78), (.95, -.34), (.98, .56), (.18, 1.08), (-.92, .82), (-1.42, -.22), (-1.0, -1.42), (-.1, -2.42), (.62, -3.36), (.66, -4.34), (.26, -4.86), (-.16, -4.28), (-.18, -3.1), (.1, -1.0), (.42, 1.1), (.46, 2.06), (.02, 2.62), (-.56, 2.34)]; cl = curve([(gx+a*u, gy+b_*u) for a, b_ in P_]); e = P_[-1]
    clef = f'<path d="{cl}" fill="none" stroke="#5a3524" stroke-width="21" stroke-linecap="round" stroke-linejoin="round"/><path d="{cl}" fill="none" stroke="#!c4502e" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{gx+(e[0]+.06)*u:.0f}" cy="{gy+(e[1]-.14)*u:.0f}" r="17" fill="#!c4502e" stroke="#5a3524" stroke-width="3.4"/><path d="{cl}" fill="none" stroke="#!ffb08c" stroke-width="3.6" stroke-linecap="round" opacity=".8" transform="translate(-2.6 -2)"/>'
    o = c.svg(sg, 1).replace('<svg', f'<svg{M("wipe", 60)}', 1)+c.svg(c.rough(clef), 2).replace('<svg', f'<svg{M("fade", 260)}', 1)+o; col = {5: ('clay', '#7d3a22'), 4: ('honey', '#8d6b35'), 3: ('sage', '#5f6d56'), 2: ('#!9cc7d6', '#!3f7288'), 1: ('#!5b9ab5', '#!2c5a70')}; hi_ = max(range(n), key=lambda i: (lv[i], i)); fly = None
    for i, q in enumerate(it):
        x = xs[i]; y = yy(x, 3-lv[i]); f, st = col[lv[i]]; fl = f if f[0] == '#' else tint(c, f, f'n{i}', x-60, y-60, 260, 190); up = lv[i] < 4 and not (lv[i] == 3 and i and lv[i-1] > 3); k = 1 if up else -1; sx, sy = x+k*43, y-k*12; ey = sy-k*150; t0 = 420+i*150
        g_ = f'<path d="M{sx:.0f} {sy:.0f}V{ey:.0f}" stroke="{st}" stroke-width="9" stroke-linecap="round"/>'+(f'<path d="M{sx-2:.0f} {ey:.0f}C{sx+4:.0f} {ey+k*40:.0f} {sx+70:.0f} {ey+k*52:.0f} {sx+46:.0f} {ey+k*124:.0f}C{sx+54:.0f} {ey+k*78:.0f} {sx+20:.0f} {ey+k*62:.0f} {sx:.0f} {ey+k*46:.0f}Z" fill="{st}"/>' if up and i % 2 == 0 or not up and i % 3 == 1 else '')+f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="49" ry="36" transform="rotate(-20 {x:.0f} {y:.0f})" fill="{fl}" stroke="{st}" stroke-width="4"/><path d="M{x-28:.0f} {y-6:.0f}Q{x-16:.0f} {y-26:.0f} {x+8:.0f} {y-27:.0f}" fill="none" stroke="#fff8e6" stroke-width="6" stroke-linecap="round" opacity=".75"/>'
        o += turn(3, x, y, 0, M('land', t0), c.svg(c.rough(g_), 1), '0 8px 7px #6b4d3830')+c.svg(dots(f'M{x:.0f} {max(yy(x, 2), y+36, ey if not up else 0)+26:.0f}V{ly-16:.0f}'), 1)
        o += tx('h3', x-w/2-6, ly, w+12, ns, nl[i], c.T, INK, lh, 'center', M('rise', t0+80))
        if q.get('note'): o += tx('p', x-w/2-4, ly+8+len(nl[i])*ns*lh, w+8, qs, wrap(q['note'], c.B, qs, w), c.B, BODY, 1.42, 'center', M('fade', t0+120))
        if i == hi_: fly = (x, min(y, ey if up else y)-(36 if not up else 0), t0)
    bx, by, t0 = fly; bw = 150; return o+im(c, 'n-bird-rose', bx-bw/2-6, by-bw*400/472+6, bw, m=M('land', t0+260), z=4, more='filter:drop-shadow(0 7px 6px #6b4d3830);')

# ---------------------------------------------------------------- 93
@layout('lit-windows', 'How many out of how many: every household, shop or person is one window, and the lit ones are counted', dict(title='text', lit='text', total='text', unit='text?', sub='text?', sign='text?'), 'green')
def lit_windows(c, d):
    """`lit` and `total` are whole numbers, `total` from 6 to 96. `sign` is the name over the shop on the ground floor."""
    N = whole(c, d, 'total', 6, 96); K_ = whole(c, d, 'lit', 0, N); br = d.get('paper') == 'brown'; top, low = ('#!3a1a12', '#!8a4a30') if br else ('#!1c3a30', '#!4d7f63'); wall, wl, dk, dk2 = ('#!3f6b45', '#!4f8055', '#!1f3a2a', '#!2c4f3a') if br else ('#!a34a30', '#!bb5a3b', '#!43201a', '#!5b2f26'); R = random.Random(N*3+7)
    X, W, Y, G = 860, 900, 176, 866; aw, ah = W-96, G-Y-74; best = None
    for cols in range(2, 13):
        rows = math.ceil(N/cols); cwd, ch = aw/cols, ah/rows; sc = min(cwd/.92, ch/1.08); best = max(best or (0,), (sc-(cols*rows-N)*.6, cols, rows))
    _, cols, rows = best; cwd, ch = aw/cols, ah/rows; ww = min(cwd*.68, ch*.70*.86); wh = ww/.80; first = N-(rows-1)*cols; pos = []
    for r in range(rows):
        k = first if r == 0 else cols
        for j in range(k): pos.append((X+48+aw/2+(j-(k-1)/2)*cwd*(1 if k == cols else min(cols/k, 1.5)), Y+44+ch*(r+.5)))
    off = []                                                                            # dark windows are spread out, never in a clump
    for _ in range(N-K_): pool = [i for i in range(N) if i not in off]; off.append(max(pool, key=lambda i: min([math.hypot(pos[i][0]-pos[j][0], pos[i][1]-pos[j][1]) for j in off] or [R.random()*9])*R.uniform(.72, 1)))
    sk = grad(c, 'sky', f'<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{low}"/></linearGradient>'); st = ''.join(f'<circle cx="{R.uniform(20, 1900):.0f}" cy="{R.uniform(16, 620):.0f}" r="{R.uniform(1.5, 3.4):.1f}" fill="#!ffeeb8" opacity="{R.uniform(.45, .95):.2f}"/>' for _ in range(0)); st = ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{q:.1f}" fill="#!ffeeb8" opacity="{p_:.2f}"/>' for x, y, q, p_ in ((R.uniform(20, 1900), R.uniform(16, 620), R.uniform(1.5, 3.4), R.uniform(.45, .95)) for _ in range(120)) if not (100 < x < 850 and y > 74)); hill = f'<path d="M0 930Q300 850 620 900T1180 880T1920 900V1080H0Z" fill="{top}" opacity=".55"/>'
    o = c.svg(f'<rect width="1920" height="1080" fill="{sk}"/>{st}{hill}', 0); wt = grad(c, 'wl', f'<linearGradient id="ID" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{wl}"/><stop offset="1" stop-color="{wall}"/></linearGradient>'); lt = grad(c, 'lit', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#!fff3bf"/><stop offset="1" stop-color="#!ffcf5c"/></linearGradient>'); dg = grad(c, 'drk', f'<linearGradient id="ID" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{dk2}"/><stop offset="1" stop-color="{dk}"/></linearGradient>')
    bl = f'<rect x="{X+W-190}" y="{Y-104}" width="66" height="110" fill="{wall}" stroke="{dk}" stroke-width="3"/><rect x="{X+W-200}" y="{Y-116}" width="86" height="20" rx="4" fill="#!f3dcb0" stroke="{dk}" stroke-width="3"/><rect x="{X}" y="{Y}" width="{W}" height="{1100-Y}" fill="{wt}" stroke="{dk}" stroke-width="3.4"/>'
    bl += ''.join(f'<path d="M{x:.0f} {y:.0f}h34M{x+17:.0f} {y+13:.0f}h34" stroke="{dk}" stroke-width="3" stroke-linecap="round" opacity=".28"/>' for x, y in ((R.uniform(X+14, X+W-70), R.uniform(Y+40, G-30)) for _ in range(46)) if all(abs(x+24-a) > ww/2+34 or abs(y+6-b_) > wh/2+20 for a, b_ in pos))
    bl += f'<rect x="{X-20}" y="{Y-16}" width="{W+40}" height="34" rx="6" fill="#!f3dcb0" stroke="{dk}" stroke-width="3"/><path d="M{X} {Y+22}H{X+W}" stroke="{dk}" stroke-width="7" opacity=".3"/><rect x="{X-8}" y="{G-10}" width="{W+16}" height="22" rx="5" fill="#!f3dcb0" stroke="{dk}" stroke-width="3"/>'
    glow = ''.join(f'<rect x="{x-ww/2-6:.1f}" y="{y-wh/2-6:.1f}" width="{ww+12:.1f}" height="{wh+12:.1f}" rx="8" fill="#!ffc94d"/>' for i, (x, y) in enumerate(pos) if i not in off); o += lift(1, M('fade', 60), c.svg(c.rough(bl), 1)); groups = [''] * 5; still = ''
    def life(x, y, k):                                                                  # what can be seen behind a lit window
        w_, h_, s_ = ww, wh, '#!a5522b'; b_ = y+h_/2-3; q = w_/70
        return [f'<path d="M{x-w_/2+3:.1f} {y-h_/2+3:.1f}h{w_*.30:.1f}q{-w_*.02:.1f} {h_*.5:.1f} {-w_*.22:.1f} {h_*.9:.1f}h{-w_*.08:.1f}Z" fill="#!f0785a" opacity=".85"/><path d="M{x+w_/2-3:.1f} {y-h_/2+3:.1f}h{-w_*.30:.1f}q{w_*.02:.1f} {h_*.5:.1f} {w_*.22:.1f} {h_*.9:.1f}h{w_*.08:.1f}Z" fill="#!f0785a" opacity=".85"/>',
         f'<path d="M{x-13*q:.1f} {b_:.1f}v{-13*q:.1f}h{26*q:.1f}v{13*q:.1f}Z" fill="#!d9543a"/>'+''.join(f'<path d="M{x:.1f} {b_-12*q:.1f}q{a*q:.1f} {-16*q:.1f} {a*1.5*q:.1f} {-r_*q:.1f}q{-a*.2*q:.1f} {18*q:.1f} {-a*1.5*q:.1f} {r_*q:.1f}Z" fill="#!4e8a3d" stroke="#!4e8a3d" stroke-width="{3*q:.1f}"/>' for a, r_ in ((-15, 25), (15, 27), (3, 36))),
         f'<path d="M{x-15*q:.1f} {b_:.1f}q{-3*q:.1f} {-22*q:.1f} {9*q:.1f} {-26*q:.1f}l{-1*q:.1f} {-13*q:.1f}l{7*q:.1f} {5*q:.1f}h{6*q:.1f}l{7*q:.1f} {-5*q:.1f}l{-1*q:.1f} {14*q:.1f}q{10*q:.1f} {6*q:.1f} {5*q:.1f} {25*q:.1f}Z" fill="{s_}"/><path d="M{x+15*q:.1f} {b_-4*q:.1f}q{16*q:.1f} 0 {12*q:.1f} {-18*q:.1f}" fill="none" stroke="{s_}" stroke-width="{5*q:.1f}" stroke-linecap="round"/>',
         f'<path d="M{x:.1f} {y-h_/2+3:.1f}v{20*q:.1f}" stroke="{s_}" stroke-width="{2.6*q:.1f}"/><path d="M{x-17*q:.1f} {y-h_/2+35*q:.1f}q{4*q:.1f} {-15*q:.1f} {17*q:.1f} {-15*q:.1f}t{17*q:.1f} {15*q:.1f}Z" fill="#!4e8a3d"/><ellipse cx="{x:.1f}" cy="{y-h_/2+36*q:.1f}" rx="{16*q:.1f}" ry="{4*q:.1f}" fill="#!fffbe6"/>',
         f'<circle cx="{x-4*q:.1f}" cy="{b_-31*q:.1f}" r="{10.5*q:.1f}" fill="{s_}"/><path d="M{x-24*q:.1f} {b_:.1f}q0 {-20*q:.1f} {20*q:.1f} {-20*q:.1f}t{20*q:.1f} {20*q:.1f}Z" fill="{s_}"/>', ''][k]
    for i, (x, y) in enumerate(pos):
        on = i not in off; a, b_ = x-ww/2, y-wh/2; k = R.choice((0, 1, 2, 3, 4, 5, 5, 0, 1)); g = f'<rect x="{a:.1f}" y="{b_:.1f}" width="{ww:.1f}" height="{wh:.1f}" rx="4" fill="{lt if on else dg}"/>'+(life(x, y, k) if on else f'<path d="M{a+ww*.18:.1f} {b_+wh*.42:.1f}l{ww*.24:.1f} {-wh*.24:.1f}M{a+ww*.2:.1f} {b_+wh*.62:.1f}l{ww*.38:.1f} {-wh*.38:.1f}" stroke="#!ffffff" stroke-width="3" stroke-linecap="round" opacity=".14"/>')
        fr = max(3.2, ww*.062); g += f'<path d="M{x:.1f} {b_:.1f}v{wh:.1f}M{a:.1f} {b_+wh*.42:.1f}h{ww:.1f}" stroke="#!f6e2b8" stroke-width="{fr*.7:.1f}" opacity="{1 if on else .62}"/><rect x="{a:.1f}" y="{b_:.1f}" width="{ww:.1f}" height="{wh:.1f}" rx="4" fill="none" stroke="#!f6e2b8" stroke-width="{fr:.1f}" opacity="{1 if on else .78}"/><rect x="{a-ww*.12:.1f}" y="{b_+wh:.1f}" width="{ww*1.24:.1f}" height="{max(6, wh*.10):.1f}" rx="3" fill="#!f3dcb0" stroke="{dk}" stroke-width="2"/>'
        if on:                                                                          # every window is there from the start, still dark; then the lights come on
            groups[R.randrange(5)] += g; still += f'<rect x="{a+1:.1f}" y="{b_+1:.1f}" width="{ww-2:.1f}" height="{wh-2:.1f}" rx="4" fill="{dg}"/><path d="M{x:.1f} {b_+1:.1f}v{wh-2:.1f}M{a+1:.1f} {b_+wh*.42:.1f}h{ww-2:.1f}" stroke="#!f6e2b8" stroke-width="{fr*.6:.1f}" opacity=".62"/><rect x="{a:.1f}" y="{b_:.1f}" width="{ww:.1f}" height="{wh:.1f}" rx="4" fill="none" stroke="#!f6e2b8" stroke-width="{fr*.8:.1f}" opacity=".78"/><rect x="{a-ww*.12+1:.1f}" y="{b_+wh+1:.1f}" width="{ww*1.24-2:.1f}" height="{max(6, wh*.10)-2:.1f}" rx="3" fill="#!f3dcb0"/>'
        else: still += g
    o += c.svg(f'<g filter="{blur(c, "gl", 13)}" opacity=".62">{glow}</g>', 1).replace('<svg', f'<svg{M("fade", 700)}', 1)+c.svg(still, 2)+''.join(c.svg(g, 2).replace('<svg', f'<svg{M("fade", 260+j*190)}', 1) for j, g in enumerate(groups) if g)
    sx, sw = X+W/2, 560; fl = f'<rect x="{sx-sw/2:.0f}" y="{G+76}" width="{sw}" height="150" fill="{lt}" stroke="{dk}" stroke-width="3"/><path d="M{sx-46:.0f} {G+76}V1090M{sx+46:.0f} {G+76}V1090M{sx-sw/2+118:.0f} {G+76}V1090M{sx+sw/2-118:.0f} {G+76}V1090" stroke="#!f6e2b8" stroke-width="9"/><rect x="{sx-44:.0f}" y="{G+78}" width="88" height="150" fill="#!d9543a"/><circle cx="{sx+28:.0f}" cy="{G+164}" r="6" fill="#!ffd36e"/>'+''.join(f'<path d="M{sx+q-16:.0f} {G+196}h32l-5 26h-22Z" fill="#!d9543a"/><path d="M{sx+q:.0f} {G+196}q-26-8-24-34q22 4 24 34q2-34 26-40q2 32-26 40" fill="#!4e8a3d"/>' for q in (-222, 222))
    o += c.svg(f'<rect x="{sx-sw/2-30:.0f}" y="{G+90}" width="{sw+60}" height="170" fill="#!ffc94d" opacity=".5" filter="{blur(c, "gl2", 30)}"/>'+c.rough(fl), 2)+im(c, 'n-awning', sx-sw/2-34, G+28, sw+68, m=M('fade', 200), z=3)
    if d.get('sign'): f, t = c.fit('sign', d['sign'], c.T, 420, c.z(40, 48), c.z(30, 34), 1); tw = width(t[0], c.T, f)+58; o += c.svg(c.rough(f'<rect x="{sx-tw/2:.0f}" y="{G-26}" width="{tw:.0f}" height="58" rx="10" fill="#!2f6a2c" stroke="#!f6e2b8" stroke-width="3.4"/>'), 4)+tx('span', sx-tw/2, G-26+29-f*.66, tw, f, t, c.T, '#!fff8e6', 1.3, 'center', more='z-index:5')
    o += im(c, 'n-sp4', X+44, Y-14-118, 104, z=2)+im(c, 'n-sp1', X+138, Y-14-130, 114, z=2)+im(c, 'n-cat', X+W-330, Y-14-118, 98, m=M('fade', 900), z=2)
    s, l = c.fit('title', d['title'], c.T, 660, c.z(92, 108), c.z(58, 68), 3, 330, c.z(1.26, 1.08), -.025, True); lh = c.z(1.26, 1.08); fs = 330; a, b_ = str(K_), f'/ {N}'; bs = 124; u = d.get('unit') or ''; us = c.z(52, 58); tw = width(a, 'hand', fs)
    while tw+26+width(b_, 'hand', bs)+(width(u, c.T, us)+16 if u else 0) > 690: fs -= 6; bs = fs*.376; tw = width(a, 'hand', fs)
    H = s*lh*len(l)+fs*1.06+(c.z(38, 33)*1.5*2 if d.get('sub') else 0); y = max(100, 500-H/2); o += tx('h2', 137, y, 700, s, l, c.T, '#fdf3de', lh, m=M('rise', 80), ls=-.025, more='z-index:4'); y += s*lh*len(l)+6; bl_ = y+fs*.90
    o += tx('p', 137-fs*.03, y, tw+30, fs, a, 'hand', '#!ffd36e', 1.1, m=M('rise', 300), more='z-index:4;font-weight:600')+tx('p', 137+tw+22, bl_-bs*.92, width(b_, 'hand', bs)+20, bs, b_, 'hand', '#!f6e2b8', 1.1, m=M('fade', 480), more='z-index:4')+(tx('p', 137+tw+22+width(b_, 'hand', bs)+16, bl_-us*1.14, 300, us, u, c.T, '#!f6e2b8', 1.3, m=M('fade', 520), more='z-index:4') if u else '')
    if d.get('sub'): q, t = c.fit('sub', d['sub'], c.B, 640, c.z(40, 35), c.z(34, 29), 2); o += tx('p', 137, y+fs*1.13, 680, q, t, c.B, '#f3e6cd', 1.5, m=M('fade', 620), more='z-index:4')
    return o

# ---------------------------------------------------------------- 94
def mend(c, ft, w, lh):
    try: return samet(c, ft, w, c.z(76, 88), c.z(40, 46), 2, None, lh)      # two lines read best; three only when they must
    except Stop: return samet(c, ft, w, c.z(76, 88), c.z(42, 48), 3, None, lh)
@layout('mended-bowl', 'What went wrong and how it was put right: a cracked bowl mended with gold, one repair on each piece', dict(title='text', sub='text?', items=('list', 2, 5, dict(problem='text', fix='text'))), 'pink')
def mended_bowl(c, d):
    it = d['items']; n = len(it); o, b = head(c, d); X, Y = 160, 326; bz = lambda t: (40*(1-t)**3+3*42*(1-t)**2*t+3*180*(1-t)*t*t+620*t**3, 120*(1-t)**3+3*540*(1-t)**2*t+3*704*(1-t)*t*t+704*t**3); prof = [bz(k/200) for k in range(201)]
    edge = lambda y: next((X+a for a, q in prof if Y+q >= y), X+620); rim = lambda x: Y+128+104*math.sqrt(max(0, 1-((x-960)/762)**2)); lh = c.z(1.22, 1.05)
    def cols(yb): L = edge(yb)+18; return L, (1920-2*L)/n
    ft = [(f'items[{i+1}].fix', q['fix']) for i, q in enumerate(it)]; pt_ = [(f'items[{i+1}].problem', q['problem']) for i, q in enumerate(it)]; pick = None
    for yb in (980, 955, 930, 905, 880, 855, 830, 805):                                     # the bowl narrows downwards: find the depth where the words have the most room
        L, cw = cols(yb)
        try: ps, pl = same(c, pt_, c.B, cw-64, c.z(40, 36), c.z(32, 28), 2, None, 1.36); fs, fl = mend(c, ft, cw-64, lh)
        except Stop: continue
        H = max(len(p)*ps*1.36+16+len(f)*fs*lh for p, f in zip(pl, fl)); y0 = rim(960)+40
        good = fs-8*(max(len(p) for p in pl)-1)-12*max(0, max(len(f) for f in fl)-2)      # big words, but not at the price of chopping them up
        if y0+H <= yb and (pick is None or good > pick[0]): pick = (good, fs, ps, pl, fl, L, cw, yb, H)
    if not pick: c.stop('the words do not fit on the bowl; shorten "fix" and "problem", or use fewer pieces')
    _, fs, ps, pl, fl, L, cw, yb, H = pick; o = c.svg(rz(c, '<path d="M0 1006H1920V1090H0Z" fill="#e2cdb4"/><path d="M0 1006H1920" stroke="#a78c68" stroke-width="3" opacity=".7"/>')+f'<ellipse cx="960" cy="1060" rx="420" ry="20" fill="#6b4d38" opacity=".22" filter="{blur(c, "sd", 9)}"/>', 0)+o
    stm = ''.join(f'<path d="M{x} {Y+70}q-46-40 0-82t0-82t{q} -76" fill="none" stroke="#!ffffff" stroke-width="15" stroke-linecap="round" opacity="{p}"/>' for x, q, p in ((1240, 12, .8), (1330, 26, .62), (1426, 8, .8))); o += c.svg(f'<g filter="{blur(c, "st", 5)}">{stm}</g>', 1).replace('<svg', f'<svg{M("rise", 700)}', 1)+im(c, 'n-bowl', X, Y, 1600, m=M('fade', 60), z=2, more='filter:drop-shadow(0 16px 18px #6b4d3833);')
    R = random.Random(n*11+2); gold = grad(c, 'gold', '<linearGradient id="ID" gradientUnits="userSpaceOnUse" x1="300" y1="450" x2="1620" y2="1040"><stop offset="0" stop-color="#!ffd766"/><stop offset=".3" stop-color="#!eeb02e"/><stop offset=".55" stop-color="#!ffe08a"/><stop offset=".8" stop-color="#!e8a727"/><stop offset="1" stop-color="#!ffd766"/></linearGradient>')
    low = rim(960)+40+max(0, yb-rim(960)-40-H)*.42+H+16
    def crack(x, i):
        P_ = [(x, rim(x)-46), (x+R.uniform(-9, 9), rim(x)+4)]; xb = 960+(x-960)*.60; y = P_[-1][1]; k = 0
        while y < 1008: y += R.uniform(48, 84); t = min(1, (y-rim(x))/(1030-rim(x))); k += 1; P_.append((x+(xb-x)*max(0, (y-low)/(1120-low))+(R.uniform(6, 12)*(1 if k % 2 else -1)), min(y, 1022)))
        dd = 'M'+'L'.join(f'{a:.0f} {q:.0f}' for a, q in P_); tw = ''
        for j in (2, len(P_)-3):
            if 1 < j < len(P_)-1 and not (j == 2 and n > 4): a, q = P_[j]; s_ = 1 if j == 2 else -1; tw += f'M{a:.0f} {q:.0f}l{s_*R.uniform(13, 17):.0f} {R.uniform(12, 20):.0f}l{s_*R.uniform(3, 7):.0f} {R.uniform(14, 22):.0f}'
        lay = lambda col, a, b_, op=1: f'<path d="{dd}" fill="none" stroke="{col}" stroke-width="{a}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}"/><path d="{tw}" fill="none" stroke="{col}" stroke-width="{b_}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}"/>'
        blob = ''.join(f'<ellipse cx="{a:.0f}" cy="{q:.0f}" rx="{r:.0f}" ry="{r*.8:.0f}" fill="{gold}" stroke="#!b77f1b" stroke-width="2.2"/>' for (a, q), r in zip(P_[1:-1:3], (12, 10, 11))); return c.svg(c.rough(lay('#!b77f1b', 15, 9)+lay(gold, 11, 5.6)+blob+f'<path d="{dd}" fill="none" stroke="#!fff4c4" stroke-width="2.6" stroke-linecap="round" opacity=".85" transform="translate(-2 -1)"/>'), 3).replace('<svg', f'<svg{M("down", 420+i*170)}', 1)
    o += ''.join(crack(L+cw*(i+1), i) for i in range(n-1))+(crack(L+cw*2.0+12, 1) if n < 2 else ''); y0 = rim(960)+40; slack = max(0, yb-y0-H)*.42
    for i, (p, f) in enumerate(zip(pl, fl)):
        x = L+cw*i; mid = x+cw/2; t0 = 520+i*170; y = y0+slack-(rim(960)-rim(mid))*.62; o += tx('p', x+10, y, cw-20, ps, p, c.B, '#a2583f', 1.36, 'center', M('fade', t0), more='z-index:4')+tx('h3', x+10, y+max(len(q) for q in pl)*ps*1.36+10, cw-20, fs, f, c.T, INK, lh, 'center', M('rise', t0+100), more='z-index:4')
    return o

# ---------------------------------------------------------------- 95
@layout('hopscotch', 'Steps in order where some happen side by side: a chalk hopscotch, two squares next to each other mean two things at once', dict(title='text', sub='text?', steps=('list', 3, 6, dict(name='text', beside='text?')), goal='text'), 'brown')
def hopscotch(c, d):
    """`beside` is a second thing done at the same time as `name`; that step then has two squares. `goal` is written in the last, round square."""
    it = d['steps']; n = len(it); o, b = head(c, d, ink='#fdf3de', sub='#f3e6cd'); S = min((1700-40)/(n+.98), 330); dbl = any(q.get('beside') for q in it); room = 1016-b-34; ang = 4.6 if n > 3 else 3.6; rise = (S*(n+1))*math.tan(math.radians(ang)); H_ = 2*S if dbl else S; S = min(S, S*room/(H_+rise+10)); tot = S*(n+.96); x0 = 960-tot/2+6; cy = b+34+(room)/2+6; P_ = 13
    c.defs[f'{c.pre}-chalk'] = f'<filter id="{c.pre}-chalk" filterUnits="userSpaceOnUse" x="-100" y="-100" width="2120" height="1280"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="5" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="7" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="9" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3.4 0 0 2.62" result="m"/><feComposite in="d" in2="m" operator="in"/></filter>'; ch = lambda g: f'<g filter="url(#{c.pre}-chalk)">{g}</g>'
    line = lambda dd, w=9, op=1: f'<path d="{dd}" fill="none" stroke="#!fff4dc" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'; R = random.Random(n); cells = []; k = 0; prev = []; tone_ = []
    for i, q in enumerate(it):
        x = x0+S*i; two_ = [q['name']]+([q['beside']] if q.get('beside') else [])
        used = []
        for j in range(len(two_)): opt = [f for f in ('rose', 'honey', 'sage', 'linen') if f not in prev+used] or ['bread']; opt = [f for f in opt if not (f == 'rose' and i == n-1)] or opt; f = min(opt, key=lambda f: (tone_.count(f), ('rose', 'sage', 'honey', 'linen').index(f) if f != 'bread' else 9)); used.append(f); tone_.append(f)
        prev = used
        for j, t in enumerate(two_): cells.append((x, cy-S*len(two_)/2+S*j, t, k, i, f'steps[{i+1}].'+('beside' if j else 'name'))); k += 1
    lh = c.z(1.22, 1.04); ns, nl = samet(c, [(q[5], q[2]) for q in cells], S-P_*2-30, c.z(66, 76), c.z(38, 42), 3, S-P_*2-max(74, S*.34)-26, lh); fs = max(70, S*.32)
    jt = ''.join(f'<path d="M{x} -200V1300" stroke="#!2e0f06" stroke-width="5" opacity=".20"/>' for x in range(-100, 2100, 420))+''.join(f'<path d="M-200 {y}H2120" stroke="#!2e0f06" stroke-width="5" opacity=".20"/>' for y in range(-120, 1300, 300)); o = c.svg(f'<g transform="rotate({-ang} 960 {cy:.0f})">{jt}</g>', 0)+o; body = ''
    for x, y, t, k, i, _ in cells:
        w = S-P_; t0 = 260+k*120; r = lambda: R.uniform(-4, 4); box = f'M{x+P_/2+r():.0f} {y+P_/2+r():.0f}L{x+w+P_/2+r():.0f} {y+P_/2+r():.0f}L{x+w+P_/2+r():.0f} {y+w+P_/2+r():.0f}L{x+P_/2+r():.0f} {y+w+P_/2+r():.0f}Z'; mx, my = x+S/2, y+S/2; ln = nl[k]; th = len(ln)*ns*lh; ty = y+S*.5+S*.13-th/2+(S*.02 if len(ln) > 2 else 0)
        body += turn(2, mx, my, 0, M('land', t0), c.svg(c.rough(f'<path d="{box}" fill="{tint(c, tone_[k], f"h{k}", x-10, y-10, 520, 420)}"/>')+ch(line(box, 10)), 1)+tx('span', x-slant(str(k+1), 'hand', fs), y+S*.075, S, fs, str(k+1), 'hand', '#a2583f', 1.05, 'center', more='z-index:2')+tx('h3', x, ty+S*.06, S, ns, ln, c.T, INK, lh, 'center', more='z-index:2'), '0 0 0 #0000')
    gx = x0+S*n; r0 = S*.96; rr = S*1.0; arc = f'M{gx+P_/2:.0f} {cy-rr*.92:.0f}Q{gx+r0*1.02:.0f} {cy-rr*.90:.0f} {gx+r0*1.02:.0f} {cy:.0f}T{gx+P_/2:.0f} {cy+rr*.92:.0f}Z' if dbl else f'M{gx+P_/2:.0f} {cy-S/2+P_/2:.0f}H{gx+S*.42:.0f}Q{gx+r0:.0f} {cy-S/2+P_/2:.0f} {gx+r0:.0f} {cy:.0f}T{gx+S*.42:.0f} {cy+S/2-P_/2:.0f}H{gx+P_/2:.0f}Z'; t0 = 320+len(cells)*120
    f, t = c.fit('goal', d['goal'], c.T, S*.76, c.z(88, 100), c.z(44, 50), 3, S*(1.0 if dbl else .56), lh, 0, True); hw = S*(.50 if dbl else .34); hh = hw*250/260; th = len(t)*f*lh; ty = cy-(hh+th)/2-4
    body += turn(2, gx+S/2, cy, 0, M('land', t0), c.svg(c.rough(f'<path d="{arc}" fill="{tint(c, "clay", "goal", gx-10, cy-S-10, 720, 760)}"/>')+ch(line(arc, 10)), 1)+im(c, 'n-cot-honey', gx+S*.45-hw/2, ty, hw, z=2)+tx('h3', gx+S*.45-S*.45, ty+hh+4, S*.90, f, t, c.T, '#!3a1206', lh, 'center', more='z-index:2'), '0 0 0 #0000')
    q = cells[0]; pbx, pby = x0+S*.80, q[1]+S*.22; body += turn(3, pbx, pby, 0, M('swing', t0+240), c.svg(c.rough(f'<ellipse cx="{pbx:.0f}" cy="{pby:.0f}" rx="26" ry="20" fill="#!7fb3c8" stroke="#!2c5a70" stroke-width="3"/><path d="M{pbx-13:.0f} {pby-5:.0f}q8-9 20-8" fill="none" stroke="#!ffffff" stroke-width="4" stroke-linecap="round" opacity=".8"/>'), 1), '0 5px 4px #2b0f0666')
    dl = ''
    if not dbl or n > 3 and not it[0].get('beside'): sx, sy = x0+S*.42, cy+S*1.02 if dbl else cy+S*1.0; dl += line(f'M{sx-34:.0f} {sy+20:.0f}a34 34 0 1 1 68 0a34 34 0 1 1-68 0'+''.join(f'M{sx+52*math.cos(a):.0f} {sy+20+52*math.sin(a):.0f}L{sx+74*math.cos(a):.0f} {sy+20+74*math.sin(a):.0f}' for a in [j*math.pi/4 for j in range(8)]), 6, .8) if sy+100 < 1040 else ''
    return o+turn(1, 960, cy, -ang, '', body+(c.svg(ch(dl), 1) if dl else ''), '0 0 0 #0000')

# ---------------------------------------------------------------- 96
def hand(x, y, w, h, b=3.2, k=0):
    """A rectangle drawn by hand: every side bows a little, no filter, so the lines stay smooth."""
    q = [(-1, 1, 1, -1), (1, -1, 1, 1), (-1, -1, 1, 1)][k % 3]; return f'M{x:.1f} {y:.1f}Q{x+w*.45:.1f} {y+b*q[0]:.1f} {x+w:.1f} {y-b*.3:.1f}Q{x+w+b*q[1]:.1f} {y+h*.55:.1f} {x+w-b*.2:.1f} {y+h:.1f}Q{x+w*.5:.1f} {y+h+b*q[2]:.1f} {x+b*.3:.1f} {y+h-b*.3:.1f}Q{x+b*q[3]:.1f} {y+h*.45:.1f} {x:.1f} {y:.1f}Z'
CELLS = {3: ((.56, 1), (.5, .5)), 4: ((.60,), (.30, .30, .40)), 5: ((.60,), (.27, .23, .23, .27)), 6: ((.31, .31), (.30, .23, .22, .25))}
@layout('comic', 'A short story in three to six comic panels: how something happened, a customer’s day, a case', dict(title='text', panels=('list', 3, 6, dict(text='text', say='text?', scene=('one', ('day', 'rain', 'night')), art='art?', image='file?'))), 'beige')
def comic(c, d):
    """`text` is the line on the paper strip, `say` a speech bubble. Panels read left to right, top to bottom. Each needs `art` (a theme picture) or `image` (your own photo). `scene` sets the light behind `art`."""
    it = d['panels']; n = len(it); X, Y, W, H, g = 104, 72, 1712, 936, 26; r1, r2 = (CELLS[n] if n > 3 else ((.60,), (.5, .5))); h1 = (H-g)*(.51 if n > 3 else .53); h2 = H-g-h1; tw = W*(1-sum(r1))-g*len(r1); cell = []; x = X+tw+g
    for q in r1: w = (W-tw-g*len(r1))*q/sum(r1); cell.append((x, Y, w, h1)); x += w+g
    a_ = [q*(1.3 if it[len(r1)+j].get('say') and len(r2) > 3 else 1) for j, q in enumerate(r2)]; r2 = [q/sum(a_) for q in a_]; x = X
    for q in r2: w = (W-g*(len(r2)-1))*q; cell.append((x, Y+h1+g, w, h2)); x += w+g
    s, l = c.fit('title', d['title'], c.T, tw-60, c.z(112, 130), c.z(56, 66), 4, h1-50, c.z(1.24, 1.06), -.025, True); lh = c.z(1.24, 1.06); o = tx('h2', 137, Y+(h1-s*lh*len(l))/2-6, tw, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025); small = n > 4
    cap = min(c.fit(f'panels[{i+1}].text', q['text'], c.T, min(w-100, 760), c.z(50, 58) if not small else c.z(44, 50), c.z(36, 40), 2, None, 1.28)[0] for i, (q, (_, _, w, _)) in enumerate(zip(it, cell)))
    for i, (q, (x, y, w, h)) in enumerate(zip(it, cell)):
        if not (q.get('art') or q.get('image')): c.stop(f'panels[{i+1}] needs "image" (your own file) or "art" (a picture from the theme library)')
        mood = q.get('scene') or 'day'; t0 = 240+i*220; nm_ = q['text'].replace('\n', ' '); ln = wrap(q['text'], c.T, cap, min(w-100, 760)); ch = len(ln)*cap*1.28+26; cw = max(width(t, c.T, cap) for t in ln)+56
        if q.get('image'): inner = f'<div class="wp-frame" style="left:0;top:0;width:{w:.0f}px;height:{h:.0f}px">'+c.pic(f'panels[{i+1}]', q, (0, 0, w, h), nm_)+'</div>'
        else:
            wl, fl = {'day': (('#!fde3b4', '#!f3bf72'), ('#!cfe6b4', '#!9cc878'), ('#!ffd2bd', '#!f3a084'))[(i+(n == 4)) % 3], 'rain': ('#!cbe3ea', '#!a3cbd6'), 'night': ('#!2c5a66', '#!3f7f6a')}[mood]; fy = h*.70; R = random.Random(i+3); ph = min(h*1.22, w*.96); pw = ph*1.5
            if pw > w*1.28: pw = w*1.28; ph = pw/1.5
            sc = f'<rect width="{w:.0f}" height="{h:.0f}" fill="{wl}"/>'; by = min(h-ch-4, h*.90) if ph*foot(q['art']) > h*.62 else h*.86
            if mood == 'day': sc += f'<path d="M{w*.08:.0f} {h*.08:.0f}L{w*.66:.0f} {-h*.05:.0f}V{h*.48:.0f}L{w*.08:.0f} {h*.60:.0f}Z" fill="#!fffbe8" opacity=".55"/><path d="M{w*.36:.0f} {-h*.05:.0f}V{h*.6:.0f}M0 {h*.35:.0f}L{w*.72:.0f} {h*.2:.0f}" stroke="{wl}" stroke-width="10"/>'
            if mood == 'rain': sc += ''.join(f'<path d="M{a:.0f} {b_:.0f}l{-L*.24:.0f} {L:.0f}" stroke="#!ffffff" stroke-width="{R.uniform(3, 5.4):.1f}" stroke-linecap="round" opacity="{R.uniform(.5, .95):.2f}"/>' for a, b_, L in ((R.uniform(0, w*1.1), R.uniform(-30, h*.86), R.uniform(38, 82)) for _ in range(int(w/11))))+f'<path d="M{w*.05:.0f} {-20}q{w*.05:.0f} 66 {w*.16:.0f} 52q{w*.08:.0f} 46 {w*.18:.0f} 6q{w*.09:.0f} 30 {w*.17:.0f} -8q{w*.10:.0f} 40 {w*.2:.0f} 0q{w*.1:.0f} 16 {w*.14:.0f} -60Z" fill="#!f4fafb" opacity=".9"/>'
            if mood == 'night': mx_, my_ = w*.80, h*.24; mr = min(w, h)*.115; sc += f'<circle cx="{mx_:.0f}" cy="{my_:.0f}" r="{mr*1.7:.0f}" fill="#!ffe9a8" opacity=".16"/><path d="M{mx_-mr*.2:.0f} {my_-mr:.0f}A{mr:.0f} {mr:.0f} 0 1 1 {mx_-mr*.9:.0f} {my_+mr*.42:.0f}A{mr*.86:.0f} {mr*.86:.0f} 0 0 0 {mx_-mr*.2:.0f} {my_-mr:.0f}Z" fill="#!ffe9a8"/>'+''.join(f'<circle cx="{R.uniform(10, w):.0f}" cy="{R.uniform(10, h*.5):.0f}" r="{R.uniform(2, 4):.1f}" fill="#!ffe9a8" opacity=".85"/>' for _ in range(20) if True)
            sc += f'<path d="M0 {fy:.0f}Q{w/2:.0f} {fy-7:.0f} {w:.0f} {fy+3:.0f}V{h:.0f}H0Z" fill="{fl}"/><path d="M0 {fy:.0f}Q{w/2:.0f} {fy-7:.0f} {w:.0f} {fy+3:.0f}" fill="none" stroke="#!ffffff" stroke-width="4" opacity=".5"/>'; wide = w > h*1.7 and cw < w*.62; cx = w*(.69 if wide else .5) if not q.get('say') else w*(.60 if w > h*1.15 else .58); by = h*.93 if wide else by
            glow = f'<ellipse cx="{cx:.0f}" cy="{by-ph*.30:.0f}" rx="{pw*.42:.0f}" ry="{ph*.34:.0f}" fill="{"#!ffe9a8" if mood == "night" else "#!ffffff"}" opacity="{".22" if mood == "night" else ".72"}" filter="url(#{c.pre}-gw{i})"/>' if mood != 'day' else ''; df = f'<defs><filter id="{c.pre}-gw{i}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="30"/></filter></defs>' if glow else ''
            inner = f'<div class="wp-frame" style="left:0;top:0;width:{w:.0f}px;height:{h:.0f}px"><svg viewBox="0 0 {w:.0f} {h:.0f}" aria-hidden="true">{df}{sc}{glow}</svg>'+c.pic(f'panels[{i+1}]', q, (cx-pw/2, by-ph*foot(q['art']), pw, ph), nm_)+'</div>'
        fr = hand(x-1, y-1, w+2, h+2, 4, i); bub = ''
        if q.get('say'):
            bf, bl = c.fit(f'panels[{i+1}].say', q['say'], c.T, min(w*.52, 420), c.z(58, 68) if n < 5 else c.z(46, 54), c.z(38, 44), 3, h*.44, 1.24, 0, True); bw = max(max(width(t, c.T, bf) for t in bl)+84, 170); bh = len(bl)*bf*1.24+56; bx, by_ = x+26, y+26; e = (bx+bw*.74, by_+bh)
            bub = turn(5, bx+bw*.7, by_+bh, 0, M('grow', t0+420), c.svg(c.rough(f'<path d="M{bx+bw*.56:.0f} {by_+bh-14:.0f}L{e[0]+34:.0f} {e[1]+40:.0f}L{bx+bw*.80:.0f} {by_+bh-22:.0f}" fill="#!fffdf6" stroke="#5a3a28" stroke-width="4.4" stroke-linejoin="round"/><ellipse cx="{bx+bw/2:.0f}" cy="{by_+bh/2:.0f}" rx="{bw/2:.0f}" ry="{bh/2:.0f}" fill="#!fffdf6" stroke="#5a3a28" stroke-width="4.4"/><path d="M{bx+bw*.575:.0f} {by_+bh-17:.0f}L{bx+bw*.79:.0f} {by_+bh-26:.0f}" stroke="#!fffdf6" stroke-width="9"/>'), 1)+tx('h3', bx, by_+bh/2-len(bl)*bf*.62, bw, bf, bl, c.T, INK, 1.24, 'center', more='z-index:2'), '0 0 0 #0000')
        ty = y+h-ch-20; tg = c.svg(f'<path d="{hand(x+20, ty, cw, ch, 2.6, i+1)}" fill="#!fffaf0" stroke="#5a3a28" stroke-width="3.8" stroke-linejoin="round"/>', 4)+tx('h3', x+20+27, ty+12, cw-20, cap, ln, c.T, INK, 1.28, more='z-index:5')
        o += f'<div class="wp-full" style="z-index:2;transform-origin:{x+w/2:.0f}px {y+h/2:.0f}px"{M("land", t0)}><div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;box-shadow:0 9px 15px #6b4d3830">{inner}</div>'+c.svg(f'<path d="{fr}" fill="none" stroke="#5a3a28" stroke-width="6.5" stroke-linejoin="round"/>', 4)+tg+'</div>'+bub
    return o

# ---------------------------------------------------------------- 97
SJ = -.50
def half(u):                                                                          # half the height of the big fish at u (-1 tail … 1 nose)
    if u < SJ: return .105+.27*((SJ-u)/(1+SJ))**1.2
    t = (u-SJ)/(1-SJ); return max(.105*(1-t) if t < .5 else 0, .485*max(0, math.sin(math.pi*t**.86))**.72)
@functools.lru_cache(maxsize=None)
def school(N):
    """Where the small fish swim. It depends on nothing but their number, so it is worked out once."""
    J, hb = SJ, half
    fork = lambda u: max(0, (-.80-u)/.20)*.20
    top_ = [(J-(1+J)+(2)*k/400, hb(J-(1+J)+2*k/400)) for k in range(401)]
    def lay(w, o=0):                                                                         # w: length of a small fish. First the outline, nose to tail, then rows inside it
        r = []; g = w*.93; ins = w*.20
        for s_ in (-1, 1):
            acc = g*.5 if s_ < 0 else g; pr = None
            for u, h in reversed(top_):
                q = (u-.02 if u > .9 else u, s_*max(0, h-ins)); 
                if pr:
                    acc += math.hypot(q[0]-pr[0], q[1]-pr[1])
                    if acc >= g and u < .93: r.append((q[0], q[1], math.degrees(math.atan2(pr[1]-q[1], pr[0]-q[0])))); acc = 0
                pr = q
        dy = w*.47; m = int(.6/dy)+1
        for j in range(-m, m+1):
            v = j*dy; u = .955-o*w-(w*.5 if j % 2 else 0)
            while u > -1:
                if abs(v) < hb(u)-ins-w*.29 and abs(v) >= fork(u)+(w*.16 if u < -.8 else 0) and all(math.hypot((u-a)/1.0, (v-b_)*2.0) > w*.66 for a, b_, _ in r[-0:] if abs(v-b_) < w*.46): r.append((u, v, math.degrees(math.atan((hb(u+.04)-hb(u-.04))/.08*(v/max(.1, hb(u))))) if u > J else 0))
                u -= w*.98
        return r
    lo, hi = .06, .40
    for _ in range(24):
        mid = (lo+hi)/2
        if len(lay(mid)) >= N: lo = mid
        else: hi = mid
    want = [(abs(len(q)-N), abs(k), q, lo*(1+k*.004)) for k in range(-9, 10) for o in (0, .12, .25, .38) for q in (lay(lo*(1+k*.004), o),) if len(q) >= N]      # look for a size that gives exactly this many fish
    if not want: return tuple(lay(lo)), lo
    q = min(want, key=lambda q: q[:2]); return tuple(q[2]), q[3]
@layout('shoal', 'One sentence about being stronger together: a school of small fish swims in the shape of one big fish', dict(title='text', sub='text?', count='text?'), 'sage')
def shoal(c, d):
    """`count` is how many small fish there are, 60 to 200; it can be a real number, for example one fish per member. 118 if left out."""
    N = whole(c, d, 'count', 60, 200) if d.get('count') else 118; R = random.Random(N); cx, cy, A = 1200, 650, 574; J, hb = SJ, half
    P_, lo = school(N); w = lo*A*1.10; eye = min(P_, key=lambda q: math.hypot(q[0]-.60, q[1]+.15)); fr = [q for q in P_ if q != eye]; R.shuffle(fr); P_ = fr if len(P_) <= N else sorted(fr, key=lambda q: q[0] > J or abs(q[1]) > .16)[len(P_)-N:]; P_.append(eye)
    top, low = '#!e3f4ef', '#!a5d9d3'; sk = grad(c, 'sea', f'<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{low}"/></linearGradient>'); ray = ''.join(f'<path d="M{x} -20L{x+w_} -20L{x+w_*2.1-560:.0f} 1100L{x-w_*.6-560:.0f} 1100Z" fill="#!ffffff" opacity="{p}"/>' for x, w_, p in ((760, 120, .30), (1080, 210, .24), (1500, 130, .30), (1840, 220, .20))); sand = '<path d="M0 1010Q300 968 700 1002T1400 996T1920 976V1090H0Z" fill="#!fbe9bf"/><path d="M0 1012Q300 970 700 1004T1400 998T1920 978" fill="none" stroke="#!e6c37c" stroke-width="4"/>'
    bub = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#!ffffff" fill-opacity=".45" stroke="#!ffffff" stroke-width="3.4"/><path d="M{x-r*.45:.0f} {y-r*.2:.0f}q{r*.12:.0f} {-r*.36:.0f} {r*.46:.0f} {-r*.42:.0f}" fill="none" stroke="#!ffffff" stroke-width="3.6" stroke-linecap="round"/>' for x, y, r in ((1828, 440, 20), (1850, 366, 13), (1822, 306, 9), (420, 760, 15), (440, 700, 9)))
    o = c.svg(f'<rect width="1920" height="1080" fill="{sk}"/><g filter="{blur(c, "ry", 10)}">{ray}</g>'+rz(c, sand), 0)+im(c, 'n-weed', 96, 690, 270, m=M('sway', 300), z=1, more='transform-origin:50% 100%;')+im(c, 'n-weed', 1660, 780, 200, m=M('sway', 420), z=1, more='transform-origin:50% 100%;')+c.svg(bub, 1).replace('<svg', f'<svg{M("rise", 900)}', 1)
    for f in ('clay', 'rose', 'honey', 'moss'): c.defs[f'{c.pre}-fi-{f}'] = f'<image id="{c.pre}-fi-{f}" href="{c.art("n-fish-"+f)}" width="280" height="150"/>'
    rows = [''] * 6
    for q in P_:
        u, v, a = q; x, y = cx+u*A, cy+v*A; t = v/max(.12, hb(u)); a = max(-46, min(46, a if abs(a) <= 90 else a-180*(1 if a > 0 else -1)))+R.uniform(-3, 3); e = q == eye
        f = 'moss' if e else 'clay' if t < -.28+R.uniform(-.2, .2) else 'rose' if t < .45+R.uniform(-.2, .2) else 'honey'; k = w/280*(1.22 if e else R.uniform(.95, 1.05)); g = f'<use href="#{c.pre}-fi-{f}" transform="translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k:.3f}) translate(-140 -78)"/>'; rows[5 if e else min(4, int((1-u)/2*5))] += g
    s, l = c.fit('title', d['title'], c.T, 1000, c.z(116, 134), c.z(66, 78), 3, 330, c.z(1.24, 1.06), -.025, True); lh = c.z(1.24, 1.06); g = ''.join(f'<g{M("swim", 260+j*150)}>{r}</g>' for j, r in enumerate(rows)); o += c.svg(f'<g filter="{blur(c, "fs", 7)}" opacity=".20" transform="translate(6 20)"><path d="'+''.join(f'M{cx+u*A-w*.36:.0f} {cy+v*A:.0f}h{w*.72:.0f}' for u, v, _ in P_)+f'" stroke="#!1f6a6a" stroke-width="{w*.30:.0f}" stroke-linecap="round"/></g>', 1).replace('<svg', f'<svg{M("fade", 980)}', 1)+c.svg(g, 2)
    y = 102; o += tx('h2', 137, y, 1040, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025, more='z-index:4'); y += s*lh*len(l)+20
    if d.get('sub'): q, t = c.fit('sub', d['sub'], c.B, 560, c.z(40, 35), c.z(34, 29), 2); o += tx('p', 137, y, 580, q, t, c.B, SUB, 1.5, m=M('rise', 170), more='z-index:4')
    return o

# ---------------------------------------------------------------- 98
@layout('long-shadow', 'Small today, big one day: a little thing under a lamp throws the shadow of what it will become', dict(title='text', now=('list', 1, 1, dict(label='text', text='text')), later=('list', 1, 1, dict(label='text', text='text')), shape=('one', ('tree', 'ship', 'lion'))), 'beige')
def long_shadow(c, d):
    """`now` and `later` hold one entry each. `shape`: a seedling and a tree, a paper boat and a sailing ship, or a cat and a lion."""
    k = d.get('shape') or 'tree'; a, z_ = d['now'][0], d['later'][0]; ty = 872; wall = grad(c, 'wl', '<radialGradient id="ID" gradientUnits="userSpaceOnUse" cx="560" cy="560" r="1500"><stop offset="0" stop-color="#!fff6d2"/><stop offset=".34" stop-color="#!ffe7a6"/><stop offset=".72" stop-color="#!fcd07c"/><stop offset="1" stop-color="#!f3b45e"/></radialGradient>'); tb = tint(c, 'wood', 'tb', -20, ty-40, 1980, 460); X0 = 1330
    R = random.Random(6); scal = lambda x, y, r, m=11: f'M{x+r:.0f} {y:.0f}'+''.join(f'Q{x+r*1.13*math.cos((j+.5)*2*math.pi/m):.0f} {y+r*1.13*math.sin((j+.5)*2*math.pi/m):.0f} {x+r*math.cos((j+1)*2*math.pi/m):.0f} {y+r*math.sin((j+1)*2*math.pi/m):.0f}' for j in range(m))+'Z'
    if k == 'tree':
        C = ((1330, 330, 232), (1130, 372, 168), (1530, 372, 172), (1216, 226, 150), (1448, 220, 154), (1050, 470, 116), (1614, 474, 118), (1240, 486, 150), (1430, 490, 150)); sh = ''.join(f'<path d="{scal(*q)}"/>' for q in C)+f'<path d="M1282 {ty}Q1304 760 1296 640Q1230 600 1170 560L1186 536Q1254 570 1300 590L1306 480H1356L1362 590Q1410 566 1470 530L1486 554Q1424 604 1366 640Q1358 760 1382 {ty}Z"/><path d="M1190 {ty-92}H1474L1462 {ty-52}H1448L1430 {ty+6}H1234L1216 {ty-52}H1202Z"/>'; bx = (1330, 366, 560, 330)
    elif k == 'ship':
        sh = f'<path d="M940 {ty-190}Q1330 {ty-120} 1760 {ty-214}Q1722 {ty-70} 1640 {ty+4}H1070Q972 {ty-60} 940 {ty-190}Z"/><path d="M1322 40H1342V{ty-150}H1322ZM1066 210H1082V{ty-150}H1066ZM1596 210H1610V{ty-170}H1596Z"/><path d="M1130 96Q1334 146 1540 96Q1600 330 1556 580Q1334 640 1112 580Q1066 330 1130 96Z"/><path d="M986 236Q1052 250 1100 240Q1078 420 1096 600Q1030 604 960 580Q1000 420 986 236ZM1572 240Q1630 250 1690 232Q1690 410 1726 566Q1650 600 1576 598Q1600 420 1572 240Z"/><path d="M1342 40Q1400 26 1440 60Q1396 66 1342 92Z"/>'; bx = (1334, 350, 400, 380)
    else:
        m = 15; sh = f'<path d="{scal(1310, 340, 262, 15)}"/><path d="M1130 {ty+4}Q1096 700 1160 560H1460Q1530 700 1494 {ty+4}Z"/><path d="M1490 {ty-10}Q1690 {ty+8} 1700 700Q1706 600 1760 590" fill="none" stroke-width="44" stroke-linecap="round" class="ln"/><path d="{scal(1764, 572, 50, 7)}"/><path d="M1116 {ty+4}q-6 -62 74 -62t84 62ZM1360 {ty+4}q0 -62 80 -62t82 62Z"/><circle cx="1130" cy="140" r="56"/><circle cx="1490" cy="140" r="56"/>'; bx = (1310, 344, 420, 330)
    scol = '#!d98a3c'; g = sh.replace('class="ln"', f'stroke="{scol}"'); o = c.svg(f'<rect width="1920" height="1080" fill="{wall}"/>', 0); glow = grad(c, 'gl', '<radialGradient id="ID" gradientUnits="userSpaceOnUse" cx="430" cy="560" r="560"><stop offset="0" stop-color="#!fffef2" stop-opacity=".95"/><stop offset=".5" stop-color="#!fff6cf" stop-opacity=".45"/><stop offset="1" stop-color="#!fff6cf" stop-opacity="0"/></radialGradient>')
    o += c.svg(f'<circle cx="430" cy="560" r="560" fill="{glow}"/>', 0).replace('<svg', f'<svg{M("fade", 200)}', 1)+f'<div class="wp-full" style="z-index:1;transform-origin:760px {ty}px"{M("swell", 420)}>'+c.svg(f'<g fill="{scol}" opacity=".58" filter="{blur(c, "ss", 3.2)}">{g}</g>', 1)+'</div>'
    o += c.svg(rz(c, f'<path d="M0 {ty}H1920V1090H0Z" fill="{tb}"/><path d="M0 {ty}H1920V{ty+15}H0Z" fill="#!ffeec4" opacity=".6"/>')+f'<ellipse cx="800" cy="{ty+34}" rx="240" ry="13" fill="#!8a4d1c" opacity=".34" filter="{blur(c, "s2", 9)}"/><ellipse cx="210" cy="{ty+44}" rx="130" ry="13" fill="#!8a4d1c" opacity=".34" filter="{blur(c, "s3", 9)}"/>', 1)
    o += im(c, 'n-desklamp', 96, ty+44-676*.80, 480*.80, m=M('fade', 60), z=3)+{'tree': im(c, 'n-seedling', 612, ty+32-246*.94, 220*.94, m=M('rise', 260), z=3), 'ship': im(c, 'n-paperboat', 590, ty+32-190*.80, 336*.80, m=M('rise', 260), z=3), 'lion': im(c, 'n-cat', 622, ty+34-228, 190, m=M('rise', 260), z=3)}[k]; mx = 716
    s, l = c.fit('title', d['title'], c.T, 800, c.z(104, 122), c.z(62, 74), 2, 260, c.z(1.24, 1.06), -.025, True); lh = c.z(1.24, 1.06); o += tx('h2', 137, 90, 840, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025, more='z-index:4')
    f1, t1 = c.fit('later[1].text', z_['text'], c.T, bx[2], c.z(156, 184) if width(z_['text'], c.T, 1) < c.z(4.2, 3.6) and '\n' not in z_['text'] else c.z(108, 126), c.z(56, 66), 3, bx[3]-90, c.z(1.2, 1.04), -.02, True); f2, t2 = c.fit('later[1].label', z_['label'], c.T, bx[2], c.z(50, 58), c.z(38, 44), 1); lk = c.z(1.2, 1.04); H = f2*1.4+len(t1)*f1*lk; y = bx[1]-H/2; o += tx('p', bx[0]-bx[2]/2-10, y, bx[2]+20, f2, t2, c.T, '#!7c2d0e', 1.4, 'center', M('fade', 1000), more='z-index:4')+tx('h3', bx[0]-bx[2]/2-10, y+f2*1.4, bx[2]+20, f1, t1, c.T, '#!3a1a08', lk, 'center', M('rise', 1060), ls=-.02, more='z-index:4')
    w = 560; f3, t3 = c.fit('now[1].label', a['label'], c.T, 200, c.z(42, 48), c.z(34, 38), 1); f4, t4 = c.fit('now[1].text', a['text'], c.T, w, c.z(58, 68), c.z(42, 48), 1); yb = ty+68; tw = width(t3[0], c.T, f3)+22+width(t4[0], c.T, f4); x = mx-tw/2
    return o+tx('p', x, yb+(f4-f3)*.86, 300, f3, t3, c.T, '#!7c2d0e', 1.3, m=M('fade', 500), more='z-index:4')+tx('h3', x+width(t3[0], c.T, f3)+22, yb, w, f4, t4, c.T, '#!3a1a08', 1.3, m=M('rise', 540), more='z-index:4')

# ---------------------------------------------------------------- 99
@layout('cat-card', 'Scan the code: a cat holds up a card with a QR code and one line of invitation', dict(title='text', link='text?', image='file?', caption='text?', facts=('texts?', 0, 3)), 'sage')
def cat_card(c, d):
    """Give `link` (a web address: the code is drawn for you) or `image` (a QR code picture you already have, for example from WeChat). `facts` are one to three short lines: time, place, who to ask."""
    if bool(d.get('link')) == bool(d.get('image')): c.stop('give either "link" (a web address, the QR code is made from it) or "image" (your own QR code picture), not both and not neither')
    fc = d.get('facts') or []; X, Y, W, H = 300, 398, 1320, 610; k = .95; cx = 960; o = c.svg(rz(c, f'<path d="M0 1000H1920V1090H0Z" fill="{tint(c, "honey", "tb", -20, 980, 1980, 300)}" opacity=".8"/><path d="M0 1000H1920" stroke="#a78c68" stroke-width="3" opacity=".6"/>')+f'<ellipse cx="960" cy="1014" rx="690" ry="15" fill="#5f4a2c" opacity=".30" filter="{blur(c, "sd", 9)}"/>', 0)
    o += im(c, 'n-cattail', X+W-70, 560, 240, m=M('sway', 700), z=1, more='transform-origin:20% 100%;')+im(c, 'n-peekcat', cx-320*k, Y-428*k, 640*k, m=M('pull', 240), z=1)
    g = panel(X, Y, W, H, '#!fffaf0', '#b99b6b', 26, 3.4)+f'<rect x="{X+18}" y="{Y+18}" width="{W-36}" height="{H-36}" rx="16" fill="none" stroke="#c98f7f" stroke-width="4" stroke-dasharray="14 11" stroke-linecap="round"/>'; o += lift(2, M('rise', 100), c.svg(c.rough(g), 1))+im(c, 'n-paw', cx-330, Y-52, 118, m=M('land', 620), z=5)+im(c, 'n-paw', cx+212, Y-52, 118, m=M('land', 700), z=5)
    Q = 440 if d.get('caption') else 480; qx, qy = X+76, Y+(H-Q-(58 if d.get('caption') else 0))/2
    if d.get('link'):
        try: m = qr.matrix(d['link'])
        except ValueError: c.stop('"link" is too long for a clear code; use a shorter address (up to about 200 characters)')
        n = len(m); u = Q/(n+4); run = ''
        for r, row in enumerate(m):
            j = 0
            while j < n:
                if row[j]:
                    e = j
                    while e < n and row[e]: e += 1
                    run += f'M{qx+u*(j+2):.2f} {qy+u*(r+2):.2f}h{u*(e-j):.2f}v{u+.3:.2f}h{-u*(e-j):.2f}Z'; j = e
                else: j += 1
        o += c.svg(f'<rect x="{qx}" y="{qy:.0f}" width="{Q}" height="{Q}" rx="12" fill="#!ffffff" stroke="#d9c9a8" stroke-width="3"/><path d="{run}" fill="#!3a1a0c" shape-rendering="crispEdges"/>', 3).replace('<svg', f'<svg{M("fade", 420)}', 1)
    else: o += c.svg(f'<rect x="{qx}" y="{qy:.0f}" width="{Q}" height="{Q}" rx="12" fill="#!ffffff" stroke="#d9c9a8" stroke-width="3"/>', 3)+c.pic('image', d, (qx+12, qy+12, Q-24, Q-24), d['title'].replace('\n', ' ')).replace('<img ', '<img style="object-fit:contain" ')
    if d.get('caption'): f, t = c.fit('caption', d['caption'], c.T, Q-4, c.z(42, 48), c.z(26, 28), 1); o += tx('p', qx-20, qy+Q+12, Q+40, f, t, c.T, '#a2583f', 1.3, 'center', M('fade', 520), more='z-index:4')
    x = qx+Q+78; w = X+W-66-x; s, l = c.fit('title', d['title'], c.T, w, c.z(150, 176), c.z(66, 78), 3, H-150-(70*len(fc)+30 if fc else 0), c.z(1.2, 1.04), -.025, True); lh = c.z(1.2, 1.04); fs, fl = same(c, [(f'facts[{i+1}]', q) for i, q in enumerate(fc)], c.B, w, c.z(44, 38), c.z(34, 29), 1, None, 1.5) if fc else (0, []); hh = s*lh*len(l)+(34+len(fc)*fs*1.5 if fc else 0); y = Y+max(88, (H-hh)/2+18); o += tx('h2', x, y, w+16, s, l, c.T, INK, lh, m=M('rise', 420), ls=-.025, more='z-index:4'); y += s*lh*len(l)
    if fc: o += line2(x+2, y+6, min(320, w*.6), ROSE).replace('z-index:3', 'z-index:4')+''.join(tx('p', x, y+34+i*fs*1.5, w+16, fs, t, c.B, BODY, 1.5, m=M('fade', 560+i*90), more='z-index:4') for i, t in enumerate(fl))
    return o
