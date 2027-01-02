# -*- coding: utf-8 -*-
"""Joinery layouts 1–10: cover, steps, before/after beams, trend, shares, 2×2, schedule, where time was saved, scores, matrix."""
import math
from joinery_core import *
T, S = F('text', '标题'), F('text', '标题下一行说明', opt=True)
CHAIRS = [('chair-parts', '一套零件', 'A kit of parts'), ('chair-frame', '拼好的木架', 'The frame'), ('chair-seat', '装上坐板', 'Seat in place'), ('chair-full', '完成的椅子', 'The finished chair')]

def slot(c, name, pic, label, own, field, page):
    """The picture place: the theme's own chair, or a picture of the user's."""
    st = ''
    if own:
        (src, w, h, shade), i, al = c.art(field, own), 'own', label; W, H, mid = {'cover': (1090, 940, .5), 'closing': (900, 900, .5)}.get(page, (440, 400, 0)); w, h = (w, h) if w else (W, H); k = min(W/w, H/h)
        st = '' if shade else f' style="--ow:{w*k:.0f}px;--ob:{(H-h*k)*mid:.0f}px"'      # the soft shadow it stands on, unless the picture has one
    else: src, i, al = f'data:image/webp;base64,@@zx:b64:source/media/{pic}.webp@@', name, label
    return f'<div data-artwork-slot="{page}" data-artwork-id="{i}" data-artwork-default="{name}" data-artwork-label="{E(label)}"{st}><img src="{src}" alt="{E(al)}" draggable="false"></div>'
def giant(c, p, cls, base, small, w, name, pic, label, page, w2=600):
    size, ln = c.big('title', p['title'], w, base, small, 4, 742, 1.16)
    o = f'<h1 class="as-title"{ED}'+(f' style="font-size:{size:g}px;line-height:1.16"' if size < base else '')+'>'+''.join(f'<span>{E(q)}</span>' for q in ln)+'</h1>'
    if p.get('sub'):
        z, l2 = c.para('sub', c.fill('sub', p['sub']), 'sans4', 34, w2, 2, 30, .02 if c.zh else .002); st = [f'font-size:{z}px'] if z < 34 else []; o += f'\n <p class="as-lead"{ED}'+(f' style="{";".join(st)}"' if st else '')+'>'+'<br>'.join(map(E, l2))+'</p>'
    return o+'\n <div class="as-art">'+slot(c, name, pic, label, p.get('art'), 'art', page)+'</div>'

@layout('cover', '封面：散开的木椅，左边大标题', 'as-cover', title=F('text', '大标题，1–4 行，用 \\n 断行'), sub=F('text', '左下角一两行说明', opt=True), art=F('art', '换成自己的图，不写就是主题的木椅', opt=True))
def cover(c, p): return giant(c, p, 'as-cover', c.z(158, 114), c.z(84, 76), 650, 'chair-exploded', 'cover', c.z('拆开的木椅', 'A wooden chair taken apart'), 'cover')
@layout('closing', '结尾：同一把椅子装好了，左边一句收尾的话', 'as-ready', title=F('text', '收尾的话，1–4 行，用 \\n 断行'), sub=F('text', '左下角一两行说明', opt=True), art=F('art', '换成自己的图，不写就是装好的木椅', opt=True))
def closing(c, p): return giant(c, p, 'as-ready', c.z(158, 150), c.z(84, 76), 760, 'chair-ready', 'ready', c.z('装好的木椅', 'The chair, assembled'), 'closing', 700)

@layout('steps-up', '2–5 步往上走的台阶：阶段、成长、由浅入深', 'as-steps', title=F('text', '标题，最多两行'), sub=F('text', '说明，最多两行', opt=True), items=F('list', '每一级台阶，从左到右', 2, 5, dict(name=F('text', '这一步叫什么'), text=F('text', '一两行说明', opt=True), art=F('art', '台阶上放自己的图，不写就是一步步装起来的椅子', opt=True))))
def steps_up(c, p):
    I = p['items']; n = len(I); L, M, R = (112, 36, 24) if n == 5 else (112, 64, 36); own = [bool(q.get('art')) for q in I]
    if any(own) and not all(own): c.stop('"items": give every step its own "art", or none of them')
    if n == 5 and not all(own): c.stop('"items" has 5 steps, but the chair comes together in 4. Give all five steps a picture of your own ("art"), or use 2–4 steps, or the layout "workbench"')
    o = c.head2(p, c.z(92, 72), (lambda i: 644 if i or c.zh else 718) if n < 4 else 760, 590); pick = {2: (0, 3), 3: (0, 2, 3), 4: (0, 1, 2, 3)}.get(n)
    o += '\n <div class="as-stairs">'; F2 = ('parts', 'frame', 'seat', 'full')
    for i, q in enumerate(I):
        w = 1920/n-(L if i == 0 else M)-(112 if i == n-1 else R); hs = 38 if n == 5 else 44
        z = c.room(f'items[{i+1}].name', q['name'], 'serif7', hs, w, 34); tx = ''
        if q.get('text'): tx = '<br>'.join(map(E, c.para(f'items[{i+1}].text', q['text'], 'sans4', 28, w, 2, ls=.01)[1]))
        k = pick[i] if pick else 0; name, zh, en = CHAIRS[k]; name = 'chair-parts' if k == 0 else 'chair-seat' if k == 2 else name
        o += f'<article class="as-stair"><div class="as-fig">{slot(c, name, F2[k], q["name"] if q.get("art") else c.z(zh, en), q.get("art"), f"items[{i+1}].art", f"step-{i+1}")}</div><div class="as-cap"><h2{ED}'+(f' style="font-size:{z:g}px"' if z < hs else '')+f'>{E(q["name"])}</h2>'+(f'<p{ED}>{tx}</p>' if tx else '')+'</div></article>'
    return o+'</div>'

