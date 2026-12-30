# -*- coding: utf-8 -*-
"""Ten more flexible Warm layouts (pages 50–59). Same rules as layouts.py: content in, positions worked out here."""
from warm_core import *
from warm_a import nm, nt, two, twos, put2, shot, WALL
CREAM, MUTED, GOLD = '#fbf1da', '#e6d2b8', '#e6c9a2'
hf = lambda c, s: 'hand' if not HAN.search(s) else c.T                    # figures and Latin words in the handwriting face
def panel(x, y, w, h, fill, st, r=6, sw=1.6, more=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{st}" stroke-width="{sw}" {more}/>'
def tint(c, name, key, x=0, y=0, w=900, h=600):
    """A watercolour texture tiled in page units, so a long shape is not stretched."""
    i = f'{c.pre}-{key}'; c.defs[i] = f'<pattern id="{i}" x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}" patternUnits="userSpaceOnUse"><image href="{c.art("n-t-"+name)}" width="{w}" height="{h}" preserveAspectRatio="none"/></pattern>'; return f'url(#{i})'
def grad(c, key, body): c.defs[f'{c.pre}-{key}'] = body.replace('ID', f'{c.pre}-{key}'); return f'url(#{c.pre}-{key})'

# ---------------------------------------------------------------- 50
@layout('door-ajar', 'A chapter opener: the lit room behind the door, one line of title', dict(title='text', chapter='text?', sub='text?'), 'green')
def door_ajar(c, d):
    brown = d.get('paper') == 'brown'; fl, sk = ('#6c4536', '#94634e') if brown else ('#465440', '#6b7b62'); k = .9; X, Y = 1016, 52; fy = Y+920*k
    glow = grad(c, 'glow', '<radialGradient id="ID" gradientUnits="userSpaceOnUse" cx="1330" cy="520" r="760"><stop offset="0" stop-color="#f6e0a4" stop-opacity=".42"/><stop offset=".5" stop-color="#f6e0a4" stop-opacity=".13"/><stop offset="1" stop-color="#f6e0a4" stop-opacity="0"/></radialGradient>')
    beam = grad(c, 'beam', f'<linearGradient id="ID" gradientUnits="userSpaceOnUse" x1="1330" y1="{fy:.0f}" x2="980" y2="1100"><stop offset="0" stop-color="#f9e6ae" stop-opacity="1"/><stop offset="1" stop-color="#f3d795" stop-opacity=".72"/></linearGradient>')
    soft = f'{c.pre}-soft'; c.defs[soft] = f'<filter id="{soft}" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1140"><feGaussianBlur stdDeviation="5"/></filter>'
    g = f'<rect width="1920" height="{fy:.0f}" fill="{glow}"/><path d="M0 {fy-20:.0f}H1920V1080H0Z" fill="{fl}"/><path d="M0 {fy-20:.0f}H1920V{fy:.0f}H0Z" fill="{sk}" opacity=".75"/><path d="M0 {fy:.0f}H1920" stroke="#2d2a1c" stroke-width="2" opacity=".28"/><path d="M{X+134*k:.0f} {fy:.0f}H{X+558*k:.0f}L1210 1110H330Z" fill="{beam}" filter="url(#{soft})"/>'
    o = f'<div class="wp-full" style="z-index:1"{M("light", 120)}>'+c.svg(g, 1)+'</div>'+im(c, 'n-door', X, Y, 860*k, m=M('light', 60), z=2, more='filter:drop-shadow(0 12px 16px #1f1c1240);')+im(c, 'n-slippers', 1010, 906, 172, m=M('rise', 620), z=3)
    x, w = 137, 860; s, l = c.fit('title', d['title'], c.T, w, c.z(124, 148), c.z(84, 100), 3, ls=-.02, title=True); lh = c.z(1.28, 1.05); H = s*lh*len(l); ch = 96 if d.get('chapter') else 0; sb = c.fit('sub', d['sub'], c.B, 780, c.z(38, 33), c.z(35, 29), 3) if d.get('sub') else (0, []); H2 = len(sb[1])*sb[0]*1.6+56 if sb[1] else 0; y = max(96, 450-(ch+H+H2)/2)
    if ch: f = hf(c, d['chapter']); q, l1 = c.fit('chapter', d['chapter'], f, w, 66 if f == 'hand' else 48, 40, 1); o += tx('p', x, y, w, q, l1, f, GOLD, 1.2, m=M('fade', 320), ls=0 if f == 'hand' else .08)
    o += tx('h2', x, y+ch, w, s, l, c.T, CREAM, lh, m=M('rise', 420), ls=-.02)
    if sb[1]: o += line2(x, y+ch+H+16, 260, GOLD)+tx('p', x, y+ch+H+56, w, *sb, c.B, MUTED, 1.6, m=M('rise', 540))
    return o

# ---------------------------------------------------------------- 51
@layout('record', 'A track list: moments, contents or a programme of 2 to 12 short lines, next to a record cover', dict(title='text', sleeve='text?', art='art?', image='file?', sides=('list', 1, 2, dict(name='text?', items=('list', 2, 6, dict(name='text', value='text?'))))), 'pink')
def record(c, d):
    S, X, Y = 690, 137, 195; D = 660; cx, cy = X+S-84, Y+S/2; g = panel(X, Y, S, S, tint(c, 'sage', 'cov', X, Y, 1035, 690), '#7f8d6e', 7, 2)+f'<path d="M{X+S-9} {Y+4}V{Y+S-4}" stroke="#5d6a50" stroke-width="7" opacity=".16"/>'
    wd = ''.join(f'<path d="M{D/2:.0f} {D/2:.0f}L{D/2+315*math.cos(math.radians(a-w)):.1f} {D/2+315*math.sin(math.radians(a-w)):.1f}A315 315 0 0 1 {D/2+315*math.cos(math.radians(a+w)):.1f} {D/2+315*math.sin(math.radians(a+w)):.1f}Z" fill="#fbeed2" opacity="{p}"/>' for a, w, p in ((-40, 13, .17), (140, 13, .17), (-40, 5, .14), (140, 5, .14), (-8, 4, .09), (172, 4, .09)))
    ring = f'<svg viewBox="0 0 {D} {D}" style="position:absolute;inset:0;width:100%;height:100%" aria-hidden="true"><defs><filter id="{c.pre}-sheen" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="7"/></filter><mask id="{c.pre}-ring"><circle cx="{D/2}" cy="{D/2}" r="318" fill="#fff"/><circle cx="{D/2}" cy="{D/2}" r="130" fill="#000"/></mask></defs><g mask="url(#{c.pre}-ring)"><g filter="url(#{c.pre}-sheen)">{wd}</g></g></svg>'
    o = f'<div class="wp-disc"{M("spin", 420)} style="left:{cx-D/2+20:.0f}px;top:{cy-D/2:.0f}px;width:{D}px;height:{D}px"><img src="{c.art("n-disc")}" alt="" draggable="false">{ring}</div><div class="wp-lift" style="z-index:2"{M("rise", 60)}>'+c.svg(c.rough(g), 2)+'</div>'
    f = 42; ph = S-2*f-(92 if d.get('sleeve') else 0); q = dict(name=d.get('sleeve') or d['title'].replace('\n', c.z('', ' ')), art=d.get('art'), image=d.get('image'))
    if d.get('image'): o += c.pic('image', d, (X+f, Y+f, S-2*f, ph), q['name']).replace('position:absolute;', 'position:absolute;z-index:4;', 1)
    elif d.get('art'): o += f'<div style="position:absolute;z-index:4;left:{X+f-20}px;top:{Y+f-20}px"{M("fade", 260)}>'+shot(c, 'art', d | {'name': q['name']}, S-2*f, ph, 0)+'</div>'
    else:                                                            # no picture given: a printed pattern
        pat = ['n-q-bloom', 'n-q-leaf', 'n-q-star', 'n-q-house', 'n-q-heart']; r = 3 if not d.get('sleeve') else 3; t = ph/r; m = round((S-2*f)/t); t2 = (S-2*f)/m
        o += f'<div class="wp-photo" style="position:absolute;z-index:4;left:{X+f}px;top:{Y+f}px;width:{S-2*f}px;height:{ph}px;background:#f7eedb"></div>'+''.join(im(c, pat[(i*2+j) % 5], X+f+i*t2+t2/2-min(t, t2)*.4, Y+f+j*t+t/2-min(t, t2)*.4, min(t, t2)*.8, z=5) for i in range(m) for j in range(r))
    if d.get('sleeve'): s, l = c.fit('sleeve', d['sleeve'], c.T, S-2*f, c.z(50, 60), c.z(38, 44), 1); o += tx('p', X+f, Y+S-f-66+8, S-2*f, s, l, c.T, '#33402b', 1.24, m=M('fade', 360), more='z-index:5')
    x, w = 1140, 643; ts, tl = c.fit('title', d['title'], c.T, w, c.z(80, 96), c.z(60, 70), 3, ls=-.025, title=True); lh = c.z(1.26, 1.08); th = ts*lh*len(tl); se = d['sides']; rows = sum(len(q['items']) for q in se); hd = sum(1 for q in se if q.get('name')); av = 944-th-30; hh = 70 if (av-hd*70-(len(se)-1)*18)/rows >= 58 else 56
    rh = min(86 if rows > 5 else 112, (av-hd*hh-(len(se)-1)*18)/rows)
    if rh < 48: c.stop(f'"sides" has {rows} lines in total; with this title about {int((av-hd*56-18)/48)} fit. Shorten the title to one line or drop some.')
    its = [(f'sides[{i+1}].items[{j+1}]', it) for i, q in enumerate(se) for j, it in enumerate(q['items'])]; vs = min([c.fit(p+'.value', it['value'], hf(c, it['value']), 190, min(50, rh*.8), 34, 1)[0] for p, it in its if it.get('value')] or [0]); vw = max([width(it['value'], hf(c, it['value']), vs) for _, it in its if it.get('value')] or [0]); nw = w-62-(vw+30 if vw else 0)
    ns = min(c.fit(p+'.name', it['name'], c.T, nw, max(c.z(36, 42), min(c.z(46, 54) if rows > 5 else c.z(56, 66), rh*.72)), c.z(36, 42), 1)[0] for p, it in its); tot = th+30+hd*hh+(len(se)-1)*18+rows*rh; y = max(80, 540-tot/2); o += tx('h2', x, y, w, ts, tl, c.T, INK, lh, m=M('rise', 200), ls=-.025); y += th+30; g = ''; k = 0
    for i, q in enumerate(se):
        col = [ROSE, SAGE][i]
        if q.get('name'): f = hf(c, q['name']); s, l = c.fit(f'sides[{i+1}].name', q['name'], f, w, 50 if f == 'hand' else 40, 34, 1); o += tx('p', x, y, w, s, l, f, col, (hh-14)/s, m=M('fade', 420+k*70)); g += f'<path d="M{x} {y+hh-8:.0f}Q{x+w/2:.0f} {y+hh-12:.0f} {x+w} {y+hh-8:.0f}" stroke="{col}" stroke-width="2.4" fill="none" opacity=".55" stroke-linecap="round"/>'; y += hh
        for j, it in enumerate(q['items']):
            o += tx('span', x, y, 56, ns*1.05, str(k+1), 'hand', col, rh/(ns*1.05), m=M('fade', 480+k*70), more='font-weight:500')+tx('h4', x+62, y, nw, ns, it['name'], c.T, INK, rh/ns, m=M('fade', 480+k*70))
            if it.get('value'): o += tx('p', x+w-vw-20, y, vw+20, vs, it['value'], hf(c, it['value']), '#8c6f51', rh/vs, 'right', M('fade', 520+k*70))
            y += rh; k += 1
        y += 18
    return o+c.svg(g, 1)

# ---------------------------------------------------------------- 52
@layout('nesting-dolls', 'One big goal broken into smaller ones, from the smallest (left) to the biggest (right)', dict(title='text', sub='text?', dolls=('list', 3, 5, dict(tag='text', name='text', note='text?'))), 'cream')
def nesting_dolls(c, d):
    """dolls are written from the smallest to the biggest; "tag" is the short word on the apron, such as a time span."""
    it = d['dolls']; n = len(it); hs = {3: [360, 520, 752], 4: [300, 398, 530, 752], 5: [276, 350, 440, 556, 740]}[n]; ws = [h*420/740 for h in hs]; ex = (1646-sum(ws))/n; base = 862; col = {3: [3, 2, 1], 4: [3, 4, 2, 1], 5: [3, 4, 5, 2, 1]}[n]
    o, b = head(c, d, {3: 1080, 4: 1060, 5: 1060}[n], lines=2); g = ''; x = 137; pl = []; rows = []
    for i, q in enumerate(it):
        slot = ws[i]+ex; cx = x+slot/2; cx = min(cx, 1783-ws[i]/2+6) if i == n-1 else cx; pl.append(cx); rows.append((f'dolls[{i+1}].name', q['name'], f'dolls[{i+1}].note', q.get('note'), slot-16, 2)); x += slot
    rs = twos(c, rows, 176, (c.z(50, 60), c.z(36, 42)))
    bl = [max([ws[i]]+[width(t, c.T, rs[i][0]) for t in rs[i][1]]+[width(t, c.B, rs[i][3]) for t in rs[i][4]]) for i in range(n)]; gp = (1646-sum(bl))/(n-1); x = 137      # equal gaps, flush with both margins
    for i in range(n): pl[i] = x+bl[i]/2; x += bl[i]+gp
    for i, q in enumerate(it):
        h, w, cx = hs[i], ws[i], pl[i]; g += f'<ellipse cx="{cx:.0f}" cy="{base-h*.018:.0f}" rx="{w*.37:.0f}" ry="{5+h*.014:.0f}" fill="#8d6a45" opacity=".2"/>'; m = M('grow', 200+i*150)
        o += im(c, f'n-doll{col[i]}', cx-w/2, base-h, w, m=m); r = 113/740*h; f = hf(c, q['tag']); one = next((z for z in range(int(r*.78), max(31, int(r*(.4 if c.zh else .66))), -1) if width(q['tag'], f, z) <= r*1.76), 0); s, l = (one, [q['tag']]) if one else c.fit(f'dolls[{i+1}].tag', q['tag'], f, r*1.72, int(r*.78), 32, 2, r*1.5, 1.12); o += tx('p', cx-r, base-h+h*488/740-len(l)*s*1.12/2, 2*r, s, l, f, ['#8a5a41', '#5d7051', '#86692a', '#8a5a41', '#5d7051'][i], 1.12, 'center', M('fade', 420+i*150))
        o += put2(c, cx-rows[i][4]/2, base+14, rows[i][4], rs[i], 'center', m=M('fade', 480+i*150))
    return c.svg(g, 1)+o

# ---------------------------------------------------------------- 53
def _flow(ps, tops, H, lead):
    """Run paragraphs through columns that start at tops and all end by H."""
    out, i, j = [], 0, 0
    for q, t in enumerate(tops):
        yy = t; first = True
        while i < len(ps):
            yy += 0 if first or j else lead*.42; take = min(len(ps[i])-j, int((H-yy+.1)//lead))
            if take <= 0: break
            out.append((q, yy, ps[i][j:j+take])); yy += take*lead; j += take; first = False
            if j < len(ps[i]): break
            i += 1; j = 0
    return out if i == len(ps) else None
def _briefs(c, d, x, y0, cw, bot, br, rule):
    o = g = ''; yy = y0
    if d.get('aside'): s1, l1 = c.fit('aside', d['aside'], c.T, cw-60, c.z(44, 54), c.z(36, 44), 1); g += panel(x, y0+2, cw, 72, c.tex('sage'), '#74836a', 4); o += tx('h3', x, y0+2, cw, s1, l1, c.T, '#33402b', 72/s1, 'center', M('fade', 420)); yy += 92
    rs = twos(c, [(f'briefs[{i+1}].name', q['name'], f'briefs[{i+1}].note', q.get('note'), cw, 4) for i, q in enumerate(br)], None, (c.z(46, 56), c.z(36, 44))); tot = sum(r[6] for r in rs); gap = min(64 if len(br) > 1 else 40, (bot-yy-tot)/len(br)) if len(br) else 0
    if gap < 14: c.stop('"briefs" are too long together; shorten the notes or drop one')
    for i, r in enumerate(rs):
        yy += gap/2 if i else 6; o += put2(c, x, yy, cw, r, sub='#6b5442', m=M('fade', 520+i*120)); yy += r[6]+gap/2
        if i < len(rs)-1: g += rule(yy, 1.6, x, x+cw, .5)
    if bot-yy > 250: fw = min(cw*.86, (bot-yy-20)/.6); o += im(c, 'n-drawerful', x+cw/2-fw/2, bot-fw*.6-4, fw, m=M('rise', 620)); g += rule(bot-3, 2.2, x, x+cw, .7)     # a bunch of flowers fills a short column
    return c.svg(g, 0)+o
def _front(c, d, y, rule, X, W3, G, cw, bot, br):
    """The clean front page: a headline right across, one big picture two columns wide, everything below it starts on one line. None when the story is too long for it."""
    t1 = d['title'].replace('\n', c.z('', ' ')); s = next((z for z in range(c.z(108, 124), c.z(75, 87), -1) if width(t1, c.T, z, -.02) <= W3), 0); s, l = (s, [t1]) if s else c.fit('title', d['title'], c.T, W3, c.z(80, 92), c.z(60, 72), 2, ls=-.02, title=True)
    lh = c.z(1.2, 1.04); o = tx('h2', X, y-4, W3, s, l, c.T, INK, lh, m=M('rise', 240), ls=-.02); top = y-4+s*lh*len(l)+24; w2 = 2*cw+G; cap = d.get('caption'); cs, cl = c.fit('caption', cap, c.B, w2, c.z(33, 28), c.z(31, 26), 1) if cap else (0, []); ch = cs*1.4+10 if cl else 0; ph = 0
    if br:                                                           # picture on top, the story in two even columns under it, the short items beside
        set_ = {s: ([wrap(p, c.B, s, w2) for p in d['body']], [wrap(p, c.B, s, cw) for p in d['body']]) for s in range(c.z(38, 32), c.z(34, 28)-1, -1)}     # line breaks depend on the size only
        for ph_ in range(330, 219, -10):
            for s in set_:
                t = top+ph_+ch+22; ps = set_[s][0]     # a few lines read better as one wide column than cut in two
                if all(ps) and sum(map(len, ps)) <= 3 and _flow(ps, (t,), bot, s*1.6): out = _flow(ps, (t,), bot, s*1.6); ph = ph_; break
                ps = set_[s][1]
                out = all(ps) and _flow(ps, (t, t), bot, s*1.6) and next((r for H in range(int(t+s*1.6), bot+1, 6) for r in [_flow(ps, (t, t), H, s*1.6)] if r), None)
                if out: ph = ph_; break
            if ph: break
        if not ph: return None
    else:
        ph = bot-top-ch
        for s in range(c.z(46, 38), c.z(36, 30)-1, -1):
            ps = [wrap(p, c.B, s, cw) for p in d['body']]; out = all(ps) and _flow(ps, (top-s*.3,), top+ph+s*.3, s*1.6)
            if out: out = [(2, a, b) for _, a, b in out]; break
        if not out or ph < 300: return None
    nm = cap or t1
    o += c.pic('image', d, (X, top, w2, ph), nm) if d.get('image') else f'<div style="position:absolute;left:{X-20}px;top:{top-20:.0f}px"{M("fade", 360)}>'+shot(c, 'art', d | {'name': nm}, w2, ph, 1)+'</div>'
    if cl: o += tx('p', X, top+ph+10, w2, cs, cl, c.B, '#8c6f51', 1.4, m=M('fade', 520))
    for k, (q, yy, t) in enumerate(out): o += tx('p', X+q*(cw+G), yy, cw+6, s, t, c.B, '#46352a', 1.6, m=M('fade', 480+k*110))
    g = f'<path d="M{X+w2+G/2:.0f} {top+2:.0f}V{bot}" stroke="#6b4f3c" stroke-width="1.3" opacity=".4"/>'
    if br and len({q for q, _, _ in out}) > 1: g += f'<path d="M{X+cw+G/2:.0f} {top+ph+ch+26:.0f}V{bot}" stroke="#6b4f3c" stroke-width="1.3" opacity=".4"/>'
    return o, g, top
@layout('newspaper', 'A longer story told as a front page: headline, text in columns, one picture, a few short items', dict(masthead='text', dateline=('texts?', 1, 3), title='text', body=('texts', 1, 4), art='art?', image='file?', caption='text?', aside='text?', briefs=('list?', 1, 3, dict(name='text', note='text?'))), 'cream')
def newspaper(c, d):
    """Text runs through the columns by itself. Without briefs the story takes all three columns."""
    ink, X, W3, G = '#46352a', 137, 1646, 44; cw = (W3-2*G)/3; br = d.get('briefs') or []; nc = 2 if br else 3; tw = cw*nc+G*(nc-1); g = f'<rect width="1920" height="1080" fill="#f8f2e3"/>'
    rule = lambda y, w=2.4, a=X, b=X+W3, op=.85: f'<path d="M{a:.0f} {y:.0f}Q{(a+b)/2:.0f} {y-1.5:.0f} {b:.0f} {y:.0f}" stroke="#6b4f3c" stroke-width="{w}" fill="none" opacity="{op}"/>'
    s, l = c.fit('masthead', d['masthead'], c.T, 1100, c.z(112, 138), c.z(72, 90), 1, ls=c.z(.16, .02)); o = tx('p', 410, 122-s*.62, 1100, s, l, c.T, '#8a4f38', 1.24, 'center', M('fade', 80), ls=c.z(.16, .02), more='font-weight:500'); mw = width(d['masthead'], c.T, s, c.z(.16, .02)); y = 206
    for q in (-1, 1): o += im(c, 'n-q-house' if q < 0 else 'n-q-leaf', 960+q*(mw/2+96)-52, 70, 104, m=M('fade', 200))
    g += rule(y, 6)+rule(y+9, 1.6); dl = d.get('dateline')
    if dl:
        z = min(c.fit(f'dateline[{i+1}]', t, c.B, 520, c.z(33, 28), c.z(30, 26), 1)[0] for i, t in enumerate(dl)); al = ['left', 'center', 'right'] if len(dl) == 3 else ['left', 'right'] if len(dl) == 2 else ['center']
        for t, a in zip(dl, al): o += tx('p', X, y+16, W3, z, t, c.B, '#7b5f4a', 52/z, a, M('fade', 260))
        y += 78; g += rule(y, 2.2)
    y += 26; fr = _front(c, d, y, rule, X, W3, G, cw, 1022, br) if d.get('image') or d.get('art') else None
    if fr:
        try: return c.svg(g+fr[1], 0)+o+fr[0]+(_briefs(c, d, X+2*(cw+G), fr[2], cw, 1022, br, rule) if br else '')
        except Stop: pass                                            # too many short items for the clean page: use the denser one below
    s, l = c.fit('title', d['title'], c.T, tw, c.z(88, 106), c.z(60, 72), 2, ls=-.02, title=True); lh = c.z(1.24, 1.05); o += tx('h2', X, y, tw, s, l, c.T, INK, lh, m=M('rise', 240), ls=-.02); y += s*lh*len(l)+20; bot = 1022; pic = d.get('image') or d.get('art'); cap = d.get('caption')
    if cap and not pic: c.stop('"caption" needs a picture; add "art" or "image", or remove it')
    cs, cl = c.fit('caption', cap, c.B, cw, c.z(31, 27), c.z(30, 26), 2) if cap else (0, []); best = None; brk = {s: [wrap(p, c.B, s, cw) for p in d['body']] for s in range(c.z(46, 40), c.z(34, 28)-1, -1)}
    for ph in (range(480, 209, -30) if pic else (0,)):               # picture and type grow or shrink together until the page is full
        top0 = y+(ph+(len(cl)*cs*1.4+10 if cl else 0)+20 if pic else 0)
        for s in range(c.z(46, 40), c.z(34, 28)-1, -1):
            lead = s*1.6; ps = brk[s]
            if not all(ps): continue
            for H in range(int(y+lead*2), bot+1, 8):                # lowest common bottom that holds everything = even columns
                out, i, j, ok = [], 0, 0, False
                for q in range(nc):
                    yy = (top0 if q == 0 else y)+2; first = True
                    while i < len(ps):
                        yy += 0 if first or j else lead*.42; take = min(len(ps[i])-j, int((H-yy+.1)//lead))
                        if take <= 0: break
                        out.append((q, yy, ps[i][j:j+take])); yy += take*lead; j += take; first = False
                        if j == len(ps[i]): i += 1; j = 0
                        else: break
                    if i == len(ps): ok = True; break
                if ok:
                    end = max([z[1]+len(z[2])*lead for z in out]+[top0-20 if pic else 0]); mark = 1.6*(end-y)/(bot-y)+.35*ph/480-.02*abs(s-c.z(38, 33))-.12*sum(1 for z in out if len(z[2]) == 1)
                    if best is None or mark > best[0]: best = (mark, ph, s, out, end)
                    break
    if not best:
        s = c.z(34, 28); room = int(sum((bot-(y+(230 if pic and q == 0 else 0)))//(s*1.6) for q in range(nc))*cw/(s*(1 if c.zh else .53))*.92); c.stop(f'"body" is too long; about {room} characters fit with this headline and picture. Shorten it or split the page.')
    _, ph, s, out, end = best; lead = s*1.6; end = min(bot, end+4)
    if pic: 
        if d.get('image'): o += c.pic('image', d, (X, y+4, cw, ph), cap or d['title'].replace('\n', c.z('', ' ')))
        else: o += f'<div style="position:absolute;left:{X-20}px;top:{y+4-20:.0f}px"{M("fade", 420)}>'+shot(c, 'art', d | {'name': cap or d['title'].replace('\n', c.z('', ' '))}, cw, ph, 2)+'</div>'
        g += f'<rect x="{X}" y="{y+4:.0f}" width="{cw:.0f}" height="{ph}" fill="none" stroke="#6b4f3c" stroke-width="1.6" opacity=".6"/>'
        if cl: o += tx('p', X, y+4+ph+8, cw, cs, cl, c.B, '#8c6f51', 1.4, m=M('fade', 520))
    for k, (q, yy, t) in enumerate(out): o += tx('p', X+q*(cw+G), yy, cw+6, s, t, c.B, ink, 1.6, m=M('fade', 420+k*90))
    for q in range(1, nc): g += f'<path d="M{X+q*(cw+G)-G/2:.0f} {y+6:.0f}V{end if not br else bot-6:.0f}" stroke="#6b4f3c" stroke-width="1.3" opacity=".4"/>'
    if not br and bot-end > 150:                                    # a short story: close the page with a printer's ornament
        ym = (end+30+bot)/2; g += rule(ym, 1.8, X, 690, .6)+rule(ym, 1.8, 1230, X+W3, .6); o += ''.join(im(c, f'n-q-{t}', 960+(q-2)*100-40, ym-40, 80, m=M('fade', 600+q*60)) for q, t in enumerate(('leaf', 'heart', 'house', 'heart', 'leaf')))
    if br:
        y0 = 310 if dl else 232; o += _briefs(c, d, X+2*(cw+G), y0, cw, bot, br, rule); g += f'<path d="M{X+2*(cw+G)-G/2:.0f} {y0+4}V{bot-6}" stroke="#6b4f3c" stroke-width="1.3" opacity=".4"/>'
    return c.svg(g, 0)+o

# ---------------------------------------------------------------- 54
@layout('staircase', 'Steps that lead upwards: onboarding, learning, a process of 3 to 6 steps', dict(title='text', sub='text?', steps=('list', 3, 6, dict(when='text?', name='text', note='text?'))), 'sage')
def staircase(c, d):
    it = d['steps']; n = len(it); o, b = head(c, d, 1060, lines=2); cw = 1646/n; y1, yn = {3: (764, 452), 4: (774, 436), 5: (782, 420), 6: (772, 402)}[n]; r = (y1-yn)/(n-1); ys = [y1-i*r for i in range(n)]; xs = [137+i*cw for i in range(n)]; X = [-20]+xs[1:]+[1950]; pts = f'M-20 1110V{ys[0]:.0f}'
    for i in range(n): pts += f'H{X[i+1]:.0f}'+(f'V{ys[i+1]:.0f}' if i < n-1 else 'V1110Z')
    g = f'<path d="{pts}" fill="{tint(c, "rose", "st", -20, 380, 1990, 740)}" stroke="#97705a" stroke-width="2"/>'; tr = ''
    for i in range(n):
        x0 = X[i]-(0 if i == 0 else 20); tr += f'<path d="M{x0+8:.0f} {ys[i]+26:.0f}H{X[i+1]:.0f}V{ys[i]+44:.0f}H{x0+20:.0f}Z" fill="#6b4634" opacity=".18"/>'+panel(x0, ys[i]-2, X[i+1]-x0+(0 if i == n-1 else 1), 28, tint(c, 'wood', 'tr', -30, 0, 1990, 600), '#97794f', 6, 1.8)+f'<path d="M{x0+12:.0f} {ys[i]+4:.0f}H{X[i+1]-14:.0f}" stroke="#fff6e0" stroke-width="3" stroke-linecap="round" opacity=".55"/>'
        if i: tr += f'<path d="M{X[i]+5:.0f} {ys[i]+44:.0f}V{ys[i-1]-4:.0f}" stroke="#6b4634" stroke-width="9" opacity=".1"/>'
    tw = cw-34; ws = [c.fit(f'steps[{i+1}].when', q['when'], hf(c, q['when']), tw, c.z(38, 48), c.z(34, 40), 1)[0] for i, q in enumerate(it) if q.get('when')]; wh = 64 if ws else 0; rs = twos(c, [(f'steps[{i+1}].name', q['name'], f'steps[{i+1}].note', q.get('note'), tw, 3) for i, q in enumerate(it)], 1062-(y1+48+wh), (c.z(52, 62), c.z(38, 46))); t = ''
    for i, q in enumerate(it):
        x, y = xs[i]+(0 if i == 0 else 14), ys[i]+48
        if q.get('when'): tr += panel(x, y, width(q['when'], hf(c, q['when']), min(ws))+32, 52, '#fcf3e2', '#97705a', 6, 1.5); t += tx('p', x, y, tw, min(ws), q['when'], hf(c, q['when']), '#8a4a34', 52/min(ws), 'center', m=M('fade', 420+i*140)).replace(f'width:{tw:.0f}px', f'width:{width(q["when"], hf(c, q["when"]), min(ws))+32:.0f}px')
        t += put2(c, x, y+wh, tw, rs[i], ink='#432a1e', sub='#543828', m=M('fade', 460+i*140))
    o += f'<div class="wp-lift"{M("rise", 100)}>'+c.svg(c.rough(g+tr), 1)+'</div>'+t; mid = xs[-1]+cw/2+(20 if n < 5 else 0)
    o += im(c, 'n-shoes', xs[0]+min(30, cw*.1), ys[0]-116, 200, m=M('land', 380), z=3)+im(c, 'n-cat', mid-118, ys[-1]-284, 236, m=M('land', 420+n*140), z=3); j = n//2
    low = max(ys[i]+48+wh+rs[i][6] for i in range(n) if xs[i]+cw > 1160); nw = min(620, (1080-low-34)*620/372)
    if nw > 300: o += im(c, 'n-nook', 1783-nw, 1082-nw*.6, nw, m=M('fade', 560), z=2)      # a book nook fills the space under the top steps
    return o+im(c, 'n-pot', xs[j]+cw/2-(92 if n > 3 else 105), ys[j]-(192 if n > 3 else 219), 184 if n > 3 else 210, m=M('land', 380+j*140), z=3)

# ---------------------------------------------------------------- 55
@layout('balance', 'A decision: reasons on both sides of a scale, the conclusion written on its base', dict(title='text', sub='text?', sides=('list', 2, 2, dict(name='text', items=('texts', 1, 4))), heavier=('one', ['left', 'right', 'even']), verdict='text?'), 'brown')
def balance(c, d):
    """heavier: which side goes down; "even" if left out."""
    se = d['sides']; o, b = head(c, d, ink=CREAM, sub=MUTED); a = {'left': -3.4, 'right': 3.4}.get(d.get('heavier'), 0); L = 476; py = 750; tn = [('linen', '#b39a73', '#4d382c'), ('honey', '#8d6b35', '#46340f'), ('sage', '#74836a', '#333d2a'), ('rose', '#97705a', '#4a2f22')]; out = ''; most = max(len(q['items']) for q in se); sb = py-100+20; ph = min(112, (sb-31*abs(a)/3.4-b-26)/most)
    if ph < 66: c.stop('there is no room for this many reasons under a two-line title; shorten the title, drop "sub" or cut a reason')
    k = lambda t: 1 if t else 0; pw = 540; size = min(c.fit(f'sides[{i+1}].items[{j+1}]', t, c.B, pw-76, c.z(46, 39), c.z(35, 29), 1)[0] for i, q in enumerate(se) for j, t in enumerate(q['items'])); g = ''; bs = []
    for i, q in enumerate(se):
        s_ = -1 if i == 0 else 1; ex = 960+s_*L*math.cos(math.radians(a)); ey = py+s_*L*math.sin(math.radians(a)); g += f'<path d="M{ex:.0f} {ey:.0f}V{ey-64:.0f}" stroke="#7d5d2c" stroke-width="22" stroke-linecap="round"/><path d="M{ex:.0f} {ey:.0f}V{ey-64:.0f}" stroke="#d3ad62" stroke-width="16" stroke-linecap="round"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="21" fill="#dcb971" stroke="#7d5d2c" stroke-width="2.4"/>'; pt = ey-138; m = M('rise', 240)
        o += im(c, 'n-plate', ex-330, pt, 660, m=m, z=3, more='filter:drop-shadow(0 10px 10px #2f1a1140);'); yy = pt+44
        ws = [min(pw, max(360, width(t, c.B, size)+96)) for t in q['items']]; p = ''; T = ''
        for j in range(len(ws)-1, -1, -1):                           # stacked from the plate upwards, first reason on top
            w = ws[j]; f, st, ink = tn[(j+i*2) % 4]; off = [0, 14, -12, 8][j % 4]*(1 if i else -1) if j < len(ws)-1 else 0; x = ex-w/2+off; y = yy-ph; m2 = M('land', 420+(len(ws)-1-j)*150+i*90)
            p += f'<g{m2} style="transform-box:fill-box;transform-origin:center">'+panel(x, y+2, w, ph-4, c.tex(f), st, 9, 1.8)+f'<path d="M{x+20:.0f} {y+4:.0f}V{y+ph-4:.0f}M{x+w-20:.0f} {y+4:.0f}V{y+ph-4:.0f}" stroke="{st}" stroke-width="2.6" opacity=".62"/><path d="M{x+16:.0f} {y+7:.0f}H{x+w-16:.0f}" stroke="#fffaf0" stroke-width="2.6" stroke-linecap="round" opacity=".55"/></g>'
            T += tx('p', x+30, y, w-60, size, q['items'][j], c.B, ink, ph/size, 'center', M('fade', 560+(len(ws)-1-j)*150+i*90), more='z-index:5'); yy -= ph
        o += '<div style="position:absolute;inset:0;z-index:4">'+c.svg(c.rough(p), 4)+'</div>'+T; s, l = c.fit(f'sides[{i+1}].name', q['name'], c.T, 380, c.z(66, 80), c.z(42, 50), 1); o += tx('h3', (240 if i == 0 else 1300), 862, 380, s, l, c.T, GOLD, 1.24, 'center', M('fade', 360))
    be = f'<g transform="rotate({a} 960 {py})"><path d="M{960-L} {py-13}Q960 {py-46} {960+L} {py-13}V{py+13}Q960 {py+34} {960-L} {py+13}Z" fill="{c.tex("honey")}" stroke="#7d5d2c" stroke-width="2.4"/><path d="M{960-L+20} {py-7}Q960 {py-34} {960+L-20} {py-7}" stroke="#fdf4d6" stroke-width="4" fill="none" opacity=".6" stroke-linecap="round"/></g>'
    o += f'<div class="wp-full" style="z-index:2"{M("rise", 180)}>'+c.svg(be+g, 2)+'</div>'+im(c, 'n-scale', 630, 692, 660, m=M('rise', 100), z=2, more='filter:drop-shadow(0 12px 14px #2f1a1155);')
    if not d.get('verdict'): o += im(c, 'n-q-heart', 895, 716+163-64, 130, m=M('land', 900), z=5)
    else: s, l = c.fit('verdict', d['verdict'], c.T, 336, c.z(56, 66), c.z(38, 46), 2, 142, c.z(1.26, 1.08), title=True); o += tx('p', 780, 716+163-len(l)*s*c.z(1.26, 1.08)/2, 360, s, l, c.T, '#7d4a34', c.z(1.26, 1.08), 'center', M('fade', 1100), more='z-index:5')
    return o

# ---------------------------------------------------------------- 56
@layout('two-birds', 'A conversation or questions and answers between two people, 2 to 6 lines', dict(title='text', sub='text?', lines=('list', 2, 6, dict(who='text', text='text'))), 'beige')
def two_birds(c, d):
    it = d['lines']; n = len(it); o, b = head(c, d); who = list(dict.fromkeys(q['who'] for q in it))
    if len(who) != 2: c.stop(f'"lines" has {len(who)} different names ({", ".join(who)}); this page is a talk between exactly 2')
    for i in range(1, n):
        if it[i]['who'] == it[i-1]['who']: c.stop(f'lines[{i}] and lines[{i+1}] are both by "{it[i]["who"]}"; join them into one line so the two take turns')
    y0, y1 = b+34, 1002; row = min(206 if n > 2 else 250, (y1-y0)/n); y0 += max(0, (y1-y0-row*n)*.36); bh = min(146, row*.92); bw = bh*236/200; mx = 1783-137-bw-34; lh = c.z(1.36, 1.12); tg = [(c.fit(f'lines[{i+1}].who', w_, c.T, 240, c.z(36, 44), c.z(32, 38), 1)[0], w_) for i, w_ in enumerate(who)]; mw = min(mx*.9, mx-max(width(w_, c.T, s_)+44 for s_, w_ in tg)-40)
    size = None
    for s in range(c.z(56, 66) if n > 2 else c.z(62, 74), c.z(38, 44)-1, -1):
        ls = [wrap(q['text'], c.T, s, mw) for q in it]
        if all(l and len(l)*s*lh <= row-30 and len(l) <= 2 for l in ls): size = s; break
    if not size: i = max(range(n), key=lambda i: width(it[i]['text'], c.T, 1)); s = c.z(38, 44); c.fit(f'lines[{i+1}].text', it[i]['text'], c.T, mw, s, s, max(1, min(2, int((row-30)/(s*lh))))); c.stop('the lines are too long together; shorten them')
    g = ''
    for x in (62, 1858): g += panel(x-15, -20, 30, 1130, tint(c, 'wood', 'pole', -30, 0, 1990, 600), '#97794f', 3, 2)+f'<path d="M{x-7} -20V1100" stroke="#fff6e0" stroke-width="4" opacity=".4"/>'
    seen = set()
    for i, q in enumerate(it):
        w = y0+row*(i+1)-8; sag = 15; wy = lambda x: w+sag*(1-((x-960)/898)**2)-sag; a = who.index(q['who']); g += f'<path d="M62 {w-sag:.0f}Q960 {w+sag:.0f} 1858 {w-sag:.0f}" stroke="#7d6a55" stroke-width="3.6" fill="none"/>'; o += ''.join(im(c, 'n-insul', x-20, w-sag-22, 40, z=2) for x in (62, 1858)); bx = 137 if a == 0 else 1783-bw; by = wy(bx+bw/2)-bh*.945
        o += im(c, f'n-bird-{["rose", "sage"][a]}', bx, by, bw, m='', z=3, more='transform:scaleX(-1);' if a else '').replace('class="wp-i"', f'class="wp-i"{M("land", 260+i*260)}' if not a else 'class="wp-i"')
        H = len(ls[i])*size*lh; o += tx('p', 137+bw+34 if a == 0 else 1783-bw-34-mx, w-20-H, mx, size, ls[i], c.T, INK, lh, 'left' if a == 0 else 'right', M('fade', 380+i*260))
        if q['who'] not in seen:                                     # a name tag hangs from the wire under each bird the first time it sits down
            seen.add(q['who']); s, l = tg[a][0], [q['who']]; tw = width(q['who'], c.T, s)+44; tx0 = (bx if a == 0 else bx+bw-tw); ty = w+18; th = 58; g += f'<path d="M{tx0+tw*.3:.0f} {wy(tx0+tw*.3):.0f}V{ty+2:.0f}M{tx0+tw*.7:.0f} {wy(tx0+tw*.7):.0f}V{ty+2:.0f}" stroke="#97794f" stroke-width="2.4"/>'+panel(tx0, ty, tw, th, '#fcf6e8', ['#a07a64', '#74836a'][a], 6, 1.8); o += tx('p', tx0, ty, tw, s, l, c.T, ['#8a5a41', '#55694a'][a], th/s, 'center', M('fade', 420+i*260))
    return c.svg(g, 1)+o

# ---------------------------------------------------------------- 57
GRID = {5: (3, 2), 6: (3, 2), 7: (4, 2), 8: (4, 2), 9: (3, 3), 10: (5, 2), 11: (4, 3), 12: (4, 3)}
@layout('drawers', 'An overview of 5 to 12 things: features, tools, topics, each in its own labelled drawer', dict(title='text', sub='text?', drawers=('list', 5, 12, dict(name='text', note='text?'))), 'pink')
def drawers(c, d):
    it = d['drawers']; n = len(it); o, b = head(c, d, 1180); m, r = GRID[n]; wide = m*r-n; top = max(b+52, 318); X, W0, g = 137, 1646, 18; cw = (W0-(m-1)*g)/m; y0 = top+58; dh = (1046-y0-(r-1)*g)/r; f = ''; cells = []; k = 0
    for j in range(r):
        i = 0
        while i < m: s_ = 2 if (j == 0 and i == 0 and wide) else 1; cells.append((X+i*(cw+g), y0+j*(dh+g), cw*s_+g*(s_-1), dh, j)); i += s_
    op = [i for i, q in enumerate(cells) if q[4] == 0][-1]; kn = 66; lw = [q[2]-52 for q in cells]; lh_ = dh-(58 if dh < 220 else 78)-26; rows = [(f'drawers[{i+1}].name', q['name'], f'drawers[{i+1}].note', q.get('note'), lw[i]-26, 2 if lh_ > 150 else 1) for i, q in enumerate(it)]; big = min(c.z(54, 64), int((lh_-16-c.z(33, 28)*1.42)/c.z(1.3, 1.12))) if any(q.get('note') for q in it) else c.z(58, 70); rs = twos(c, rows, lh_-10, (big, min(big, c.z(38, 46))))
    f += panel(-30, top+20, 1980, 1100, tint(c, 'moss', 'body', -30, top, 1990, 800), '#5f6d56', 4, 2)+panel(60, top-8, 1800, 34, tint(c, 'wood', 'lid', -30, 0, 1990, 600), '#97794f', 8, 2)+f'<path d="M76 {top-1:.0f}H1844" stroke="#fff6e0" stroke-width="3" opacity=".55" stroke-linecap="round"/><path d="M60 {top+27:.0f}H1860V{top+44:.0f}H60Z" fill="#2f3a29" opacity=".22"/>'
    front = tint(c, 'sage', 'dr', X-20, y0-20, 1700, 800); fg = lab = pop = ''
    for i, ((x, y, w, h, j), q) in enumerate(zip(cells, it)):
        if i == op: f += panel(x, y, w, h, '#3d4a37', '#36422f', 6, 2); G = 9; x2, y2, w2, h2 = x-G, y+30, w+2*G, h; pw = min(w2*.98, 400); pop = im(c, 'n-drawerful', x+w/2-pw/2, y2+12-pw*.6, pw, m=M('pull', 620), z=2)
        else: x2, y2, w2, h2 = x, y, w, h
        z = f'<rect x="{x2+3:.0f}" y="{y2+8:.0f}" width="{w2:.0f}" height="{h2:.0f}" rx="7" fill="#26301f" opacity="{.34 if i == op else .26}"/>'+panel(x2, y2, w2, h2, front, '#74836a', 7, 2)+f'<rect x="{x2+10:.0f}" y="{y2+10:.0f}" width="{w2-20:.0f}" height="{h2-20:.0f}" rx="4" fill="none" stroke="#eef0d8" stroke-width="2" opacity=".5"/>'+panel(x2+26, y2+26, w2-52, lh_, '#fcf6e8', '#a58a52', 5, 3.4); lt = tx; r_ = rs[i]
        if i == op: fg += z
        else: f += z
        oy = y2+26+(lh_-r_[6])/2; lab += put2(c, x2+39, oy, w2-78, r_, 'center', m=M('fade', 300+i*70)); kw = 74 if dh > 210 else 62; lab += im(c, 'n-knob', x2+w2/2-kw/2, y2+26+lh_+(h2-26-lh_-kw*.7)/2-4, kw, z=4, m=M('rise', 120))
    return o+f'<div class="wp-full" style="z-index:1"{M("rise", 120)}>'+c.svg(c.rough(f), 1)+'</div>'+pop+f'<div style="position:absolute;inset:0;z-index:3"{M("rise", 120)}>'+c.svg(c.rough(fg), 3)+'</div>'+lab.replace('class="wp-t', 'class="wp-t wp-up')

# ---------------------------------------------------------------- 58
@layout('television', 'One screenshot, video still or picture shown large, with a short text beside it', dict(title='text', body='text?', points=('texts?', 1, 3), art='art?', image='file?', caption='text?'), 'sage')
def television(c, d):
    if not (d.get('art') or d.get('image')): c.stop('needs "image" (your own screenshot or photo) or "art" (a picture from the theme library)')
    k = .93; X, Y = 1800-1020*k, 118; sx, sy, sw, sh = X+82*k, Y+262*k, 690*k, 466*k; fy = Y+853*k; g = panel(X-150, fy, 1300, 34, tint(c, 'wood', 'sh', -30, 0, 1990, 600), '#97794f', 7, 2)+f'<path d="M{X-132:.0f} {fy+7:.0f}H1940" stroke="#fff6e0" stroke-width="3" opacity=".6"/><path d="M{X-120:.0f} {fy+36:.0f}H1940V{fy+52:.0f}H{X-120:.0f}Z" fill="#6b5a3c" opacity=".14"/>'
    o = c.svg(c.rough(g), 1)+im(c, 'n-tv', X, Y, 1040*k, m=M('rise', 80), z=2, more='filter:drop-shadow(0 12px 14px #6b5a3c38);'); nm_ = d['title'].replace('\n', c.z('', ' ')); box = f'position:absolute;z-index:3;left:{sx:.0f}px;top:{sy:.0f}px;width:{sw:.0f}px;height:{sh:.0f}px;border-radius:34px;overflow:hidden'
    o += f'<div style="{box}"{M("light", 520)}>'+(c.pic('image', d, (0, 0, sw, sh), nm_) if d.get('image') else '<div style="position:absolute;left:-20px;top:-20px">'+shot(c, 'art', d | {'name': nm_}, sw, sh, 2)+'</div>')+f'<svg viewBox="0 0 {sw:.0f} {sh:.0f}" style="position:absolute;inset:0;width:100%;height:100%;z-index:6;pointer-events:none" aria-hidden="true"><path d="M{sw*.05:.0f} {sh*.42:.0f}Q{sw*.05:.0f} {sh*.07:.0f} {sw*.34:.0f} {sh*.06:.0f}" stroke="#ffffff" stroke-width="10" stroke-linecap="round" fill="none" opacity=".5"/><rect x="3" y="3" width="{sw-6:.0f}" height="{sh-6:.0f}" rx="32" fill="none" stroke="#54392b" stroke-width="10" opacity=".16"/></svg></div>'
    x, w = 137, X-137-96; po = d.get('points') or []; ts, tl = c.fit('title', d['title'], c.T, w, c.z(92, 110), c.z(66, 80), 4, ls=-.025, title=True); lh = c.z(1.27, 1.08); th = ts*lh*len(tl)
    bs, bl = c.fit('body', d['body'], c.B, w, c.z(38, 33), c.z(35, 29), 6 if not po else 4) if d.get('body') else (0, []); bh = len(bl)*bs*1.62+34 if bl else 0; ps = [c.fit(f'points[{i+1}]', t, c.B, w-52, c.z(38, 33), c.z(35, 29), 2) for i, t in enumerate(po)]; z = min([p[0] for p in ps] or [0]); pl = [wrap(t, c.B, z, w-52) for t in po]; pj = sum(len(l)*z*1.4+22 for l in pl)+30 if po else 0
    if th+bh+pj > 900: c.stop('title, "body" and "points" together are too tall; shorten the body or drop a point')
    y = max(90, 540-(th+bh+pj)/2); o += tx('h2', x, y, w, ts, tl, c.T, INK, lh, m=M('rise', 200), ls=-.025); y += th
    if bl: o += tx('p', x, y+34, w, bs, bl, c.B, SUB, 1.62, m=M('rise', 320)); y += bh
    y += 30
    for i, l in enumerate(pl): o += im(c, 'n-q-bloom', x-4, y+z*.7-22, 44, z=3, m=M('fade', 420+i*110))+tx('p', x+52, y, w-52, z, l, c.B, '#5b4636', 1.4, m=M('fade', 440+i*110)); y += len(l)*z*1.4+22
    if d.get('caption'): s, l = c.fit('caption', d['caption'], c.B, 940, c.z(35, 30), c.z(32, 27), 1); o += tx('p', X, fy+58, 1020*k, s, l, c.B, '#6b5a45', 1.3, 'center', M('fade', 700))
    return o

# ---------------------------------------------------------------- 59
FAB = [('linen', '#4d382c'), ('cream', '#4d382c')]
@layout('quilt', 'Thank-you names, partners or team members, 6 to 16 of them, sewn into one quilt; logos also work', dict(title='text', sub='text?', names=('list', 6, 16, dict(name='text', note='text?', image='file?'))), 'cream')
def quilt(c, d):
    """image: a logo on a light or transparent background, shown whole inside the patch."""
    it = d['names']; n = len(it); W, H = 1920/7, 270; free = [(r, q) for r in range(4) for q in range(7) if not (r in (1, 2) and q in (2, 3, 4))]; A = [z for z in free if (z[0]+z[1]) % 2 == 0]; B_ = [z for z in free if (z[0]+z[1]) % 2]
    pick = [A[round(i*(len(A)-1)/(n-1))] for i in range(n)] if n <= len(A) else A+[B_[round(i*(len(B_)-1)/max(1, n-len(A)-1))] for i in range(n-len(A))] if n-len(A) > 1 else A+[B_[len(B_)//2]]
    pick = sorted(set(pick)); g = o = ''; tw = W-66; rs = twos(c, [(f'names[{i+1}].name', q['name'], f'names[{i+1}].note', q.get('note'), tw, 2) for i, q in enumerate(it)], 190, (c.z(58, 66), c.z(38, 46)))
    pt = lambda k, body, s: c.defs.setdefault(f'{c.pre}-{k}', f'<pattern id="{c.pre}-{k}" width="{s}" height="{s}" patternUnits="userSpaceOnUse">{body}</pattern>') and f'url(#{c.pre}-{k})'
    gh = lambda k, a, b_: pt(k, f'<rect width="54" height="54" fill="{a}"/><path d="M0 0H27V54H0Z" fill="{b_}" opacity=".5"/><path d="M0 0H54V27H0Z" fill="{b_}" opacity=".5"/>', 54); dot = lambda k, a, b_: pt(k, f'<rect width="44" height="44" fill="{a}"/><circle cx="11" cy="11" r="5.4" fill="{b_}"/><circle cx="33" cy="33" r="5.4" fill="{b_}"/>', 44); st = lambda k, a, b_: pt(k, f'<rect width="36" height="36" fill="{a}"/><path d="M0 0H15V36H0Z" fill="{b_}"/>', 36)
    calm = [('#f6ecd8', '#4d382c'), ('#ead3c5', '#4a2f22'), ('#dbe1ca', '#333d2a'), ('#f1e1b9', '#46340f')]; motif = [['leaf', 'heart'], ['star', 'leaf'], ['house', 'bloom'], ['heart', 'bloom']]; deco = ['m', 'dh', 'm', 'gr', 'm', 'ds', 'm', 'ss', 'm', 'gs', 'dr', 'm', 'sr', 'pin', 'm', 'm']; used = [0]*4; de = ci = 0; low = c.rough
    puff = grad(c, 'puff', '<radialGradient id="ID" cx=".42" cy=".38" r=".75"><stop offset="0" stop-color="#fffaf0" stop-opacity=".3"/><stop offset=".55" stop-color="#fffaf0" stop-opacity="0"/><stop offset="1" stop-color="#6b4c39" stop-opacity=".2"/></radialGradient>'); im_ = ''
    def patch(x, y, w, h, fill, thread='#fffaf0'): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w+.6:.1f}" height="{h+.6:.1f}" fill="{fill}"/><rect x="{x:.1f}" y="{y:.1f}" width="{w+.6:.1f}" height="{h+.6:.1f}" fill="{puff}"/><rect x="{x+13:.1f}" y="{y+13:.1f}" width="{w-26:.1f}" height="{h-26:.1f}" rx="5" fill="none" stroke="{thread}" stroke-width="2.6" stroke-dasharray="11 8" stroke-linecap="round" opacity=".85"/>'
    for (r, q) in free:
        x, y = q*W, r*H
        if (r, q) in pick:
            i = pick.index((r, q)); a, ink = calm[(q+r*2) % 4]; g += patch(x, y, W, H, a, '#a98a6a'); e = it[i]
            if e.get('image'): z = c.pic(f'names[{i+1}].image', e, (x+34, y+40, W-68, H-40-34-(rs[i][2]+6)), e['name']); im_ += z.replace('<img ', '<img style="object-fit:contain" ', 1); o += tx('h3', x+33, y+H-26-rs[i][2], tw, rs[i][0], rs[i][1], c.T, ink, c.z(1.3, 1.12), 'center', M('fade', 420+i*60))
            else: o += put2(c, x+33, y+(H-rs[i][6])/2, tw, rs[i], 'center', ink, ink, M('fade', 420+i*60))
            continue
        k = deco[de % len(deco)]; de += 1
        if k == 'm': z = (q+r*2) % 4; g += patch(x, y, W, H, calm[z][0], '#a98a6a'); im_ += im(c, 'n-q-'+motif[z][used[z] % 2], x+W/2-82, y+H/2-82, 164, z=2); used[z] += 1
        elif k == 'pin':
            u = [(x, y), (x+W, y), (x+W, y+H), (x, y+H)]; m = (x+W/2, y+H/2); g += patch(x, y, W, H, '#f6ecd8', '#a98a6a')+''.join(f'<path d="M{p[0]:.0f} {p[1]:.0f}L{(p[0]+z[0])/2:.0f} {(p[1]+z[1])/2:.0f}L{m[0]:.0f} {m[1]:.0f}Z" fill="{["#b5806a", "#94a180"][j % 2]}" opacity=".9"/>' for j, (p, z) in enumerate(zip(u, u[1:]+u[:1])))
        else: f = {'dh': lambda: dot('dh', '#c9a45c', '#fbf1d8'), 'gr': lambda: gh('gr', '#f7ebdc', '#bd8570'), 'gs': lambda: gh('gs', '#f1efdc', '#8a9c79'), 'ds': lambda: dot('ds', '#8fa081', '#f4f0dc'), 'dr': lambda: dot('dr', '#bb8772', '#fbeee0'), 'ss': lambda: st('ss', '#f4ead2', '#d0b06c'), 'sr': lambda: st('sr', '#f6e9dc', '#c4957f')}[k](); g += patch(x, y, W, H, f)
    X, Y, TW, TH = 2*W, H, 3*W, 2*H; g += patch(X, Y, TW, TH, '#fbf4e4', '#b98d78')+f'<rect x="{X+30:.0f}" y="{Y+30:.0f}" width="{TW-60:.0f}" height="{TH-60:.0f}" rx="4" fill="none" stroke="#c9a08b" stroke-width="1.6" opacity=".8"/>'
    sm = ''.join(f'M{q*W:.1f} 0V1080' if q not in (3, 4) else f'M{q*W:.1f} 0V{H}M{q*W:.1f} {3*H}V1080' for q in range(1, 7))+''.join(f'M0 {r*H}H1920' if r != 2 else f'M0 {r*H}H{2*W:.1f}M{5*W:.1f} {r*H}H1920' for r in range(1, 4)); g += f'<path d="{sm}" stroke="#6b4c39" stroke-width="9" opacity=".1" fill="none"/><path d="{sm}" stroke="#6b4c39" stroke-width="2.4" opacity=".42" fill="none"/>'
    s, l = c.fit('title', d['title'], c.T, TW-130, c.z(92, 112), c.z(62, 76), 3, 330, c.z(1.28, 1.08), -.02, True); lh = c.z(1.28, 1.08); sb = c.fit('sub', d['sub'], c.B, TW-150, c.z(37, 32), c.z(34, 28), 2) if d.get('sub') else (0, []); h2 = 34+len(sb[1])*sb[0]*1.5 if sb[1] else 0; y = Y+TH/2-(len(l)*s*lh+h2)/2; o += tx('h2', X+65, y, TW-130, s, l, c.T, INK, lh, 'center', M('rise', 260), ls=-.02)
    if sb[1]: o += tx('p', X+75, y+len(l)*s*lh+34, TW-150, *sb, c.B, SUB, 1.5, 'center', M('rise', 360))
    return f'<div class="wp-full" style="z-index:1"{M("fade", 0)}>'+c.svg(c.rough(g), 1)+'</div>'+im_+o
