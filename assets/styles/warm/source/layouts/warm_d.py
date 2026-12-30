# -*- coding: utf-8 -*-
"""Ten more flexible Warm layouts (pages 70–79). Same rules as layouts.py: content in, positions worked out here."""
import itertools
from warm_core import *
from warm_a import two, twos, put2, shot
from warm_b import tint, grad, panel, hf, CREAM, MUTED, GOLD
from warm_c import full, same
CLAY = '#8a4f38'
def need_pic(c, f, q):
    if not (q.get('art') or q.get('image')): c.stop(f'{f} needs "image" (your own file) or "art" (a picture from the theme library)')
def samet(c, rows, w, big, small, lines, h, lh):
    """Like same(), but size and breaks are chosen together, so a word is not cut in the middle when a slightly smaller size avoids it. Two big lines beat one small one."""
    def get(lo): s = int(min(c.fit(f, t, c.T, w, big, lo, lines, h, lh, 0, True)[0] for f, t in rows)); return s, [c.fit(f, t, c.T, w, s, s, lines, None, lh, 0, True)[1] for f, t in rows]
    cut = lambda r: any(len(q) == 2 and '\n' not in str(t) and any(p in str(t)[:-1] for p in '，、；,;') and q[0].rstrip()[-1] not in '，、；,;' or len(q) == 2 and '\n' not in str(t) and seam(q[0], q[1], bool(HAN.search(str(t)))) >= .6 for q, (_, t) in zip(r[1], rows))
    try: r = get(max(small, round(big*.85)))
    except Stop: return get(small)
    if cut(r): q = get(small); r = r if cut(q) else q      # break at the comma, and never inside a word or between a number and its unit, even if the letters get a little smaller
    return r
def rz(c, g): return f'<g transform="translate(-14 -8) scale(1.015)">{c.rough(g)}</g>'      # full-width ground: a touch larger, so no gaps show along the edges
def lift(z, m, g): return f'<div class="wp-lift" style="z-index:{z}"{m}>{g}</div>'

# ---------------------------------------------------------------- 70
@layout('ticket', 'An invitation: one event, with date, time and place, printed on a big ticket', dict(title='text', facts=('list', 2, 4, dict(label='text', value='text')), stub='text', code='text?', art='art?', image='file?'), 'brown')
def ticket(c, d):
    X, Y, W, H, S = 104, 178, 1312, 724, 372; fs = d['facts']; n = len(fs); has = d.get('art') or d.get('image'); R = 15; m = int((H-40)/(R*2.9))
    def shape(x, w, left, right):                                                   # rounded paper with punched holes along the torn sides
        st = (H-40)/m; g = f'M{x+22} {Y}H{x+w-22}'+(f'V{Y+20}'+''.join(f'V{Y+20+i*st+st/2-R:.1f}A{R} {R} 0 0 0 {x+w-22} {Y+20+i*st+st/2+R:.1f}' for i in range(m))+f'V{Y+H}' if right else f'Q{x+w} {Y} {x+w} {Y+22}V{Y+H-22}Q{x+w} {Y+H} {x+w-22} {Y+H}')
        return g+f'H{x+22}'+(''.join(f'V{Y+H-20-i*st-st/2+R:.1f}A{R} {R} 0 0 0 {x+22} {Y+H-20-i*st-st/2-R:.1f}' for i in range(m))+f'V{Y}Z' if left else f'Q{x} {Y+H} {x} {Y+H-22}V{Y+22}Q{x} {Y} {x+22} {Y}Z')
    pf = grad(c, 'pp', '<linearGradient id="ID" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#fdf8ec"/><stop offset="1" stop-color="#f6ead2"/></linearGradient>'); g = f'<path d="{shape(X, W, 0, 1)}" fill="{pf}" stroke="#cdb48c" stroke-width="2"/><path d="M{X+34} {Y+30}H{X+W-62}V{Y+H-30}H{X+34}Z" fill="none" stroke="#b9806a" stroke-width="2.6"/>'
    o = lift(1, M('rise', 80), c.svg(g, 1)); x0 = X+82; wp = 0
    if has: wp = 440; o += f'<div class="wp-pic" style="position:absolute;z-index:2;left:{X+34}px;top:{Y+30}px;width:{wp}px;height:{H-60}px;overflow:hidden"{M("fade", 260)}><div style="position:absolute;left:-20px;top:-20px">'+shot(c, 'image' if d.get('image') else 'art', {**d, 'name': d['title'].replace('\n', c.z('', ' '))}, wp, H-60, 0, 1.75)+'</div></div>'; x0 = X+34+wp+56
    w = X+W-62-44-x0; ls = c.z(34, 29); row = lambda z: sum(max(width(q['value'], c.T, z), width(q['label'], c.B, ls)) for q in fs)+40*(n-1)      # one row, every column as wide as its own words
    vs = next((z for z in range(c.z(50, 58), c.z(38, 44)-1, -1) if row(z) <= w), 0) if n < 4 and not any('\n' in q['value']+q['label'] for q in fs) else 0; cols = n if vs else 2; rows = math.ceil(n/cols); cw = w/cols; vl = [[q['value']] for q in fs]
    if not vs: vs, vl = same(c, [(f'facts[{i+1}].value', q['value']) for i, q in enumerate(fs)], c.T, cw-44, c.z(50, 58), c.z(36, 42)); ls = min(c.fit(f'facts[{i+1}].label', q['label'], c.B, cw-44, c.z(34, 29), c.z(30, 25), 1)[0] for i, q in enumerate(fs))
    fh = ls*1.5+vs*1.4+18; fy = Y+H-74-rows*fh+18
    s, l = c.fit('title', d['title'], c.T, w, c.z(116, 136) if has else c.z(156, 180), c.z(66, 80), 3, fy-Y-150, c.z(1.24, 1.06), -.025, True); lh = c.z(1.24, 1.06); th = s*lh*len(l); o += tx('h2', x0, Y+72+max(0, (fy-Y-120-th)*.42), w+10, s, l, c.T, INK, lh, m=M('rise', 220), ls=-.025)
    o += c.svg(f'<path d="M{x0} {fy-24:.0f}H{x0+w}" stroke="#b9806a" stroke-width="3" stroke-dasharray="3 11" stroke-linecap="round" opacity=".9"/>', 2)
    wd = [max(width(q['value'], c.T, vs), width(q['label'], c.B, ls)) for q in fs]; gp = min((w-sum(wd))/max(1, n-1), 150); xs = [x0+sum(wd[:i])+gp*i for i in range(n)] if cols == n else [x0+(i % cols)*cw for i in range(n)]
    for i, q in enumerate(fs): a, b = i % cols, i//cols; o += tx('p', xs[i], fy+b*fh, max(cw-20, wd[i]+8), ls, q['label'], c.B, CLAY, 1.5, m=M('fade', 360+i*80))+tx('h3', xs[i], fy+b*fh+ls*1.5, max(cw-14, wd[i]+8), vs, vl[i], c.T, INK, 1.4, m=M('fade', 400+i*80))
    g = f'<path d="{shape(X+W-22, S, 1, 0)}" fill="#!d95f40" stroke="#97604c" stroke-width="2"/><path d="M{X+W+34} {Y+30}H{X+W+S-52}V{Y+H-30}H{X+W+34}Z" fill="none" stroke="#fdf0dd" stroke-width="2.6" opacity=".8"/>'; sx = X+W+34; sw = S-86
    q, m_ = c.fit('stub', d['stub'], c.T, sw-36, c.z(84, 96), c.z(44, 52), 3, 300, c.z(1.25, 1.06), 0, True); lh = c.z(1.25, 1.06); sh = q*lh*len(m_); y = Y+H/2-(190+30+sh)/2-(24 if d.get('code') else 0)
    o += f'<div class="wp-full" style="z-index:3;transform-origin:{X+W}px {Y+H}px;transform:translate(16px,0) rotate(3.2deg);filter:drop-shadow(0 16px 18px #3d251b55)"{M("swing", 420)}>'+c.svg(g, 1)+im(c, 'n-q-heart', sx+sw/2-70, y+20, 140, z=2, more='filter:brightness(1.7) saturate(.55);')+tx('h3', sx+18, y+200, sw-36, q, m_, c.T, '#fff6e6', lh, 'center', more='z-index:3;font-weight:500')
    if d.get('code'): k, t = c.fit('code', d['code'], hf(c, d['code']), sw-30, c.z(40, 44), c.z(32, 32), 1); o += tx('p', sx, Y+H-116, sw, k, t, hf(c, d['code']), '#fff6e6', 1.4, 'center', more='z-index:3')
    return o+'</div>'