@layout('beams', '2–5 项前后对比，数越小越好（用时、成本、出错）：整根木梁是之前，红段是现在', 'as-chart', title=F('text', '标题，最多两行'), sub=S, before=F('text', '“之前”怎么叫，如 重组前'), after=F('text', '“现在”怎么叫，如 重组后'), unit=F('text', '单位', opt=True), items=F('list', '每一项', 2, 5, dict(name=F('text', '名称'), before=F('num', '之前的数', 0), after=F('num', '现在的数', 0))), total=F('text', '右上角大数字上面的话，如 平均用时；数字自动算（{total}）'))
def beams(c, p):
    I = p['items']; n = len(I); a, b = sum(q['after'] for q in I), sum(q['before'] for q in I)
    if not b: c.stop('"before" is 0 everywhere; there is nothing to compare')
    rate = r0((a/b-1)*100); c.facts['total'] = f'{abs(rate)}%'; txt = f'{sign(rate)}'; bw = width(txt, 'serif6', 300, -.05)+width('%', 'serif6', 150)+24
    for i, q in enumerate(I):
        if q['before'] < q['after']: c.notes.append(f'"{q["name"]}" went up ({num(q["before"])} → {num(q["after"])}); its beam is drawn without the light part')
    c.room('total', p['total'], 'sans4', 32, 620); o = c.head2(p, 96, min(1000, 1696-bw-60), min(1000, 1696-bw-60), 'h2' if n > 1 else 'h1'); mx = max(max(q['before'], q['after']) for q in I); u = c.z(0, 0); first = next((i for i, q in enumerate(I) if q['after'] < q['before']), None)
    z = min(1, 597/(n*149)); unit = p.get('unit') or ''; c.room('unit', unit, 'sans5', c.z(26, 28), 130) if unit else 0; small = f'<small>{E(unit)}</small>' if unit else ''
    pitch = (588-140*z)/(n-1); uu = 1e9
    for i, q in enumerate(I):
        uu = min(uu, (1696/z-80-max(56, 28*len(num(q['before']))))/max(1, q['before'], q['after']))
    at = min(range(n), key=lambda i: I[i]['before'])          # the unit is written once, on the shortest beam
    at = 0 if (1696/z-80-width(num(I[0]['before'])+unit, 'serif7', 46)) > I[0]['before']*uu else at
    o += f'\n <aside class="as-sum"><p{ED}>{E(p["total"])}</p><div class="as-big"{ED}>{txt}<span>%</span></div></aside>\n <div class="as-beams" style="--u:51">'
    for i, q in enumerate(I):
        A = q['after']*uu; t = width(num(q['after']), 'serif7', 46)+(width(unit, 'sans5', 28)+16 if unit and i == at else 0)
        if A < t+34: c.stop(f'"items[{i+1}].after" is {num(q["after"])}, too short a beam next to {num(mx)} to carry its number. Use the layout "racetrack" for these items (3–7 of them), or leave this one out')
        c.room(f'items[{i+1}].name', q['name'], 'sans6', 30, 560)
        o += f'<div class="as-beam" style="--a:{num(q["after"])};--b:{num(q["before"])}"><p class="as-name"{ED}>{E(q["name"])}</p>'+(f'<p class="as-key-label after"{ED}>{E(c.room("after", p["after"], "sans4", 28, 260) and p["after"])}</p><p class="as-key-label before"{ED}>{E(c.room("before", p["before"], "sans4", 28, 260) and p["before"])}</p>' if i == first else '')
        o += f'<div class="as-wood" aria-hidden="true"><b class="red"><i></i><i></i></b><b class="pale"><i></i><i></i></b></div><div class="as-after"{ED}>{num(q["after"])}{small if i == at else ""}</div><div class="as-before"{ED}>{num(q["before"])}{small if i == at else ""}</div></div>'
    return o+'</div>'

