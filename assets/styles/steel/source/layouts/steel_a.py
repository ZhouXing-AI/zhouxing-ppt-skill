# -*- coding: utf-8 -*-
"""Steel layouts 1–10: cover, forming steps, stacked columns, weights, pipeline, statement, caliper schedule, three parts, gauges, priority board."""
import itertools, math
from steel_core import *
WH = ' fill="#fff"'

def block(c, d, w, big, note_w, top, gap, art, notes=3):
    """Two-part text of a full-picture page: a tall title and a note under it, centred on the height the sample uses. top = {(lines, size): (title top, note top)} for the designed cases."""
    z, ln = tall(c, d, lambda a, b: w, big, 84, 1.2); note = ''; h = len(ln)*z*1.2
    if d.get('note'): inner, s = c.one('note', d['note'], note_w, 36, 28, notes, 400, lh=1.5); n = inner.count('<br>')+1; nh = n*(int(s[10:-2]) if s else 36)*1.5
    else: nh = -gap
    if (len(ln), z) in top: a, b = top[len(ln), z]; at, nt = '', ''
    else: a = max(84, 552-(h+gap+nh)/2); at, nt = f'top:{a:.0f}px', f'top:{a+h+gap:.0f}px'
    if d.get('note'): note = el('p', 'st-note', inner, nt, s)
    return el('h2', 'st-title', spans(ln), at, '' if z == big else f'font-size:{z}px')+note+art

@layout('cover', '封面', dict(title='text', note='text?', **PIC), film='b')
def cover(c, d):
    edge = [(0, 1570), (90, 1480), (200, 1375), (260, 1310), (350, 1170), (434, 985), (480, 905), (560, 800), (660, 690), (800, 560)]
    def right(y): return next((x0+(x1-x0)*(y-y0)/(y1-y0) for (y0, x0), (y1, x1) in zip(edge, edge[1:]) if y <= y1), 500)
    if d.get('art') or d.get('image'): return own_cover(c, d)
    z, ln = tall(c, d, lambda a, b: right(84+b)-104, 146, 80, 1.2)
    o = el('h1', 'st-title', spans(ln), '' if z == 146 else f'font-size:{z}px')
    if d.get('note'): inner, s = c.one('note', d['note'], 680, c.z(36, 32), 26, 4, 400, lh=1.5, h=170); o += el('p', 'st-note', inner, s)
    return o+f'<div class="st-art">{c.scene(d, "b", c.z("流线钢片", "Steel ribbon"), (980, 70, 820, 800))}</div>'

def own_cover(c, d):
    """A cover with the user's own picture: beside the title, or under it when the picture is wide and becomes clearly larger there."""
    k = 'art' if d.get('art') else 'image'; _, iw, ih = c.picture(k, d[k]); fit = lambda w, h: min(w/iw, h/ih) if w > 0 and h > 0 else 0; best = None; art = c.z('主图', 'Main picture')
    for side in (1, 0):
        try: z, ln = tall(c, d, lambda a, b: 830 if side else 1712, 146, 80, 1.2)
        except Stop:
            if side: continue
            raise
        top = 84+len(ln)*z*1.2; inner, s = c.one('note', d['note'], 680, c.z(36, 32), 26, 4, 400, lh=1.5, h=170) if d.get('note') else ('', ''); nw = max(width(plain(q), c.f(400), c.z(36, 32)) for q in inner.split('<br>')) if inner else -60
        if side: r = fit(820, 800); box = (980+(820-iw*r)/2, 70+(800-ih*r)/2); left = False
        else:
            r1, r2 = fit(1712-nw-60, 996-top-44), fit(1712, (996 if not inner else 996-62*(1+inner.count('<br>')))-top-44); r = max(r1, r2)      # the note stands beside the picture, or under it
            box = (1816-iw*r, top+44) if r1 >= r2 else (104+(1712-iw*r)/2, top+44); left = True
            if r1 >= r2: box = (box[0], 996-ih*r)
        if not best or r > best[0]*1.12: best = (r, z, ln, inner, s, box, left)
    r, z, ln, inner, s, (x, y), left = best
    o = el('h1', 'st-title', spans(ln), '' if z == 146 else f'font-size:{z}px')
    if inner: o += el('p', 'st-note'+(' left' if left else ''), inner, s)
    return o+f'<div class="st-art">{c.scene(d, "b", art, (x, y, iw*r, ih*r))}</div>'

