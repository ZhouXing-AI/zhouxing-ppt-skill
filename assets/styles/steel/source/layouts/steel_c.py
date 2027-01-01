# -*- coding: utf-8 -*-
"""Steel layouts 21–30: gyroscope, faders, tubes, turbine, abacus, bearing, interlocking blocks, counter, gears, cradle."""
from steel_core import *
from steel_a import block
from steel_b import crew

@layout('decision-system', '左边几样信息汇到中间，右边得出几样结论，黑底', dict(title='text', inputs=('list', 2, 4, dict(name='text', text='text?')), outputs=('list', 1, 4, dict(name='text', text='text?')), **PIC), tone='dark', film='v')
def system(c, d):
    return head(c, d)+f'<div class="st-art">{c.scene(d, "v", c.z("三个钢环转到同一个平面，中间是一颗红色的球", "Three steel rings turning into one plane around a red ball"), (600, 236, 720, 780))}</div>'+crew(c, 'inputs', d['inputs'], 470, 54, ' st-take', (350, 380))+crew(c, 'outputs', d['outputs'], 380, 54, ' st-give', (1500, 260), pick=True)

@layout('capability-radar', '三到六项评分，和目标放在同一把尺上看差多少', dict(title='text', label='text', items=('list', 3, 6, dict(name='text', now='number', target='number')), max='number?', scale='text?', lead='text?', text='text?', now_label='text?', target_label='text?'), film='f0')
def faders(c, d):
    it = d['items']; n = len(it); A, B = [q['now'] for q in it], [q['target'] for q in it]; top = max(A+B); mx = d.get('max') or next((x for x in (5, 10, 100) if top <= x), 0); w = 1150/n; f = c.f(700); dec = decimals(A+B)
    if min(A+B) < 0 or top > mx: c.stop(f'"now" and "target" must lie between 0 and the full scale ("max": {mx or "…"})')
    k = max(range(n), key=lambda i: B[i]-A[i]); b1, b2, b3 = min(c.z(38, 31), w*c.z(.166, .135)), min(72, w*.32), min(27, w*.13); nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w-10, b1, 19, 1, ls=c.z(0, -.01)); s1 = '' if s1 == f'font-size:{int(b1)}px' else s1
    nl, tl = d.get('now_label') or c.z('当前', 'Current'), d.get('target_label') or c.z('目标', 'Target'); tg, s2 = c.group('target_label', [f'{tl} {fmt(b, dec)}' for b in B], w-8, b3, 18, 1, 400); s2 = '' if s2 == f'font-size:{int(b3)}px' else s2
    td = decimals([mx/5]) if mx/5 != int(mx/5) else 0; big = 22 if mx >= 100 else 26; tz = next((q for q in range(big, 13, -1) if max(width(fmt(mx*j/5, td), c.f(700), q) for j in range(6)) <= 64), 0)
    if not tz: c.stop('the scale is too long to stand beside the faders; use a larger unit (万, 亿, k, M)')
    ticks = ''.join(f'<div style="--k:{j}">{el("span", "", fmt(mx*j/5, td), f"font-size:{tz}px" if tz < 26 else "")}</div>' for j in range(5, -1, -1))
    o = ''.join(f'<div class="st-fader{" pick" if i == k else ""}" style="--i:{i};--v:{A[i]};--t:{B[i]}"><i class="sl" aria-hidden="true"></i><i class="rl" aria-hidden="true"></i><i class="gh" aria-hidden="true"></i><i class="cp" aria-hidden="true"></i><div class="tx">{el("h3", "", nm[i], s1)}<p>{el("strong", "", fmt(A[i], dec))}{el("span", "", tg[i], s2)}</p></div></div>' for i in range(n))
    lb, s3 = c.one('label', d['label'], 700, 28, 23); sc, s8 = c.one('scale', d.get('scale') or c.z(f'{mx:g} 分制', f'out of {mx:g}'), 430, 28, 22, 1, 400); ld, s4 = c.one('lead', d.get('lead') or c.z('优先补齐：', 'Strengthen first:'), 440, 32, 24, 1, 400); nz, s5 = c.one('name', it[k]['name'], 412, 92, 40, 2, lh=1.12, ls=c.z(0, -.015), h=206, title=True); h2 = (nz.count('<br>')+1)*(int(s5[10:-2]) if s5 else 92)*(1.12 if '<br>' in nz else 1.25)
    tx, s6 = c.one('text', d['text'], 448, 30, 22, 5, 400, lh=1.6, h=684-286-45-h2-26-16) if d.get('text') else ('', ''); lab, s7 = c.group('now_label / target_label', [nl, tl], 200, 30, 22, 1, 400); z = 116
    while z > 60 and sum(max(width(fmt(v, dec), f, z, -.02), 80) for v in (A[k], B[k]))+64 > 416: z -= 2
    gz = '' if z == 116 else f'font-size:{z}px'
    return head(c, d)+f'<p class="st-what st-scale">{el("b", "", lb, s3)}{el("span", "", sc, s8)}</p><div class="st-desk" style="--n:{n};--max:{mx:g}"><i class="pl" aria-hidden="true"></i><div class="st-ticks">{ticks}</div>{o}</div><div class="st-lack">{el("p", "", ld, s4)}{el("h3", "", nz, s5, "line-height:1.12" if "<br>" in nz else "")}{el("p", "tip", tx, s6) if tx else ""}</div><div class="st-gap"><div>{el("p", "", lab[0], s7)}{el("strong", "", fmt(A[k], dec), gz)}</div><div>{el("p", "", lab[1], s7)}{el("strong", "", fmt(B[k], dec), gz)}</div></div>'