@layout('trend', '3–8 个时间点的走势：红木条被木板顶弯，最后一个数最大', 'as-trail', title=F('text', '标题，最多两行'), sub=F('text', '说明，最多两行', opt=True), unit=F('text', '单位，如 %', opt=True), goal=F('num', '目标线的数', 0, opt=True), goal_text=F('text', '目标线上的字，如 阶段目标 80%', opt=True), items=F('list', '每个时间点，先后顺序', 3, 8, dict(name=F('text', '时间点'), value=F('num', '数', 0), note=F('text', '数下面的小字，只给一两个点写；最后一个点写这个数是什么', opt=True))))
def trend(c, p):
    I = p['items']; n = len(I); step = 1448/(n-1); unit = p.get('unit') or ''; o = c.head2(p, c.z(92, 86), 720, 600); g = p.get('goal'); mx = max(q['value'] for q in I)
    if mx <= 0: c.stop('every value is 0')
    if unit: c.room('unit', unit, 'serif7', 28, 90)
    if p.get('goal_text') and g is None: c.stop('"goal_text" needs "goal", the number the line stands at')
    if g is not None and g > mx*1.35: c.stop(f'"goal" is {num(g)}, far above the highest value {num(mx)}; the line would leave the picture. Leave "goal" out and say it in "sub"')
    if g is not None and not p.get('goal_text'): p['goal_text'] = c.z('目标 ', 'Target ')+num(g)+unit
    c.facts.update(first=num(I[0]['value'])+unit, last=num(I[-1]['value'])+unit, change=sign(I[-1]['value']-I[0]['value'])+unit)
    o += f'\n <div class="as-bend" style="--goal:{num(g or 0)}"><img class="as-bend-art" src="{GIF}" data-key="" alt="{E(joint([q["name"]+" "+num(q["value"])+unit for q in I], c.zh))}" draggable="false">'
    if g is not None: c.room('goal_text', p['goal_text'], 'sans4', 28, 330); o += f'<p class="as-goal"{ED}>{E(p["goal_text"])}</p>'
    for i, q in enumerate(I):
        last = i == n-1; c.room(f'items[{i+1}].name', q['name'], 'sans4', 28, step-18, why=f' with {n} points'); c.room(f'items[{i+1}].value', num(q['value'])+unit, 'serif7', 46, 520 if last else step-10)
        if q.get('note'): c.room(f'items[{i+1}].note', q['note'], 'sans5', 32 if last else 28, 620 if last else step-14)
        if last and width(num(q['value']), 'serif6', 230, -.045)+width(unit, 'serif6', 115) > 900: c.stop(f'the last value {num(q["value"])}{unit} is too long for the big figure; use a larger unit (for example 1.2 with "万")')
        o += f'<div class="as-pt{" last" if last else ""}" style="--v:{num(q["value"])}"><b{ED}>{num(q["value"])}'+(f'<span>{E(unit)}</span>' if unit else '')+'</b>'+(f'<small{ED}>{E(q["note"])}</small>' if q.get('note') else '')+f'<p{ED}>{E(q["name"])}</p></div>'
    return o+'</div>'

def shares(c, I, field='items', least=0):
    """Shares that add up to 100 stay as written; other amounts are turned into whole percentages that add up to 100."""
    V = [q['value'] for q in I]; t = sum(V)
    if t <= 0: c.stop(f'"{field}": every value is 0')
    if abs(t-100) > .6 and 88 <= t <= 112 and all(v <= 100 for v in V): c.stop(f'"{field}": the values add up to {num(t)}. Shares must add up to 100')
    if abs(t-100) > .6:
        W = [v/t*100 for v in V]; K = [int(w+1e-9) for w in W]
        for i in sorted(range(len(W)), key=lambda i: K[i]-W[i])[:int(round(100-sum(K)))]: K[i] += 1
        c.notes.append('values turned into percentages: '+', '.join(f'{q["name"]} {k}%' for q, k in zip(I, K))); V = K
    for q, v in zip(I, V):
        if v < least: c.stop(f'"{field}": "{q["name"]}" is only {num(v)}%, too small to show here. Merge the smallest ones into "{c.z("其他", "Other")}"'+(', or use the "cabinet" layout, which shows shares down to 2.5%' if least == 6 else ''))
    return V