@layout('editorial', '两到五个步骤或要点，各配两三行说明', dict(title='text', items=('list', 2, 5, dict(name='text', text='text?')), **PIC), film='d')
def editorial(c, d):
    it = d['items']; n = len(it); w = (1712-(n-1)*c.z(56, 88))/n
    if n > 3: w = (1712-(n-1)*44)/n
    a, s1 = c.group('items[{}].name', [q['name'] for q in it], w, c.z(40, 46), 28, 2, lh=c.z(1.3, 1.2), ls=c.z(0, -.015), h=c.z(74, 70)); two = any('<br>' in x for x in a)
    b, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, c.z(27, 26), 21, 4, 400, lh=c.z(1.6, 1.5), h=118 if two else 136)
    body = ''.join(f'<article class="st-step">{el("h3", "", x, s1)}{el("p", "", y, s2) if y else ""}</article>' for x, y in zip(a, b))
    return head(c, d)+f'<div class="st-art">{c.scene(d, "d", c.z("方钢穿过红色模具，变成一根工字钢梁", "A square steel bar passes through a red die and comes out as an I-beam"), (104, 214, 1712, 570))}</div><div class="st-steps"{st("gap:44px" if n > 3 else "")}>{body}</div>'

@layout('results-chart', '一项指标的前后变化：两到八个时期或对象，最后一根标出增量', dict(title='text', note='text?', label='text', items=('list', 2, 8, dict(name='text', value='number')), unit='text?', gain='text?', gain_unit='text?'), film='e')
def results_chart(c, d):
    it = d['items']; V = [q['value'] for q in it]; u = d.get('unit') or ''; dec = decimals(V); n = len(it)
    if min(V) < 0 or max(V) <= 0: c.stop('"items" values must be 0 or more here; for gains and losses use improvement-waterfall')
    z, ln = c.fit('title', d['title'], 566, 104, 56, 4, title=True, ls=c.z(0, -.015), lh=c.z(1.2, 1.14), h=376); h = len(ln)*z*c.z(1.2, 1.14)
    o = el('h2', 'st-title', spans(ln), '' if z == 104 else f'font-size:{z}px')
    if d.get('note'): inner, s = c.one('note', d['note'], 560, c.z(30, 28), 24, 4, 400, lh=1.6, h=150); o += el('p', 'st-lead', inner, f'top:{78+h+c.z(23.6, 40):.0f}px', s)
    mx = max(V); per = 1 if 50 <= mx <= 100 else mx/74; N = [v/per for v in V]; kmax = min(1, (1112-(n-1)*16)/(144*n)); k = min(kmax, 75/max(1, max(N))); pitch = 1112/n-6
    short = u if u in ('%', '％', '‰') or len(u) == 1 else ''; lab = [fmt(v, dec)+short for v in V]; names, s2 = c.group('items[{}].name', [q['name'] for q in it], pitch, 28, 18, 1, 400)
    vz = next((z for z in range(40, 21, -1) if all(width(t, c.f(700), z) <= pitch+4 for t in lab)), 0)
    if not vz: c.stop('the figures are too long to stand above the columns; use a larger unit (万, 亿, k, M)')
    up = V[-1] > V[0]; g = V[-1]-V[0]; cols = ''
    for i in range(n):
        last = i == n-1; pile = '<div class="st-pile low"><i></i></div><div class="st-pile up"><i></i></div>' if last else '<div class="st-pile"><i></i></div>'
        cols += f'<div class="st-col{" st-gain" if last else ""}" data-v="{V[i]:.10g}" style="--n:{r2(N[i])}{f";--base:{r2(N[0] if up else 0)}" if last else ""}">{el("div", "st-val", X(lab[i]), "" if vz == 40 else f"font-size:{vz}px;line-height:{48/vz:.3f}")}<div class="st-stack" aria-hidden="true">{pile}</div>{el("div", "st-cat", names[i], s2)}</div>'
    num, s3 = c.big('items', fmt(V[-1], dec), c.u(u), 548, 208, 92); l1, s4 = c.one('label', d['label'], 580, 30, 24, 2, 400, lh=1.4)
    gu = d.get('gain_unit') if d.get('gain_unit') is not None else c.z('个百分点', 'percentage points') if u == '%' else u; gt = d.get('gain') or fmt(g, dec, True); room = 580-width(gt, c.f(700), 64)-14
    gz = next((z for z in range(30, 21, -1) if width(gu, c.f(700), z) <= room), 0)
    if gu and not gz: c.stop('"gain" and "gain_unit" together are too long; keep the unit to a few characters')
    o += f'<div class="st-sum">{el("p", "", l1, s4)}{el("div", "st-big", num, s3)}<div class="st-up"{" style=margin-top:26px" if "," in fmt(V[-1], dec) else ""}>{el("strong", "", X(gt))}{el("span", "", X(gu), "" if gz == 30 else f"font-size:{gz}px") if gu else ""}</div></div>'
    attr = (f'--k:{k:.4f};' if k < 1 else '')+('justify-content:space-evenly' if n < 4 else '')
    return o+f'<div class="st-piles"{st(attr.rstrip(";"))} data-per="{per:.6g}" data-kmax="{kmax:.4f}" role="group" aria-label="{html.escape(plain(d["label"]))}: {", ".join(lab)}">{cols}</div>'