SAMPLE = [[20, 30, 10], [15, 15, 10]]      # the split of the ready-made picture; any other split is drawn by parts/motion.js when the page opens
@layout('resource-sankey', '两到三个来源流向二到四个去处，用钢管根数表示多少，黑底', dict(title='text', label='text', to=('list', 2, 4, dict(name='text', short='text?')), sources=('list', 2, 3, dict(name='text', values='numbers')), unit='text?'), tone='dark', film='q0')
def flows(c, d):
    S, T = d['sources'], d['to']; m, n = len(S), len(T); u = c.u(d['unit'] if d.get('unit') is not None else '%'); R = [q['values'] for q in S]; A = [v for r in R for v in r]; dec = decimals(A); tot = sum(A)
    for i, r in enumerate(R):
        if len(r) != n: c.stop(f'"sources[{i+1}].values" has {len(r)} entries; there are {n} entries in "to"')
        if sum(r) <= 0: c.stop(f'"sources[{i+1}]" sends nothing; leave it out')
    if min(A) < 0: c.stop('values must be 0 or more')
    if any(sum(r[j] for r in R) <= 0 for j in range(n)): c.stop('every entry of "to" must receive something; leave empty ones out')
    if u in ('%', '％') and abs(tot-100) > 1.01: c.stop(f'the shares add up to {tot:g}%, not 100%. Correct the values, or set "unit" when they are amounts')
    k = 620/tot; ctr = lambda s, gap: [226+395-(sum(s)*k+gap*(len(s)-1))/2+sum(s[:i])*k+gap*i+s[i]*k/2 for i in range(len(s))]; Ls, Rs = [sum(r) for r in R], [sum(r[j] for r in R) for j in range(n)]; gl = 92 if m < 3 else min(92, (790-24-620)/(m-1)); gr = 58 if n < 4 else min(58, (790-20-620)/(n-1)); ly, ry = ctr(Ls, gl), ctr(Rs, gr)
    lb, s0 = c.one('label', d['label'], 900, 28, 23, 1, 400); a, s1 = c.group('sources[{}].name', [q['name'] for q in S], 272, 40, 27, 1); b, s2 = c.group('to[{}].name', [q['name'] for q in T], 300, 40, 27, 1); fz = lambda t, big, w: next((z for z in range(big, 39, -2) if width(t, c.f(700), z, -.02)+width(u, c.f(700), z*.46, -.02)+.04*z <= w), 0)
    z1, z2 = min(fz(fmt(v, dec), 104, 276) for v in Ls), min(fz(fmt(v, dec), 92, 306) for v in Rs)
    if not z1 or not z2: c.stop('the totals are too long; use a larger unit (万, 亿, k, M)')
    sh = [q.get('short') or q['name'] for q in T]; two = m == 3 and n > 2; ps, s3 = c.group('to[{}].short', [f'{sh[j]} {fmt(v, dec)}{u}' for r in R for j, v in enumerate(r)], 146 if two else 274, 26 if two else 28, 20, 1, 400); big = lambda v, z, b0: el('strong', '', X(fmt(v, dec))+(f'<span>{X(u)}</span>' if u else ''), '' if z == b0 else f'font-size:{z}px')
    o = ''.join(f'<div class="st-from{" pick" if i == 0 else ""}{" two" if two else ""}" style="--y:{ly[i]:.0f}px">{el("h3", "", a[i], s1)}{big(Ls[i], z1, 104)}{"".join(el("p", "", ps[i*n+j], s3) for j in range(n))}</div>' for i in range(m))+''.join(f'<div class="st-to" style="--y:{ry[j]:.0f}px">{el("h3", "", b[j], s2)}{big(Rs[j], z2, 92)}</div>' for j in range(n))
    return head(c, d)+f'<p class="st-what st-scale">{el("span", "", lb, s0)}</p><img class="st-rods" src="{c.img("rods")}"{"" if R == SAMPLE else " data-draw=1"} alt="{c.z("钢管从左边的来源弯向右边的去处，根数对应比例", "Steel tubes bend from the sources to where the effort goes; the number of tubes shows each share")}" draggable="false">{o}'