@layout('round-table', '2–5 份怎么分：时间、预算、人手的占比，桌面按比例拼成', 'as-split', title=F('text', '标题，最多两行'), sub=F('text', '说明，最多两行', opt=True), hot=F('text', '哪一份刷成红色（写它的 name），不写就是最大的那份', opt=True), items=F('list', '每一份', 2, 5, dict(name=F('text', '名称'), value=F('num', '占比；写数量也行，会自动换算成百分比', 0), text=F('text', '一两行说明，5 份时只能一行', opt=True))))
def round_table(c, p):
    I = p['items']; n = len(I); V = shares(c, I, least=6); k = c.hot('hot', p, I, max(range(n), key=lambda i: (V[i], -i))); o = c.head2(p, c.z(92, 76), lambda i: 590 if i else 726 if not c.zh else 640, 530); M = ('red', 'blue', 'wood', 'ivory', 'wal'); C = [M[(i-k) % n] for i in range(n)]
    big = max(zip(V, I), key=lambda t: t[0]); c.facts.update(top=big[1]['name'], top_value=num(big[0])+'%'); hs = {4: 38, 5: 34}.get(n, 44); a = b = ''
    for i, (q, v) in enumerate(zip(I, V)):
        c.room(f'items[{i+1}].name', q['name'], 'serif7', hs, 430)
        t = '<br>'.join(map(E, c.para(f'items[{i+1}].text', q['text'], 'sans4', 28, 440, 1 if n == 5 else 2)[1])) if q.get('text') else ''
        a += f'<article class="{C[i]}"><i aria-hidden="true"></i><h2{ED}>{E(q["name"])}</h2>'+(f'<p{ED}>{t}</p>' if t else '')+'</article>'; b += f'<div class="as-share" data-m="{C[i]}" style="--v:{num(v)}"><b{ED}>{num(v)}<span>%</span></b><em aria-hidden="true">{E(q["name"])}</em></div>'
    return o+f'\n <div class="as-list">{a}</div>\n <div class="as-table"><img src="data:image/webp;base64,@@zx:b64:source/media/table.webp@@" alt="{E(joint([q["name"]+" "+num(v)+"%" for q, v in zip(I, V)], c.zh))}" draggable="false"><div class="as-tops" aria-hidden="true"></div><svg class="as-seams" viewBox="0 0 1400 1080" fill="none" aria-hidden="true"></svg>{b}</div>'

@layout('tray', '把 3–10 件事放进四个格子：投入和收益、紧急和重要', 'as-sort', title=T, sub=S, x=F('text', '横轴叫什么，如 投入'), y=F('text', '纵轴叫什么，如 收益'), cells=F('texts', '四个格子的名字：左上（红）、右上（蓝）、左下、右下', 4, 4), low=F('text', '轴的低端，不写是 低', opt=True), high=F('text', '轴的高端，不写是 高', opt=True), items=F('list', '每件事', 3, 10, dict(name=F('text', '名称'), x=F('num', '横轴 0–10，5 是中线', 0, 10), y=F('num', '纵轴 0–10，5 是中线', 0, 10))))
def tray(c, p):
    lo, hi = p.get('low') or c.z('低', 'Low'), p.get('high') or c.z('高', 'High'); o = c.head(p, 'h2'); [c.room(k, v, 'sans4', 28, 100) for k, v in (('low', lo), ('high', hi))]; yl = c.para('y', p['y'], 'sans6', 28, c.z(58, 100), c.z(4, 3), why=' beside the tray')[1]; I = p['items']
    c.room('x', p['x'].replace('\n', ''), 'sans6', 28, 900); [c.room(f'cells[{i+1}]', q, 'serif7', 40, 470) for i, q in enumerate(p['cells'])]; box = {}
    for i, q in enumerate(I): c.room(f'items[{i+1}].name', q['name'], 'sans6', 28, 204 if c.zh else 238); box.setdefault((q['x'] > 5, q['y'] >= 5), []).append(q)
    for (R, U), L in box.items():
        if len(L) > 4: c.stop(f'{len(L)} entries land in the cell "{p["cells"][(0 if U else 2)+(1 if R else 0)]}"; 4 fit. Move the weaker ones to another page or drop them')
    spread(c, I); c.facts.update(first=c.z('、', ', ').join(q['name'] for q in box.get((False, True), [])))
    o += f'\n <div class="as-axis v"><b{ED}>{"<br>".join(map(E, yl))}</b><p class="hi"{ED}>{E(hi)}</p><p class="lo"{ED}>{E(lo)}</p></div>\n <div class="as-tray"><img src="data:image/webp;base64,@@zx:b64:source/media/tray.webp@@" alt="{E(joint([q+c.z("：", ": ")+c.z("、", ", ").join(t["name"] for t in I if (0 if t["y"] >= 5 else 2)+(1 if t["x"] > 5 else 0) == i) for i, q in enumerate(p["cells"])], c.zh))}" draggable="false">'
    o += ''.join(f'<p class="as-cell {k}"{ED}>{E(q)}</p>' for k, q in zip('abcd', p['cells']))+''.join(f'<div class="as-tile" style="--e:{num(q["x"])};--b:{num(q["y"])}"><span{ED}>{E(q["name"])}</span></div>' for q in I)
    return o+f'</div>\n <div class="as-axis h"><b{ED}>{E(p["x"])}</b><p class="lo"{ED}>{E(lo)}</p><p class="hi"{ED}>{E(hi)}</p></div>'