@layout('comparison', '两到五个方案，按同样的几条标准逐行比', dict(title='text', columns=('list', 2, 5, dict(name='text', pick='bool?')), rows=('list', 2, 6, dict(name='text', cells='texts*')), tag='text?'), film='w')
def comparison(c, d):
    co, rows = d['columns'], d['rows']; n, m = len(co), len(rows); w = (1712-270)/n-24; pk = [i for i, q in enumerate(co) if q.get('pick')]
    if len(pk) > 1: c.stop('only one of "columns" can have "pick": true')
    for j, r in enumerate(rows):
        if len(r['cells']) != n: c.stop(f'"rows[{j+1}].cells" has {len(r["cells"])} entries; there are {n} columns')
    pk = pk[0] if pk else -1; names, s1 = c.group('columns[{}].name', [q['name'] for q in co], w, c.z(44, 42), 28, 1, ls=c.z(0, -.01)); hr = 329/m-10
    lab, s2 = c.group('rows[{}].name', [r['name'] for r in rows], 252, 28, 21, 2, 400, h=hr); flat = [x for r in rows for x in r['cells']]; cells, s3 = c.group('rows[].cells[{}]', flat, w, 34, 21, 2, h=hr); o = ''
    tg, s4 = c.one('tag', d.get('tag') or c.z('建议路径', 'Recommended'), w, 28, 22)
    for i in range(n):
        p = 'pick' if i == pk else ''; size = round(296*(.60+.40*i/max(1, n-1)))
        o += f'<div class="st-weigh" style="--x:{i+2};--y:1">{el("p", "st-tag", tg, s4) if p else ""}<div class="st-weight" style="--s:{size}" aria-hidden="true"><i class="sh"></i><i class="bd {p}"></i></div></div>{el("h3", p, names[i], f"--x:{i+2};--y:2", s1)}'
    for j in range(m):
        o += f'<span class="st-rule" style="--y:{j+3}" aria-hidden="true"></span>{el("p", "st-row", lab[j], f"--x:1;--y:{j+3}", s2)}'
        o += ''.join(el('p', f'st-cell {"pick" if i == pk else ""}', cells[j*n+i], f'--x:{i+2};--y:{j+3}', s3) for i in range(n))
    return head(c, d)+f'<div class="st-vs" style="--cols:{n};--rows:{m}">{o}</div>'