@layout('red-statement', '整页一句号召，红底', dict(title='text', note='text?', **PIC), tone='red', film='c')
def red(c, d):
    art = f'<div class="st-art">{c.scene(d, "c", c.z("银色涡轮", "Silver turbine"), (1010, 90, 810, 860))}</div>'; lh = c.z(1.2, 1.1)
    if c.zh: return block(c, d, 806, 146, 830, {(2, 146): (306, 690)}, 34, art, 4)
    z, ln = tall(c, d, lambda a, b: 806, 148, 84, lh); h = len(ln)*z*lh; same = (len(ln), z) == (3, 148); a = 226 if same else max(110, 530-(h+44+90)/2); o = el('h2', 'st-title', spans(ln), '' if same else f'top:{a:.0f}px', '' if z == 148 else f'font-size:{z}px')
    if d.get('note'): t, s = c.one('note', d['note'], 830, 36, 28, 4, 400, lh=1.5); o += el('p', 'st-note', t, '' if same else f'top:{a+h+44:.0f}px', s)
    return o+art

@layout('feedback-distribution', '三到七项反馈，每项分成两到三种态度，合计 100%', dict(title='text', label='text', kinds=('texts', 2, 3), items=('list', 3, 7, dict(name='text', values='numbers')), lead='text?', text='text?'), film='i0')
def abacus(c, d):
    it, K = d['items'], d['kinds']; n, m = len(it), len(K); f = c.f(700); ls = c.z(0, -.01)
    for i, q in enumerate(it):
        if len(q['values']) != m: c.stop(f'"items[{i+1}].values" has {len(q["values"])} entries; "kinds" has {m}')
        if min(q['values']) < 0 or abs(sum(q['values'])-100) > 1.01: c.stop(f'"items[{i+1}].values" must be percentages that add up to 100; they add up to {sum(q["values"]):g}')
    dec = decimals([v for q in it for v in q['values']]); k = max(range(n), key=lambda i: it[i]['values'][-1]); z0 = min(1, 643/n/128); kk = (('st', 'dk', 'rd') if m == 3 else ('st', 'rd')); lw = max(width(q['name'], f, 30*z0, ls) for q in it)
    first = min(q['values'][0] for q in it)*11.4
    if lw+20+width('88%', f, 36*z0) > max(first, 330): c.stop(f'the names of "items" are too long for the rods; keep them to about {c.z(6, 16)} characters')
    def beads(q):
        o = ''; a = 0; s = sum(q['values'])
        for g, v in enumerate(q['values']): p = v/s*100; o += f'<div class="st-bd {kk[g]}{"" if v > 0 else " none"}" style="--a:{r2(a)};--g:{g+(m == 2 and g == 1)};--v:{r2(p)};--c:{max(1, round(p/2))}"><i aria-hidden="true"></i>{el("strong", "", X(fmt(v, dec))+"<span>%</span>")}</div>'; a += p
        return o
    ld, s1 = c.one('lead', d.get('lead') or c.z('优先关注', 'Priority'), 384, 32, 23, 1, 400); nm, s2 = c.one('name', it[k]['name'], 386, c.z(78, 68), 36, 2, lh=1.12, ls=c.z(0, -.015), title=True); tx, s3 = c.one('text', d.get('text') or c.z('是'+K[-1], K[-1].lower()), 390, 32, 22, 2, 400, lh=1.4); num, s4 = c.big('share', fmt(it[k]['values'][-1], dec), '%', 392, 232, 130, .42, .06, -.04)
    lab, s5 = c.group('kinds[{}]', K, 304, 28, 21, 1, 400); lb, s6 = c.one('label', d['label'], 420, 28, 21)
    fig = f'<div class="st-pct"{st("bottom:50px" if "<br>" in tx else "")}>{el("strong", "", num, s4)}{el("p", "", tx, s3)}</div>'
    rows = ''.join(f'<div class="st-line{" pick" if i == k else ""}" style="--i:{i}"><i class="rod" aria-hidden="true"></i>{el("h3", "", X(q["name"]))}{beads(q)}</div>' for i, q in enumerate(it))
    key = ''.join(f'<span class="{kk[i]}"><i aria-hidden="true"></i>{el("span", "", x, s5)}</span>' for i, x in enumerate(lab))
    return head(c, d)+f'<div class="st-pick">{el("p", "", ld, s1)}{el("h3", "", nm, s2, "line-height:1.14" if "<br>" in nm else "")}</div>{fig}<div class="st-kinds">{el("b", "", lb, s6)}{key}</div><div class="st-aba" style="--n:{n}"><i class="fr" aria-hidden="true"></i><div class="in">{rows}</div></div>'