def spread(c, I):
    """Two name plates must not overlap: where two entries of one cell sit too close, they are nudged apart (order kept)."""
    W, H = c.z(1.45, 1.65), 1.75
    for _ in range(40):
        moved = False
        for i, a in enumerate(I):
            for b in I[i+1:]:
                if (a['x'] > 5) != (b['x'] > 5) or (a['y'] >= 5) != (b['y'] >= 5): continue
                dx, dy = b['x']-a['x'], b['y']-a['y']
                if abs(dx) >= W or abs(dy) >= H: continue
                moved = True; L, R = (5.75, 9.3) if a['x'] > 5 else (.75, 4.25); B, U = (5.7, 8.4) if a['y'] >= 5 else (.7, 3.4); sx = 1 if dx >= 0 else -1; sy = 1 if dy >= 0 else -1
                if (H-abs(dy))/H < (W-abs(dx))/W: q = (H-abs(dy))/2+.03; a['y'], b['y'] = clamp(B, a['y']-sy*q, U), clamp(B, b['y']+sy*q, U)
                else: q = (W-abs(dx))/2+.03; a['x'], b['x'] = clamp(L, a['x']-sx*q, R), clamp(L, b['x']+sx*q, R)
        if not moved: return

@layout('schedule', '3–7 件事的排期，木料从左下往右上搭：项目计划、里程碑', 'as-plan', title=F('text', '标题，最多两行'), sub=F('text', '说明，最多两行', opt=True), periods=F('texts', '底下木板上的时间格，如 第 1 周、第 2 周……', 3, 12), unit=F('text', '一格是什么，用来写时长，如 周、个月；英文写成 wk/wks'), hot=F('text', '哪一件刷成红色（写它的 name），不写就是最长的那件', opt=True), items=F('list', '每件事，从先到后', 3, 7, dict(name=F('text', '名称'), start=F('num', '从第几格开始，第一格是 1'), end=F('num', '到第几格结束，含这一格'))), milestone=F('text', '小旗上的字，如 方向确认', opt=True), after=F('num', '小旗插在第几格之后', opt=True))
def schedule(c, p):
    I = p['items'] = sorted(p['items'], key=lambda q: (q['start'], q['end'])); n, N = len(I), len(p['periods']); u = 1624/N; h = min(150, 640/n); flat = h < 112; sx = 46.8*h/127.8; p['unit'] = {'月': '个月', '日': '天', '号': '天'}.get(p['unit'].strip(), p['unit']); one, _, many = p['unit'].partition('/'); many = many or one
    [c.room(f'periods[{i+1}]', q, 'sans5', 28, u-10, why=f' with {N} periods') for i, q in enumerate(p['periods'])]; X = lambda v: 126+v*(1624-14-max(0, sx-58))/N; top = []
    for i, q in enumerate(I):
        if not 1 <= q['start'] <= q['end'] <= N: c.stop(f'"items[{i+1}]" ("{q["name"]}") runs from {num(q["start"])} to {num(q["end"])}; it must start at 1 or later, end no later than {N} and not end before it starts')
        q['d'] = q['end']-q['start']+1; top.append((920-(i+1)*h-35.57*h/127.8-8, X(q['start']-1)))
    k = c.hot('hot', p, I, max(range(n), key=lambda i: (I[i]['d'], -i))); fl = p.get('milestone')
    if fl and p.get('after') is None or p.get('after') is not None and not fl: c.stop('"milestone" and "after" go together: the words on the flag and the period it stands behind')
    if fl and not 1 <= p['after'] < N: c.stop(f'"after" is {num(p["after"])}; the flag stands behind a period from 1 to {N-1}')
    if fl:      # the flag must stand in the open, not behind a plank
        s7 = h/127.8; fw = 34+46+width(fl, 'sans6', 28); at = next((i for i, q in enumerate(I) if q['end'] == p['after']), None); fx = X(p['after']) if at is None else X(I[at]['end'])+46.8*s7+20; fy = 920-at*h if at else 920; box = (fx, fy-min(118, h-8), fx+fw, fy)
        hit = [q['name'] for i, q in enumerate(I) if X(q['start']-1)-6 < box[2] and X(q['end'])+46.8*s7 > box[0]+4 and 920-(i+1)*h-35.57*s7 < box[3]-4 and 920-i*h > box[1]+4]
        if hit or box[2] > 1808: c.stop(f'the flag "{fl}" would stand behind the plank "{hit[0]}"; let it follow another period, shorten it, or leave "milestone" out' if hit else f'the flag "{fl}" would stick out at the right; shorten it or let it follow an earlier period')
    free = lambda y0, y1: min([x-46 for y, x in top if y < y1 and y+h > y0]+[1808])-112
    base = c.z(92, 86); w = free(84, 84+2.48*base+6); w2 = free(330, 436 if len((p.get('sub') or '').split('\n')) > 1 or width(p.get('sub') or '', 'sans4', 30, .02) > free(330, 388) else 388)
    if w < 420 or (p.get('sub') and w2 < 300): c.stop(f'the last entries start so early that their wood would run into the title. Make "{I[-1]["name"]}" start later, or use at most {max(3, n-1)} entries')
    c.facts.update(periods=str(N), longest=c.z('、', ', ').join(q['name'] for q in I if q['end']-q['start'] == max(t['end']-t['start'] for t in I))); o = c.head2(p, base, min(w, 1000), min(w2, 860))
    o += f'\n <div class="as-stage79 as-gantt">'+c.pic(joint([f'{q["name"]} {p["periods"][int(q["start"])-1]}–{p["periods"][int(q["end"])-1]}' for q in I], c.zh))
    for i, q in enumerate(I):
        wd = X(q['end'])-X(q['start']-1); d = f'{num(q["d"])} {one if q["d"] == 1 else many}'
        if flat: c.room(f'items[{i+1}].name', q['name'], 'serif7', 38, min(wd-36-width(d, 'sans5', 28), wd*1), 28, why=f' on a plank {num(q["d"])} long')
        else: c.room(f'items[{i+1}].name', q['name'], 'serif7', 46, wd-44, 28, why=f' on a plank {num(q["d"])} long'); c.room('unit', d, 'sans5', 30, wd-34)
        o += f'<div class="as-bar" data-m="{"red" if i == k else "wood"}" style="--s:{num(q["start"]-1)};--e:{num(q["end"])}"><b{ED}>{E(q["name"])}</b><span{ED}>{E(d)}</span></div>'
    o += ''.join(f'<p class="as-week"{ED}>{E(q)}</p>' for q in p['periods'])
    if fl: c.room('milestone', fl, 'sans6', 28, 340); o += f'<p class="as-flag" style="--at:{num(p["after"])}"{ED}>{E(fl)}</p>'
    return o+'</div>'