@layout('decision-flow', '一条流程中间有一次检验：通过往前走，不通过退回去改', dict(title='text', steps=('list', 2, 2, dict(name='text', note='text?')), check='text', goal=('obj', dict(name='text', note='text?')), retry=('obj', dict(name='text', note='text?')), yes='text?', no='text?', back='text?'), film='p')
def decision_flow(c, d):
    A, B = d['steps']; G, R = d['goal'], d['retry']; YM, YL, CX = 526, 850, (207, 699, 1192, 1684); s = c.z(40, 36); t = c.z(27, 25); ls = c.z(0, -.01)
    nm, z1 = c.group(['steps[1].name', 'steps[2].name', 'check', 'goal.name'], [A['name'], B['name'], d['check'], G['name']], [440, 430, 440, 440], s, 27, 2, ls=ls, lh=1.3, h=108); nt, z2 = c.group(['steps[1].note', 'steps[2].note', '', 'goal.note'], [A.get('note'), B.get('note'), None, G.get('note')], [440, 430, 440, 440], t, 21, 1, 400)
    if any('<br>' in x and i != 2 for i, x in enumerate(nm)): c.stop('names of "steps" and "goal" take one line each; shorten the longest one')
    wide = lambda i: max(width(plain(x).replace('<br>', ''), c.f(f), int(z[10:-2]) if z else q) for x, f, z, q in ((nm[i], 700, z1, s), (nt[i] or '', 400, z2, t)))
    def node(x, h, p, cls, at, sh, sp, top=''): return f'<div class="st-node{cls}" data-at="{at}" style="--cx:{x}px{top}">{el("h3", "", h, sh)}{el("p", "", p, sp) if p else ""}</div>'
    o = node(CX[0], nm[0], nt[0], ' at0' if not c.zh or wide(0) > 212 else '', 0, z1, z2)+node(CX[1], nm[1], nt[1], '', 220, z1, z2)+node(CX[2], nm[2], '', '', 700, z1, z2, ';--t:262px' if c.zh and '<br>' in nm[2] else '')+node(CX[3], nm[3], nt[3], ' pick'+(' at3' if not c.zh or wide(3) > 272 else ''), 1250, z1, z2)
    rn, z3 = c.one('retry.name', R['name'], 350, c.z(40, 32), 26, ls=ls); rp, z4 = c.one('retry.note', R['note'], 350, c.z(27, 23), 20, 2, 400, lh=1.5) if R.get('note') else ('', '')
    o += node((CX[1]+CX[2])//2, rn, rp, ' low', 900, z3, z4, ';--t:636px')
    y, zy = c.one('yes', d.get('yes') or c.z('通过', 'Pass'), 300, 28, 22); no, zn = c.one('no', d.get('no') or c.z('未达预期', 'Not yet'), 500, 28, 22, 1, 400); bk, zb = c.one('back', d.get('back') or c.z('退回修改', 'Back to work'), 470, 28, 22, 1, 400)
    ar = lambda x, y, r, k='': f'<path transform="translate({x} {y}) rotate({r})" d="M-13-15 15 0-13 15-6 0Z"{k}/>'
    o += el('p', 'st-way pick', y, f'left:{(CX[2]+CX[3])//2}px;top:424px;translate:-50% 0', zy, more=' data-at="1250"')+el('p', 'st-way', no, f'left:{CX[2]+76}px;top:680px', zn, more=' data-at="800"')+el('p', 'st-way', bk, f'right:{1920-CX[1]+76}px;top:680px', zb, more=' data-at="1000"')
    l, tp, w, h = RECT['p']; c.films.append('p')
    return head(c, d)+f'<div class="st-art"><img class="st-scene" style="left:{l}px;top:{tp}px;width:{w}px;height:{h}px" src="{c.img("still_p")}" alt="{c.z("钢管线：经过红色阀门，通过就往前走，没通过就绕回去", "A steel pipeline: through the red valve it moves forward, otherwise it loops back")}" draggable="false"></div>{o}<svg class="st-arrows" data-at="1500" viewBox="0 0 1920 1080" aria-hidden="true">{ar(453, YM, 0)}{ar(945, YM, 0)}{ar(1192, 712, 90)}{ar(1026, YL, 180)}{ar(699, 712, -90)}{ar(1438, YM, 0, WH)}</svg>'

@layout('statement', '整页一句观点，黑底', dict(title='text', note='text?', **PIC), tone='dark', film='a')
def statement(c, d):
    art = f'<div class="st-art">{c.scene(d, "a", c.z("红端钢梁", "Red-capped beam"), (1010, 90, 810, 860))}</div>'
    return block(c, d, 968 if not c.still else 880, 146, 900, {(2, 146): (306, 690)} if c.zh else {(3, 146): (204, 758)}, c.z(34, 28), art, 4)

@layout('timeline', '几件事各占哪几周（月、天），两到十二个时间格', dict(title='text', periods=('texts', 2, 12), rows=('list', 2, 6, dict(name='text', note='text?', bar='text?', **{'from': 'number', 'to': 'number'}, key='bool?'))), film='k')
def timeline(c, d):
    P, R = d['periods'], d['rows']; n, m = len(P), len(R); F0, F1 = 508, 1628; W = F1-F0; hr = 496/m; keys = [i for i, r in enumerate(R) if r.get('key')]
    if len(keys) > 1: c.stop('only one of "rows" can have "key": true')
    key = keys[0] if keys else m-1
    for i, r in enumerate(R):
        a, b = r['from'], r['to']
        if a != int(a) or b != int(b) or not 1 <= a <= b <= n: c.stop(f'"rows[{i+1}]": "from" and "to" count the entries of "periods" (1 to {n}), first and last one included; got {a} to {b}')
    ps, s0 = c.group('periods[{}]', P, W/n-8, 30, 19); wj = 318; has = any(r.get('note') for r in R)
    nm, s1 = c.group('rows[{}].name', [r['name'] for r in R], wj, c.z(36, 40), 25, 1 if has else 2, ls=c.z(0, -.01), h=hr*(.56 if has else .9)); nt, s2 = c.group('rows[{}].note', [r.get('note') for r in R], wj, c.z(25, 24), 19, 1, 400, lh=1.5, h=hr*.38+2)
    pad, fz = c.z(28, 22), c.z(30, 28); bars = [r.get('bar') or '' for r in R]; room = [W*(r['to']-r['from']+1)/n for r in R]; o = ''
    z = next((z for z in range(fz, 23, -1) if all(width(t, c.f(700), z, c.z(0, -.01))+2*pad <= w for t, w in zip(bars, room))), 24)
    for i, r in enumerate(R):
        a, b = int(r['from'])-1, int(r['to']); wd = width(bars[i], c.f(700), z, c.z(0, -.01)); cls = ' pick' if i == key else ''; free = W-W*b/n
        if bars[i] and wd+2*pad > room[i]:                             # the word stands next to its rod
            if free >= wd+20: cls += ' out'
            elif W*a/n >= wd+20: cls += ' out left'
            else: c.stop(f'"rows[{i+1}].bar" is too long for its rod; shorten "{bars[i]}"')
        o += f'<div class="st-job">{el("h3", "", nm[i], s1)}{el("p", "", nt[i], s2) if nt[i] else ""}</div><div class="st-rod{cls}" style="--a:{a};--b:{b}"><i aria-hidden="true"></i>{el("span", "", X(bars[i]), "" if z == fz else f"font-size:{z}px")}</div>'
    at = lambda r: f'left:{r[0]}px;top:{r[1]}px;width:{r[2]}px;height:{r[3]}px'
    return head(c, d)+f'<div class="st-gauge" style="--weeks:{n};--rows:{m};--x0:{F0}px;--w:{W}px"><img class="st-beam" style="{at(RECT["k_body"])}" src="{c.img("k_body")}" alt="" draggable="false"><div class="st-ticks" aria-hidden="true"><i class="g"></i><i class="d"></i><i class="w"></i></div><div class="st-weeks">{"".join(el("p", "", x, s0) for x in ps)}</div><div class="st-plan">{o}</div><img class="st-jaw" style="{at(RECT["k_slide"])}" src="{c.img("k_slide")}" alt="" draggable="false"></div>'

@layout('three-pillars', '三个并列的要点，各有一件钢件（自己配图时两到五个都行）', dict(title='text', items=('list', 2, 5, dict(name='text', text='text?', **PIC))), film='n')
def three_pillars(c, d):
    it = d['items']; n = len(it); own = [bool(q.get('art') or q.get('image')) for q in it]; w = (1712-(n-1)*56)/n
    if any(own) and not all(own): c.stop('give every item its own "art" or "image", or none of them')
    if not any(own) and n != 3: c.stop(f'the bolt, washer and nut are exactly three parts and "items" has {n}. For {n} points use editorial'+(' or capability-hierarchy' if n > 2 else '')+', or give every item its own "art"')
    a, s1 = c.group('items[{}].name', [q['name'] for q in it], w, c.z(48, 54), 32, 1, ls=c.z(0, -.015)); b, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, 30, 22, 4, 400, lh=c.z(1.6, 1.5), h=196); alt = c.z(('六角螺栓', '抛光垫圈', '红色螺母'), ('Hex bolt', 'Polished washer', 'Red nut')); o = ''
    for i, q in enumerate(it):
        if own[i]:
            k = 'art' if q.get('art') else 'image'; src, iw, ih = c.picture(f'items[{i+1}].{k}', q[k]); r = min(w/iw, 420/ih); pic = f'<div class="st-hold"><div class="st-pic {"own" if k == "art" else "shot"}" style="width:{iw*r:.0f}px;height:{ih*r:.0f}px"><img src="{src}" alt="{html.escape(plain(q["name"]))}" draggable="false"></div></div>'
        else: pic = f'<div class="st-pic"><img src="{c.img(f"still_n{i}")}" alt="{alt[i]}" draggable="false"></div>'
        o += f'<div class="st-part">{pic}<div class="st-fact" data-at="{850+i*230}">{el("h3", "", a[i], s1)}{el("p", "", b[i], s2) if b[i] else ""}</div></div>'
    c.still = any(own); c.films += [] if c.still else ['n']
    return head(c, d)+f'<div class="st-trio">{o}</div>'