ANGLE = {3: (180, -45, 45), 4: (-135, -45, 45, 135), 5: (180, -135, -45, 45, 135), 6: (180, -135, -45, 0, 45, 135)}      # names stand at these places only, clear of the title and the page edge
@layout('learning-loop', '三到六步转圈的循环，右边是每一圈留下的东西，黑底', dict(title='text', center='text', stages=('list', 3, 6, dict(name='text', text='text?')), list_title='text?', items=('list?', 2, 4, dict(name='text', text='text?'))), tone='dark', film='h0')
def loop(c, d):
    S = d['stages']; n = len(S); AN = ANGLE[n]; sh = 180 in AN; room = lambda a: {180: 184 if sh else 178, 0: 210}.get(a, (292 if sh else 254) if abs(a) > 90 else (330 if not sh else 290)); W = [room(a) for a in AN]
    nm, s1 = c.group('stages[{}].name', [q['name'] for q in S], W, 56, 32, 1, lh=1.25); tx, s2 = c.group('stages[{}].text', [q.get('text') for q in S], W, 28, 20, 2, 400, lh=1.4); ce, s3 = c.one('center', d['center'], 226, c.z(58, 40), 28, 3, lh=1.22, ls=c.z(0, -.01), title=True, h=200)
    o = ''.join(f'<article class="st-stop{" pick" if i == 0 else ""}{" l" if abs(AN[i]) > 90 else ""}" style="--a:{AN[i]}deg">{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</article>' for i in range(n))
    balls = ''.join(f'<div class="bl{" rd" if k == 0 else ""}" style="--k:{k}"><i></i></div>' for k in range(12))
    bear = f'<div class="st-bear" style="--a0:{AN[0]}deg{";--sh:60px" if sh else ""}{"" if d.get("items") else ";--sh:354px"}"><div class="wh" aria-hidden="true"><i class="fl"></i><div class="orb">{balls}</div><i class="sh"></i><i class="rg"></i></div>{el("div", "core", ce, s3)}{o}</div>'; it = d.get('items') or []
    if not it: return head(c, d)+bear
    lt, s4 = c.one('list_title', d.get('list_title') or c.z('每一轮留下', 'What each round leaves'), 560, 32, 24, 1, 400); a, s5 = c.group('items[{}].name', [q['name'] for q in it], 396, c.z(54, 48), 32, 2, lh=1.25, ls=c.z(0, -.01), h=136 if len(it) < 4 else 72); b, s6 = c.group('items[{}].text', [q.get('text') for q in it], 396, c.z(30, 28), 21, 2 if len(it) < 4 else 1, 400, lh=1.4)
    return head(c, d)+bear+f'<div class="st-trace">{el("h3", "", lt, s4)}'+''.join(f'<article><i aria-hidden="true"></i><div>{el("h4", "", x, s5)}{el("p", "", y, s6) if y else ""}</div></article>' for x, y in zip(a, b))+'</div>'