# ---------------------------------------------------------------- 71
APPLES = {3: ((290, 640), (770, 470), (470, 230)), 4: ((260, 650), (800, 610), (300, 370), (720, 250)), 5: ((260, 660), (820, 640), (540, 480), (250, 350), (760, 250)), 6: ((250, 680), (830, 660), (540, 515), (225, 415), (860, 385), (530, 210))}
@layout('orchard', 'What to do first: three to six things as apples on a tree, the easy ones hang low', dict(title='text', sub='text?', items=('texts', 3, 6)), 'cream')
def orchard(c, d):
    """Write the easiest thing first; it hangs lowest. The last one sits at the top of the tree."""
    it = d['items']; n = len(it); k = .98; X, Y = 790, 1080-1110*k+34; g = '<path d="M0 1004C300 940 620 966 960 980S1660 930 1920 962V1080H0Z" fill="#cbd5b7"/><path d="M0 1048C420 1000 900 1040 1300 1024S1780 1000 1920 1016V1080H0Z" fill="#b3c09b"/>'
    s, l = c.fit('title', d['title'], c.T, 660, c.z(112, 132), c.z(72, 86), 3, 470, c.z(1.24, 1.06), -.025, True); lh = c.z(1.24, 1.06); y = 150; o = c.svg(rz(c, g), 1)+tx('h2', 137, y, 670, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025); y += s*lh*len(l)+22
    if d.get('sub'): q, m = c.fit('sub', d['sub'], c.B, 600, c.z(38, 33), c.z(34, 28), 2); o += tx('p', 137, y, 620, q, m, c.B, SUB, 1.5, m=M('rise', 170))
    o += im(c, 'n-appletree', X, Y, 1100*k, m=M('fade', 60), z=2)+im(c, 'n-ladder', 758, 440, 186, m=M('rise', 260), z=3, more='transform:rotate(13deg);filter:drop-shadow(0 10px 10px #5a4a3226);')+im(c, 'n-applebasket', 250, 788, 300, m=M('rise', 320), z=3, more='filter:drop-shadow(0 12px 12px #6b5a3c33);')
    a = {3: 158, 4: 150, 5: 140, 6: 132}[n]; mw = {3: 420, 4: 390, 5: 346, 6: 340}[n]; ts, tl = same(c, [(f'items[{i+1}]', t) for i, t in enumerate(it)], c.T, mw-44, c.z(50, 58), c.z(36, 42)); th = ts*1.62
    for i, (t, (px, py)) in enumerate(zip(tl, APPLES[n])):
        cx, cy = X+px*k, Y+py*k; tw = max(width(it[i], c.T, ts)+52, 150); cx = min(cx, 1800-tw/2); t0 = 340+i*130; o += im(c, 'n-apple', cx-a/2, cy-a*.62, a, m=M('land', t0), z=4, more='filter:drop-shadow(0 8px 8px #3d4a3366);')+tx('span', cx-a/2-slant(str(i+1), 'hand', a*.42), cy-a*.25, a, a*.42, str(i+1), 'hand', '#!ffffff', 1.2, 'center', M('fade', t0+120), more='z-index:6')
        o += f'<div class="wp-tag" style="left:{cx-tw/2:.0f}px;top:{cy+a*.53:.0f}px;width:{tw:.0f}px;height:{th:.0f}px;z-index:5"{M("fade", t0+100)}><i></i></div>'+tx('h3', cx-tw/2, cy+a*.53, tw, ts, t, c.T, INK, th/ts, 'center', M('fade', t0+160), more='z-index:6')
    return o