def dial(c, a, b, mx, big=False):
    """One gauge: 0 at the lower left (−135°), full scale at the lower right (+135°). Two needles, the red arc between them."""
    p = lambda r, g: f'{r*math.sin(math.radians(g)):.1f} {-r*math.cos(math.radians(g)):.1f}'; deg = lambda v: -135+270*v/mx; r = 170 if big else 214; N = mx if mx <= 10 and mx == int(mx) else 5; N = int(N); m = (5 if N <= 6 else 2) if big else 2; n = N*m
    if big and N == 10: m = 2; n = 20
    ar = f'M{p(r, -135)}A{r} {r} 0 1 1 {p(r, 135)}'; tk = lambda ms: ''.join(f'M{p(185 if big else 196, deg(i*mx/n))}L{p(207 if big and i % m == 0 else 200 if big else 164, deg(i*mx/n))}' for i in range(n+1) if (i % m == 0) == ms)
    an = {'a': round(deg(a), 2), 'b': round(deg(b), 2)}; fine = '<path class="tk" d="'+tk(False)+'"/>' if big else ''; s = 1 if big else 1.75; la, lb = (152, 162) if big else (184, 200)
    nd = lambda k, w, l, t: f'<g class="nd {k}" transform="rotate({an[k]})"><path d="M{-w} {t}L-2 {-l}H2L{w} {t}Z"/></g>'
    num = ''.join(el('span', 'st-num', fmt(i*mx/N, decimals([mx/N]) if mx/N != int(mx/N) else 0), f'left:{50+227*math.sin(math.radians(deg(i*mx/N)))/5.8:.2f}%;top:{50-227*math.cos(math.radians(deg(i*mx/N)))/5.8:.2f}%', 'font-size:26px' if N > 6 or mx >= 50 else '') for i in range(N+1)) if big else ''
    return f'<div class="st-meter{" big" if big else ""}" style="--a:{a};--b:{b};--max:{mx}"><img src="{c.img("meter" if big else "meter_s")}" alt="" draggable="false"><svg viewBox="-290 -290 580 580" aria-hidden="true"><path class="tr" d="{ar}"/><path class="up" pathLength="{mx}" d="{ar}"/>{fine}<path class="tk m" d="{tk(True)}"/><g transform="translate(5 9)" opacity=".16">{nd("a", 6*s, la, 34)}{nd("b", 8*s, lb, 46)}</g>{nd("a", 6*s, la, 34)}{nd("b", 8*s, lb, 46)}</svg><img class="hub" src="{c.img("hub")}" alt="" draggable="false">{num}'