@layout('handover-criteria', '左边一张大图，右边两到四条标准或要点', dict(title='text', items=('list', 2, 4, dict(name='text', text='text?')), **PIC), film='j')
def handover(c, d):
    it = d['items']; n = len(it); hh = (702-(n-1)*30)/n; a, s1 = c.group('items[{}].name', [q['name'] for q in it], 526, 60, 34, 2, lh=1.25, ls=c.z(0, -.015), h=hh*.5); b, s2 = c.group('items[{}].text', [q.get('text') for q in it], 526, c.z(31, 29), 21, 4, 400, lh=c.z(1.6, 1.55), h=hh*.55)
    return head(c, d)+f'<div class="st-art">{c.scene(d, "j", c.z("一块红漆钢件严丝合缝地嵌进银色钢块", "A red steel piece fits tightly into a silver block"), (104, 262, 1090, 730))}</div><div class="st-own">'+''.join(f'<article data-at="{900+i*260}">{el("h3", "", x, s1)}{el("p", "", y, s2) if y else ""}</article>' for i, (x, y) in enumerate(zip(a, b)))+'</div>'

@layout('outcome-summary', '两到四个成果数字，各带起始值和变化', dict(title='text', items=('list', 2, 4, dict(name='text', value='number', unit='text?', before='text?', change='text?')), before_label='text?'), film='m0')
def counters(c, d):
    it = d['items']; n = len(it); cw = 1712/n; f = c.f(700); bz = ''.join(f'<b class="{k}"></b>' for k in ('sd', 't', 'b', 'l', 'r', 'tl', 'tr', 'bl', 'br')); o = ''; w = cw-84; b1 = min(46, cw*.088); ls = c.z(0, -.01)
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, b1, 26, 1, ls=ls); ch, s2 = c.group('items[{}].change', [q.get('change') for q in it], w, b1, 24, 1, ls=ls); s1, s2 = ('' if s == f'font-size:{int(b1)}px' else s for s in (s1, s2)); bl = d.get('before_label') or c.z('起始', 'From')
    same = 60                                                        # units of one page share one size
    for last in (0, 1):
     if last: o = ''
     for i, q in enumerate(it):
        v = q['value']; t = f'{v:g}' if not isinstance(v, float) or v == int(v) and '.' not in str(v) else str(v); u = q.get('unit') or ''; a, _, z = t.partition('.'); t = f'{int(a):,}'+('.'+z if z else ''); g = sum(x.isdigit() for x in t); dot = t.count('.')+t.count(',')
        if v < 0: c.stop(f'"items[{i+1}].value" may not be negative; write the size of the change in "change"')
        if g > 5: c.stop(f'"items[{i+1}].value" {t} needs {g} wheels; five fit. Use a larger unit (万, 亿, k, M)')
        cap = min(172, (cw-272)/2); best = next((b for lo in (47, 35) for b in [max((round(min(cap, (cw-116-(width(u, f, z) if u else 0))/(g+dot*.3)), 1), z) for z in range(max(same, lo+1), lo, -1))] if b[0] >= (72 if lo > 40 else 0))); dw, uz = best; same = min(same, uz) if u else same; dt = min(40, dw*.3); own = '' if abs(dw-min(cap, (cw-232-dot*40)/g)) < .6 and dt == 40 else f'--dw:{dw}px;--dt:{dt:.0f}px'
        if dw < 46: c.stop(f'{n} counters with {g} digits do not fit; use fewer counters or a larger unit')
        wh = ''.join(f'<i class="dt">{x}</i>' if x in '.,' else f'<i data-a="{(int(x)+9)%10}" data-b="{(int(x)+1)%10}">{x}</i>' for x in t)
        bf = f'<p class="was">{el("span", "", X(bl))} {el("b", "", X(q["before"]))}</p>' if q.get('before') else '<p class="was" aria-hidden="true">\u00a0</p>' if q.get('change') and any(x.get('before') for x in it) else ''
        if q.get('before') and width(f'{bl} {q["before"]}', c.f(400), 32) > w: c.stop(f'"items[{i+1}].before" is too long')
        o += f'<article class="st-count" style="--i:{i};--c:{g};--dot:{dot}{";"+own if own else ""}">{el("strong", "st-digits", wh)}{el("span", "st-unit", X(u), "" if uz == 60 else f"font-size:{uz}px") if u else ""}<i class="wn" aria-hidden="true">{bz}</i>{el("h3", "", nm[i], s1)}{bf}{el("p", "up", ch[i], s2) if ch[i] else ""}</article>'
    return head(c, d)+f'<div class="st-odo" style="--n:{n}"><i class="pl" aria-hidden="true"></i>{o}</div>'