# ---------------------------------------------------------------- 72
@layout('sailboat', 'Looking back on a project: what pushed us (wind), what held us (anchor), what lies ahead (rocks), where we are going (island)', dict(title='text', wind='text', anchor='text', rocks='text', island='text', labels=('texts?', 4, 4)), 'sage')
def sailboat(c, d):
    """`labels` renames the four small headings, in this order: wind, anchor, rocks, island."""
    lb = d.get('labels') or c.z(['推着我们走的', '拖住我们的', '前面要绕开的', '想去的地方'], ['What pushed us', 'What held us back', 'What to steer around', 'Where we are going']); sky = grad(c, 'sky', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#!cfeae6"/><stop offset="1" stop-color="#!fdf6e4"/></linearGradient>'); se = grad(c, 'sea', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#!4a9084"/><stop offset=".45" stop-color="#!2f776b"/><stop offset="1" stop-color="#!24594f"/></linearGradient>')
    wave = lambda y, a, p, o: f'M0 {y}'+''.join(f'q{p/4:.0f} {-a} {p/2:.0f} 0t{p/2:.0f} 0' for _ in range(int(1920/p)+1))+'V1080H0Z'
    g0 = f'<rect width="1920" height="1080" fill="{sky}"/><path d="{wave(622, 7, 240, 1)}" fill="#a3b7a8"/>'; g1 = f'<path d="{wave(700, 13, 320, 1)}" fill="{se}"/>'+''.join(f'<path d="M{x} {y}q22-11 44 0t44 0" fill="none" stroke="#dfe7d8" stroke-width="3.4" stroke-linecap="round" opacity=".34"/>' for x, y in ((90, 772), (1180, 786), (980, 1010), (1760, 1000), (330, 1012), (1240, 960)))
    wc = ''.join(f'<path d="{p}" fill="none" stroke="#a9b99a" stroke-width="{w}" stroke-linecap="round" opacity=".85"/>' for p, w in (('M150 610C290 576 440 620 586 588C646 566 636 518 598 522C570 528 576 562 602 560', 6), ('M210 646C330 622 440 654 600 622', 5)))
    s, l = c.fit('title', d['title'], c.T, 640, c.z(92, 108), c.z(62, 74), 2, 250, c.z(1.25, 1.08), -.025, True); lh = c.z(1.25, 1.08); o = c.svg(g0, 0)+lift(1, M('wipe', 200), c.svg(wc, 1))+tx('h2', 137, 76, 660, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025)
    k = .93; bx, by = 640, 48; o += im(c, 'n-isle', 1436, 398, 440, m=M('fade', 300), z=1)+im(c, 'n-boat', bx, by, 650*k, m=M('sway', 160), z=2, more='transform-origin:50% 90%;filter:drop-shadow(0 8px 8px #4b635833);')+c.svg(rz(c, g1), 3)
    ch = f'<path d="M{bx+150*k:.0f} {by+690*k:.0f}C{bx+120} 790 {bx+60} 770 {bx+18} 806" fill="none" stroke="#3b4f46" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 14"/><path d="M{bx+150*k:.0f} {by+690*k:.0f}C{bx+120} 790 {bx+60} 770 {bx+18} 806" fill="none" stroke="#e3c98c" stroke-width="5.4" stroke-linecap="round" stroke-dasharray="1 14"/>'; o += c.svg(ch, 4)+im(c, 'n-anchor', bx-62, 800, 156, m=M('down', 420), z=4)+im(c, 'n-rocks', 1242, 596, 290, m=M('rise', 360), z=2)
    rows = [('wind', 137, 392, 470, 0, INK, CLAY), ('anchor', 772, 826, 480, 1, '#fdf3dd', '#!ffe9c4'), ('rocks', 1330, 826, 453, 2, '#fdf3dd', '#!ffe9c4'), ('island', 1330, 176, 453, 3, INK, CLAY)]; ts, tl = samet(c, [(f, d[f]) for f, *_ in rows], 450, c.z(54, 62), c.z(40, 46), 2, None, c.z(1.3, 1.12)); q = min(c.fit(f'labels[{i+1}]', t, c.B, 440, c.z(35, 30), c.z(30, 26), 1)[0] for i, t in enumerate(lb)); lh = c.z(1.3, 1.12)
    for j, ((f, x, y, w, i, a, b), t) in enumerate(zip(rows, tl)): hh = ts*lh*len(t); y = y if f in ('anchor', 'rocks') else 544-hh-q*1.6 if f == 'wind' else 372-hh-q*1.6; o += tx('p', x, y, w, q, lb[i], c.B, b, 1.5, m=M('fade', 380+j*140), more='z-index:5')+tx('h3', x, y+q*1.6, w+8, ts, t, c.T, a, lh, m=M('fade', 440+j*140), more='z-index:5')
    return o

# ---------------------------------------------------------------- 73
def crossing(main, words):
    """Where each word crosses the main one: [(column, index inside the word)]. Words stay at least one column apart; the flattest grid wins."""
    lo = lambda t: t.lower(); opt = [[(k, j) for k, a in enumerate(lo(main)) for j, b in enumerate(lo(w)) if a == b] for w in words]; best = None
    for i, q in enumerate(opt):
        if not q: return i, None
    for p in itertools.product(*opt):
        cs = sorted(k for k, _ in p)
        if any(b-a < 2 for a, b in zip(cs, cs[1:])): continue
        up = max(j for _, j in p); dn = max(len(w)-1-j for w, (_, j) in zip(words, p)); cost = (up+dn+1, abs(up-dn), -(cs[-1]-cs[0]), sum(k != q for (k, _), q in zip(p, cs)))
        if best is None or cost < best[0]: best = (cost, p, up, dn)
    return (None, best[1:]) if best else (-1, None)
@layout('tiles', 'Key words as letter tiles: one main word across, one to four words crossing it', dict(title='text', sub='text?', main='text', cross=('texts', 1, 4)), 'green')
def tiles(c, d):
    """Every word in `cross` must share one character with `main`; the crossing point is found for you."""
    mn = str(d['main']).strip(); ws = [str(w).strip() for w in d['cross']]
    for f, w, a, b in [('main', mn, 3, 9)]+[(f'cross[{i+1}]', w, 2, 7) for i, w in enumerate(ws)]:
        if not w.isalnum(): c.stop(f'"{f}" takes one word without spaces or punctuation')
        if not a <= len(w) <= b: c.stop(f'"{f}" has {len(w)} characters; this place takes {a}–{b}')
    bad, r = crossing(mn, ws)
    if r is None: c.stop(f'"cross[{bad+1}]" ({ws[bad]}) shares no character with "main" ({mn}); every crossing word needs one' if bad >= 0 else f'the words in "cross" would touch each other; pick words that cross "main" ({mn}) at least two characters apart, or use fewer words')
    pos, up, dn = r; rows = up+dn+1; cols = len(mn); T = min(206, 930/rows, 1110/cols); gw = T*cols; x0 = 1783-gw; y0 = 540-T*rows/2+T*up; w = x0-137-80; q, m = (0, [])
    s, l = c.fit('title', d['title'], c.T, w, c.z(104, 122), c.z(60, 70), 4, 560, c.z(1.26, 1.08), -.025, True); lh = c.z(1.26, 1.08); H = s*lh*len(l)
    if d.get('sub'): q, m = c.fit('sub', d['sub'], c.B, w, c.z(37, 32), c.z(33, 28), 3)
    y = 540-(H+(24+q*1.5*len(m) if m else 0))/2; o = tx('h2', 137, y, w+10, s, l, c.T, '#fdf3dd', lh, m=M('rise', 80), ls=-.025)+(tx('p', 137, y+H+24, w, q, m, c.B, '#dfe3cb', 1.5, m=M('rise', 170)) if m else ''); e = T*.045; t_ = ''; cells = [(k, 0, a, 1) for k, a in enumerate(mn)]
    for wd, (k, j) in zip(ws, pos): cells += [(k, i-j, a, 0) for i, a in enumerate(wd) if i != j]
    f = c.T if c.zh and any('\u4e00' <= a <= '\u9fff' for a in mn+''.join(ws)) else 'hand'; fs = T*(.58 if f == 'cjk' else .72)
    for i, (k, r_, a, main) in enumerate(cells):
        x, yy = x0+k*T+e, y0+r_*T+e; z = T-2*e; t0 = 160+(k*70 if main else 480+abs(r_)*110); h = T*.085; a = a if c.zh else a.upper(); face, side, ink = ('#!d95f40', '#!a03a22', '#!fffaf0') if main else ('#fcf5e4', '#cdb388', INK)
        o += f'<div class="wp-tile" style="position:absolute;z-index:{2+(r_+9)};left:{x:.1f}px;top:{yy:.1f}px;width:{z:.1f}px;height:{z:.1f}px;box-sizing:border-box;border-radius:{T*.12:.0f}px;background:linear-gradient(135deg,#ffffff38,#ffffff00 55%),{face};box-shadow:0 {h:.0f}px 0 {side},0 {h+10:.0f}px 16px #2b352666,inset 0 0 0 2px #ffffff40"{M("land", t0)}></div>'
        t_ += tx('span', x-slant(a, f, fs), yy+z/2-fs*(.6 if f == 'cjk' else .56), z, fs, a, f, ink, 1.2, 'center', M('fade', t0+60), more='z-index:20;font-weight:500')
    return o+t_

# ---------------------------------------------------------------- 74
@layout('bridge', 'From where we are to where we want to be, and the two to five things that get us across', dict(title='text', start='text', end='text', items=('texts', 2, 5), labels=('texts?', 2, 2)), 'pink')
def bridge(c, d):
    """`labels` renames the two small headings over `start` and `end`."""
    it = d['items']; n = len(it); lb = d.get('labels') or c.z(['现在', '以后'], ['Now', 'Next']); k = .965; X, Y = 362, 400; dy = lambda x: Y+k*(330-180*(1-(((x-X)/k-620)/600)**2)); o, b = head(c, d, lines=1)
    wt = grad(c, 'wt', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d3ddd0"/><stop offset="1" stop-color="#a9bdb0"/></linearGradient>'); gr = grad(c, 'gr', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cdd6b6"/><stop offset="1" stop-color="#b2be98"/></linearGradient>')
    g = f'<path d="M0 860H1920V1080H0Z" fill="{wt}"/>'+''.join(f'<path d="M{x} {y}q26-11 52 0t52 0" fill="none" stroke="#fdf8ec" stroke-width="4" stroke-linecap="round" opacity=".75"/>' for x, y in ((620, 940), (900, 1006), (1120, 930), (760, 1036), (1240, 1024)))+f'<path d="M0 742C130 700 300 704 420 730C500 750 560 900 610 1080H0Z" fill="{gr}" stroke="#94a582" stroke-width="2.4"/><path d="M1920 742C1790 700 1630 704 1508 730C1428 750 1370 900 1320 1080H1920Z" fill="{gr}" stroke="#94a582" stroke-width="2.4"/>'
    o += c.svg(rz(c, g), 1)+im(c, 'n-cot-l', 118, 494, 236, m=M('fade', 120), z=2)+im(c, 'n-cot-r', 1494, 442, 420, m=M('fade', 420), z=2)+im(c, 'n-bridge', X, Y, 1240*k, m=M('wipe', 160), z=2, more='filter:drop-shadow(0 14px 12px #6b4d3826);'); es, el = same(c, [('start', d['start']), ('end', d['end'])], c.T, 340, c.z(58, 68), c.z(40, 46), 2, None, c.z(1.25, 1.08)); q = min(c.fit(f'labels[{i+1}]', t, c.B, 330, c.z(36, 31), c.z(32, 27), 1)[0] for i, t in enumerate(lb)); lh = c.z(1.25, 1.08)
    for i, (x, al) in enumerate(((137, 'left'), (1783-340, 'right'))): o += tx('p', x, 772, 340, q, lb[i], c.B, CLAY, 1.5, al, M('fade', 260+i*300), more='z-index:3')+tx('h3', x, 772+q*1.5, 340, es, el[i], c.T, INK, lh, al, M('fade', 320+i*300), more='z-index:3')
    a, z = (566, 1354) if n < 5 else (506, 1414); gw = (z-a)/n; tw = min(gw-(26 if n < 5 else 14), 330); ts, tl = samet(c, [(f'items[{i+1}]', t) for i, t in enumerate(it)], tw-28, c.z(50, 58), c.z(34, 38), 2, None, c.z(1.24, 1.06)); lh = c.z(1.24, 1.06); mx = max(len(t) for t in tl); th = ts*lh*mx+34; cl = ['#fbf3e0', '#f3ddd0', '#f8e9c0', '#e3e9d2', '#fbf3e0']
    for i, t in enumerate(tl):
        x = a+gw*(i+.5); y = dy(x)+20; tp = y+34; t0 = 520+i*140; g = f'<path d="M{x-tw*.34:.0f} {y:.0f}V{tp+8:.0f}M{x+tw*.34:.0f} {y:.0f}V{tp+8:.0f}" stroke="#6b4d38" stroke-width="4"/><path d="M{x-tw/2:.0f} {tp:.0f}H{x+tw/2:.0f}V{tp+th:.0f}L{x+tw*.25:.0f} {tp+th+13:.0f} {x:.0f} {tp+th:.0f} {x-tw*.25:.0f} {tp+th+13:.0f} {x-tw/2:.0f} {tp+th:.0f}Z" fill="{cl[i]}" stroke="#a78c68" stroke-width="2.2"/><path d="M{x-tw/2+9:.0f} {tp+11:.0f}H{x+tw/2-9:.0f}" stroke="#b9806a" stroke-width="2.4" stroke-dasharray="8 7"/>'
        o += f'<div class="wp-full" style="z-index:4;transform-origin:{x:.0f}px {y:.0f}px;filter:drop-shadow(0 8px 8px #6b4d3833)"{M("swing", t0)}>'+c.svg(g, 1)+tx('h3', x-tw/2, tp+20+(mx-len(t))*ts*lh/2, tw, ts, t, c.T, INK, lh, 'center', more='z-index:2')+'</div>'
    return o

# ---------------------------------------------------------------- 75
@layout('weather', 'How two to five teams or projects are doing today, each house under its own weather', dict(title='text', sub='text?', items=('list', 2, 5, dict(name='text', note='text?', status=('one', ('sunny', 'cloudy', 'rainy', 'rainbow'))))), 'sage')
def weather(c, d):
    """`sunny` going well, `cloudy` a small worry, `rainy` stuck and needs help, `rainbow` just got through. Without `status` it is sunny."""
    it = d['items']; n = len(it); o, b = head(c, d); cw = 1646/n; rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].note', q.get('note'), cw-30, 1 if n < 4 else 2) for i, q in enumerate(it)], None, (c.z(56, 66), c.z(42, 48))); lab = max(r[6] for r in rs); hy = lambda x: 762+26*math.sin((x-200)/1920*2*math.pi+.6)
    pts = [(x, hy(x)) for x in range(-60, 2000, 120)]; gr = grad(c, 'gr', '<linearGradient id="ID" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cbd6b2"/><stop offset="1" stop-color="#b1bf97"/></linearGradient>'); g = '<path d="M0 730C300 640 560 700 860 690S1500 620 1920 700V1080H0Z" fill="#dbe2c8"/>'+f'<path d="{curve(pts)}V1080H-60Z" fill="{gr}"/>'
    hw = min(cw*.58, 270); hh = hw*250/260; top = min(b+24, 300); iw = {'sunny': 400, 'cloudy': 520, 'rainy': 460, 'rainbow': 500}; ih = {'sunny': 320, 'cloudy': 320, 'rainy': 356, 'rainbow': 310}; o = c.svg(rz(c, g), 1)+o; kinds = ['rose', 'honey', 'clay', 'sage', 'moss']
    zone = min(hy(137+cw*(i+.5)) for i in range(n))-hh*.94-top; k = min((cw*.86)/520, (zone+26)/356, .92)
    for i, q in enumerate(it):
        x = 137+cw*(i+.5); y = hy(x); st = q.get('status') or 'sunny'; kk = min(k*{'sunny': 1.3, 'cloudy': 1, 'rainy': 1.1, 'rainbow': 1.08}[st], (cw*.94)/iw[st], (zone+10)/ih[st]); w = iw[st]*kk; h = ih[st]*kk; t0 = 180+i*140; cy = top+zone*.52
        o += im(c, f'n-cot-{kinds[i]}', x-hw/2, y-hh*.93, hw, m=M('fade', t0), z=2)+im(c, f'n-wx-{st}', x-w/2, cy-h/2, w, m=M('down' if st == 'rainy' else 'land', t0+160), z=3, more='filter:drop-shadow(0 10px 10px #5f6d5626);')+put2(c, x-cw/2, 806, cw, rs[i], 'center', m=M('fade', t0+200), sub='#5c4a39')
    return o

# ---------------------------------------------------------------- 76
@layout('cup-phone', 'What was said, and what was heard: two paper cups on one string', dict(title='text', sides=('list', 2, 2, dict(who='text', text='text'))), 'cream')
def cup_phone(c, d):
    sd = d['sides']; o, b = head(c, d, lines=1); lh = c.z(1.24, 1.06); top = b+46; W_ = 780; bot = 660; q = min(c.fit(f'sides[{i+1}].who', t['who'], c.B, W_, c.z(40, 34), c.z(34, 28), 1)[0] for i, t in enumerate(sd)); res = [c.fit(f'sides[{i+1}].text', t['text'], c.T, W_, c.z(118, 140), c.z(62, 74), 2, bot-top-q*1.6, lh, -.02, True) for i, t in enumerate(sd)]; s = min(r[0] for r in res); ls = [c.fit(f'sides[{i+1}].text', t['text'], c.T, W_, s, s, 2, None, lh, -.02, True)[1] for i, t in enumerate(sd)]
    y = 838; hx, hy = 960, 900; p = f'M470 {y}C600 {y+6} 700 {hy+58} {hx} {hy+34}C{hx+118} {hy-34} {hx+92} {hy-122} {hx+40} {hy-118}C{hx+14} {hy-114} {hx+2} {hy-92} {hx} {hy-76}C{hx-2} {hy-92} {hx-14} {hy-114} {hx-40} {hy-118}C{hx-92} {hy-122} {hx-118} {hy-34} {hx} {hy+34}C1220 {hy+58} 1320 {y+6} 1450 {y}'
    g = f'<path d="{p}" fill="none" stroke="#8d5f47" stroke-width="9" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#c79c86" stroke-width="6.4" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#f6e6d8" stroke-width="5" stroke-dasharray="2.4 8" opacity=".75"/>'; o += lift(1, M('wipe', 380), c.svg(g, 1)); cw = 390
    for i, t in enumerate(sd):
        x = 137 if i == 0 else 1783-W_; al = 'left' if i == 0 else 'right'; H = q*1.6+s*lh*max(map(len, ls)); yy = top+(bot-top-H)*.5; o += tx('p', x, yy, W_, q, t['who'], c.B, CLAY if i == 0 else '#5d7051', 1.5, al, M('fade', 160+i*500))+tx('h3', x, yy+q*1.6, W_, s, ls[i], c.T, INK, lh, al, M('rise', 220+i*500), ls=-.02)
    return o+im(c, 'n-tincup-rose', 98, y-172, cw, m=M('land', 200), z=3, more='filter:drop-shadow(0 16px 14px #6b4d3833);')+f'<div class="wp-flip" style="z-index:3;left:{1920-98-cw}px;top:{y-172}px;width:{cw}px;height:346px"><img class="wp-i" src="{c.art("n-tincup-sage")}" alt="" draggable="false"{M("land", 700)} style="left:0;top:0;width:{cw}px;filter:drop-shadow(0 16px 14px #6b4d3833)"></div>'

# ---------------------------------------------------------------- 77
@layout('train', 'A plan in two to five stages: every stage is one carriage, the engine pulls them uphill', dict(title='text', sub='text?', items=('list', 2, 5, dict(when='text', name='text', note='text?'))), 'beige')
def train(c, d):
    it = d['items']; n = len(it); o, b = head(c, d, 1240); k = min(1.04, 1700/(n*414+520)); cw = 414*k; L = n*cw+520*k; x0 = (1920-L)/2; ry = 838; kinds = ['rose', 'sage', 'honey', 'clay', 'moss']; top = ry-300*k
    back = '<path d="M0 640C240 520 520 600 820 520S1400 330 1920 420V1080H0Z" fill="#dfe5cd"/><path d="M0 760C360 640 760 700 1160 560S1700 470 1920 500V1080H0Z" fill="#d3dcbd"/>'
    g = f'<svg class="wp-i" style="left:-200px;top:0;width:2320px;max-width:none;height:1480px;max-height:none;z-index:0" viewBox="-200 0 2320 1480" aria-hidden="true"><path d="M-200 {ry+16}H2120V1480H-200Z" fill="#c4cea9"/><path d="M-200 {ry+16}H2120" stroke="#9dab86" stroke-width="3"/>'+''.join(f'<rect x="{x}" y="{ry+2}" width="34" height="15" rx="3" fill="#a5805a" stroke="#6b4d38" stroke-width="2"/>' for x in range(-180, 2100, 62))+f'<path d="M-200 {ry}H2120" stroke="#5a3d2d" stroke-width="8"/><path d="M-200 {ry-1}H2120" stroke="#c9b08c" stroke-width="4"/></svg>'
    ns, nl = same(c, [(f'items[{i+1}].name', q['name']) for i, q in enumerate(it)], c.T, 306*k, min(62*k+8, c.z(60, 70)), c.z(36, 42), 2, 140*k, c.z(1.2, 1.02)); ws, _ = same(c, [(f'items[{i+1}].when', q['when']) for i, q in enumerate(it)], c.T, cw-20, c.z(48, 56), c.z(36, 42)); nt_ = [(f'items[{i+1}].note', q['note']) for i, q in enumerate(it) if q.get('note')]; qs = same(c, nt_, c.B, cw-34, c.z(36, 31), c.z(32, 27), 2, None, 1.42)[0] if nt_ else 0; lh = c.z(1.2, 1.02); cars = ''; tt = ''
    for i, q in enumerate(it):
        x = x0+i*cw; mx = x+198*k; t0 = 200+i*120; cars += im(c, f'n-car-{kinds[i]}', x, top, 420*k, z=2)+tx('h3', x+42*k, top+125*k-ns*lh*len(nl[i])/2, 312*k, ns, nl[i], c.T, INK, lh, 'center', more='z-index:4')+tx('p', x, top+18*k-ws*1.4, 396*k, ws, q['when'], c.T, CLAY, 1.4, 'center', more='z-index:4')
        if q.get('note'): tt += tx('p', mx-(cw-34)/2, ry+42, cw-34, qs, wrap(q['note'], c.B, qs, cw-34), c.B, '#4f4433', 1.42, 'center', M('fade', 900+i*120), more='z-index:4')
    lx = x0+n*cw-6; cars += im(c, 'n-loco', lx, ry-336*k, 530*k, z=2)
    bk = c.svg(back, 0)+im(c, 'n-sun', 1556, 84, 170, m=M('fade', 120), z=0)+im(c, 'n-cot-honey', 1126, 322, 118, z=0)+im(c, 'n-cot-rose', 1232, 292, 132, z=0)
    return bk+f'<div class="wp-full" style="z-index:1;transform:rotate(-3.6deg);transform-origin:50% 78%">'+g+f'<div class="wp-full" style="z-index:2;filter:drop-shadow(0 12px 10px #5a3d2d2e)"{M("drive", 60)}>{cars}</div>{tt}'+im(c, 'n-puff', lx+392*k-300, ry-336*k-96, 290, m=M('fade', 900), z=1, more='transform:scaleX(-1);')+'</div>'+('' if nt_ else ''.join(im(c, f'n-sp{j}', x, 1100-h_, w_, m=M('fade', 700+x//4), z=3) for j, x, w_, h_ in ((2, 70, 150, 260), (4, 190, 130, 210), (1, 1560, 140, 230), (3, 1690, 150, 280))))+o

# ---------------------------------------------------------------- 78
@layout('cake-stands', 'A ranking of three to five favourites on cake stands; the winner stands tallest in the middle', dict(title='text', sub='text?', items=('list', 3, 5, dict(name='text', note='text?', art='art?', image='file?'))), 'pink')
def cake_stands(c, d):
    """Write the winner first. An item without a picture gets a cupcake."""
    it = d['items']; n = len(it); od = {3: (1, 0, 2), 4: (3, 1, 0, 2), 5: (3, 1, 0, 2, 4)}[n]; cw = 1646/n; mid = 137+cw*(od.index(0)+.5); pw = min(cw*.90, 430); o, b = head(c, d, mid-cw/2-137-10, y=96, lines=2); rs = twos(c, [(f'items[{i+1}].name', q['name'], f'items[{i+1}].note', q.get('note'), cw-24, 1) for i, q in enumerate(it)], None, (c.z(56, 66), c.z(40, 46))); lab = max(r[6] for r in rs); fy = 1014-lab; ph = pw*110/480; fh = 130*pw*.62/280; ah = min(pw*.86, 370)
    y1 = 44+ah*.885-ph*.56; y9 = fy-fh-78; y2 = max(b+24+ah*.80, y1+90); ys = [y1]+[y2+(y9-y2)*i/(n-2) for i in range(n-1)]; g = '<path d="M0 %d H1920V1080H0Z" fill="#dcc6b2" opacity=".55"/><path d="M0 %d H1920" stroke="#b39a83" stroke-width="2.4" opacity=".6"/>' % (fy-fh*.42, fy-fh*.42); o = c.svg(g, 1)+o; fk = ['rose', 'sage', 'honey']
    for p, i in enumerate(od):
        q = it[i]; x = 137+cw*(p+.5); y = ys[i]; f = fk[i % 3]; t0 = 160+(n-1-i)*170; sw = 60*pw/430
        o += f'<div style="position:absolute;z-index:2;left:{x-sw/2:.0f}px;top:{y+ph*.52:.0f}px;width:{sw:.0f}px;height:{fy-fh*.86-y-ph*.52:.0f}px;overflow:hidden"{M("fade", t0)}><img class="wp-i" src="{c.art("n-std-stem-"+f)}" alt="" draggable="false" style="left:0;top:0;width:{sw:.0f}px;height:640px"></div>'+im(c, f'n-std-foot-{f}', x-pw*.31, fy-fh, pw*.62, m=M('fade', t0), z=2, more='filter:drop-shadow(0 10px 9px #6b4d3833);')+im(c, f'n-std-top-{f}', x-pw/2, y, pw, m=M('land', t0+60), z=3, more='filter:drop-shadow(0 12px 10px #6b4d3826);')
        if q.get('image'): h = ah*.92; w = min(h*1.4, pw*.8); o += f'<div style="position:absolute;z-index:4;left:{x-w/2:.0f}px;top:{y+ph*.46-h:.0f}px;width:{w:.0f}px;height:{h:.0f}px;box-sizing:border-box;background:#fdf8ec;border:2px solid #b9a27f;border-radius:6px;box-shadow:0 8px 12px #6b4d3833"{M("rise", t0+160)}>'+c.pic(f'items[{i+1}]', q, (10, 10, w-24, h-24), q['name'])+'</div>'
        elif q.get('art'): w = ah*1.5; o += f'<div style="position:absolute;z-index:4;left:{x-w/2:.0f}px;top:{y+ph*.56-ah*.885:.0f}px;width:{w:.0f}px;height:{ah:.0f}px"{M("rise", t0+160)}>'+c.pic(f'items[{i+1}]', q, (0, 0, w, ah), q['name'])+'</div>'
        else: w = ah*.86; o += im(c, f'n-cupcake-{f}', x-w/2, y+ph*.5-w*.915, w, m=M('rise', t0+160), z=4)
        md = 104*pw/430+12; o += im(c, f'n-mb-{("honey", "sage", "rose", "clay", "clay")[i]}', x-md/2, fy-fh*.40-md*.80, md, m=M('land', t0+260), z=5, more='filter:drop-shadow(0 6px 6px #6b4d3840);')+tx('span', x-md/2-slant(str(i+1), 'hand', md*.52), fy-fh*.40-md*.80+md*.562-md*.312, md, md*.52, str(i+1), 'hand', '#46291c', 1.2, 'center', M('fade', t0+300), more='z-index:6')+put2(c, x-cw/2+6, fy+10, cw-12, rs[i], 'center', m=M('fade', t0+320))
    return o

# ---------------------------------------------------------------- 79
@layout('fridge', 'Three to six house rules, reminders or agreements, stuck on the fridge door', dict(title='text', sub='text?', items=('texts', 3, 6), art='art?', image='file?'), 'cream')
def fridge(c, d):
    """`art` or `image` puts one photo on the freezer door; without it there are four magnets."""
    it = d['items']; n = len(it); X, Y = 800, 46; g = '<path d="M0 1004H1920V1080H0Z" fill="#dcc6a8"/><path d="M0 1004H1920" stroke="#a78c68" stroke-width="3" opacity=".6"/>'
    s, l = c.fit('title', d['title'], c.T, 610, c.z(104, 122), c.z(64, 76), 4, 520, c.z(1.25, 1.08), -.025, True); lh = c.z(1.25, 1.08); y = 150; o = c.svg(g, 1)+tx('h2', 137, y, 620, s, l, c.T, INK, lh, m=M('rise', 80), ls=-.025); y += s*lh*len(l)+22
    if d.get('sub'): q, m = c.fit('sub', d['sub'], c.B, 590, c.z(37, 32), c.z(33, 28), 2); o += tx('p', 137, y, 600, q, m, c.B, SUB, 1.5, m=M('rise', 170))
    o += im(c, 'n-cat', 300, 700, 290, m=M('fade', 260), z=3, more='filter:drop-shadow(0 12px 10px #6b5a3c33);')+im(c, 'n-fridge', X, Y, 1060, m=M('fade', 60), z=2, more='filter:drop-shadow(0 14px 18px #6b5a3c33);'); fx = X+118; fw = 880; mg = lambda k, x, y, w, t0, z=6: im(c, f'n-q-{k}', x-w/2, y-w/2, w, m=M('land', t0), z=z, more='filter:drop-shadow(0 5px 4px #4d5a4566);')
    if d.get('art') or d.get('image'):
        w, h = 300, 212; px = fx+fw-w-30; o += f'<div style="position:absolute;z-index:3;left:{px}px;top:{Y+48}px;width:{w}px;height:{h}px;box-sizing:border-box;background:#fdf8ec;border:1.6px solid #c9b793;box-shadow:0 8px 12px #4d5a4540;transform:rotate(2deg)"{M("land", 240)}><div style="position:absolute;left:-7px;top:-7px">'+shot(c, 'image' if d.get('image') else 'art', {**d, 'name': d['title'].replace('\n', c.z('', ' '))}, w-28, h-28, 0, 1.4)+'</div></div>'+mg('heart', px+w/2, Y+52, 74, 360)+''.join(mg(k, fx+90+i*150, Y+150+(i % 2)*26-13, 100, 420+i*80) for i, k in enumerate(('house', 'star', 'bloom')))
    else: o += ''.join(mg(k, fx+110+i*220, Y+152+(i % 2)*36-18, 104, 300+i*80) for i, k in enumerate(('house', 'heart', 'star', 'bloom')))
    y0, y1 = Y+336, 1050; G = 34; cols = 1 if n == 3 else 2; rows = math.ceil(n/cols); nw = (fw-(cols-1)*G)/cols; nh = min((y1-y0-(rows-1)*G)/rows, 330); lh = c.z(1.32, 1.12); wide = lambda i: cols == 2 and i == n-1 and i % 2 == 0; fs = [min(c.fit(f'items[{i+1}]', t, c.T, (fw if wide(i) else nw)-70, c.z(64, 76) if n < 5 else c.z(54, 64), c.z(38, 44), 1 if n == 3 else 2 if n > 4 else 3, nh-66, lh, 0, True)[0] for i, t in enumerate(it))]
    for i, t in enumerate(it):
        r, k = divmod(i, cols); w = fw if wide(i) else nw; x = fx+k*(nw+G); y = y0+r*(nh+G); t0 = 340+i*120; ln = c.fit(f'items[{i+1}]', t, c.T, w-70, fs[0], fs[0], 3, None, lh, 0, True)[1]; H = fs[0]*lh*len(ln); a = (-1.1, .9, .8, -1, -.8, 1)[i]; cl = ('#fdf7e9', '#f8e6db', '#f9edc9', '#eef0dc', '#fdf7e9', '#f8e6db')[i]
        o += f'<div style="position:absolute;z-index:3;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{nh:.0f}px;transform:rotate({a}deg);background:{cl};border:1.6px solid #cbb993;box-sizing:border-box;box-shadow:0 10px 14px #4d5a4540"{M("land", t0)}>'+tx('h3', 20, (nh-H)/2+(8 if n < 5 else 15), w-43, fs[0], ln, c.T, INK, lh, 'center')+'</div>'+mg(('leaf', 'heart', 'star', 'bloom', 'house', 'leaf')[i], x+w/2, y+(10 if n < 5 else 4), 78 if n < 5 else 60, t0+140)
    return o