@layout('before-after-chart', '两到六项评分的改进前后，加一个总表盘', dict(title='text', items=('list', 2, 6, dict(name='text', before='number', after='number')), max='number?', label='text?', unit='text?', before_label='text?', overall=('obj?', dict(before='number', after='number'))), film='g')
def before_after(c, d):
    it = d['items']; n = len(it); A, B = [q['before'] for q in it], [q['after'] for q in it]; top = max(A+B); mx = d.get('max') or next((x for x in (5, 10, 100) if top <= x), 0)
    if min(A+B) < 0 or top > mx: c.stop(f'values must lie between 0 and the full scale ("max": {mx or "…"})')
    dec = decimals(A+B); ov = d.get('overall'); avg = lambda v: round(sum(v)/n+1e-9, max(1, dec)); A0, B0 = (ov['before'], ov['after']) if ov else (avg(A), avg(B)); D0 = max(dec, decimals([A0, B0]) if ov or mx <= 10 or A0 % 1 or B0 % 1 else 0); u = d['unit'] if d.get('unit') is not None else c.z('分', 'pts'); g = B0-A0
    lb, s1 = c.one('label', d.get('label') or c.z('改进后 · 平均评分', 'After · Average rating'), 300, 25, 19, 1, 400); bl = d.get('before_label') or c.z('改进前', 'Before'); mean, s2 = c.big('average', fmt(B0, D0), '', 330, 112, 70)
    o = f'{dial(c, A0, B0, mx, True)}<div class="st-read">{el("p", "", lb, s1)}{el("strong", "st-mean", mean, s2)}<p class="pick">{el("b", "st-lift", fmt(g, D0, True))}{" "+el("span", "", X(u)) if u else ""}</p></div></div>'
    cols, rows = (1, n) if n < 4 else (2, (n+1)//2); w0 = (250 if c.zh else 226) if rows < 3 else 196; gap = c.z(30, 26); w = (968-34*(cols-1))/cols-w0-gap; w = 420 if cols == 1 else w
    nm, s3 = c.group('items[{}].name', [q['name'] for q in it], w, c.z(36, 34), 24, 2, ls=c.z(0, -.01), h=94 if rows < 3 else 70); sz = '' if rows < 3 or cols == 1 else 'font-size:66px'; bf, s4 = c.group('before', [f'{bl} {fmt(a, dec)}' for a in A], w, 27, 20, 1, 400)
    gp = 40 if rows < 3 else 14
    o += f'<div class="st-set{" wide" if cols == 1 else ""}"{st(f"--dial:{w0}px;grid-template-columns:repeat({cols},minmax(0,1fr));gap:{gp}px 34px" if n != 4 else "")}>'+''.join(f'<div class="st-one">{dial(c, a, b, mx)}</div><div class="st-say">{el("h3", "", x, s3)}{el("strong", "st-after", fmt(b, dec), sz)}{el("p", "st-before", y, s4)}</div></div>' for x, y, a, b in zip(nm, bf, A, B))+'</div>'
    return head(c, d)+f'<div class="st-meters" data-dec="{dec}" data-dec0="{D0}"{" data-own=1" if ov else ""}>{o}</div>'

def corners(names, balls):
    """The name of each quadrant stands in its top left corner, or in the next corner that no ball covers → boxes and styles."""
    out = []
    for i, w in enumerate(names):
        x0 = 104 if i % 2 == 0 else 104+540; y0 = 292 if i < 2 else 292+260.5; xl, xr = x0+(24 if i % 2 == 0 else 30), x0+540-26; yt, yb = y0+(16 if i < 2 else 20), y0+(206 if i < 2 else 176)
        near = lambda x, y: sum(max(0, min(x+w+8, b[2])-max(x-8, b[0]))*max(0, min(y+36, b[3])-max(y, b[1])) for b in balls); spots = [(xl, yt), (xr-w, yt), (xl, yb), (xr-w, yb)]; k = min(range(4), key=lambda j: (near(*spots[j]) > 60, j)); x, y = spots[k]
        out.append(((x, y, x+w, y+36), f'left:{x:.0f}px;top:{y:.0f}px' if k else ''))
    return out
def place(c, dots, sizes, tags):
    """Names beside the balls: right or left, whichever keeps clear of the other balls, the other names and the plate edges."""
    X0, W, T, H = 104, 1080, 292, 521; P = [(X0+W*x/10, T+H*(1-y/10), 49 if k else 40) for _, x, y, k in dots]
    def box(i, side):
        w, h = sizes[i]; x, y, r = P[i]; cy = y-r*.643; return (x+r+9, cy-h/2, x+r+9+w, cy+h/2) if side == 0 else (x-r-6-w, cy-h/2, x-r-6, cy+h/2)
    hit = lambda a, b: max(0, min(a[2], b[2])-max(a[0], b[0]))*max(0, min(a[3], b[3])-max(a[1], b[1])); balls = [(x-r, y-r*1.6, x+r, y+r*.5) for x, y, r in P]; mid = X0+W/2
    cost = {}
    for i, (_, x, y, k) in enumerate(dots):
        for s in (0, 1):
            b = box(i, s); half = 5-x if x < 5 else 10-x
            cost[i, s] = (.6 if s != (half*108 < 190) else 0)+(60 if b[0] < X0+10 or b[2] > X0+W-10 else 0)+(8 if b[0] < mid < b[2] else 0)+sum(hit(b, q)/160 for j, q in enumerate(balls) if j != i)+sum(hit(b, q)/90 for q in tags)
    best = min(itertools.product((0, 1), repeat=len(dots)), key=lambda t: sum(cost[i, s] for i, s in enumerate(t))+sum(hit(box(i, t[i]), box(j, t[j]))/90 for i in range(len(dots)) for j in range(i)))
    bad = [dots[i][0] for i in range(len(dots)) if any(hit(box(i, best[i]), box(j, best[j])) > 40 for j in range(len(dots)) if j != i) or any(hit(box(i, best[i]), q) > 500 for j, q in enumerate(balls) if j != i) or cost[i, best[i]] > 50]
    return best, bad

@layout('priority-matrix', '三到八件事按投入和价值摆进四格，点出最先做的一件', dict(title='text', items=('list', 3, 8, dict(name='text', effort='number', value='number', pick='bool?')), headline='text', text='text?', max='number?', quadrants=('texts?', 4, 4), effort_label='text?', value_label='text?', kicker='text?'), film='q')
def priority(c, d):
    it = d['items']; mx = d.get('max') or 10; pk = [i for i, q in enumerate(it) if q.get('pick')]
    if len(pk) > 1: c.stop('only one of "items" can have "pick": true')
    for i, q in enumerate(it):
        if not (0 <= q['effort'] <= mx and 0 <= q['value'] <= mx): c.stop(f'"items[{i+1}]": effort and value must lie between 0 and {mx}'+('' if d.get('max') else ' (set "max" for another scale)'))
    k = pk[0] if pk else max(range(len(it)), key=lambda i: (it[i]['value']-it[i]['effort'], it[i]['value'])); X10 = lambda v: v/mx*10; dots = [(q['name'], min(9.55, max(.45, X10(q['effort']))), min(9.0, max(.35, X10(q['value']))), i == k) for i, q in enumerate(it)]
    Q = d.get('quadrants') or c.z(['优先推进', '重点规划', '顺手优化', '谨慎投入'], ['Do first', 'Plan ahead', 'Quick wins', 'Think twice']); qs, s1 = c.group('quadrants[{}]', Q, 300, 28, 22, 1, 400); f, ls = c.f(700), c.z(0, -.01)
    cn = corners([width(q, f, 28) for q in Q], [(104+108*x-r, 292+521*(1-y/10)-r*1.6, 104+108*x+r, 292+521*(1-y/10)+r*.4) for _, x, y, k_ in dots for r in [49 if k_ else 40]])
    for z in range(c.z(29, 28), 20, -1):                               # smaller names before a crowded board
        ln = [([q['name']] if c.zh else c.fit(f'items[{i+1}].name', q['name'], max(max(width(t, f, z, ls) for t in q['name'].split())+1, width(q['name'], f, z, ls)*.62), z, z, 3, ls=ls)[1]) for i, q in enumerate(it)]
        best, bad = place(c, dots, [(max(width(t, f, z, ls) for t in l), z*c.z(1.3, 1.16)*len(l)) for l in ln], [b for b, _ in cn])
        if not bad: break
    if bad: c.stop(f'the names {", ".join(bad)} run into each other or leave the board. Shorten them, move their scores apart, or drop one')
    xl, yl = d.get('effort_label') or c.z('实施投入', 'Effort'), d.get('value_label') or c.z('预期价值', 'Value')
    R = RECT['slab']; bl = ''.join(f'<div class="st-ball{" pick" if q[3] else ""}{" flip" if best[i] else ""}" style="--x:{q[1]:g};--y:{q[2]:g};z-index:{round(100-q[2]*10)}"><i class="rf" aria-hidden="true"></i><i class="bl" aria-hidden="true"></i>{el("p", "", J(ln[i]), "white-space:nowrap" if not c.zh else "", "" if z == c.z(29, 28) else f"font-size:{z}px")}</div>' for i, q in enumerate(dots))
    kk, s2 = c.one('kicker', d.get('kicker') or c.z('第一优先 / ', 'First priority / ')+it[k]['name'], 526, 30, 22, 2, h=80); hl, s3 = c.one('headline', d['headline'], 526, 56, 36, 3, lh=c.z(1.25, 1.16), title=True, h=170); tx, s4 = c.one('text', d['text'], 526, c.z(30, 28), 24, 4, 400, lh=1.6, h=172) if d.get('text') else ('', '')
    dec = decimals([it[k]['effort'], it[k]['value']]); fig = lambda v: el('strong', '@', f'{fmt(v, dec)}<small>/{mx:g}</small>', '' if mx <= 10 and not dec else 'font-size:104px'); la, s5 = c.group('axis label {}', [xl, yl], 250, 28, 21, 1, 400)
    duo = f'<div class="st-duo" data-max="{mx:g}"><div>{el("span", "", la[0], s5)}{fig(it[k]["effort"]).replace("@", "st-cost")}</div><div class="pick">{el("span", "", la[1], s5)}{fig(it[k]["value"]).replace("@", "st-worth")}</div></div>'
    return head(c, d)+f'<div class="st-board"><div class="st-slabs" aria-hidden="true" style="left:{R[0]}px;top:{R[1]}px;width:{R[2]}px;height:{R[3]}px;--cx:{R[4]}px;--cy:{R[5]}px"><i></i></div>{"".join(el("p", f"st-quad q{i}"+(" pick" if i == 0 else ""), q, cn[i][1], s1) for i, q in enumerate(qs))}{bl}{el("p", "st-ay", X(yl)+" ↑")}{el("p", "st-ax", X(xl)+" →")}</div><div class="st-first">{el("p", "pick", kk, s2)}{el("h3", "", hl, s3)}{el("p", "", tx, s4) if tx else ""}{duo}</div>'