@layout('next-action-roadmap', '三步接着做，一步带动一步，黑底', dict(title='text', note='text?', items=('list', 3, 3, dict(when='text', name='text', text='text?'))), tone='dark', film='x')
def gears(c, d):
    it = d['items']; W = (500, 600, 520); a, s0 = c.group('items[{}].when', [q['when'] for q in it], W, 32, 24, 1, 400); b, s1 = c.group('items[{}].name', [q['name'] for q in it], W, 64, 38, 1, lh=1.25, ls=c.z(0, -.015)); t, s2 = c.group('items[{}].text', [q.get('text') for q in it], W, c.z(30, 28), 22, 2, 400, lh=1.5)
    o = ''
    if d.get('note'): x, s = c.one('note', d['note'], 1100, c.z(30, 28), 24, 1, 400); o = el('p', 'st-lead', x, 'top:226px', s)
    l, tp, w, h = RECT['x']; c.films.append('x')
    return head(c, d)+o+f'<div class="st-art"><img class="st-scene" style="left:{l}px;top:{tp}px;width:{w}px;height:{h}px" src="{c.img("still_x")}" alt="{c.z("三个咬合的齿轮：小的红齿轮带动中间的，再带动最大的", "Three meshed gears: the small red one drives the middle one, which drives the largest")}" draggable="false"></div>'+''.join(f'<article class="st-go{" pick" if i == 0 else ""}" data-at="{700+i*320}" style="left:{(104, 640, 1330)[i]}px;bottom:{(382, 487, 592)[i]}px">{el("p", "when", a[i], s0)}{el("h3", "", b[i], s1)}{el("p", "", t[i], s2) if t[i] else ""}</article>' for i in range(3))

@layout('closing', '结尾：一句收束和致谢', dict(title='text', note='text?', **PIC), film='z')
def closing(c, d):
    art = f'<div class="st-art">{c.scene(d, "z", c.z("牛顿摆：四颗钢球静止，一颗红球抬在右边，正要落下来", "Newton’s cradle: four steel balls at rest, one red ball raised on the right, about to drop"), (1010, 90, 810, 860))}</div>'
    return block(c, d, 735 if c.zh else 750, c.z(146, 122), 800, {(2, 146): (306, 690)} if c.zh else {(2, 122): (344, 690)}, 34, art)