def piece(c, q, u):
    """The width of a piece that was cut off: to scale, but never narrower than its name in two lines."""
    t = q['name'].strip(); w = -q['value']*u; one = width(t, 'sans6', 28)
    if w >= one+12: return w
    h = -(-len(t)//2); P = t.split(' '); return max(58, w, 12+(max(width(t[:h], 'sans6', 28), width(t[h:], 'sans6', 28)) if c.zh else min([one]+[max(width(' '.join(P[:i]), 'sans6', 28), width(' '.join(P[i:]), 'sans6', 28)) for i in range(1, len(P))])))
@layout('saw', '一个总数怎么降下来的：一根木料锯掉 1–5 段，也可以接上几段', 'as-saw', title=T, sub=S, start=F('num', '原来的总数', 1), unit=F('text', '单位'), before=F('text', '原来的总数叫什么，如 原总用时'), after=F('text', '现在的总数叫什么，如 优化后用时'), saved=F('text', '右边大数字叫什么，如 总用时下降'), items=F('list', '每一段：减少写负数，增加写正数', 2, 6, dict(name=F('text', '名称'), value=F('num', '变化，如 -18 或 6'))))
def saw(c, p):
    I = p['items']; a = p['start']; cut = [q for q in I if q['value'] < 0]; add = [q for q in I if q['value'] > 0]; down, up = -sum(q['value'] for q in cut), sum(q['value'] for q in add); now = r1(a-down+up); rate = r0((now/a-1)*100)
    if any(q['value'] == 0 for q in I): c.stop('an entry with the value 0 changes nothing; leave it out')
    if not cut: c.stop('nothing gets shorter here; write reductions as negative numbers, or use the layout "trend"')
    if len(cut) > 5: c.stop('5 reductions fit; merge the smallest ones')
    if now >= a: c.stop(f'the total does not fall ({num(a)} → {num(now)}); this page is about saving. Use "trend" or "stacks"')
    c.facts.update(before=num(a), after=num(now), saved=num(r1(a-now)), rate=f'{abs(rate)}%'); SX = 54; u = (1808-SX-112)/max(a, now); w0 = (a-down)*u; unit = p['unit']; pw = max(width(unit, 'serif6', 56), width(p['after'], 'sans5', 30)); need = width(num(now), 'serif6', 70, -.045)+24+pw+100
    if w0 < need: c.stop(f'only {num(r1(a-down))} of {num(a)} is left uncut, too short a beam for its figures. Say this with "round-table" or a "statement" page')
    c.room('unit', unit, 'serif6', 56, 230); c.room('after', p['after'], 'sans5', 30, 330); c.room('before', p['before'], 'sans4', 28, 460); gw = (a-now)*u-SX; tot = sum(piece(c, q, u)+SX for q in cut)+14*(len(cut)-1)
    if tot > 1000 and tot > sum(-q['value']*u+SX for q in cut)+14*(len(cut)-1)+1: c.stop('the pieces cut off need more room for their names than there is beside the trestle; shorten the names or merge two pieces')
    if tot > 1640: c.stop('the pieces cut off are too many and too long for one row; merge two of them')
    if gw >= 150: c.room('saved', p['saved'], 'sans4', 28, gw+90)
    o = c.head(p)+f'\n <div class="as-stage79 as-cut" style="--a:{num(a)}">'+c.pic(f'{p["before"]} {num(a)} {unit}'+c.z('；', '; ')+joint([f'{q["name"]} {sign(q["value"])}' for q in I], c.zh)+c.z('；', '; ')+f'{p["after"]} {num(now)} {unit}')
    o += f'<p class="as-from"><span{ED}>{E(p["before"])}</span><b{ED}>{num(a)} {E(unit)}</b></p><div class="as-kept"><b{ED}>{num(now)}</b><p{ED}><b>{E(unit)}</b>{E(p["after"])}</p></div>'
    for i, q in enumerate(I):
        w = abs(q['value'])*u; f = f'items[{i+1}].name'; L = width(q['name'], 'sans5', 28)
        if q['value'] < 0:
            w = piece(c, q, u)
            if L > w-10 and (c.zh or ' ' in q['name']): 
                half = -(-len(q['name'])//2)*28 if c.zh else max(width(x, 'sans5', 28) for x in (wrap(q['name'], 'sans5', 28, max(120, w-6)) or [q['name']]))
                if half > w+SX-6 or (not c.zh and len(wrap(q['name'], 'sans5', 28, max(120, w-6)) or 'xxx') > 2): c.stop(f'"{f}" ("{q["name"]}") is too long under a piece this short; about {c.z(max(2, int((w+SX-6)/28)*2), max(8, int((w+SX)/13)))} characters fit')
            else: c.room(f, q['name'], 'sans5', 28, w+SX-8)
        else: c.room(f, q['name'], 'sans5', 28, max(180, w+110))
        o += f'<div class="as-off{" add" if q["value"] > 0 else ""}" style="--v:{num(q["value"])}"><b{ED}>{sign(q["value"])}</b><span{ED}>{E(q["name"])}</span></div>'
    return o+f'<div class="as-gone"><p{ED}>{E(p["saved"])}</p><strong{ED}>{sign(rate)}<span>%</span></strong></div></div>'

@layout('barrel', '4–8 项得分找短板：桶板高低就是得分，水只到最短的那块', 'as-short', title=F('text', '标题，最多两行'), sub=F('text', '左下角一行说明，如 各维度满分 100', opt=True), before=F('text', '上一次的得分怎么叫，如 初版；不写就不显示', opt=True), items=F('list', '每一项，满分 100', 4, 8, dict(name=F('text', '名称'), value=F('num', '得分', 0, 100), before=F('num', '上一次的得分', 0, 100, opt=True))))
def barrel(c, p):
    I = p['items']; n = len(I); V = [clamp(4, q['value'], 108) for q in I]; lo = V.index(min(V)); st = 360/n; old = p.get('before') or ''; RO = 380.07*1.04; c.facts.update(lowest=I[lo]['name'], lowest_value=num(I[lo]['value']))
    if min(V) < 25: c.stop(f'"items[{lo+1}].value" is {num(I[lo]["value"])}; a plank under 25 is too short to carry its name. Use "pounding-bench" or "round-table"')
    if any(q.get('before') is None for q in I) and any(q.get('before') is not None for q in I): c.stop('give every entry a "before" score, or none')
    if I[0].get('before') is not None and not old: c.stop('"before" is missing: what is the earlier score called? For example '+c.z('初版', '"Initial"'))
    side = [((lo-i)*st+540) % 360-180 for i in range(n)]; right = max([width(q['name'], 'sans6', 32) for q, m in zip(I, side) if m > 0 and abs(m) <= 179]+[width(f'{old} {num(q["before"])}', 'sans4', 28) for q, m in zip(I, side) if m > 0 and q.get('before') is not None]+[96])
    base = c.z(1246, 1160); cx = min(base, 1810-RO-62-right)
    if cx < 1080: c.stop('the names at the right are too long; about '+c.z('8 字', '14 letters')+' fit')
    left = max([width(q['name'], 'sans6', 32) for q, m in zip(I, side) if m < 0 and abs(m) <= 179]+[0]); lx = cx-RO-74
    if left > lx-130: c.stop('the names at the left are too long; about '+c.z('9 字', '18 letters')+' fit')
    o = c.head2(p, c.z(92, 78), cx-RO-40-112+c.z(0, 0), min(600, lx-left-150 if n > 6 else 520), 'h2', low=True)
    o += f'\n <div class="as-stage79 as-tub"'+(f' data-cx="{cx:.0f}"' if cx < base else '')+'>'+c.pic(joint([f'{q["name"]} {num(q["value"])}' for q in I], c.zh))
    for i, q in enumerate(I):
        if abs(side[i]) > 179: c.room(f'items[{i+1}].name', q['name'], 'sans6', 32, 340, why=' above the plank at the back')
        if i == lo and width(q['name'], 'sans6', 32) > 2*RO*math.sin(min(90, st/2)*math.pi/180)-70: c.stop(f'"items[{i+1}].name" ("{q["name"]}") is too long for the red plank; about {int((2*RO*math.sin(min(90, st/2)*math.pi/180)-70)/c.z(33, 17))} characters fit')
        o += f'<div class="as-dim" style="--a:{num(q["before"] if q.get("before") is not None else 0)};--b:{num(q["value"])}"><h3{ED}>{E(q["name"])}</h3><b{ED}>{num(q["value"])}</b>'+(f'<small{ED}>{E(old)} {num(q["before"])}</small>' if q.get('before') is not None else '')+'</div>'
    return o+'</div>'

@layout('drawers', '3–6 行 × 3–7 列的数字表：抽屉拉出多少就是多大，平均最高的一列是红色', 'as-cabinet', title=T, sub=S, unit=F('text', '每格数字后面的单位，如 %；不写就是纯数字', opt=True), columns=F('texts', '列名', 3, 7), items=F('list', '每一行', 3, 6, dict(name=F('text', '行名'), values=F('nums', '每列一个数，个数和 columns 一样', 0))), callout=F('text', '右上角大数字下面的话；数字自动算（最高那列的平均），可用 {column}', opt=True))
def drawers(c, p):
    H, R = p['columns'], p['items']; n, m = len(H), len(R); unit = p.get('unit') or ''; top = max([v for q in R for v in q['values']]+[1e-6]); ph = min(142, 530/m); out = [min(1, q['values'][0]/top)*ph*.5/((ph-26)/80)/35.07*17.6 for q in R]
    ST = max([196]+[30+width(q['name'], 'sans6', 30)+max(out[i], out[i-1] if i else 0)+10 for i, q in enumerate(R)]); pw = (1660-min(330, ST)-26)/n
    for i, q in enumerate(R):
        if len(q['values']) != n: c.stop(f'"items[{i+1}].values" has {len(q["values"])} numbers, but there are {n} columns')
        c.room(f'items[{i+1}].name', q['name'], 'sans6', 30, 290-max(out[i], out[i-1] if i else 0)); [c.room(f'items[{i+1}].values', num(v)+unit, 'sans6', 36, pw-30) for v in q['values']]
    [c.room(f'columns[{j+1}]', q, 'sans6', 30, pw-10, 28, why=f' with {n} columns') for j, q in enumerate(H)]; mean = [sum(q['values'][j] for q in R)/m for j in range(n)]; k = mean.index(max(mean))
    if max(mean) <= 0: c.stop('every value is 0')
    c.facts.update(column=H[k], value=num(r1(mean[k]))+unit); fig, a, b = c.corner('as-mean', num(r1(mean[k])), unit, p.get('callout') or c.z('{column}的平均值', 'Average for {column}'), half=len(unit) < 2)
    o = c.head(p, right=a, right2=b)+f'\n <div class="as-stage79 as-cab">'+c.pic(joint([q['name']+' '+' '.join(num(v)+unit for v in q['values']) for q in R], c.zh))+''.join(f'<p class="as-col"{ED}>{E(q)}</p>' for q in H)
    return o+''.join(f'<div class="as-row"><h3{ED}>{E(q["name"])}</h3>'+''.join(f'<b class="as-pull" style="--v:{num(v)}"{ED}>{num(v)}{E(unit)}</b>' for v in q['values'])+'</div>' for q in R)+fig+'</div>'
