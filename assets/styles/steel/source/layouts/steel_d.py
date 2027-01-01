# -*- coding: utf-8 -*-
"""Steel layouts 30–59: chess pieces, wind chimes, toggle switches, lockers, a microphone, a zipper, a tape measure, a wire, a saw blade, a pocket knife, dumbbells, hard hats, dog tags, a balance, a roller coaster, a magnet, a split-flap board, a mobile, engine pistons, a fish bone, a telephone, lipsticks, a vault door, a desk bell, a gated gear shift, a paint roller, trophies on a podium, fountain pens back to back, a steel trap, a chain with a broken link."""
from steel_core import *
from steel_core import _even
PART = {'chess_pawn_st': (-102.78, -285.52, 277.78, 308.33),
        'size_pawn': (203.3, 285.0),
        'chess_rook_st': (-110.56, -322.74, 335.0, 347.22),
        'size_rook': (220.0, 321.6),
        'chess_knight_st': (-110.56, -354.41, 305.56, 378.89),
        'size_knight': (220.0, 353.9),
        'chess_bishop_st': (-110.56, -396.08, 274.44, 420.56),
        'size_bishop': (220.0, 395.0),
        'chess_queen_st': (-120.56, -461.63, 287.78, 488.33),
        'size_queen': (240.0, 461.1),
        'chess_king_st': (-126.67, -559.41, 456.67, 587.22),
        'size_king': (251.7, 558.9),
        'tube': (76.36, 545.45),
        'tube_top': 63.07,
        'chess_pawn_rd': (-102.78, -285.52, 290.0, 308.33),
        'chess_rook_rd': (-110.56, -322.74, 355.56, 347.22),
        'chess_knight_rd': (-110.56, -354.41, 323.33, 378.89),
        'chess_bishop_rd': (-110.56, -396.08, 320.56, 420.56),
        'chess_queen_rd': (-120.56, -461.63, 382.22, 488.33),
        'chess_king_rd': (-126.67, -559.41, 456.67, 587.78),
        'kit_blade_l': (-423.0, -205.0, 487.5, 284.5),
        'kit_blade_r': (-50.5, -205.0, 489.0, 285.5),
        'kit_scissors_l': (-214.0, -387.0, 278.0, 466.5),
        'kit_scissors_r': (-50.5, -387.0, 273.5, 465.5),
        'kit_opener_l': (-49.5, -377.0, 166.0, 456.5),
        'kit_opener_r': (-101.0, -377.0, 187.5, 455.5),
        'kit_glass_l': (-49.5, -418.5, 229.0, 498.0),
        'kit_glass_r': (-161.5, -418.5, 247.5, 497.0),
        'kit_cork_l': (-213.0, -369.5, 277.5, 449.0),
        'kit_cork_r': (-50.5, -369.5, 269.5, 448.5),
        'kit_saw_l': (-411.0, -236.0, 475.5, 315.0),
        'kit_saw_r': (-50.5, -236.0, 485.5, 316.5),
        'kit_b0': (-472.5, -135.0, 1109.0, 423.5),
        'kit_b1': (-467.5, -113.0, 935.0, 99.5),
        'kit_b2': (-464.0, -101.5, 928.0, 79.5),
        'kit_b3': (-472.5, -92.0, 945.0, 226.0),
        'bell_l': (-50.83, -85.42, 215.83, 178.75),
        'bell_r': (-65.83, -85.42, 188.33, 178.75),
        'bell_shade': 68.33,
        'hat_rd': (0.0, 0.0, 786.0, 459.5),
        'hat_st': (0.0, 0.0, 786.0, 459.5),
        'bell_rod': 44.0,
        'tag_2': (-295.0, -620.0, 640.0, 1390.0),
        'tag_3': (-236.0, -620.0, 522.0, 1390.0),
        'tag_4': (-193.0, -620.0, 436.0, 1390.0),
        'ride_car': (-2.5, -3.584, 5.0, 3.76),
        'ride_nose': (-2.5, -3.584, 5.0, 3.76),
        'ride_tower': (-23.5, 0.0, 47.0, 64.0),
        'lip_foot': (-75.83, -50.1, 151.67, 60.42),
        'lip_neck': (-75.42, -8.33, 150.83, 121.67),
        'lip_body': (-75.42, 0.0, 150.83, 3.33),
        'lip_tip': (-53.75, 0.0, 107.5, 150.0),
        'lip_red': (-53.75, 0.0, 107.5, 3.333)}      # left, top, width, height of each part, from its anchor
BL, BR = -PART['bell_l'][0], PART['bell_r'][0]+PART['bell_r'][2]-PART['bell_shade']      # how far a dumbbell reaches beyond the middle of its heads

def title_box(c, d):
    """Where the one-line title ends (x) and its lower edge (y)."""
    big, ls = c.z(104, 92), c.z(0, -.015); t = d['title'].strip()
    if '\n' not in t:
        for z in range(big, c.z(74, 66)-1, -2):
            if width(t, c.f(700), z, ls) <= 1716+slack(t, z): return 98+width(t, c.f(700), z, ls)-slack(t, z), 214
    return 1816, 226

SET = {3: ('pawn', 'bishop', 'king'), 4: ('pawn', 'bishop', 'queen', 'king'), 5: ('pawn', 'rook', 'bishop', 'queen', 'king'), 6: ('pawn', 'rook', 'knight', 'bishop', 'queen', 'king')}
@layout('numbered-steps', '三到六步，自动编号，一步比一步高', dict(title='text', items=('list', 3, 6, dict(name='text', text='text?', pick='bool?'))), film='n0')
def chess(c, d):
    it = d['items']; n = len(it); P = 1712/n; S = SET[n]; pk = next((i for i, q in enumerate(it) if q.get('pick')), n-1); w = P-c.z(26, 30); floor = 850
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    nm, s1 = c.group('items[{}].name', [f'{i+1} {q["name"]}' for i, q in enumerate(it)], w, c.z(46, 44), 26, 1, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, c.z(30, 28), 20, 3, 400, lh=1.45, h=132)
    floor -= 22*max(t.count('<br>')+1 if t else 0 for t in tx)      # the longer the text, the higher the floor line
    r, b = title_box(c, d); X = [104+P*(i+.5) for i in range(n)]; k = 1.26
    while k > .6 and not all(k*PART['size_'+s][0] <= P-26 and floor-k*PART['size_'+s][1] >= (b+16 if x-k*PART['size_'+s][0]/2 < r+34 else 74) for s, x in zip(S, X)): k -= .01
    o = ''
    for i, (s, x) in enumerate(zip(S, X)):
        f = f'chess_{s}_{"rd" if i == pk else "st"}'; l, t, a, h = PART[f]; m = nm[i].split(' ', 1)
        o += f'<article class="st-chess{" pick" if i == pk else ""}" style="left:{x-w/2:.1f}px;width:{w:.1f}px;top:{floor}px"><img src="{c.img(f)}" alt="" draggable="false" style="left:{w/2+l*k:.1f}px;top:{t*k:.1f}px;width:{a*k:.1f}px;height:{h*k:.1f}px">{el("h3", "", f"<b>{m[0]}</b>{m[1]}", s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</article>'
    return head(c, d)+f'<div class="st-chessmen">{o}</div>'

@layout('monthly-chart', '一项指标在五到十三个时期（如全年十二个月）里的高低，看哪个最突出，黑底', dict(title='text', label='text', unit='text?', items=('list', 5, 13, dict(name='text', value='number', pick='bool?')), lead='text?'), tone='dark', film='u0')
def chimes(c, d):
    it = d['items']; n = len(it); V = [q['value'] for q in it]; f = c.f(700); dec = decimals(V); mx = max(V); P = 1712/n; BAR, LOW = 368, 936
    if min(V) < 0 or mx <= 0: c.stop('"items" values must be 0 or more here; for gains and losses use improvement-waterfall')
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), V.index(mx)); lab = [fmt(v, dec) for v in V]
    vz = next((z for z in range(42, 21, -1) if all(width(t, f, z*(1.3 if i == pk and P > 110 else 1), -.01) <= P-6 for i, t in enumerate(lab))), 0)
    if not vz: c.stop('the figures are too long to stand under the tubes; use a larger unit (万, 亿, k, M)')
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], P-8, 30, 18, 1, 400); u = d.get('unit') or ''; lb, s2 = c.one('label', d['label'], 900, 32, 24); un, s3 = c.one('unit', u, 300, 32, 24, 1, 400) if u else ('', '')
    k = max(.62, min(1.42, P*.56/PART['tube'][0])); TOP = BAR+PART['tube_top']*k; FULL = LOW-TOP; end = [TOP+max(v/mx*FULL, 34*k)+14+vz*(1.3 if i == pk else 1)*1.2 for i, v in enumerate(V)]
    tubes = ''.join(f'<article class="st-pipe{" pick" if i == pk else ""}" style="--i:{i};--v:{r2(V[i]/mx)}"><i class="rod" aria-hidden="true"><i class="hk"></i><i class="tb"></i></i>{el("h3", "", nm[i], s1)}{el("strong", "", X(lab[i]))}</article>' for i in range(n))
    # the share above the average stands in the empty corner under the short tubes, as large as that corner allows
    mean = sum(V)/n; pc = round((V[pk]/mean-1)*100); num = f'{abs(pc):,}'; more = pc >= 0; ld = d.get('lead') or (c.z(f'{it[pk]["name"]}比平均{"多" if more else "少"}', f'{it[pk]["name"]} is {"above" if more else "below"} average by')); say = ''
    for z in (216, 184, 156, 130):
        lw = min(width(ld, c.f(400), 32), 560); w = max(width(num, f, z, -.03)+width('%', f, z*.42)+z*.05, lw)+8; h = z*.98+56; spots = [104, 1816-w]+[104+P*i for i in range(1, n)]
        at = next((x for x in spots if x+w <= 1817 and all(end[i] < 996-h-26 for i in range(n) if 104+P*(i+1) > x-14 and 104+P*i < x+w+14)), None)
        if at is not None and pc: lt, s4 = c.one('lead', ld, 560, 32, 22, 1, 400); say = f'<div class="st-most" style="left:{at:.0f}px" data-auto="{0 if d.get("lead") else 1}">{el("p", "", lt, s4)}{el("strong", "", num+"<span>%</span>", "" if z == 216 else f"font-size:{z}px")}</div>'; break
    if d.get('lead') and not say: c.stop('there is no empty corner for "lead" and its figure beside these tubes; leave "lead" out')
    auto = '' if any(q.get('pick') for q in it) else ' data-auto="1"'
    alt = html.escape(plain(d['label'])+': '+', '.join(plain(q['name'])+' '+t for q, t in zip(it, lab)))
    return head(c, d)+f'<div class="st-kind">{el("b", "", lb, s2)}{el("span", "", un, s3) if u else ""}</div><div class="st-chime" style="--n:{n};--k:{r2(k)};--full:{FULL:.1f}px;--vz:{vz}px;--big:{1.3 if P > 110 else 1}" data-dec="{dec}"{auto} role="group" aria-label="{alt}"><i class="bar" aria-hidden="true"></i>{tubes}</div>{say}'

@layout('checklist', '三到六条清单或规矩，每条都是大字，右边一排开关标出做没做完', dict(title='text', items=('list', 3, 6, dict(text='text', done='bool?', state='text?'))), film='q0')
def switches(c, d):
    it = d['items']; n = len(it); P = 740/n; todo = [q.get('done') is False for q in it]; say = any(todo) or any(q.get('state') for q in it); st_ = [q.get('state') or (c.z('还没做', 'To do') if t else c.z('已完成', 'Done')) for q, t in zip(it, todo)] if say else ['']*n
    sw = max([width(t, c.f(700), 34) for t in st_]+[0]); sw = min(sw+6, 300); w = 1430-186-(sw+50 if say else 0); z = int(min(76, P*.44)); tx, s1 = c.group('items[{}].text', [q['text'] for q in it], w, z, 30, 2, lh=1.24, h=P-22, ls=c.z(0, -.01)); s1 = s1 or ('' if z == 65 else f'font-size:{z}px'); ss, s2 = c.group('items[{}].state', st_, 300, 34, 22, 1) if say else (st_, '')
    red = todo if any(todo) else [i == n-1 for i in range(n)]
    o = ''.join(f'<article class="st-switch{" off" if todo[i] else ""}{" pick" if red[i] else ""}" style="--i:{i}">{el("b", "", str(i+1), s1)}{el("h3", "", tx[i], s1)}{el("p", "", ss[i], s2) if say else ""}<i class="lv" aria-hidden="true"></i></article>' for i in range(n))
    return head(c, d)+f'<div class="st-switches" style="--n:{n};--k:{r2(min(1.22, P/148))}" data-on="{c.z("已完成", "Done")}" data-off="{c.z("还没做", "To do")}"><i class="pl" aria-hidden="true"></i>{o}</div>'

@layout('agenda', '目录：三到七章，一章一扇柜门，正要讲的那章是红的（讲到哪章就复制一页、换一扇红门）', dict(title='text', items=('list', 3, 7, dict(name='text', text='text?', pick='bool?'))), film='l0')
def lockers(c, d):
    it = d['items']; n = len(it); P = 1712/n; k = min(1, P/342); pad = 28 if P > 300 else 22 if P > 260 else 18; w = P-22-2*pad
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), 0); big = min(c.z(64, 54), round(P*c.z(.186, .158)))
    def most(key, steps, wt, lh, ls=0, h=None):      # one size for the whole row: the largest at which every entry fits; steps = (lines, largest, smallest)
        for k, hi, lo in steps:
            for z in range(hi, lo-1, -1):
                try: return z, [J(c.fit(f'items[{i+1}].{key}', q[key], w, z, z, k, wt, ls=ls, lh=lh, h=h)[1]) if q.get(key) else '' for i, q in enumerate(it)]
                except Stop:
                    if (k, z) == (steps[-1][0], steps[-1][2]): raise
    z, nm = most('name', ((1, big, min(big, c.z(40, 44))), (2, min(big, c.z(56, 54)), 34), (3, 40, 28)), 700, 1.22, c.z(0, -.01)); rows = max(t.count('<br>')+1 for t in nm); TZ = c.z(34, 32) if P > 300 else c.z(32, 30) if P > 260 else 28
    y, tx = most('text', ((4, TZ, 26), (7, 28, 22)), 400, 1.42, 0, 734-362-rows*z*1.22-22); s1, s2 = f'font-size:{z}px', f'font-size:{y}px'
    o = ''.join(f'<article class="st-locker{" pick" if i == pk else ""}" style="--i:{i}"><i class="dr" aria-hidden="true"></i>{el("b", "", str(i+1))}<div>{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>' for i in range(n))
    return head(c, d)+f'<div class="st-lockers" style="--fr:url({c.img(f"locker_frame_{n}")});--st:url({c.img(f"locker_st_{n}")});--rd:url({c.img(f"locker_rd_{n}")});--n:{n};--pad:{pad}px;--nz:{round(152*max(.66, k))}px;--rows:{rows*z*1.22:.0f}px">{o}</div>'

@layout('customer-quote', '整页一句客户原话，红底，右边一支麦克风', dict(title='text', name='text?', role='text?', **PIC), tone='red', film='m')
def quote(c, d):
    if d.get('role') and not d.get('name'): c.stop('"role" needs a "name"; write who said it, or leave both out')
    art = f'<div class="st-art">{c.scene(d, "m", c.z("复古麦克风", "Vintage microphone"), (1090, 90, 760, 900))}</div>'; lh = c.z(1.24, 1.12); raw = d['title'].strip().strip('“”"「」『』').strip().rstrip('。'); room = 940
    foot = 0 if not d.get('name') else 74+c.z(52, 50)+(50 if d.get('role') else 0); lo = c.z(66, 60)
    for top in range(c.z(118, 112), lo-1, -4):      # smaller type until the quote and the name under it fit the height of the page
        try: z, ln = tall(c, dict(d, title=raw+'”'), lambda a, b: room, top, lo, lh, 6)
        except Stop: c.stop(f'"title" is too long for this page ({len(raw)} characters); keep the quote to about {c.z(50, 140)}')
        h = len(ln)*z*lh; a = max(86, 540-(h+foot)/2)
        if a+h+foot <= 1004: break
    else: c.stop(f'"title" is too long for this page ({len(raw)} characters); keep the quote to about {c.z(50, 140)}')
    o = f'<b class="st-qm" data-at="0" style="right:{1920-104+z*.06:.0f}px;top:{a:.0f}px;font-size:{z}px;line-height:{lh}"{E}>“</b>'+el('h2', 'st-title', spans(ln), f'top:{a:.0f}px;font-size:{z}px;line-height:{lh}')
    if d.get('name'):
        nm, s1 = c.one('name', d['name'], room, 42, 30); o += el('p', 'st-who', nm, f'top:{a+h+74:.0f}px', s1, more=' data-at="700"')
        if d.get('role'): rl, s2 = c.one('role', d['role'], room, 32, 24, 1, 400); o += el('p', 'st-role', rl, f'top:{a+h+74+c.z(60, 58):.0f}px', s2, more=' data-at="820"')
        o += f'<i class="st-dash" data-at="600" style="top:{a+h+38:.0f}px" aria-hidden="true"></i>'
    return o+art

ZC, ZA, ZL, ZP, ZR, ZO = 580, 235, 265, 1920/72, 57.5, 34      # zipper: centre line, how far it opens, how fast, pitch, half a tooth, overlap when closed
def zip_gap(x, xs): return ZA*(1-math.exp(-(max(0, x-xs)/ZL)**1.5))
@layout('goal-progress', '一个目标完成到哪了：拉链合上的那段是做完的，张开的那段是还差的，黑底', dict(title='text', label='text', unit='text?', value='number', goal='number', marks=('list?', 0, 4, dict(name='text', value='number'))), tone='dark', film='y0')
def zipper(c, d):
    v, g, u, mk = d['value'], d['goal'], d.get('unit') or '', d.get('marks') or []; f = c.f(700); r = c.f(400)
    if g <= 0 or v < 0: c.stop('"goal" must be more than 0 and "value" 0 or more')
    if any(q['value'] > v or q['value'] < 0 for q in mk): c.stop('"marks" are earlier readings of the same running total: each value must lie between 0 and "value"')
    q = min(1, v/g); xs = 104+1712*q; pc = v/g*100; pt = fmt(int(pc+.5), 0) if pc < 99.5 or pc >= 100 else '99'; pt = '1' if 0 < pc < .5 else pt; dec = decimals([v, g]); left = g-v; U = (' '+u) if u else ''
    lb, s1 = c.one('label', d['label'], 900, 32, 24); un, s2 = c.one('unit', u, 300, 32, 24, 1, 400) if u else ('', '')
    say0 = c.z('已完成 ', '')+fmt(v, dec)+U+c.z('', ' so far'); done = el('p', '', X(say0)); W1 = width(say0, r, 32)+6; W2 = width(pt, f, 216, -.03)+width('%', f, 91)+14; W0 = max(W1, W2)
    say = c.z('还差', 'Still to go') if left > 0 else c.z('超出目标', 'Beyond the goal') if left < 0 else c.z('目标全部完成', 'Goal reached'); num = fmt(abs(left), dec); gl = c.z(f'目标 {fmt(g, dec)}{U}', f'Goal {fmt(g, dec)}{U}')
    if not left: num = fmt(g, dec); gl = ''
    z = next((z for z in range(76, 43, -4) if width(num, f, z, -.02) <= 300), 44); G = max(width(num, f, z, -.02), width(say, r, 32), width(gl, r, 30))+4; H = 45+z*1.12+(46 if gl else 0)
    inner = lambda x: 2*(zip_gap(x, xs)-ZO)-22      # free height between the open rows
    low = xs-96 < 104+W0+34      # the slider stands where the large figure would be: it moves into the open mouth
    x1 = next((x for x in range(round(xs)+230, 1816, 6) if inner(x) >= 270), 1816) if low else 0
    if low and x1+W0+70+G > 1816: c.stop('the figures are too long to stand inside the open zipper; use a larger unit (万, 亿, k, M)')
    if not low and inner(1816-G) >= H and 1816-G > xs+196: at = f'right:104px;top:{ZC-H/2:.0f}px'; m = 'in'
    elif low: at = f'right:104px;top:{ZC-H/2:.0f}px'; m = 'in'
    elif 1816-G > xs+100 and ZC+zip_gap(1816, xs)+81 < 996-H-12: at = f'right:104px;top:{996-H:.0f}px'; m = 'under'
    else: at = f'right:{1920-xs+118:.0f}px;top:{996-H:.0f}px'; m = 'left'
    if m == 'left' and xs-118-G < 104+W0+50: c.stop('the figures are too long for this page; use a larger unit (万, 亿, k, M)')
    T = ''
    if mk:
        P = [104+1712*b['value']/g for b in mk]
        for zz in range(30, 21, -1):
            B = [max(width(b['name'], r, zz), width(fmt(b['value'], dec), f, zz*1.27)) for b in mk]; L = [max(104, p-b/2) for p, b in zip(P, B)]; o = sorted(range(len(mk)), key=lambda i: P[i])
            if all(L[o[i]]+B[o[i]]+22 <= L[o[i+1]] for i in range(len(o)-1)) and all(L[i]+B[i] < xs+110 or zip_gap(L[i]+B[i], xs) < 40 for i in o): break
        else: c.stop('"marks" stand too close together; keep fewer of them or shorten their names')
        T = ''.join(f'<article class="st-tick" style="left:{p:.0f}px;font-size:{zz}px"><div style="left:{l-p:.0f}px;width:{b:.0f}px">{el("p", "", X(q_["name"]))}{el("strong", "", X(fmt(q_["value"], dec)))}</div></article>' for q_, p, l, b in zip(mk, P, L, B))
    teeth = ''.join(f'<i class="t{" up" if i % 2 else ""}" style="left:{(i+.5)*ZP-960:.2f}px;top:{(-1 if i % 2 else 1)*(zip_gap((i+.5)*ZP, xs)+ZR-ZO):.1f}px"></i>' for i in range(72)); pts = [xs+k*20 for k in range(0, 96)]; tape = ''
    for sg in (-1, 1):
        A = [(-10, 0)]+[(x, zip_gap(x, xs)) for x in pts if x < 1960]; row = lambda o, R=False: ' '.join(f'{x:.0f},{ZC+sg*(y+o):.1f}' for x, y in (A[::-1] if R else A)); tape += f'<polygon class="tp" points="{row(60)} {row(134, True)}"/><polyline class="cd" points="{row(66)}"/><polyline class="sm" points="{row(118)}"/>'
    alt = html.escape(f'{plain(d["label"])}: {pt}%')
    return head(c, d)+f'<div class="st-kind">{el("b", "", lb, s1)}{el("span", "", un, s2) if u else ""}</div><div class="st-zip" style="--x:{xs:.1f}px" data-v="{v}" data-goal="{g}" data-dec="{dec}" role="img" aria-label="{alt}"><svg viewBox="0 0 1920 1080" aria-hidden="true">{tape}</svg><div class="th" aria-hidden="true">{teeth}</div><div class="sl" aria-hidden="true"><i class="bd"></i><i class="tb"></i></div></div>{T}<div class="st-done{" mid" if low else ""}" style="{f"left:{x1:.0f}px" if low else "left:104px"}">{done}{el("strong", "", pt+"<span>%</span>")}</div><div class="st-left {m}" style="{at}">{el("p", "", X(say))}{el("strong", "", X(num), "" if z == 76 else f"font-size:{z}px")}{el("p", "g", X(gl)) if gl else ""}</div>'

TY, TM, HK = 632, 1340, 80      # tape measure: centre line of the tape, where it leaves the case, width of the hook
@layout('milestones', '发展历程：三到七个年份，印在一把拉开的钢卷尺上，每个年份写当时多大、发生了什么', dict(title='text', items=('list', 3, 7, dict(year='text', name='text', text='text?', figure='text?', pick='bool?'))), film='h0')
def tape(c, d):
    it = d['items']; n = len(it); f = c.f(700); F = [q.get('figure') or '' for q in it]
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    if any(F) and not all(F): c.stop('give every item a "figure", or none of them')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), n-1); Y = [int(q['year']) if re.fullmatch(r'(19|20)\d\d', q['year'].strip()) else None for q in it]
    fig = [re.match(r'(\D{0,3}[\d][\d.,]*)\s*(.*)$', t, re.S) for t in F]; U = lambda m, t: (m[1], m[2]) if m else (t, '')
    # years on an even scale stand where they belong; when two of them come too close, or the marks are not years, all steps are alike
    gap = [b-a for a, b in zip(Y, Y[1:])] if all(Y) else []; even = 1/(n-1)
    for FZ in range(96, 47, -4) if any(F) else (0,):
        fw = [width(U(m, t)[0], f, FZ, -.02)+width(U(m, t)[1], f, FZ*.42)+FZ*.1 for m, t in zip(fig, F)] if FZ else [0]*n; span = min(1110, TM-104-max(68+fw[-1], 88+width(it[-1]['year'], f, 60 if n < 6 else 38)))
        true = bool(gap) and min(gap) > 0 and min(gap)/sum(gap)*span >= max(168, .56*span*even) and gap[0]/sum(gap)*span >= 215; P = [104+span*((Y[i]-Y[0])/sum(gap) if true else i*even) for i in range(n)]
        if span*even >= 150 and all(fw[i] <= P[i+1]-P[i]-24 for i in range(n-1)): break
    else: c.stop('"figure" is too long to stand above the tape; keep it to a number and a short unit, like 300 people')
    W = [(P[i+1] if i < n-1 else min(1816, P[i]+span/(n-1)*1.25)+26)-P[i]-26 for i in range(n)]
    for i, q in enumerate(it):
        if '\n' in q['year']: c.stop(f'"items[{i+1}].year" must be one line')
    yz = next((z for z in range(60, 29, -2) if all(width(q['year'], f, z) <= (P[i+1]-P[i]-(HK+12 if i == 0 else 32) if i < n-1 else TM-P[i]-84) for i, q in enumerate(it))), 0)
    if not yz: c.stop('"year" is too long to stand on the tape; write 2026, Q3 or 5 月')
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], W, c.z(46, 44), 28, 2, lh=1.22, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], W, c.z(32, 30), 22, 4, 400, lh=1.42, h=172)
    per = gap if true else [1]*(n-1); u = span/sum(per); s = next(k for k in ((12, 4, 2, 1) if true else (10, 5, 4, 2, 1)) if u/k >= 15 or k == 1); step = u/s; T = []; k = 1; major = {round((p-104)/step) for p in P}; year = {j*s for j in range(sum(per)+1)}
    while 104+k*step < TM+30:
        x = 104+k*step; h = 0 if k in major else 24 if true and k in year else 20 if k % s*2 == s else 13
        if x > 104+HK+6 and h: T += [f'M{x:.1f} -61v{h}', f'M{x:.1f} 53v-{h}']
        k += 1
    big = ''.join(f'M{p:.1f} -61v114' for p in P[1:]); o = ''; R_ = 92 if n > 1 else 0
    yr = ''.join(el('b', 'yr'+(' pick' if i == pk else ''), X(q['year']), f'left:{P[i]+(76+min(18, (P[1]-P[0]-76-width(q["year"], f, yz))/2) if i == 0 else 16):.0f}px') for i, q in enumerate(it))
    for i, q in enumerate(it):
        up = 40+R_*i/(n-1) if F[i] else 0; a, b = U(fig[i], F[i]); fg = f'<div class="fg" style="bottom:{1080-(TY-61)+up:.0f}px">{el("strong", "", X(a)+(f"<span>{X(b)}</span>" if b else ""))}</div><i class="stem" style="top:{TY-61-up:.0f}px;height:{up:.0f}px"></i>' if F[i] else ''
        o += f'<article class="st-mile{" pick" if i == pk else ""}" style="left:{P[i]:.0f}px">{fg}<div class="dn">{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>'
    return head(c, d)+f'<div class="st-tape" style="--yz:{yz}px"><div class="run"><div class="band"><i class="bd"></i><svg viewBox="104 -80 1500 160" aria-hidden="true"><path d="{"".join(T)}"/><path class="m" d="{big}"/></svg><i class="gw"></i><i class="hk"></i>{yr}</div></div><i class="cs" aria-hidden="true"></i></div><div class="st-miles" style="--fz:{FZ}px">{o}</div>'

@layout('before-after', '同一件事的以前和现在，左黑右白各一到四句短话；中间一根钢丝，左边一团乱，右边成了一枚回形针', dict(title='text', before=('texts', 1, 4), after=('texts', 1, 4), before_label='text?', after_label='text?'), film='f')
def wire(c, d):
    A, B = d['before'], d['after']; n = max(len(A), len(B)); lo = c.z(64, 54)
    z, ln = tall(c, d, lambda a, b: 800, c.z(104, 90), lo, 1.2, 2 if c.zh else 3)
    while len(ln)*z*1.2 > 250 and z > lo-8: z -= 2
    if len(ln)*z*1.2 > 262: c.stop('"title" is too long for the left half of this page; keep it to two short lines')
    L = [d.get('before_label') or c.z('以前', 'Before'), d.get('after_label') or c.z('现在', 'Now')]; big, lh = {1: (64, 1.3), 2: (56, 1.4), 3: (46, 1.42), 4: (36, 1.4)}[n]
    tx, s = c.group([f'before[{i+1}]' for i in range(len(A))]+[f'after[{i+1}]' for i in range(len(B))], A+B, [800]*len(A)+[752]*len(B), big, 30, 1, lh=lh, ls=c.z(0, -.01)); s = s or f'font-size:{big}px'
    lb, s0 = c.group(['before_label', 'after_label'], L, 700, 32, 26, 1); y = 996-n*big*lh-c.z(58, 56)
    side = lambda cls, l, rows, at: f'<div class="st-side {cls}" style="top:{y:.0f}px;--lh:{lh}">{el("p", "k", l, s0, more=f""" data-at="{at}" """.rstrip())}<div>'+''.join(el('p', 'r', t, s, more=f' data-at="{at+130*(i+1)}"') for i, t in enumerate(rows))+'</div></div>'
    return el('h2', 'st-title', spans(ln), f'font-size:{z}px')+f'<div class="st-art">{c.scene(d, "f", c.z("一根钢丝从乱团变成回形针", "One wire, first a tangle, then a paper clip"), (0, 0, 1920, 1080))}</div>'+side('was', lb[0], tx[:len(A)], 500)+side('now', lb[1], tx[len(A):], 1500)

SC, SR, SH, ST = 1080, 662, .40, 722      # saw blade: height of its centre, outer edge of the painted ring, its hole (share of that), tips of the teeth
def cut(V, pk):
    """Shares → (start, end) angles in degrees, 180 = left, 0 = right, and the shade of each piece: 0 the red one, then 1 (bright) to 5 (dark) by size."""
    s = sum(V); a = 180.; out = []; rank = {i: k+1 for k, i in enumerate(sorted((i for i in range(len(V)) if i != pk), key=lambda i: -V[i]))}
    for i, v in enumerate(V): b = a-180*v/s; out.append((a, b, 0 if i == pk else rank[i])); a = b
    return out
def seat(a, b, w, h):      # where a label of this size stands clear of the edges of its piece, as near as can be to the middle of it; None = nowhere
    m, r = (a+b)/2, SR*(1+SH)/2; p = lambda r, w: (r*math.cos(math.radians(w)), r*math.sin(math.radians(w))); x0, y0 = p(r, m)
    q = [(round(math.hypot(x-x0, y-y0), 3), k, x, y) for k, (x, y) in enumerate(p(r+j*20, m+i*(a-b)/40) for i in range(-16, 17) for j in range(-7, 8)) if clear(a, b, x, y, w, h)]
    return min(q)[2:] if q else None
def clear(a, b, x, y, w, h):
    return all(SR*SH+12 < math.hypot(x+i*w/2, y+j*h/2) < SR-12 and y+j*h/2 > 84 and (a >= 179 or math.degrees(math.atan2(y+j*h/2, x+i*w/2)) < a-1.1) and (b <= 1 or math.degrees(math.atan2(y+j*h/2, x+i*w/2)) > b+1.1) for i in (-1, 0, 1) for j in (-1, 1))
@layout('share-chart', '一个整体分成几份，各占多少：一片圆锯片切成二到六块，最大的一块是红的，黑底', dict(title='text', label='text?', note='text?', items=('list', 2, 6, dict(name='text', value='number', pick='bool?'))), tone='dark', film='i0')
def saw(c, d):
    it = d['items']; n = len(it); V = [q['value'] for q in it]; f = c.f(700)
    if min(V) <= 0: c.stop('"items" values must be more than 0; leave out what has no share')
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    for i, q in enumerate(it):
        if '\n' in q['name']: c.stop(f'"items[{i+1}].name" must be one line')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), V.index(max(V))); C = cut(V, pk); pc = [f'{int(v/sum(V)*100+.5)}%' if v/sum(V) >= .005 else '<1%' for v in V]
    size = lambda i, z: (max(width(it[i]['name'], f, z), width(pc[i], f, z)), 2*z*1.2); fit_ = lambda i, hi, lo: next((z for z in range(hi, lo-1, -2) if seat(C[i][0], C[i][1], *size(i, z))), 0)
    Z = [fit_(i, 72 if i == pk else 46, 28) for i in range(n)]; inn = [z for i, z in enumerate(Z) if z and i != pk]; z0 = min(inn) if inn else 0; Z = [z if i == pk else z0 if z else 0 for i, z in enumerate(Z)]; o = ''; paths = ''; box = []
    for i, (a, b, k) in enumerate(C):
        A, B = math.radians(a), math.radians(b); r0, r1 = SR*SH, SR; pt = lambda r, w: f'{r*math.cos(w):.1f} {-r*math.sin(w):.1f}'; m = (A+B)/2
        paths += f'<path class="s{k}" d="M{pt(r1, A)}A{r1} {r1} 0 0 1 {pt(r1, B)}L{pt(r0, B)}A{r0:.1f} {r0:.1f} 0 0 0 {pt(r0, A)}Z"/>'; out = not Z[i]; z = Z[i] or 30; w, h = size(i, z)
        r = ST+18+(abs(math.cos(m))*w+abs(math.sin(m))*h)/2; u = None if out else seat(a, b, w, h); x, y = (960+u[0], SC-u[1]) if u else (960+r*math.cos(m), min(SC-r*math.sin(m), 996-h/2))
        if out:
            x = max(104+w/2, min(1816-w/2, x)); box.append((x-w/2, y-h/2, x+w/2, y+h/2))
            if math.hypot(min(abs(x-w/2-960), abs(x+w/2-960)), SC-y-h/2) < ST+6 or y-h/2 < 232: c.stop(f'"items[{i+1}]" is too small a share for its name to stand beside the blade; join the smallest ones as {c.z("“其他”", "Other")}, or shorten the name')
        o += f'<article class="st-share s{k}{" out" if out else ""}{" pick" if i == pk else ""}" style="left:{x:.1f}px;top:{y:.1f}px;font-size:{z}px">{el("h3", "", X(it[i]["name"]))}{el("strong", "", X(pc[i]))}</article>'
    if any(p[0] < q[2]+10 and q[0] < p[2]+10 and p[1] < q[3]+4 and q[1] < p[3]+4 for i, p in enumerate(box) for q in box[:i]): c.stop(f'several shares are too small for their names; join the smallest ones as {c.z("“其他”", "Other")}')
    kind = ''
    if d.get('label') or d.get('note'):
        lb, s1 = c.one('label', d.get('label') or '', 460, 32, 24) if d.get('label') else ('', ''); nt, s2 = c.one('note', d['note'], 460, 32, 24, 1, 400) if d.get('note') else ('', ''); kind = f'<div class="st-kind">{el("b", "", lb, s1) if lb else ""}{el("span", "", nt, s2) if nt else ""}</div>'
    alt = html.escape(', '.join(f'{plain(q["name"])} {p}' for q, p in zip(it, pc)))
    return head(c, d)+kind+f'<div class="st-saw" data-v="{",".join(str(v) for v in V)}" data-pk="{pk}"{"" if any(q.get("pick") for q in it) else " data-auto=1"} role="img" aria-label="{alt}"><i class="dk" aria-hidden="true"></i><i class="rg" aria-hidden="true"></i><svg viewBox="-960 -1080 1920 1080" aria-hidden="true">{paths}</svg><i class="gl" aria-hidden="true"></i><i class="hb" aria-hidden="true"></i></div><div class="st-shares">{o}</div>'
KC, KP, KS = 850, 385, 11.7      # pocket knife: height of the two hinges, their distance from the middle, step from one layer to the next
TOOL = dict(blade=(475, 28, 0), scissors=(437, 64, 26), opener=(395, 100, 0), glass=(442, 100, 0), cork=(436, 64, 34), saw=(450, 28, 48))      # length, angle of the drawing (0 = lying outward, 90 = straight up), half its width at the tip
FAN = {1: (54,), 2: (34, 76), 3: (28, 64, 100)}; ROOM = {1: (400,), 2: (270, 300), 3: (222, 240, 250)}
KIT = {3: 'blade scissors glass', 4: 'blade scissors glass saw', 5: 'blade scissors opener glass saw', 6: 'blade scissors opener glass cork saw'}
@layout('toolkit', '一样东西的三到六种本事：一把红柄折刀，每种本事是一件弹出来的工具，刀柄上印产品名', dict(title='text', label='text', items=('list', 3, 6, dict(name='text', text='text?', tool='text?'))), film='t0')
def knife(c, d):
    it = d['items']; n = len(it); nl = (n+1)//2; K = [q.get('tool') for q in it]
    for i, k in enumerate(K):
        if k and k not in TOOL: c.stop(f'"items[{i+1}].tool" must be one of {", ".join(TOOL)}'+Ctx.near(k, TOOL))
        if k and K.count(k) > 1: c.stop(f'"tool": "{k}" is used twice; every tool can be out only once')
    free = [k for k in KIT[n].split() if k not in K]+[k for k in TOOL if k not in K and k not in KIT[n].split()]; own = KIT[n].split(); K = [k or (own[i] if own[i] in free else None) for i, k in enumerate(K)]; free = [k for k in free if k not in K]; K = [k or free.pop(0) for k in K]
    if '\n' in d['label']: c.stop('"label" must be one line; it is printed on the handle')
    lb, s0 = c.one('label', d['label'], 700, 84, 40, ls=c.z(.02, 0)); P = []
    for i, k in enumerate(K):       # (left?, step from the outside in, angle)
        L = i < nl; m = nl if L else n-nl; j = i if L else n-1-i; P.append((L, j, FAN[m][j], ROOM[m][j]))
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], [p[3] for p in P], c.z(46, 42), 26, 1, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], [p[3] for p in P], c.z(30, 28), 20, 2, 400, lh=1.4); f7, f4 = c.f(700), c.f(400); z1 = float(re.sub(r'[^\d.]', '', s1) or c.z(46, 42)); z2 = float(re.sub(r'[^\d.]', '', s2) or c.z(30, 28)); o = ''; T = {0: '', 1: '', 2: ''}; box = []
    for i, (k, (L, j, a, room)) in enumerate(zip(K, P)):
        ln, a0, hw = TOOL[k]; g = -1 if L else 1; slot = {1: (1,), 2: (0, 1), 3: (0, 1, 2)}[nl if L else n-nl][j]; y0 = KC-(slot-1)*KS; r = math.radians(a); x = 960+g*(KP+ln*math.cos(r)); y = y0-.951*(ln*math.sin(r)+hw*abs(math.cos(r)))-6
        if k == 'glass': x = 960+g*(KP+(ln-102)*math.cos(r)); y = y0-.951*(ln-102)*math.sin(r)-106
        key = f'kit_{k}_'+('l' if L else 'r'); q = PART[key]; T[slot] += f'<i class="tl {k}" data-to="{i}" style="left:{960+g*KP+q[0]:.1f}px;top:{y0+q[1]:.1f}px;width:{q[2]}px;height:{q[3]}px;transform-origin:{-q[0]:.1f}px {-q[1]:.1f}px;rotate:{g*(a0-a)}deg;--shut:{g*(a0-180)}deg;background-image:url({c.img(key)})"></i>'
        w = max([width(html.unescape(nm[i]), f7, z1)]+[width(html.unescape(t), f4, z2) for t in tx[i].split('<br>') if t]); h = z1*1.25+(8+z2*1.4*len(tx[i].split('<br>')) if tx[i] else 0); cx = max(104+w/2, min(1816-w/2, x)); at = 'l' if cx > x+30 else 'r' if cx < x-30 else 'c'; box.append((cx-w/2, y-18-h, cx+w/2, y-18))
        o += f'<article class="st-kit {at}" style="left:{({"l": 104, "r": 1816, "c": cx})[at]:.0f}px;bottom:{1080-y+18:.0f}px">{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</article>'
    for i, p in enumerate(box):
        if any(p[0] < q[2]+12 and q[0] < p[2]+12 and p[1] < q[3]+6 and q[1] < p[3]+6 for q in box[:i]) or p[1] < 222: c.stop(f'the words beside tool {i+1} have no room; shorten "items[{i+1}].name" or "items[{i+1}].text"')
    return head(c, d)+f'<div class="st-knife4"><i class="b0"></i>{T[2]}<i class="b1"></i>{T[1]}<i class="b2"></i>{T[0]}<i class="b3"></i>{el("b", "", lb, s0)}</div>'+o

BT, BB = 300, 1000      # dumbbells: upper and lower end of the rows
@layout('dumbbell-chart', '两到六个对象各自以前是多少、现在是多少：一行一只哑铃，银的一头是以前，红的一头是现在，杆越长变化越大', dict(title='text', label='text', unit='text?', before_label='text?', after_label='text?', items=('list', 2, 6, dict(name='text', before='number', after='number'))), film='e0')
def bells(c, d):
    it = d['items']; n = len(it); A = [q['before'] for q in it]; B = [q['after'] for q in it]; dec = decimals(A+B); f = c.f(700); P = (BB-BT)/n; k = min(1.2, P*.66/170); u = d.get('unit') or ''
    mx, mn = max(A+B), min(A+B); lo = mn if mn < 0 else min(mn, max(.5*mx, mn-1.5*(mx-mn)) if mx > mn else .5*mx); hi = mx if mx > lo else lo+1; z0 = {2: 60, 3: 56, 4: 52, 5: 48, 6: 42}[n]
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], 380, {2: 60, 3: 56, 4: 52, 5: 48, 6: 44}[n], 26, 1, ls=c.z(0, -.01)); nz = float(re.sub(r'[^\d.]', '', s1) or {2: 60, 3: 56, 4: 52, 5: 48, 6: 44}[n]); s1 = f'font-size:{nz:.0f}px'
    dif = [round(b-a, dec) for a, b in zip(A, B)]; ta, tb, td = [fmt(v, dec) for v in A], [fmt(v, dec) for v in B], [fmt(v, dec, True) if v else c.z('没变', 'same') for v in dif]
    for vz in range(z0, 25, -2):
        wl = max(width(a if x <= y else b, f, vz*(.86 if x <= y else 1.16)) for a, b, x, y in zip(ta, tb, A, B)); wr = max(width(b if x <= y else a, f, vz*(1.16 if x <= y else .86)) for a, b, x, y in zip(ta, tb, A, B)); wd = max(width(t, f, vz*.86) for t in td)
        x0 = 104+max(width(html.unescape(t), f, nz) for t in nm)+56+wl+18+BL*k; x1 = 1816-wd-60-wr-18-BR*k
        if x1-x0 >= 560: break
    else: c.stop('names and figures leave no room for the bars; shorten the names or use a larger unit (万, 亿, k, M)')
    L = [d.get('before_label') or c.z('去年', 'Last year'), d.get('after_label') or c.z('今年', 'This year')]; lb, s2 = c.one('label', d['label'], 760, 32, 24); un, s3 = c.one('unit', u, 300, 32, 24, 1, 400) if u else ('', ''); kl, s4 = c.group(['before_label', 'after_label'], L, 260, 34, 24, 1); o = ''
    pos = lambda v: x0+(v-lo)/(hi-lo)*(x1-x0)
    for i in range(n):
        a, b = pos(A[i]), pos(B[i]); dn = B[i] < A[i]; o += f'<article class="st-bell{" down" if dn else ""}" style="--y:{BT+P*(i+.5):.1f}px;--a:{a:.1f}px;--b:{b:.1f}px">{el("h3", "", nm[i], s1)}<div class="bell" aria-hidden="true"><i class="hl"></i><i class="br"></i><i class="hr"></i></div>{el("strong", "a", X(ta[i]))}{el("strong", "b", X(tb[i]))}{el("strong", "d", X(td[i]))}</article>'
    alt = html.escape(', '.join(f'{plain(q["name"])} {a} → {b}' for q, a, b in zip(it, ta, tb)))
    return head(c, d)+f'<div class="st-ofwhat">{el("b", "", lb, s2)}{el("span", "", un, s3) if u else ""}</div><div class="st-key2"><i></i>{el("b", "was", kl[0], s4)}<i class="rd"></i>{el("b", "now", kl[1], s4)}</div><div class="st-bells" style="--k:{k:.4f};--p:{P:.2f}px;--vz:{vz}px;--x0:{x0:.1f}px;--x1:{x1:.1f}px" data-dec="{dec}" role="img" aria-label="{alt}">{o}</div>'

HF = 672      # hard hats: the line they stand on
@layout('team-roles', '一件事由谁负责：红安全帽是负责人，旁边二到五顶钢帽是组员，每人写姓名、职责、找他办什么，黑底', dict(title='text', items=('list', 3, 6, dict(name='text', role='text', text='text?'))), tone='dark', film='a0')
def hats(c, d):
    it = d['items']; n = len(it)-1; two = n > 3; col = {2: 2, 3: 3, 4: 2, 5: 3}[n]; X0 = 970 if n == 4 else 860; w1 = {2: 430, 3: 300, 4: 304, 5: 276}[n]; P = (1816-w1-X0)/(col-1); W = [P-24 if i % col < col-1 else w1 for i in range(n)]; crew = it[1:]
    for i, q in enumerate(it):
        for k in ('name', 'role'):
            if '\n' in q[k]: c.stop(f'"items[{i+1}].{k}" must be one line')
    f7 = c.f(700); nm, s0 = c.one('items[1].name', it[0]['name'], 680, 76, 44); rl, s1 = c.one('items[1].role', it[0]['role'], 680, 42, 28); tl, s2 = c.one('items[1].text', it[0]['text'], 680, 32, 24, 3, 400, lh=1.45) if it[0].get('text') else ('', '')
    F = [f'items[{i+2}].' for i in range(n)]; big = {2: 56, 3: 50, 4: 46, 5: 42}[n]
    if two:      # name and role share a line; when they do not fit side by side the role goes below
        for z in range(big, round(big*.8)-1, -1):
            if all(width(q['name'], f7, z)+20+width(q['role'], f7, z*.68) <= w for q, w in zip(crew, W)): side = True; break
        else: side = False; z = min(c.fit(F[i]+'name', q['name'], W[i], big, 24)[0] for i, q in enumerate(crew))
        rz = max(20, round(z*.68)); ro = [c.fit(F[i]+'role', q['role'], W[i], rz, 20) for i, q in enumerate(crew)] if not side else []; rz = min([rz]+[q[0] for q in ro])
    else: side = False; z = min(c.fit(F[i]+'name', q['name'], W[i], big, 24)[0] for i, q in enumerate(crew)); rz = min(c.fit(F[i]+'role', q['role'], W[i], {2: 38, 3: 34}[n], 22)[0] for i, q in enumerate(crew))
    to, s3 = c.group([a+'text' for a in F], [q.get('text') for q in crew], W, {2: 32, 3: 30}.get(n, 28), 20, 2 if two else 4, 400, lh=1.45, h=88 if two else 190); s3 = s3 or f'font-size:{dict([(2, 32), (3, 30)]).get(n, 28)}px'
    any_ = any(to); q0, q1 = PART['hat_rd'], PART['hat_st']; h1 = w1*q1[3]/q1[2]; step = 366 if any_ else 330
    if two:      # the hats of the upper row give way to the words above the lower row
        pz = float(re.sub(r'[^\d.]', '', s3)); h = 26+z*1.2+(0 if side else 2+rz*1.3)+(6+pz*1.45*max(len(t.split('<br>')) for t in to if t) if any_ else 0); h1 = min(h1, step-h-22); w1 = h1*q1[2]/q1[3]
    o = f'<article class="st-hat pick" style="left:104px;top:{HF}px;--w:680px;--h:{680*q0[3]/q0[2]:.1f}px"><div class="ht" aria-hidden="true"><i class="mr"></i><i class="im"></i></div><div class="tx">{el("h3", "", nm, s0)}{el("b", "", rl, s1)}{el("p", "", tl, s2) if tl else ""}</div></article>'
    y0 = 246+h1+(0 if any_ else 30)
    for i, q in enumerate(crew):
        x = X0+P*(i % col); y = y0+step*(i//col) if two else HF
        o += f'<article class="st-hat{" two" if two else ""}{" side" if side else ""}" style="left:{x:.1f}px;top:{y:.1f}px;--w:{w1:.1f}px;--h:{h1:.1f}px"><div class="ht" aria-hidden="true"><i class="mr"></i><i class="im"></i></div><div class="tx"><div>{el("h3", "", X(q["name"]), f"font-size:{z}px")}{el("b", "", X(q["role"]), f"font-size:{rz}px")}</div>{el("p", "", to[i], s3) if to[i] else ""}</div></article>'
    return head(c, d)+f'<div class="st-hats">{o}</div>'
TAG = {2: (470, 36), 3: (352, 28), 4: (266, 22)}      # metal tags: width of one, space between two
@layout('price-plans', '两到四档价格、套餐或版本：一档一块不锈钢吊牌，写名称、价格、包含什么，推荐的那档是红的', dict(title='text', note='text?', items=('list', 2, 4, dict(name='text', price='text', per='text?', points=('texts?', 1, 4), pick='bool?'))), film='g0')
def tags(c, d):
    it = d['items']; n = len(it); W, gap = TAG[n]; x0 = 1816-n*W-(n-1)*gap; pad = {2: 48, 3: 36, 4: 26}[n]; w = W-2*pad; f = c.f(700)
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), min(1, n-1)); room = x0-104-44
    z, ln = tall(c, d, lambda a, b: room, c.z(104, 88), c.z(60, 52), 1.2, 4); nt, s0 = c.one('note', d['note'], room, 32, 24, 4, 400, lh=1.5) if d.get('note') else ('', '')
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, {2: 52, 3: 46, 4: 40}[n], 24, 1, ls=c.z(0, -.01))
    for i, q in enumerate(it):
        if '\n' in q['price']: c.stop(f'"items[{i+1}].price" must be one line; what it is per goes into "per"')
    big = {2: 136, 3: 124, 4: 96}[n]; pz = next((z for z in range(big, 39, -2) if all(width(q['price'], f, z, -.02) <= w for q in it)), 0)
    if not pz: c.stop('a "price" is too long for its tag; write only the figure and put the rest into "per"')
    un, s3 = c.group('items[{}].per', [q.get('per') for q in it], w, {2: 34, 3: 32, 4: 28}[n], 20, 1, 400); has = any(un); cm = 12 if any(',' in q['price'] for q in it) else 0; P = [q.get('points') or [] for q in it]; m = max(len(p) for p in P); ps = ''
    y1 = 178+big*.92+(58+cm if has else 14)+24; free = 566-y1      # where the list may start; the height left for it
    if m:
        F = [(f'items[{i+1}].points[{j+1}]', t) for i, p in enumerate(P) for j, t in enumerate(p)]; top = {2: 36, 3: 32, 4: 28}[n]
        for z2, rows in [(z, 1) for z in range(top, round(top*.78), -1)]+[(z, 2) for z in range(top, 19, -1)]:
            try: got = {k: c.fit(k, t, w, z2, z2, rows, 400, lh=1.32)[1] for k, t in F}
            except Stop:
                if (z2, rows) == (20, 2): raise
                continue
            hs = [sum(len(got[f'items[{i+1}].points[{j+1}]'])*z2*1.32+z2*.34 for j in range(len(p))) for i, p in enumerate(P)]
            if max(hs) <= free: break
        else: c.stop('the "points" are too long for their tags; keep each to a few words')
        gapp = min(z2*.62, z2*.34+(free-max(hs))/m*.5); ps = f'font-size:{z2}px;--pg:{gapp:.1f}px'
    o = ''
    for i, q in enumerate(it):
        x = x0+i*(W+gap); y = 344 if i == pk else 276; k = 'rd' if i == pk else 'st'; b = PART[f'tag_{n}']
        li = ''.join(el('p', '', J(got[f'items[{i+1}].points[{j+1}]'])) for j in range(len(P[i])))
        o += f'<article class="st-hang{" pick" if i == pk else ""}" style="left:{x}px;top:{y}px;width:{W}px"><i class="mt" aria-hidden="true" style="left:{W/2+b[0]:.1f}px;top:{b[1]:.1f}px;width:{b[2]}px;height:{b[3]}px;background-image:url({c.img(f"tag_{n}_{k}")})"></i><div class="tx" style="left:{pad}px;right:{pad}px">{el("h3", "", nm[i], s1 or f"font-size:{ {2: 52, 3: 46, 4: 40}[n]}px")}{el("strong", "", X(q["price"]), f"font-size:{pz}px")}{el("b", "", un[i], s3 or f"font-size:{ {2: 34, 3: 32, 4: 28}[n]}px") if un[i] else ""}</div>'+(f'<div class="ls" style="left:{pad}px;right:{pad}px;top:{y1:.0f}px;{ps}">{li}</div>' if li else '')+'</article>'
    return el('h2', 'st-title', spans(ln), f'font-size:{z}px')+(el('p', 'st-fine', nt, s0) if nt else '')+f'<div class="st-hangs" style="--big:{big}px;--cm:{14+cm}px">{o}</div>'

SX, SY = 960, 764      # balance: where the beam turns
@layout('pros-cons', '一件事的好处和坏处（或两种选择的理由）：一条理由一块砝码，放在天平两边，哪边重往哪边沉，红底', dict(title='text', label='text?', left_label='text?', right_label='text?', left=('texts', 1, 4), right=('texts', 1, 4), lean='text?'), tone='red', film='j0')
def balance(c, d):
    A, B = d['left'], d['right']; m = max(len(A), len(B)); k = {1: 1.12, 2: 1.10, 3: 1.08, 4: .98}[m]; lean = (d.get('lean') or '').strip().lower(); ok = ('left', 'right', 'even')
    if lean and lean not in ok: c.stop(f'"lean" must be one of {", ".join(ok)}'+Ctx.near(lean, ok))
    g = len(A)-len(B); g = {'left': max(1, g), 'right': min(-1, g), 'even': 0}.get(lean, g); th = 0 if not g else math.copysign(4.6 if abs(g) == 1 else 6.2, g)      # degrees; left side down = positive
    f = [f'left[{i+1}]' for i in range(len(A))]+[f'right[{i+1}]' for i in range(len(B))]; tx, s1 = c.group(f, A+B, 500*k, round(44*k), 24, 1); s1 = s1 or f'font-size:{round(44*k)}px'
    H = [d.get('left_label') or c.z('好处', 'For'), d.get('right_label') or c.z('麻烦', 'Against')]; hd, s2 = c.group(['left_label', 'right_label'], H, 560*k, 48, 28, 1); s2 = s2 or 'font-size:48px'; dy = 455*k*math.sin(math.radians(th)); o = ''
    for sd, L, sg, off in (('l', A, 1, 0), ('r', B, -1, len(A))):
        t = 'st' if sd == 'l' else 'dk'; n = len(L); y = SY+sg*dy; blocks = ''.join(f'<div class="wt" style="--i:{n-1-i}"><i aria-hidden="true"></i>{el("p", "", tx[off+i], s1)}</div>' for i in range(n))
        o += f'<div class="st-pan {sd}" style="--y:{y:.1f}px;--n:{n}"><i class="pn" aria-hidden="true"></i><i class="tr" aria-hidden="true"></i>{blocks}{el("h3", "", hd[sd == "r"], s2)}</div>'
    lb = ''
    if d.get('label'):
        if '\n' in d['label']: c.stop('"label" must be one line; it stands on the foot of the balance')
        q, s3 = c.one('label', d['label'], 372*k, round(36*k), 20); lb = el('b', '', q, s3 or f'font-size:{round(36*k)}px')
    alt = html.escape(f'{plain(H[0])}: {len(A)}, {plain(H[1])}: {len(B)}'); return head(c, d)+f'<div class="st-tilt" style="--k:{k};--th:{-th:.2f}deg" data-th="{th:.2f}" role="group" aria-label="{alt}"><i class="bs" aria-hidden="true"></i><i class="bm" aria-hidden="true"></i>{lb}{o}</div>'

GY, TOPY, LOW = 868, 490, 60      # roller coaster: the ground, the highest the track may go, the least height of the track
def rail(V, g, sub, x0):
    """Heights above the ground → the points of the months, their slopes and the path of the track; the same sums as in motion.js."""
    mx, mn = max(V), min(V); lo = (0 if mn <= .5*mx else mn-.6*(mx-mn)) if mn >= 0 else mn; lo = lo if mx > lo else mx-1; H = [LOW+(v-lo)/(mx-lo)*(GY-TOPY-LOW) for v in V]; P = g*sub; n = len(V); D = [(b-a)/P for a, b in zip(H, H[1:])]
    S = [0]+[0 if a*b <= 0 else 2*a*b/(a+b) for a, b in zip(D, D[1:])]+[0]; q = [(x0+i*P, GY-h) for i, h in enumerate(H)]; t = f'M-20 {q[0][1]:.1f}H{x0:.1f}'
    for i in range(n-1): (a, y), (b, z) = q[i], q[i+1]; t += f'C{a+P/3:.1f} {y-S[i]*P/3:.1f} {b-P/3:.1f} {z+S[i+1]*P/3:.1f} {b:.1f} {z:.1f}'
    def at(x):
        u = (x-x0)/P; i = int(u) if u > 0 else 0
        if u <= 0: return H[0]
        if i >= n-1: return H[-1]
        t = u-i; return (2*t**3-3*t*t+1)*H[i]+(t**3-2*t*t+t)*P*S[i]+(3*t*t-2*t**3)*H[i+1]+(t**3-t*t)*P*S[i+1]
    return q, t+'H1960', at
@layout('line-chart', '一项指标在四到十三个时期里的起伏走势，停在最新一期：红色过山车轨道就是折线，小车停在最后，黑底', dict(title='text', label='text', unit='text?', items=('list', 4, 13, dict(name='text', value='number')), lead='text?'), tone='dark', film='o0')
def coaster(c, d):
    it = d['items']; n = len(it); V = [q['value'] for q in it]; dec = decimals(V); f = c.f(700); lab = [fmt(v, dec) for v in V]; u = d.get('unit') or ''
    sub = min(range(1, 5), key=lambda s: abs(math.log((1690/((n-1)*s+2.5))/122))); N = (n-1)*sub
    for _ in range(2): w0 = width(lab[0], f, 36); x0 = 104+max(30, w0/2); g = (1822-x0)/(N+2.5)      # one cell of the track is as long as one car
    P = g*sub; vz = next((z for z in range(38, 21, -1) if all(width(t, f, z) <= P-14 for t in lab)), 0)
    if not vz: c.stop('the figures are too long to stand side by side; use a larger unit (万, 亿, k, M)')
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], P-8, 28, 18, 1, 400); lb, s2 = c.one('label', d['label'], 900, 32, 24); un, s3 = c.one('unit', u, 300, 32, 24, 1, 400) if u else ('', ''); q, path, at = rail(V, g, sub, x0); k = g/5; tw = PART['ride_tower'][2]
    towers = ''.join(f'<i class="tw" style="--x:{x0+j*g:.1f}px;--h:{min(at(x0+j*g-20), at(x0+j*g+20)):.1f}px"></i>' for j in range(int((1920-x0)/g)+2) if x0+j*g < 1945); cars = ''
    for j, m in ((N+1, 'car'), (N+2, 'nose')): b = PART['ride_'+m]; cars += f'<i class="cr {m}" style="left:{x0+j*g+b[0]*k:.1f}px;top:{b[1]*k:.1f}px;width:{b[2]*k:.1f}px;height:{b[3]*k:.1f}px;transform-origin:{-b[0]*k:.1f}px {-b[1]*k:.1f}px;background-image:url({c.img("ride_"+m)})"></i>'
    top = V[-1] >= max(V) and V.count(max(V)) == 1; low = V[-1] <= min(V) and V.count(min(V)) == 1; ld = d.get('lead') or (c.z(f'{it[-1]["name"]}，最高的一次', f'{it[-1]["name"]}, the highest yet') if top else c.z(f'{it[-1]["name"]}，最低的一次', f'{it[-1]["name"]}, the lowest yet') if low else it[-1]['name']); room = 1816-(q[-1][0]+16); bz = next((z for z in range(112, 55, -2) if width(lab[-1], f, z, -.03) <= room), 56); lt, s4 = c.one('lead', ld, room+60, 32, 20, 1, 400)
    o = ''.join(f'<article class="st-mon" style="left:{p[0]:.1f}px">{el("strong", "", X(lab[i]), f"font-size:{vz}px")}{el("h3", "", nm[i], s1)}</article>' for i, p in enumerate(q)); lines = ''.join(f'<path class="{a}" d="{path}"/>' for a in ('r1', 'r2', 'r3', 'r4', 'r5', 'r6', 'ti'))
    alt = html.escape(plain(d['label'])+': '+', '.join(plain(a['name'])+' '+b for a, b in zip(it, lab)))
    return head(c, d)+f'<div class="st-gauge2">{el("b", "", lb, s2)}{el("span", "", un, s3) if u else ""}</div><div class="st-ride" style="--ly:{q[-1][1]:.1f}px" data-g="{g:.3f}" data-sub="{sub}" data-x="{x0:.2f}" data-y="{GY},{TOPY},{LOW}" data-dec="{dec}" role="img" aria-label="{alt}"><i class="gd" aria-hidden="true"></i><div class="tws" aria-hidden="true">{towers}</div><div class="crs" aria-hidden="true">{cars}</div><svg viewBox="0 0 1920 1080" aria-hidden="true">{lines}</svg></div>{o}<div class="st-here" style="--ly:{q[-1][1]:.1f}px;--up:{3.62*k:.1f}px">{el("p", "", lt, s4)}{el("strong", "", X(lab[-1]), f"font-size:{bz}px")}</div>'
FLOOR = 968      # magnet: the floor the balls lie on
REST = (-1, 2, 0, 3, -3, -4, -5, -6, -7, -8, 1, -2)      # the places on the floor in the order they are taken, counted in balls from the middle of the magnet; the last two are under the poles
@layout('x-out-of-y', '几个里有几个：红色磁铁吸起几颗钢球，剩下的留在地上，配一个很大的数字', dict(title='text', value='number', total='number', unit='text?', note='text?'), film='b0')
def magnet(c, d):
    v, n = d['value'], d['total']
    if v != int(v) or n != int(n) or not 3 <= n <= 12 or not 1 <= v <= n: c.stop('"total" must be a whole number from 3 to 12 and "value" a whole number from 1 to "total"; turn larger figures into "7 out of 10"')
    v, n = int(v), int(n); rows = (n+1)//2; D = min(132, FLOOR/(rows+4.16)); k = D/112; y0 = FLOOR-rows*D; cx = 1816-4*D; room = cx-246.5*k-56-104; U = G = ''
    z, ln = tall(c, d, lambda a, b: room, c.z(104, 92), c.z(60, 52), 1.2, 3); th = len(ln)*z*1.2; f = c.f(700); un, s1 = c.one('unit', d['unit'], 220, 56, 30, 1, 700) if d.get('unit') else ('', '')
    nt, s2 = c.one('note', d['note'], room, 32, 24, 2, 400, lh=1.5) if d.get('note') else ('', ''); nl = nt.split('<br>') if nt else []; edge = min([cx+(REST[i-v]+.5)*D-D/2 for i in range(v, n)]+[1920]); low = FLOOR if 104+max([width(html.unescape(t), c.f(400), 32) for t in nl]+[0])+56 <= edge and 104+room*.8 <= edge else FLOOR-D-24; base = low-(len(nl)*48+58 if nl else 0); free = base-(84+th); bz = next((q for q in range(400, 199, -10) if width(str(v), f, q, -.04)+width(f'/{n}', f, q*.4, -.02)+(width(plain(d['unit']), f, 56)+20 if un else 0) <= room and q*.71 <= free-84), 200)
    for i in range(n):
        up = i < v; a = (-2 if i%2 == 0 else 1) if up else REST[i-v]; y = y0+(i//2+.5)*D if up else FLOOR-D/2; t = f'<i style="left:{cx+(a+.5)*D:.1f}px;top:{y:.1f}px"></i>'; U, G = (U+t, G) if up else (U, G+t)
    alt = html.escape(c.z(f'{n} 个里有 {v} 个', f'{v} out of {n}'))
    return el('h2', 'st-title', spans(ln), f'font-size:{z}px')+f'<div class="st-pull" style="--k:{k:.4f};--d:{D:.2f}px;--cx:{cx:.1f}px;--y0:{y0:.1f}px" data-n="{n}" data-d="{D:.3f}" data-cx="{cx:.2f}" role="img" aria-label="{alt}"><div class="fl0">{G}</div><div class="up">{U}<b class="mg" aria-hidden="true"></b></div></div><div class="st-of" style="--z:{bz}px;--b:{base:.0f}px">{el("strong", "", X(v))}{el("span", "", f"/{n}")}{el("b", "", un, s1) if un else ""}</div>'+(el('p', 'st-fine', nt, s2, f'bottom:{1080-low-8:.0f}px') if nt else '')

@layout('data-table', '两到六列、两到六行的表格：机场翻牌显示屏，一格一块翻牌，可以挑一行标红，黑底', dict(title='text', columns=('texts', 2, 6), rows=('list', 2, 6, dict(cells=('texts', 2, 6), pick='bool?'))), tone='dark', film='d0')
def board(c, d):
    C, R = d['columns'], d['rows']; m, n = len(C), len(R); f = c.f(700); g = 10; W = 1712-2*50; ls = c.z(0, -.01)
    for i, q in enumerate(R):
        if len(q['cells']) != m: c.stop(f'"rows[{i+1}].cells" has {len(q["cells"])} items, but there are {m} columns')
        for j, t in enumerate(q['cells']):
            if '\n' in t: c.stop(f'"rows[{i+1}].cells[{j+1}]" must be one line')
    if sum(bool(q.get('pick')) for q in R) > 1: c.stop('only one of "rows" can have "pick": true')
    h = min({2: 160, 3: 136, 4: 130}.get(n, 116), (568-(n-1)*g)/n); big = round(min(64, h*.49)); pad = 27; w1 = lambda t, z: width(t, f, z, ls); hz0 = 30
    def need(z): hz = min(hz0, z); return [max([w1(t, z)+2*pad for t in [q['cells'][j] for q in R]]+[w1(C[j], hz)+18]) for j in range(m)], hz
    for z in range(big, 21, -1):
        N, hz = need(z)
        if sum(N)+(m-1)*g <= W: break
    else:
        j = max(range(m), key=lambda j: N[j]); c.stop(f'the table is too wide; shorten the words in column {j+1} ("{C[j]}") or leave out a column')
    x = W-(m-1)*g-sum(N); ws = [a+x*(.5/m+.5*a/sum(N)) for a in N]; H = 72+28+64+n*h+(n-1)*g; top = 246+max(0, 732-H)*.42; o = ''
    hd = ''.join(el('b', 'l' if not j else '', X(plain(t)), f'width:{ws[j]:.1f}px') for j, t in enumerate(C))
    for q in R:
        k = ' pick' if q.get('pick') else ''; o += f'<div class="rw{k}" role="row">'+''.join(f'<div class="fl{"" if j else " l"}" role="cell" style="width:{ws[j]:.1f}px"><i class="a" aria-hidden="true"></i><i class="b" aria-hidden="true"></i>{el("p", "", X(t))}</div>' for j, t in enumerate(q['cells']))+'</div>'
    return head(c, d)+f'<div class="st-flaps" role="table" style="top:{top:.1f}px;height:{H:.1f}px;--h:{h:.2f}px;--z:{z}px;--hz:{hz}px"><i class="cs" aria-hidden="true" style="background-image:url({c.img(f"board_case{min(n, 5)}")})"></i><div class="hd" role="row">{hd}</div>{o}</div>'

def bow(x, a, b, y, sag):
    """A rod that hangs from (x, y): its height at any place, and its path from a to b."""
    e = max(x-a, b-x, 1); r = sag/e/e; at = lambda t: y+r*(t-x)**2; return at, f'M{a:.1f} {at(a):.1f}Q{(a+x)/2:.1f} {y:.1f} {x:.1f} {y:.1f}T{b:.1f} {at(b):.1f}' if abs((x-a)-(b-x)) < 1 else f'M{a:.1f} {at(a):.1f}Q{(a+x)/2:.1f} {y:.1f} {x:.1f} {y:.1f}Q{(b+x)/2:.1f} {y:.1f} {b:.1f} {at(b):.1f}'
@layout('org-chart', '组织架构、项目分工、分类：一架挂起来的钢风铃，最上面一片是负责人，下面两到五组，每组再挂几片，红底', dict(title='text', lead='text', lead_note='text?', items=('list', 2, 5, dict(name='text', note='text?', members=('texts?', 1, 5)))), tone='red', film='k0')
def mobile(c, d):
    G = d['items']; n = len(G); M = [q.get('members') or [] for q in G]; deep = any(M); L = [max(len(m), 1.25 if deep else 1) for m in M]; S = sum(L)
    if sum(len(m) for m in M) > 12: c.stop('there are more than 12 "members" in all; keep the most important ones')
    p = min(262 if deep else 420, 1712/S); x = 960-p*S/2; X_ = []      # one member is as wide as p
    for l in L: X_.append(x+p*l/2); x += p*l
    d2 = min(172, p-20); d1 = min(224, *(p*l-22 for l in L)) if deep else min(288, p-34); d0 = 272 if deep else 290; xl = max(1030, min(1240, sum(X_)/n)); xl = min(xl, X_[-1]-60); yl = 226 if deep else 236; r0, r1, r2 = d0/2, d1/2, d2/2
    y1 = yl+1.045*r0; at, main = bow(xl, X_[0], X_[-1], y1, .088*max(xl-X_[0], X_[-1]-xl)); c1 = max(at(X_[0]), at(X_[-1]))+(38 if deep else 124)+1.09*r1; room = xl-r0-60-104
    z, ln = tall(c, d, lambda a, b: room if b <= 270 else 0, c.z(104, 88), c.z(50, 44), 1.2, 4)
    a0, s0 = c.one('lead', d['lead'], d0*.80, 58, 28); b0, t0 = c.one('lead_note', d['lead_note'], d0*.74, 32, 20, 1, 400) if d.get('lead_note') else ('', '')
    a1, s1 = c.group('items[{}].name', [q['name'] for q in G], d1*.82, round(min(50, d1*.225)), 22); b1, t1 = c.group('items[{}].note', [q.get('note') for q in G], d1*.74, round(min(30, d1*.135)), 18, 1, 400)
    a2, s2 = c.group([f'items[{i+1}].members[{j+1}]' for i, m in enumerate(M) for j in range(len(m))], [t for m in M for t in m], d2*.82, round(min(38, d2*.23)), 18, 2, h=d2*.6, lh=1.2) if deep else ([], '')
    rod = lambda q, on, px, py: f'<svg class="ar" data-on="{on}" data-x="{px:.2f}" data-y="{py:.2f}" viewBox="0 0 1920 1080" aria-hidden="true" style="transform-origin:{px:.2f}px {py:.2f}px">'+''.join(f'<path class="{k}" d="{q}"/>' for k in ('s1', 's2', 'a1', 'a2', 'a3'))+'</svg>'
    def disc(k, on, px, py, cy, dd, tx, st_): return f'<div class="st-dc {k}" data-on="{on}" data-x="{px:.2f}" data-y="{py:.2f}" style="left:{px:.1f}px;top:{cy:.1f}px;--d:{dd:.1f}px;--w:{cy-1.09*dd/2-py:.1f}px"><u aria-hidden="true"></u><i aria-hidden="true"></i><div>{tx}</div></div>'
    o = rod(main, 0, xl, y1); low = c1+1.045*r1; j = 0
    for i, q in enumerate(G):
        k = len(M[i]); y = at(X_[i]); o += disc('k1' if k else 'k1 end', 0, X_[i], y, c1, d1, el('h3', '', a1[i], s1 or f'font-size:{round(min(50, d1*.225))}px')+(el('p', '', b1[i], t1 or f'font-size:{round(min(30, d1*.135))}px') if b1[i] else ''), '')
        if not k: continue
        a = X_[i]-p*(k-1)/2; b = X_[i]+p*(k-1)/2; f_, path = bow(X_[i], a, b, low, .10*(b-a)/2 if k > 1 else 0); c2 = low+.10*p*(max(map(len, M))-1)/2+34+1.09*r2
        if k > 1: o += rod(path, i+1, X_[i], low)
        for u in range(k): xx = a+p*u; o += disc('k2', i+1 if k > 1 else -i-1, xx, f_(xx), c2, d2, el('p', '', a2[j], s2 or f'font-size:{round(min(38, d2*.23))}px'), ''); j += 1
    return el('h2', 'st-title', spans(ln), f'font-size:{z}px')+f'<div class="st-mob" data-y="{y1:.2f}">{o}{disc("k0", 0, xl, -40, yl, d0, el("h3", "", a0, s0 or "font-size:58px")+(el("p", "", b0, t0 or "font-size:32px") if b0 else ""), "")}</div>'
DECK = 846      # pistons: the upper face of the engine block = nought
def slots(n):
    """Every bar of the chart has a slot of one width: two for a pair, one (or two) between pairs → (slots a group moves on, width, left edge)."""
    gs = 2 if n == 2 else 1; C = 2*n+gs*(n-1); w = min(200, 1632/C); return 2+gs, w, 960-C*w/2
def grown(c, a, b, unit, dec):
    if '%' in unit: v = round(b-a, dec); return (fmt(v, dec, True)+c.z(' 个百分点', ' pts')) if v else c.z('没变', 'same')
    if not a: return ''
    v = (b-a)/a*100; t = 1 if abs(v) >= 1 or not v else 10; v = math.copysign(math.floor(abs(v)*t+.5)/t, v); return fmt(v, 0 if v == int(v) else 1, True)+'%' if v else c.z('没变', 'same')
@layout('paired-bars', '两到六组，每组比两个数（去年和今年、计划和实际、我们和对手）：一排发动机活塞，银的是以前，红的是现在，升多高就是多少，下面自动算涨了百分之几，黑底', dict(title='text', label='text', unit='text?', before_label='text?', after_label='text?', items=('list', 2, 6, dict(name='text', before='number', after='number'))), tone='dark', film='r0')
def pistons(c, d):
    it = d['items']; n = len(it); A = [q['before'] for q in it]; V = [q['after'] for q in it]; dec = decimals(A+V); f = c.f(700); G, w, x0 = slots(n); D = w*.9; u = d.get('unit') or ''; mx = max(A+V)
    for i, q in enumerate(it):
        for k in ('before', 'after'):
            if q[k] < 0: c.stop(f'"items[{i+1}].{k}" is below zero; a piston cannot stand lower than the block. Use dumbbell-chart')
    if mx <= 0: c.stop('all figures are 0; there is nothing to compare')
    ta, tb = [fmt(v, dec) for v in A], [fmt(v, dec) for v in V]; gr = [grown(c, a, b, u, dec) for a, b in zip(A, V)]
    vz = next((z for z in range(60, 23, -2) if max(max(width(t, f, z*.82) for t in ta), max(width(t, f, z) for t in tb)) <= w*1.0), 0)
    if not vz: c.stop('the figures are too long for this many pairs; use a larger unit (万, 亿, k, M) or fewer decimals')
    U = (DECK-(302+vz*1.2+D*.12+8))/mx; wide = (2 if n < 3 else 2.7)*w
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], wide, {2: 40, 3: 40, 4: 38, 5: 34, 6: 32}[n], 24, 1, 400)
    gz = next((z for z in range({2: 56, 3: 56, 4: 52, 5: 46, 6: 42}[n], 23, -2) if max(width(t, f, z) for t in gr) <= wide), 24)
    L = [d.get('before_label') or c.z('去年', 'Last year'), d.get('after_label') or c.z('今年', 'This year')]; lb, s2 = c.one('label', d['label'], 760, 32, 24); un, s3 = c.one('unit', u, 300, 32, 24, 1, 400) if u else ('', ''); kl, s4 = c.group(['before_label', 'after_label'], L, 260, 34, 24, 1); P = N = ''
    for i in range(n):
        for j, (v, t) in enumerate(((A[i], ta[i]), (V[i], tb[i]))): x = x0+(G*i+j+.5)*w; P += f'<i class="ps{" now" if j else ""}" style="--x:{x:.2f}px;--v:{r2(v)}"><u></u></i>'; N += f'<strong class="{"b" if j else "a"}" style="--x:{x:.2f}px;--v:{r2(v)}"{E}>{X(t)}</strong>'
        N += f'<article style="left:{x0+(G*i+1)*w:.2f}px">{el("h3", "", nm[i], s1)}<p{E}>{X(gr[i])}</p></article>'
    alt = html.escape(', '.join(f'{plain(q["name"])} {a} → {b}' for q, a, b in zip(it, ta, tb)))
    return head(c, d)+f'<div class="st-ofwhat">{el("b", "", lb, s2)}{el("span", "", un, s3) if u else ""}</div><div class="st-key2"><i></i>{el("b", "was", kl[0], s4)}<i class="rd"></i>{el("b", "now", kl[1], s4)}</div><div class="st-engine" style="--d:{D:.2f}px;--u:{U:.5f}px;--vz:{vz}px;--gz:{gz}px" data-dec="{dec}" data-w="{w:.3f}" data-x0="{x0:.3f}" data-g="{G}" role="img" aria-label="{alt}"><b class="bk" aria-hidden="true" style="background-image:url({c.img(f"block{n}_b")})"></b><div class="run" aria-hidden="true">{P}</div><b class="ft" aria-hidden="true" style="background-image:url({c.img(f"block{n}_f")})"></b></div><div class="st-pst" style="--d:{D:.2f}px;--u:{U:.5f}px;--vz:{vz}px;--gz:{gz}px">{N}</div>'

FY_, FK = 636, 1.28      # fish bone: height of the spine, size of the head
@layout('root-causes', '一个问题的三到八条原因：一副钢鱼骨，红色鱼头上写问题，上下的大刺各指着一条原因', dict(title='text', problem='text', items=('list', 3, 8, dict(name='text', text='text?'))), film='s0')
def fish(c, d):
    it = d['items']; n = len(it); m = (n+1)//2; hx = 1816-205*FK; a = hx-215; q = min(680, (a-505)/max(1, m-1)); X0 = [a-q*(m-1-i) for i in range(m)]; k = 1.02; w = min(470, q-44); H = 134
    nm, s1 = c.group('items[{}].name', [t['name'] for t in it], w, {2: 46, 3: 46, 4: 40}[m], 26, 1); tx, s2 = c.group('items[{}].text', [t.get('text') for t in it], w, {2: 30, 3: 30, 4: 27}[m], 22, 2, 400, lh=1.4)
    p = d['problem'].strip()
    if '\n' not in p:      # a few words fill the head better in two lines
        for z in range(64, 39, -2):
            t = _even(tokens(p), c.f(700), z, 172, 0, 2, True, True)
            if t: p = '\n'.join(t[1]); break
    pr, s3 = c.one('problem', p, 172, 64, 28, 2, lh=1.16); o = ''; sx = hx-54*FK; st = q/round(q/39); L = [X0[-1]+st*i for i in range(-60, 12)]; L = [x for x in L if 272 < x < sx]; nb = len(L); L = [(x, 'b', .84+.32*i/nb) for i, x in enumerate(L)]; tail = L[0][0]-st*.5-10; tk = (tail-102)/160
    near = lambda x: min(range(nb), key=lambda i: abs(L[i][0]-x)); big = {near(x): j for j, x in enumerate(X0)}; mid = sorted(big); small = set()
    for u, v in zip([max(-1, mid[0]-(9 if m < 3 else 6))]+mid, mid):      # short bones between two long ones
        g = v-u; r = max(1, round(g/3.4)-1) if g >= 4 else 0; small |= {u+round(g*(i+1)/(r+1)) for i in range(r)}
    small = {i for i in small if 1 <= i < nb-1 and i not in big}
    for g in range(0, nb, 3):      # three vertebrae with their ribs move as one piece
        part = ''; cx = sum(L[i][0] for i in range(g, min(nb, g+3)))/len(range(g, min(nb, g+3)))
        for i in range(g, min(nb, g+3)):
            x, _, z = L[i]
            if i in big: j = big[i]; part += f'<i class="ru" style="left:{x:.1f}px;--k:{k}"></i>'+(f'<i class="rd" style="left:{x:.1f}px;--k:{k}"></i>' if m+j < n else f'<i class="td" style="left:{x:.1f}px;--k:.66"></i>')
            elif i in small: part += f'<i class="tu" style="left:{x:.1f}px;--k:.64"></i><i class="td" style="left:{x:.1f}px;--k:.64"></i>'
        part += ''.join(f'<i class="bd" style="left:{L[i][0]:.1f}px;--k:{L[i][2]*st/34:.4f}"></i>' for i in range(g, min(nb, g+3))); o += f'<div class="sg" data-x="{cx:.1f}" style="transform-origin:{cx:.1f}px {FY_}px">{part}</div>'
    T = ''
    for i in range(n):
        up = i < m; j = i if up else i-m; tip = L[near(X0[j])][0]-113*k; y = FY_-(208*k+20) if up else FY_+208*k+18
        T += f'<article class="{"up" if up else "dn"}" style="left:{tip-w/2:.1f}px;width:{w:.1f}px;top:{y:.1f}px">{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</article>'
    return head(c, d)+f'<div class="st-fish" style="--y:{FY_}px"><div class="sg" data-x="{tail:.1f}" style="transform-origin:{tail:.1f}px {FY_}px"><i class="tl" style="left:{tail:.1f}px;--k:{tk:.4f}"></i></div>{o}<div class="sg hd" data-x="{hx:.1f}" style="transform-origin:{hx:.1f}px {FY_}px"><i class="hx" style="left:{hx:.1f}px;--k:{FK}"></i><h3 style="left:{hx-9:.1f}px{";"+s3 if s3 else ""}">{pr}</h3></div></div><div class="st-why">{T}</div>'

@layout('contact', '联系方式：一台红色拨盘电话，左边一个很大的电话号码，下面可以写邮箱、地址、营业时间，能放自己的二维码，黑底', dict(title='text', phone='text', items=('list?', 0, 3, dict(label='text', text='text')), image='image?'), tone='dark', film='w0')
def phone(c, d):
    it = d.get('items') or []; room = 720; f = c.f(700); z, ln = tall(c, d, lambda a, b: 700, c.z(104, 92), c.z(56, 48), 1.2, 3); top = 104+len(ln)*z*1.2
    if '\n' in d['phone']: c.stop('"phone" must be one line')
    pz = next((q for q in range(116, 47, -2) if width(d['phone'], f, q, -.01) <= 630), 0)
    if not pz: c.stop('"phone" is too long; write one number (about 20 characters)')
    qr = ''; x = 104; low = 966; h = 0; n = len(it)
    if d.get('image'):
        src, iw, ih = c.picture('image', d['image']); r = min(212/iw, 212/ih); qr = f'<div class="st-qr" style="top:{low-228}px;width:{iw*r+16:.0f}px;height:{ih*r+16:.0f}px"><img src="{src}" alt="{c.z("二维码", "QR code")}" draggable="false"></div>'; x = 104+iw*r+16+40; h = 228
    lw = 0; rows = ''; rh = 62
    if n:
        lb, s1 = c.group('items[{}].label', [q['label'] for q in it], 150, 30, 24, 1, 400); lz = float(re.sub(r'[^\d.]', '', s1) or 30); lw = max(width(html.unescape(t), c.f(400), lz) for t in lb)+30
        tx, s2 = c.group('items[{}].text', [q['text'] for q in it], 104+676-x-lw, 34, 24, 2 if n < 3 or not qr else 1, 400, lh=1.4); y = low
        H = [max(rh, len(t.split('<br>'))*48+14) for t in tx]; h = max(h, sum(H)); y = low-(h+sum(H))/2 if qr and sum(H) < h else low-sum(H)
        for i in range(n): rows += f'<div style="top:{y:.0f}px;left:{x:.0f}px">{el("span", "", lb[i], (s1+";" if s1 else "")+f"width:{lw:.0f}px")}{el("p", "", tx[i], s2)}</div>'; y += H[i]
    base = low-h-(56 if h else 0); free = base-pz*.76-top
    if free < 24: c.stop('the title, the number and the lines below it do not fit; shorten the title or leave out one of "items"')
    return el('h2', 'st-title', spans(ln), f'font-size:{z}px')+f'<div class="st-tel" aria-hidden="true"><i class="bd"></i><i class="dl"></i><i class="cp"></i><i class="sp"></i><i class="hs"></i></div><strong class="st-call" style="top:{base-pz*.5:.0f}px;font-size:{pz}px"{E}>{X(d["phone"])}</strong>{qr}<div class="st-reach">{rows}</div>'
LIP = 868      # lipsticks: the floor they stand on = nought
@layout('stacked-columns', '三到八期（或三到八家），每一期的总数由两部分叠成（老客和新客、线上和线下、成本和利润）：一排口红，银色管身是垫底的一部分，红色膏体是想突出的那部分，下面自动合计', dict(title='text', label='text', unit='text?', base_label='text', top_label='text', items=('list', 3, 8, dict(name='text', base='number', top='number'))), film='p0')
def lipsticks(c, d):
    it = d['items']; n = len(it); A = [q['base'] for q in it]; B = [q['top'] for q in it]; dec = decimals(A+B); f = c.f(700); P = 1712/n; D = min(168, P*.56); k = D/150; u = d.get('unit') or ''
    for i, q in enumerate(it):
        for key in ('base', 'top'):
            if q[key] < 0: c.stop(f'"items[{i+1}].{key}" is below zero; a stacked column cannot hold a negative part. Use improvement-waterfall')
    mx = max(a+b for a, b in zip(A, B))
    if mx <= 0: c.stop('all figures are 0; there is nothing to stack')
    ta, tb = [fmt(v, dec) for v in A], [fmt(v, dec) for v in B]; sm = [c.z('共 ', 'Total ')+fmt(a+b, dec) for a, b in zip(A, B)]; w = P-c.z(24, 20)
    vz = next((z for z in range(60, 23, -2) if max(width(t, f, z, -.01) for t in tb) <= P-18), 0)
    if not vz: c.stop('the figures are too long for this many columns; use a larger unit (万, 亿, k, M) or fewer decimals')
    U = (LIP-(296+vz*1.2+10))/mx; az = next((z for z in range(44, 21, -2) if max(width(t, f, z, -.01) for t in ta) <= D*.78), 0)
    if not az or any(a*U < 118*k+az*.9 for a in A): az = 0      # a case is too short to carry its figure: both parts go under it instead
    if not az: sm = [f'{a} + {b} = {fmt(x+y, dec)}' for a, b, x, y in zip(ta, tb, A, B)]
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, 36, 24, 1, 400); gz = next((z for z in range(46, 21, -2) if max(width(t, f, z, -.01) for t in sm) <= (w if az else P-42)), 0)
    if not gz: c.stop('the totals are too long for this many columns; use a larger unit (万, 亿, k, M) or fewer decimals')
    lb, s2 = c.one('label', d['label'], 640, 32, 24); un, s3 = c.one('unit', u, 260, 32, 24, 1, 400) if u else ('', ''); kl, s4 = c.group(['base_label', 'top_label'], [d['base_label'], d['top_label']], 300, 34, 24, 1); o = ''
    for i in range(n): o += f'<article style="--x:{104+P*(i+.5):.2f}px;--a:{r2(A[i])};--b:{r2(B[i])}"><i class="cs" aria-hidden="true"><i class="bd"></i><i class="ft"></i><i class="nk"></i></i><i class="wn" aria-hidden="true"><i class="bl"><i class="st"></i><i class="tp"></i></i></i>{el("strong", "", X(tb[i]))}{el("b", "", X(ta[i])) if az else ""}{el("h3", "", nm[i], s1)}<p{E}>{X(sm[i])}</p></article>'
    alt = html.escape(', '.join(f'{plain(q["name"])} {a} + {b}' for q, a, b in zip(it, ta, tb)))
    return head(c, d)+f'<div class="st-ofwhat">{el("b", "", lb, s2)}{el("span", "", un, s3) if u else ""}</div><div class="st-key2"><i></i>{el("b", "was", kl[0], s4)}<i class="rd"></i>{el("b", "now", kl[1], s4)}</div><div class="st-lips" style="--k:{k:.4f};--u:{U:.5f}px;--vz:{vz}px;--az:{az or 44}px;--gz:{gz}px" data-dec="{dec}" data-in="{int(bool(az))}" data-p="{P:.3f}" data-g="{",".join(f"{v*k:.2f}" for v in (-PART["lip_foot"][1], PART["lip_foot"][3]+PART["lip_foot"][1], -PART["lip_neck"][1], PART["lip_neck"][3]+PART["lip_neck"][1], PART["lip_tip"][3], 7.7, 22, 9))}" role="img" aria-label="{alt}">{o}</div>'

VX, VY, VR = 1424, 622, 392      # vault door: its middle and how large it is; a bolt sticks out VB
VB, VK = 128, VR/400
@layout('safeguards', '三到六道保障、原则或规矩：一扇金库门，左边每一条都对着一根锁舌，黑底', dict(title='text', items=('list', 3, 6, dict(name='text', text='text?'))), tone='dark', film='v0')
def vault(c, d):
    it = d['items']; n = len(it); S = {3: 200, 4: 168, 5: 146, 6: 122}[n]; two = n < 5; Y = [VY+(i-(n-1)/2)*S for i in range(n)]; T = [VX-math.sqrt(VR**2-(y-VY)**2)-VB for y in Y]; nx = 104+{3: 104, 4: 98, 5: 90, 6: 84}[n]; w = min(T)-40-nx
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, {3: 56, 4: 52, 5: 48, 6: 44}[n], 28, 1, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, {3: 34, 4: 32, 5: 30, 6: 28}[n], 22, 2 if two else 1, 400, lh=1.4)
    B = ''.join(f'<i class="bt" style="--x:{T[i]:.1f}px;--y:{Y[i]:.1f}px;--i:{i}"></i>' for i in range(n)); o = ''.join(f'<article style="top:{Y[i]:.1f}px;--i:{i}">{el("b", "", str(i+1), "font-size:%dpx" % {3: 88, 4: 84, 5: 76, 6: 70}[n])}<div style="left:{nx-104}px">{el("h3", "", nm[i], s1 or "font-size:%dpx" % {3: 56, 4: 52, 5: 48, 6: 44}[n])}{el("p", "", tx[i], s2 or "font-size:%dpx" % {3: 34, 4: 32, 5: 30, 6: 28}[n]) if tx[i] else ""}</div></article>' for i in range(n))
    return head(c, d)+f'<div class="st-vault" aria-hidden="true">{B}<i class="dr"></i><i class="hd"></i></div><div class="st-locks">{o}</div>'

@layout('q-and-a', '提问时间：一只前台桌铃，左边一句大字，下面可以写一句说明，或者列一到四个大家最常问的问题，红底', dict(title='text', note='text?', items=('list?', 0, 4, dict(text='text'))), tone='red', film='x0')
def desk_bell(c, d):
    it = d.get('items') or []; n = len(it); lh = c.z(1.22, 1.1); room = 850; hi, lo = (c.z(124, 116), c.z(72, 64)) if not it else (c.z(112, 104), c.z(64, 56))
    nt, s1 = c.one('note', d['note'], 760, 36, 26, 3, 400, lh=1.5) if d.get('note') else ('', ''); nh = (nt.count('<br>')+1)*54+36 if nt else 0
    tx, s2 = c.group('items[{}].text', [q['text'] for q in it], 740, 38, 26, 1, 400) if it else ([], ''); ih = n*78+44 if it else 0
    for top in range(hi, lo-1, -4):
        try: z, ln = tall(c, d, lambda a, b: room, top, lo, lh, 4)
        except Stop: c.stop(f'"title" is too long for this page; keep it to about {c.z(24, 60)} characters')
        h = len(ln)*z*lh; a = 540-(h+nh+ih)/2
        if a >= 92: break
    else: c.stop('the title, the note and the questions do not fit on one page; shorten the title or leave out "note"')
    o = el('h2', 'st-title', spans(ln), f'top:{a:.0f}px;font-size:{z}px;line-height:{lh}')
    if nt: o += el('p', 'st-ask', nt, f'top:{a+h+36:.0f}px', s1)
    if it: o += f'<div class="st-asked" style="top:{a+h+nh+44:.0f}px">'+''.join(el('p', '', t, s2) for t in tx)+'</div>'
    arc = lambda r, a0, a1, s: f'M{s*r*math.cos(math.radians(a0)):.1f} {-r*math.sin(math.radians(a0)):.1f}A{r} {r} 0 0 {int(s < 0)} {s*r*math.cos(math.radians(a1)):.1f} {-r*math.sin(math.radians(a1)):.1f}'
    W = ''.join(f'<svg class="wv" viewBox="-640 -640 1280 1280" style="--i:{i}"><path d="{arc(r, 16, 56, -1)}{arc(r, 16, 56, 1)}"/></svg>' for i, r in enumerate((222, 280, 338)))
    return o+f'<div class="st-ringer" aria-hidden="true"><i class="sh"></i><i class="bs"></i><i class="dm"></i><i class="bn"></i>{W}</div>'
# The gear shift: the middle of its plate is at 960, 690; the four ends of the gate are 138 to the side and 161 up or down
@layout('swot', '四象限分析（优势、劣势、机会、威胁），或者正好四个方面、每个方面一到三条：中间一块带 H 形槽的换挡面板，红球头的挡杆挨个挂进四个挡位，四个角各写一块，黑底', dict(title='text', items=('list', 4, 4, dict(name='text', points=('texts', 1, 3), pick='bool?'))), tone='dark', film='g9')
def gear_shift(c, d):
    it = d['items']; w = 484
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), -1); m = max(len(q['points']) for q in it)
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, 72, 36, 1, ls=c.z(0, -.01)); fl = [(i, j) for i, q in enumerate(it) for j in range(len(q['points']))]
    for z in range(42, 23, -1):      # the largest size at which the longest of the four still fits its half of the page
        try: pt, s2 = c.group([f'items[{i+1}].points[{j+1}]' for i, j in fl], [it[i]['points'][j] for i, j in fl], w, z, min(z, 24), 2 if m < 3 else 1, 400, lh=1.4)
        except Stop:
            if z == 24: raise
            continue
        z2 = int(re.search(r'(\d+)px', s2)[1]) if s2 else z; H = [sum((pt[k].count('<br>')+1)*z2*1.4+12 for k, (a, b) in enumerate(fl) if a == i) for i in range(4)]
        if max(H) <= 236: break
    s2 = f'font-size:{z2}px'; o = ''
    for i, q in enumerate(it):
        x, y = (104 if i < 2 else 1816-w), (446 if i % 2 == 0 else 822); ps = ''.join(el('p', '', pt[k], s2) for k, (a, b) in enumerate(fl) if a == i)
        o += f'<article class="{"pick" if i == pk else ""}" style="left:{x}px;top:{y}px;--i:{i}"><div>{el("h3", "", nm[i], s1)}{ps}</div></article>'
    g = pk if pk >= 0 else 0; return head(c, d)+f'<div class="st-gate" data-pick="{g}" aria-hidden="true"><i class="pt"></i><i class="lv"></i></div><div class="st-four">{o}</div>'

@layout('big-percent', '一个百分比，占满整页：油漆滚筒从左边刷过来，刷到百分之几就停在页面的百分之几，大数字压在红漆上，浅底', dict(title='text', value='number', label='text', rest='text?', note='text?'), film='r9')
def paint_roller(c, d):
    v = d['value']; dec = decimals([v]); f = c.f(700); big = 316
    if not 0 < v <= 100: c.stop('"value" must be above 0 and at most 100 here')
    x = 19.2*v; num = fmt(v, dec); inn = v >= COAT; at = 104 if inn else x+590; room = min(x-100, 1816)-104 if inn else 1816-at; wide = lambda z: width(num, f, z, -.03)+width('%', f, z*.5)+z*.05
    z = next(z for z in range(big, 100, -6) if wide(z) <= room); lb, s1 = c.one('label', d['label'], room, 48, 28); left = fmt(100-v, dec)+'%'; o = ''; nx, ny, nw = at, COATY, (max(x+60, 900) if inn else 1816)-at
    if d.get('rest') and v < 100:      # what is left over: in the bare wall beside the roller; under the paint when there is no room; one short line under the figure when the figure stands on the wall itself
        q = d['rest']; lw = width(left, f, 104 if inn else 72, -.02); on = inn and x+226+max(lw, width(q, c.f(400), 24)) <= 1816; rs, s2 = c.one('rest', q, 1816-x-226 if on else 600 if inn else room-lw-20, 36, 24, 1, 400)
        o = f'<div class="st-rest" style="left:{x+226 if on else at:.1f}px;top:{330 if on else COATY}px">{el("b", "", left)}{el("span", "", rs, s2)}</div>'
        if not on:
            if inn: w = max(lw, width(q, c.f(400), int(re.search(r'(\d+)px', s2)[1]) if s2 else 36))+84; nx += w; nw -= w; ny += 112
            else: ny += 92
    if d.get('note'): nt, s3 = c.one('note', d['note'], nw, 36, 22, 1, 400); o += el('p', 'st-under', nt, f'left:{nx:.1f}px;top:{ny}px', s3)
    return head(c, d)+f'<div class="st-coat{"" if inn else " few"}" style="--v:{r2(v)}" data-dec="{dec}" role="group" aria-label="{html.escape(plain(d["label"]))} {num}%"><div class="pw" aria-hidden="true"><i class="pt"></i></div><div class="st-fig" style="--z:{z}px">{el("strong", "", f"{num}<span>%</span>")}{el("p", "", lb, s1)}</div><i class="rl" aria-hidden="true"><i class="sp"></i></i>{o}</div>'

COAT, COATY = 38, 812      # from this percentage on, the figure stands in the paint
PODH, PODW = (438, 342, 264), 570.7      # how high the first, second and third place stand; how wide each block is
@layout('top-three', '前三名：钢领奖台，第一名红漆奖杯、第二名银奖杯、第三名铜奖杯，名字和成绩写在台子上，黑底', dict(title='text', items=('list', 3, 3, dict(name='text', value='text?', text='text?'))), tone='dark', film='t9')
def podium(c, d):
    it = d['items']; w = PODW-186-30
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, 62, 30, 1, ls=c.z(0, -.01)); vl, s2 = c.group('items[{}].value', [q.get('value') for q in it], w, 40, 24, 1); tx, s3 = c.group('items[{}].text', [q.get('text') for q in it], w, 34, 22, 1 if any(q.get('value') for q in it) else 2, 400, lh=1.4); o = ''
    for i in (1, 2, 0): o += f'<article class="p{i+1}" style="left:{104+PODW*(1, 0, 2)[i]:.1f}px;top:{1080-PODH[i]}px;height:{PODH[i]}px;--i:{i}"><i class="bk" aria-hidden="true"></i><i class="cp" aria-hidden="true"></i>{el("b", "", str(i+1))}<div>{el("h3", "", nm[i], s1)}{el("strong", "", vl[i], s2) if vl[i] else ""}{el("p", "", tx[i], s3) if tx[i] else ""}</div></article>'
    return head(c, d)+f'<div class="st-podium">{o}</div>'
PENT, PENB = 372, 1012      # pens: upper and lower end of the rows
@layout('mirror-bars', '两群人（或两样东西）在二到六件事上左右对比：中间写是哪件事，钢色的钢笔往左、红漆的钢笔往右，越长数越大，浅底', dict(title='text', label='text', unit='text?', left_label='text', right_label='text', items=('list', 2, 6, dict(name='text', left='number', right='number'))), film='p10')
def pens(c, d):
    it = d['items']; n = len(it); A, B = [q['left'] for q in it], [q['right'] for q in it]; dec = decimals(A+B); f = c.f(700); P = (PENB-PENT)/n; k = min(.76, P*.53/100); u = d.get('unit') or ''; mx = max(A+B)
    if min(A+B) < 0 or mx <= 0: c.stop('"left" and "right" must be 0 or more here, and not all 0')
    z0 = {2: 60, 3: 56, 4: 52, 5: 48, 6: 42}[n]; nm, s1 = c.group('items[{}].name', [q['name'] for q in it], 320, z0, 26, 1, ls=c.z(0, -.01)); nz = float(re.sub(r'[^\d.]', '', s1) or z0); s1 = f'font-size:{nz:.0f}px'
    pc = u in ('%', '％'); ta, tb = [fmt(v, dec)+('%' if pc else '') for v in A], [fmt(v, dec)+('%' if pc else '') for v in B]; mid = max(width(html.unescape(t), f, nz) for t in nm)+56; root = mid/2+PEN*k
    for vz in range(z0+8, 27, -2):
        wa, wb = [width(t, f, vz, -.01) for t in ta], [width(t, f, vz, -.01) for t in tb]; far = lambda V, W, u: max(v/mx*u+w for v, w in zip(V, W)); u0, u1 = 0, 1700      # as long as both sides reach their margins; the middle moves over when one side has the smaller figures
        for _ in range(30): ln = (u0+u1)/2; u0, u1 = (ln, u1) if far(A, wa, ln)+far(B, wb, ln)+2*root+36 <= 1712 else (u0, ln)
        cx = 104+far(A, wa, ln)+18+root
        if abs(cx-960) < 90: cx = 960; ln = min(q for q in [ln]+[(838-root-w)*mx/v for v, w in zip(A+B, wa+wb) if v > 0])
        if ln >= 430: break
    else: c.stop('names and figures leave no room for the pens; shorten the names or use a larger unit (万, 亿, k, M)')
    lb, s2 = c.one('label', d['label'], 760, 32, 24); un, s3 = c.one('unit', u, 300, 32, 24, 1, 400) if u and not pc else ('', ''); kl, s4 = c.group(['left_label', 'right_label'], [d['left_label'], d['right_label']], min(cx-104, 1816-cx)-root-6, 46, 28, 1)
    o = ''.join(f'<article class="st-pen" style="--y:{PENT+P*(i+.5):.1f}px;--a:{r2(A[i]/mx*100)};--b:{r2(B[i]/mx*100)};--i:{i}">{el("h3", "", nm[i], s1)}<div class="pl" aria-hidden="true"><i class="bd"></i><i class="tp"></i></div><i class="fl" aria-hidden="true"></i><div class="pr" aria-hidden="true"><i class="bd"></i><i class="tp"></i></div><i class="fr" aria-hidden="true"></i>{el("strong", "a", X(ta[i]))}{el("strong", "b", X(tb[i]))}</article>' for i in range(n))
    alt = html.escape(', '.join(f'{plain(q["name"])} {a} / {b}' for q, a, b in zip(it, ta, tb)))
    return head(c, d)+f'<div class="st-ofwhat">{el("b", "", lb, s2)}{el("span", "", un, s3) if un else ""}</div><div class="st-pens" style="--k:{k:.4f};--rt:{root:.1f}px;--len:{ln:.1f}px;--cx:{cx:.1f}px;--vz:{vz}px" data-dec="{dec}" data-room="{ln*max(A)/mx:.1f} {ln*max(B)/mx:.1f}" role="img" aria-label="{alt}">{el("b", "wl", kl[0], s4)}{el("b", "wr", kl[1], s4)}{o}</div>'

PEN = 214      # from the back of the cap to its mouth, where the barrel comes out, at full size
@layout('pitfalls', '二到四个别踩的坑、别做的事、常见的错：右边一只张开的钢捕兽夹，左边一条一个大字，下面写该怎么做，红底', dict(title='text', items=('list', 2, 4, dict(name='text', text='text?'))), tone='red', film='t10')
def trap(c, d):
    it = d['items']; n = len(it); w = 700 if n == 2 else 664; top, low = title_box(c, d)[1]+96, 996; P = (low-top)/n; two = any(q.get('text') for q in it); B_ = {2: 72, 3: 66, 4: 56}[n]; go = lambda lo, l: c.group('items[{}].name', [q['name'] for q in it], w, B_, lo, l, ls=c.z(0, -.01), lh=1.22)
    try: nm, s1 = go(int(B_*.8), 1 if two and n > 2 else 2)      # without a second line, large type may take two lines
    except Stop: nm, s1 = go(34, 1 if n > 2 else 2)
    tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, {2: 38, 3: 36, 4: 32}[n], 24, 2 if n < 4 else 1, 400, lh=1.45)
    z = float(re.sub(r'[^\d.]', '', s1) or {2: 72, 3: 66, 4: 56}[n]); s1 = f'font-size:{z:.0f}px'; s2 = s2 or f'font-size:{ {2: 38, 3: 36, 4: 32}[n]}px'
    o = ''.join(f'<article style="top:{top+P*i:.1f}px;height:{P:.1f}px;--i:{i}"><div><i class="no" aria-hidden="true" style="--d:{z*.9:.0f}px;top:{z*.16:.0f}px"></i>{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>' for i in range(n))
    return head(c, d)+f'<div class="st-trap" data-n="{n}" aria-hidden="true"><i class="mv"></i><i class="jw"></i></div><div class="st-dont">{o}</div>'

@layout('weak-link', '一条流程的三到六环，卡在哪一环：一条绷紧的钢链，一环一步，最慢（或你点名）的那一环是红的、被拉断了，黑底', dict(title='text', label='text?', unit='text?', items=('list', 3, 6, dict(name='text', value='number?', text='text?', pick='bool?'))), tone='dark', film='c10')
def chain(c, d):
    it = d['items']; n = len(it); P = 1712/n; k = P/LINK; V = [q.get('value') for q in it]; f = c.f(700); has = [v is not None for v in V]
    if any(has) and not all(has): c.stop('give every one of "items" a "value", or none of them')
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    if d.get('unit') and not d.get('label'): c.stop('"unit" needs a "label" that says what is measured')
    if d.get('label') and not all(has): c.stop('"label" says what the figures are; without "value" leave it out')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), None)
    if pk is None:
        if not all(has): c.stop('mark the link that breaks with "pick": true')
        pk = V.index(max(V))
    w = P-28; cy = 636 if all(has) else 580; o = ''; X0 = [104+P*(i+.5) for i in range(n)]; base = cy-122*k-22; low = cy+96*k+{3: 34, 4: 34, 5: 34, 6: 32}[n]
    if all(has):
        dec = decimals(V); lab = [fmt(v, dec) for v in V]; z1 = next((z for z in range(96, 39, -2) if all(width(t, f, z, -.02) <= w for t in lab)), 0); z2 = next((z for z in range(168, 47, -2) if width(lab[pk], f, z, -.02) <= w+(P*.1 if n > 3 else 0)), 0)
        if not z1 or not z2: c.stop('the figures are too long to stand above the links; use a larger unit (万, 亿, k, M)')
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, {3: 64, 4: 58, 5: 52, 6: 46}[n], 28, 1, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, {3: 36, 4: 34, 5: 32, 6: 30}[n], 22, 2, 400, lh=1.42)
    s1 = s1 or f'font-size:{ {3: 64, 4: 58, 5: 52, 6: 46}[n]}px'; s2 = s2 or f'font-size:{ {3: 36, 4: 34, 5: 32, 6: 30}[n]}px'
    for i in range(n): o += f'<article class="{"pick" if i == pk else ""}" style="left:{X0[i]-w/2:.1f}px;width:{w:.1f}px;--i:{i}">'+(el('strong', '', X(lab[i]), f'top:{base:.1f}px;font-size:{z2 if i == pk else z1}px') if all(has) else '')+f'<div style="top:{low:.1f}px">{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>'
    g = ''
    if d.get('label'): lb, s3 = c.one('label', d['label'], 760, 32, 24); un, s4 = c.one('unit', d['unit'], 300, 32, 24, 1, 400) if d.get('unit') else ('', ''); g = f'<div class="st-gauge2">{el("b", "", lb, s3)}{el("span", "", un, s4) if un else ""}</div>'
    return head(c, d)+g+f'<div class="st-chain" style="--k:{k:.5f};--cy:{cy}px;--x:{X0[pk]:.1f}px;--p:{P:.3f}px" aria-hidden="true"><i class="ln"></i><i class="rd"></i></div><div class="st-links">{o}</div>'

LINK = 336      # one steel link and the next one across it, at full size
SEEN.update({('milestones', 'items.year'): {1}, ('milestones', 'items.figure'): {1}, ('before-after', 'title'): {2}, ('share-chart', 'items.name'): {1}, ('dumbbell-chart', 'items.name'): {1}, ('toolkit', 'items.tool'): {1}, ('price-plans', 'title'): {4}, ('price-plans', 'items.price'): {1}, ('pros-cons', 'left'): {1}, ('pros-cons', 'right'): {1}, ('x-out-of-y', 'title'): {3}, ('data-table', 'rows.cells'): {1}, ('data-table', 'columns'): {1}, ('org-chart', 'title'): {4}, ('contact', 'title'): {3}, ('contact', 'phone'): {1}, ('q-and-a', 'title'): {4}})      # places measured above, not by fit()


# ---- pages 60-62: push pins, a forklift, calculator keys ----
def ticks(lo, hi, want=5):
    """Round numbers for an axis: (first, last, step). It starts at 0 unless every figure is far from 0."""
    if lo >= 0 and lo <= .55*hi: lo = 0
    if hi <= 0 and hi >= .55*lo: hi = 0
    if hi == lo: hi = lo+1
    best = None
    for e in range(-6, 13):
        for m in (1, 2, 2.5, 5):
            s = m*10.**e; a = math.floor(lo/s+1e-9)*s; b = math.ceil(hi/s-1e-9)*s; n = round((b-a)/s)
            if 3 <= n <= 6 and (best is None or abs(n-want)+(m == 2.5)*.5+(b-a-hi+lo)/(hi-lo) < best[0]): best = (abs(n-want)+(m == 2.5)*.5+(b-a-hi+lo)/(hi-lo), a, b, s)
    return [int(round(q)) if abs(q-round(q)) < 1e-9 else round(q, 6) for q in best[1:]]
def money(v, u): return u+v if u in tuple('$€£¥') else v+plain(u)      # $9, but 9 元
def rects(a, b): return max(0, min(a[2], b[2])-max(a[0], b[0]))*max(0, min(a[3], b[3])-max(a[1], b[1]))
@layout('scatter-plot', '四到十二样东西，看两个数之间有没有关系：一样一枚钢图钉，钉在横竖两把尺子上，最想说的一枚是红的，浅底', dict(title='text', x_label='text', x_unit='text?', y_label='text', y_unit='text?', items=('list', 4, 12, dict(name='text', x='number', y='number', pick='bool?'))), film='n11')
def pins(c, d):
    it = d['items']; n = len(it); f = c.f(700); g = c.f(400); top = title_box(c, d)[1]+34; xs, ys = [q['x'] for q in it], [q['y'] for q in it]
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    for k, V in (('x', xs), ('y', ys)):
        if len(set(V)) < 2: c.stop(f'every "{k}" is the same figure; a scatter plot needs two figures that change')
    x0, x1, xt = ticks(min(xs), max(xs), 6)
    k = {4: 1.0, 5: 1.0, 6: .96, 7: .92, 8: .88, 9: .84}.get(n, .78); room = lambda: min((x1-q['x'])/(x1-x0)*1600+(144 if q['x'] <= x1 else 0)-240*k*(1.2 if q.get('pick') else 1) for q in it)      # 144: from the end of the axis to the edge of the page
    for _ in range(4):
        if room() < 0: x0, x1, xt = ticks(min(xs), x1+(x1-x0)*.02, 6)      # the last pin and its shadow stay on the page
    y0, y1, yt = ticks(min(ys), max(ys), 5); k = {4: 1.0, 5: 1.0, 6: .96, 7: .92, 8: .88, 9: .84}.get(n, .78); dx, dy = decimals([x0, x1, xt]), decimals([y0, y1, yt]); nx, ny = round((x1-x0)/xt), round((y1-y0)/yt)
    tx, ty = [fmt(x0+xt*i, dx) for i in range(nx+1)], [fmt(y0+yt*i, dy) for i in range(ny+1)]; L = 104+math.ceil(max(width(t, g, 28) for t in ty))+24; R, T, B = 1816, top+86, 930; W, H = R-L-40, B-T-60; X = lambda v: L+W*(v-x0)/(x1-x0); Y = lambda v: B-H*(v-y0)/(y1-y0); K = lambda i: k*(1.2 if it[i].get('pick') else 1.)
    P = [(X(q['x']), Y(q['y'])) for q in it]; val = {i: f'{money(fmt(q["x"], decimals([q["x"]])), c.u(d.get("x_unit") or ""))} · {money(fmt(q["y"], decimals([q["y"]])), c.u(d.get("y_unit") or ""))}' for i, q in enumerate(it) if q.get('pick')}
    body = [(x+4*K(i), y-150*K(i), x+142*K(i), y-16*K(i)) for i, (x, y) in enumerate(P)]; best = None
    for z in (32, 30, 28, 26, 24, 22):      # a name goes under the point, beside it or a little further out, wherever it is free
        dim = [(max(width(q['name'], f, z+4*(i in val)), width(val[i], f, z-2) if i in val else 0)+4, (z+4)*1.25+(z*1.3 if i in val else 0) if i in val else z*1.25) for i, q in enumerate(it)]
        def at(i, j): (x, y), (w, h) = P[i], dim[i]; a, b = [(-w/2, 10), (-w-16, -h*.45), (12, 6), (-w-4, 12), (18, -h*.1), (-w/2, 26), (-w-30, -h-6), (30, 20)][j]; return x+a, y+b, x+a+w, y+b+h
        def cost(i, j, now): r = at(i, j); return j*.5+max(0, 104-r[0])*60+max(0, r[2]-R)*60+max(0, r[3]-B+4)*60+max(0, L+6-r[0])*8+sum(rects(r, at(q, now[q]))*4 for q in range(n) if q != i)+sum(rects(r, body[q])*1. for q in range(n))+sum(12 for g in range(ny+1) if r[1]+3 < B-H*g/ny < r[3]-3)
        now = [0]*n
        for _ in range(6):
            for i in range(n): now[i] = min(range(8), key=lambda j: cost(i, j, now))
        bad = sum(cost(i, now[i], now) > 60 for i in range(n)); best = min(best or (99,), (bad, 32-z, z, [at(i, now[i]) for i in range(n)], [dim[i] for i in range(n)]), key=lambda q: q[:2])
        if not bad: break
    if best[0]: c.stop('some points are so close together that their names cannot be read; leave a few out, or shorten the names')
    z, spot = best[2], best[3]; al = lambda i: 'l' if spot[i][0] >= P[i][0] else 'r' if spot[i][2] <= P[i][0] else 'c'
    xl, s1 = c.one('x_label', d['x_label'], 620, 32, 24); xu, s2 = c.one('x_unit', d['x_unit'], 260, 32, 24, 1, 400) if d.get('x_unit') else ('', ''); yl, s3 = c.one('y_label', d['y_label'], 620, 32, 24); yu, s4 = c.one('y_unit', d['y_unit'], 260, 32, 24, 1, 400) if d.get('y_unit') else ('', '')
    G = ''.join(f'<i class="hy" style="top:{B-H*i/ny:.1f}px;left:{L}px"></i><span class="ty" style="top:{B-H*i/ny:.1f}px;right:{1920-L+20}px">{t}</span>' for i, t in enumerate(ty))+''.join(f'<span class="tx" style="left:{L+W*i/nx:.1f}px;top:{B+14}px">{t}</span>' for i, t in enumerate(tx))
    o = sorted(range(n), key=lambda i: (bool(it[i].get('pick')), P[i][1])); rank = {i: j for j, i in enumerate(sorted(range(n), key=lambda i: P[i][0]))}
    A = ''.join(f'<article class="st-dot {"pick" if i in val else ""}" data-i="{i}" data-v="{it[i]["x"]} {it[i]["y"]}" style="left:{P[i][0]:.1f}px;top:{P[i][1]:.1f}px;--k:{K(i):.3f};--i:{rank[i]}"><i class="pn" aria-hidden="true"></i><div class="{al(i)}" style="left:{r2(spot[i][0]-P[i][0])}px;top:{r2(spot[i][1]-P[i][1])}px;width:{r2(best[4][i][0])}px;font-size:{z}px">{el("b", "", X_(it[i]["name"]))}{f"<span>{X_(val[i])}</span>" if i in val else ""}</div></article>' for i in o)
    alt = html.escape('; '.join(f'{plain(q["name"])} {fmt(q["x"], decimals(xs))}, {fmt(q["y"], decimals(ys))}' for q in it))
    return head(c, d)+f'<div class="st-yname" style="top:{top}px">{el("b", "", yl, s3)}{el("span", "", yu, s4) if yu else ""}</div><div class="st-xname" style="top:{B+58}px">{el("b", "", xl, s1)}{el("span", "", xu, s2) if xu else ""}</div><div class="st-scat" data-x="{x0:g} {x1:g} {dx}" data-y="{y0:g} {y1:g} {dy}" data-box="{L} {B-H:.1f} {W} {H:.1f}" role="img" aria-label="{alt}">{G}{A}</div>'
X_ = X

LIFT_ = 196      # how far the forks go up
@layout('one-number', '一个大数字占满整页：红叉车开进来，把数字从地上举起来，下面露出一行说明，黑底', dict(title='text', value='text', unit='text?', label='text', note='text?'), tone='dark', film='f11')
def forklift(c, d):
    f = c.f(700); v, u = str(d['value']).strip(), str(d.get('unit') or '').strip(); k = 1.2; rx, gy = 711, 974; W = 1010; low = title_box(c, d)[1]
    if len(v) > 9: c.stop('"value" is for one short figure such as 326, 4.8 or 1,280; put the words into "label"')
    for z in range(560, 199, -4):
        w1 = width(v, f, z, -.02); w2 = width(u, f, z*.26, 0)+z*.05 if u else 0
        if w1+w2 <= W and gy-LIFT_-20-z*.74 >= low+40: break
    else: c.stop('"value" with its "unit" is too long to stand on the forks; use a larger unit (万, 亿, k, M)')
    x = rx+70+(W-w1-w2)*.42; lb, s1 = c.one('label', d['label'], 1010, 54, 32, ls=c.z(0, -.01)); nt, s2 = c.one('note', d['note'], 1010, 34, 24, 1, 400) if d.get('note') else ('', '')
    return head(c, d)+f'<div class="st-truck" style="--k:{k};--x:{rx}px;--y:{gy}px;--u:{LIFT_}px"><i class="fk" aria-hidden="true"></i><i class="wr" aria-hidden="true"></i><i class="wf" aria-hidden="true"></i><i class="tk" aria-hidden="true"></i><div class="nu" style="left:{x:.1f}px;font-size:{z}px">{el("strong", "", X(v))}{el("span", "", X(u)) if u else ""}</div></div><div class="st-below" style="left:{rx+70}px">{el("h3", "", lb, s1)}{el("p", "", nt, s2) if nt else ""}</div>'

OPS = {'×': 'x', 'x': 'x', 'X': 'x', '*': 'x', '+': 'p', '＋': 'p', '-': 'm', '−': 'm', '–': 'm', '÷': 'd', '/': 'd'}
@layout('formula', '一条算式：两到四个数用钢按键（加、减、乘、除）连起来，按下红色等号，得出最后那个数，浅底', dict(title='text', items=('list', 2, 4, dict(op='text?', value='text', unit='text?', name='text', text='text?')), result='text', result_unit='text?', result_name='text', result_text='text?'), film='k11')
def keys(c, d):
    it = d['items']+[dict(value=d['result'], unit=d.get('result_unit'), name=d['result_name'], text=d.get('result_text'))]; n = len(it); f = c.f(700); cy = 540; KW = {3: 232, 4: 208, 5: 172}[n]; ks = []
    for i, q in enumerate(d['items']):
        o = str(q.get('op') or '').strip()
        if i == 0 and o: c.stop('the first of "items" has nothing before it; leave out its "op"')
        if i and o not in OPS: c.stop(f'items[{i+1}] needs an "op": +, -, × or ÷')
        if i: ks.append(OPS[o])
    ks.append('e'); v, u = [str(q['value']).strip() for q in it], [str(q.get('unit') or '').strip() for q in it]
    for z in range(196, 67, -2):
        w = [width(a, f, z, -.02)+(width(b, f, z*.32)+z*.06 if b else 0) for a, b in zip(v, u)]; w = [max(q, 150) for q in w]; g = (1712-sum(w)-KW*(n-1))/(2*n-2)
        if g >= (26 if n < 5 else 18): break
    else: c.stop('the figures are too long for one line; use larger units (万, 亿, k, M)')
    xs = [104]; [xs.append(xs[-1]+q+KW+2*g) for q in w[:-1]]; lim = [xs[i+1]-xs[i]-26 for i in range(n-1)]+[1816-xs[-1]]
    nm, s1 = c.group(['items[{}].name'.format(i+1) for i in range(n-1)]+['result_name'], [q['name'] for q in it], lim, {3: 48, 4: 44, 5: 38}[n], 24, 2 if n > 3 else 1, ls=c.z(0, -.01), lh=1.25); tx, s2 = c.group(['items[{}].text'.format(i+1) for i in range(n-1)]+['result_text'], [q.get('text') for q in it], lim, {3: 32, 4: 30, 5: 28}[n], 20, 3, 400, lh=1.45)
    s1 = s1 or f'font-size:{ {3: 48, 4: 44, 5: 38}[n]}px'; s2 = s2 or f'font-size:{ {3: 32, 4: 30, 5: 28}[n]}px'
    o = ''.join(f'<article class="{"out" if i == n-1 else ""}" style="left:{xs[i]:.1f}px;--i:{i}"><div class="nu" style="top:{cy}px;font-size:{z}px">{el("strong", "", X(v[i]))}{el("span", "", X(u[i])) if u[i] else ""}</div><div class="wd" style="top:{cy+KW*.5+36:.0f}px">{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>' for i in range(n))
    kk = ''.join(f'<div class="kk" style="left:{xs[i]+w[i]+g+KW/2:.1f}px;top:{cy}px;--i:{i+1}"><i class="bs"></i><i class="cp k-{q}"></i><i class="lp"></i></div>' for i, q in enumerate(ks))
    return head(c, d)+f'<div class="st-eq" style="--k:{KW/232:.4f}"><div aria-hidden="true">{kk}</div>{o}</div>'
SEEN.update({('scatter-plot', 'items.name'): {1}, ('one-number', 'value'): {1}, ('one-number', 'unit'): {1}, ('formula', 'items.value'): {1}, ('formula', 'items.unit'): {1}, ('formula', 'result'): {1}, ('formula', 'result_unit'): {1}, ('formula', 'items.op'): {1}})


# ---- pages 63-65: audio cables, linking rings, five stars ----
def slopes(H, P):
    """Slopes of a smooth line through points P apart: flat at every turn, so that it never overshoots."""
    g = [(b-a)/P for a, b in zip(H, H[1:])]; return [g[0]]+[0 if a*b <= 0 else 2*a*b/(a+b) for a, b in zip(g, g[1:])]+[g[-1]]
def apart(Y, gap, lo, hi):
    """Heights of the plugs: as close as possible to the figures, at least gap apart, between lo and hi (measured upwards)."""
    o = sorted(range(len(Y)), key=lambda i: -Y[i]); p = []
    for i in o: p.append(min(Y[i], p[-1]-gap if p else hi))
    for k in range(len(p)-1, -1, -1): p[k] = max(p[k], p[k+1]+gap if k+1 < len(p) else lo)
    return [p[o.index(i)] for i in range(len(Y))]
@layout('multi-line', '两到四样东西，三到十二期的走势放在一起比：一样一根音频线，末端插头指着名字和最新的数，最想说的一根是红的，黑底', dict(title='text', label='text', unit='text?', periods=('texts', 3, 12), items=('list', 2, 4, dict(name='text', values='numbers', pick='bool?'))), tone='dark', film='j12')
def cables(c, d):
    it, pr = d['items'], d['periods']; n, m = len(it), len(pr); f, g = c.f(700), c.f(400); top = title_box(c, d)[1]+34; u = d.get('unit') or ''
    for i, q in enumerate(it):
        if len(q['values']) != m: c.stop(f'items[{i+1}].values has {len(q["values"])} numbers; there are {m} "periods", so it needs {m}')
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), 0); A = [v for q in it for v in q['values']]
    y0, y1, yt = ticks(min(A), max(A), 5); ny = round((y1-y0)/yt); dy = decimals([y0, y1, yt]); ty = [fmt(y0+yt*i, dy) for i in range(ny+1)]; dec = decimals([q['values'][-1] for q in it]); last = [fmt(q['values'][-1], dec) for q in it]
    L = 104+math.ceil(max(width(t, g, 28) for t in ty))+24; T, B = top+92, 936; H = B-T
    for z in range(40, 23, -2):      # names and figures at the right-hand end, inside the margin
        wn = [width(plain(q['name']), f, z) for q in it]; wv = [width(t, f, z+8) for t in last]; W = max(wn)+24+max(wv)
        if W <= 420 and z*1.2 <= 56: break
    else: c.stop('names and last figures leave no room for the lines; shorten the names or use a larger unit (万, 亿, k, M)')
    k = 1.12; XP = 1816-W-24-198*k; XE = XP-96; X0 = L+(24 if m > 6 else 40); P = (XE-X0)/(m-1); Y = lambda v: H*(v-y0)/(y1-y0)
    pt, s1 = c.group('periods[{}]', pr, P-14, 30, 20, 1, 400); lb, s2 = c.one('label', d['label'], 900, 32, 24); un, s3 = c.one('unit', u, 300, 32, 24, 1, 400) if u else ('', '')
    E = apart([Y(q['values'][-1]) for q in it], 58, 6, H); K = ['st', 'mid', 'dk']; rest = [i for i in range(n) if i != pk]; col = {pk: 'rd', **{i: K[j] for j, i in enumerate(rest)}}
    def path(i):
        h = [Y(v) for v in it[i]['values']]; s = slopes(h, P); h += [E[i]]; s += [0]; X_ = [X0+P*j for j in range(m)]+[XP+6]; o = f'M{X_[0]:.1f} {B-h[0]:.1f}'
        for j in range(m): w = X_[j+1]-X_[j]; o += f'C{X_[j]+w/3:.1f} {B-h[j]-s[j]*w/3:.1f} {X_[j+1]-w/3:.1f} {B-h[j+1]+s[j+1]*w/3:.1f} {X_[j+1]:.1f} {B-h[j+1]:.1f}'
        return o
    G = ''.join(f'<i class="hy" style="top:{B-H*i/ny:.1f}px;left:{L}px;width:{XE+48-L:.1f}px"></i><span class="ty" style="top:{B-H*i/ny:.1f}px;right:{1920-L+20}px">{t}</span>' for i, t in enumerate(ty))+''.join(f'<span class="tx" data-edit style="left:{X0+P*i:.1f}px;top:{B+16}px;{s1}">{t}</span>' for i, t in enumerate(pt))
    o = ''.join(f'<article class="st-wire {col[i]}" data-i="{i}" data-v="{" ".join(map(str, it[i]["values"]))}" style="--y:{B-E[i]:.1f}px;--i:{rest.index(i) if i in rest else len(rest)}"><svg viewBox="0 0 1920 1080" aria-hidden="true"><path class="e" d="{path(i)}"/><path class="b" d="{path(i)}"/><path class="h" d="{path(i)}"/></svg><i class="jk" aria-hidden="true"></i>{el("b", "", X(it[i]["name"]))}{el("strong", "", X(last[i]))}</article>' for i in rest+[pk])
    alt = html.escape('; '.join(f'{plain(q["name"])}: {", ".join(fmt(v, decimals(A)) for v in q["values"])}' for q in it))
    return head(c, d)+f'<div class="st-wname" style="top:{top}px">{el("b", "", lb, s2)}{el("span", "", un, s3) if un else ""}</div><div class="st-wires" style="--k:{k};--xp:{XP:.1f}px;--xl:{XP+198*k+24:.1f}px;--z:{z}px;--xv:{XP+198*k+24+max(wn)+24:.1f}px" data-n="{n}" data-ax="{y0:g} {yt:g} {ny} {dy}" data-box="{X0:.2f} {P:.4f} {B:.1f} {H:.1f} {XP:.2f}" data-dec="{dec}" role="img" aria-label="{alt}">{G}{o}</div>'

@layout('overlap', '两三样东西有什么是一样的：两三个钢圈套在一起，各写各的，中间红的那块写共同点，浅底', dict(title='text', items=('list', 2, 3, dict(name='text', text='text?')), shared='text', shared_text='text?'), film='r12')
def rings(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; hh = 1040-low-10
    if n == 2: k = min(1.2, hh/674); D = [(-170*k, 0), (170*k, 0)]; cy = low+20+(1040-low-20)/2
    else: k = min(.95, hh/970); D = [(196*k*math.cos(math.radians(t)), -196*k*math.sin(math.radians(t))) for t in (210, 330, 90)]; cy = low+10+337*k+196*k
    if n == 3: D = [D[2], D[0], D[1]]
    cx = 960; r_in = 303*k; lens = 238*k if n == 2 else 200*k
    if n == 2: w = 268*k; at = [(-320*k-w/2, 0), (320*k-w/2, 0)]; big = 60
    else: w = 262*k; at = [(-w/2, -(196+150)*k), (-304*k-w/2, (98+100)*k), (304*k-w/2, (98+100)*k)]; big = 44
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, big, 28, 1, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, 34 if n == 2 else 28, 22, 4 if n == 2 else 2, 400, lh=1.5)
    sh, s3 = c.one('shared', d['shared'], lens-34*k if n == 2 else lens-30*k, 50 if n == 2 else 38, 26 if n == 2 else 22, 3 if n == 2 else 2, lh=1.25)
    if d.get('shared_text') and n == 3: c.stop('there is no room for "shared_text" between three rings; put it into the title')
    st, s4 = c.one('shared_text', d['shared_text'], lens-34*k, 30, 22, 3, 400, lh=1.4) if d.get('shared_text') else ('', '')
    s1 = s1 or f'font-size:{big}px'; s2 = s2 or f'font-size:{34 if n == 2 else 28}px'; s3 = s3 or f'font-size:{50 if n == 2 else 38}px'
    R_ = ''.join(f'<i class="rg r{i}" style="--x:{x:.1f}px;--y:{y:.1f}px"></i>' for i, (x, y) in enumerate(D))
    def cross(a, b):      # the outer one of the two places where rings a and b meet
        (x1, y1), (x2, y2) = D[a], D[b]; mx, my = (x1+x2)/2, (y1+y2)/2; L = math.hypot(x2-x1, y2-y1); h = math.sqrt((320*k)**2-L*L/4); q = [(mx-(y2-y1)/L*h*s, my+(x2-x1)/L*h*s) for s in (1, -1)]; return min(q, key=lambda p: p[1]) if n == 2 else max(q, key=lambda p: math.hypot(*p))
    for a, b in ([(0, 1)] if n == 2 else [(0, 1), (1, 2)]): px, py = cross(a, b); R_ += f'<i class="rg pt r{a}" style="--x:{D[a][0]:.1f}px;--y:{D[a][1]:.1f}px;--px:{px-D[a][0]:.1f}px;--py:{py-D[a][1]:.1f}px"></i>'
    if n == 3: px, py = min([(mx, my) for mx, my in [cross(2, 0)]], key=lambda p: 0); R_ += f'<i class="rg pt r0 in" style="--x:{D[0][0]:.1f}px;--y:{D[0][1]:.1f}px;--px:{(D[0][0]+D[2][0])-px-D[0][0]:.1f}px;--py:{(D[0][1]+D[2][1])-py-D[0][1]:.1f}px"></i>'
    o = ''.join(f'<article class="a{i}" style="left:{at[i][0]:.1f}px;top:{at[i][1]:.1f}px;width:{w:.1f}px"><div>{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>' for i in range(n))
    return head(c, d)+f'<div class="st-magic n{n}" style="--k:{k:.4f};left:{cx}px;top:{cy:.1f}px"><i class="ls" aria-hidden="true"></i><div aria-hidden="true">{R_}</div>{o}<div class="mid" style="width:{lens:.1f}px;left:{-lens/2:.1f}px;top:{0 if n == 2 else 8*k:.1f}px"><div>{el("h3", "", sh, s3)}{el("p", "", st, s4) if st else ""}</div></div></div>'

fill = lambda v: int(v)+(.0802+.8396*(v-int(v)) if v % 1 else 0)      # red goes from tip to tip of the last star, not over the gap beside it
@layout('star-rating', '满分五星的评分：五颗钢星，红漆涂到几点几颗，下面一个大数字，右边可以放一到三句客人的话，黑底', dict(title='text', value='number', label='text', note='text?', items=('list?', 0, 3, dict(text='text', name='text?'))), tone='dark', film='s12')
def stars(c, d):
    v = d['value']; it = d.get('items') or []; f = c.f(700)
    if not 0 <= v <= 5: c.stop('"value" is a rating from 0 to 5; turn a score out of 10 or 100 into five stars first')
    if len(str(v).split('.')[-1]) > 2 and '.' in str(v): c.stop('"value" takes one or two decimals, such as 4.6')
    low = title_box(c, d)[1]; top = low+30; t = fmt(v, max(1, decimals([v]))); z = 250 if it else 330; w = width(t, f, z, -.02); cy = top+342.4*.5; base = min(960, cy+171+300)
    lw = 560 if it else 1200; lb, s1 = c.one('label', d['label'], lw, 40 if it else 72, 26, ls=c.z(0, -.01)); nt, s2 = c.one('note', d['note'], lw, 30 if it else 42, 22, 1, 400) if d.get('note') else ('', '')
    q, s3 = c.group('items[{}].text', [x['text'] for x in it], 1816-880, 44, 26, 1 if len(it) == 3 else 2, ls=c.z(0, -.01), lh=1.35) if it else ([], ''); nm, s4 = c.group('items[{}].name', [x.get('name') for x in it], 900, 28, 20, 1, 400) if it else ([], '')
    y0, y1 = cy+171+18, 1010; P = (y1-y0)/max(1, len(it))
    o = ''.join(f'<article style="top:{y0+P*i:.1f}px;height:{P:.1f}px;--i:{i}"><div>{el("h3", "", q[i], s3)}{el("p", "", nm[i], s4) if nm[i] else ""}</div></article>' for i in range(len(it)))
    return head(c, d)+f'<div class="st-five" style="top:{cy:.1f}px;--v:{fill(v)/5*100:.3f}%" role="img" aria-label="{html.escape(t)} / 5"><div class="sh"></div><div class="rs"><div></div></div></div><div class="st-rate{"" if it else " solo"}" style="top:{y0 if it else y0+(y1-y0-z)*.42:.0f}px"><strong data-edit style="font-size:{z}px">{t}</strong><div>{el("h3", "", lb, s1)}{el("p", "", nt, s2) if nt else ""}</div></div>'+(f'<div class="st-said">{o}</div>' if it else '')
SEEN.update({('multi-line', 'items.name'): {1}, ('star-rating', 'items.text'): {1}})


# ---- pages 66-68: car gauges, a torch taken apart, a steel stamp ----
@layout('kpi-gauges', '两到四个指标现在到哪了：一个指标一块汽车仪表，指针指着数，可以标出目标，黑底', dict(title='text', items=('list', 2, 4, dict(name='text', value='number', unit='text?', max='number?', target='number?', note='text?', pick='bool?'))), tone='dark', film='g13')
def gauges(c, d):
    it = d['items']; n = len(it); f, g = c.f(700), c.f(400); k = {2: 1.06, 3: 1., 4: .74}[n]; R_ = 272*k; low = title_box(c, d)[1]
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    some = any(q.get('pick') for q in it); xs = [960-390, 960+390] if n == 2 else [104+R_+(1712-2*R_)*i/(n-1) for i in range(n)]; S = []
    for i, q in enumerate(it):
        v = q['value']; top = max(v, q.get('target') or 0)
        if v < 0 or (q.get('target') or 0) < 0: c.stop(f'items[{i+1}]: a gauge starts at 0; use another layout for figures below 0')
        if q.get('max') is not None:
            if q['max'] < top or q['max'] <= 0: c.stop(f'items[{i+1}].max is smaller than its value or target')
            a, b, st = ticks(0, q['max'], 5); b = q['max'] if abs(b-q['max']) > 1e-9 else b; st = b/5 if abs(b/st-round(b/st)) > 1e-9 else st
        elif (q.get('unit') or '') == '%' and top <= 100: b, st = 100, 20
        else: a, b, st = ticks(0, max(top*1.08, 1e-6), 5)
        S.append((b, st, round(b/st)))
    txt = [fmt(q['value'], decimals([q['value']]))+(q['unit'] if (q.get('unit') or '') in ('%', '‰', '°') else '') for q in it]; un = [q.get('unit') if (q.get('unit') or '') not in ('', '%', '‰', '°') else '' for q in it]
    for z in range(round(88*k), 33, -2):
        if max(width(t, f, z) for t in txt) <= 216*k: break
    else: c.stop('a "value" is too long for its gauge; use a larger unit (万, 亿, k, M)')
    w = 2*R_-10; nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, 46 if n < 4 else 40, 26, ls=c.z(0, -.01))
    nt = [q.get('note') or (c.z('目标 ', 'Target ')+fmt(q['target'], decimals([q['target']]))+((' ' if c.zh and q['unit'] not in ('%', '‰', '°') else '')+c.u(q['unit']) if q.get('unit') else '') if q.get('target') is not None else '') for q in it]; nt, s2 = c.group('items[{}].note', nt, w, 32, 22, 1, 400)
    uz = max(20, round(28*k)); lz = max(20, round(27*k)); H = 2*R_+26+62+(50 if any(nt) else 0); cy = low+24+max(0, (1030-low-24-H)/2)+R_; P = lambda r, u: (r*k*math.sin(math.radians(-135+270*u)), -r*k*math.cos(math.radians(-135+270*u)))
    for i, u in enumerate(un):
        if u and width(u, g, uz) > 190*k: c.stop(f'items[{i+1}].unit does not fit on the dial; shorten it or put it into the name')
    o = ''
    for i, q in enumerate(it):
        b, st, m = S[i]; u = min(1, q['value']/b); dc = decimals([0, st, b]); T_ = ''; hot = bool(q.get('pick')) or not some
        for j in range(m*2+1):
            (x1, y1), (x2, y2) = P(182 if j % 2 == 0 else 180, j/m/2), P(158 if j % 2 == 0 else 168, j/m/2); T_ += f'<path class="{"mj" if j % 2 == 0 else "mn"}" d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"/>'
        rl = lambda j: 148-(width(fmt(st*j, dc), g, lz)/2*abs(math.sin(math.radians(-135+270*j/m)))+lz*.36*abs(math.cos(math.radians(-135+270*j/m))))/k; L_ = ''.join(f'<span class="tk" style="left:{P(rl(j), j/m)[0]:.1f}px;top:{P(rl(j), j/m)[1]:.1f}px;font-size:{lz}px">{fmt(st*j, dc)}</span>' for j in range(m+1)); A = lambda r: 'M%.2f %.2fA%.2f %.2f 0 1 1 %.2f %.2f' % (*P(r, 0), r*k, r*k, *P(r, 1))
        tg = ''
        if q.get('target') is not None: (x1, y1), (x2, y2) = P(213, q['target']/b), P(185, q['target']/b); tg = f'<path class="tg" d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"/>'
        o += f'<article class="st-dial {"rd" if hot else ""}" data-v="{q["value"]}" data-ax="{b:g} {m}" data-dec="{decimals([q["value"]])}" data-dc="{dc}" style="left:{xs[i]:.1f}px;top:{cy:.1f}px;--i:{i};--u:{u:.5f}"><i class="bz" aria-hidden="true"></i><svg viewBox="-300 -300 600 600" aria-hidden="true">{T_}<path class="tr" d="{A(199)}"/><path class="ar" pathLength="1" d="{A(199)}"/>{tg}</svg>{L_}<svg class="nd" viewBox="-300 -300 600 600" aria-hidden="true"><path class="e" d="M0 {40*k:.1f}V{-100*k:.1f}"/><path class="e2" d="M0 0V{-172*k:.1f}"/><path class="b" d="M0 {38*k:.1f}V{-100*k:.1f}"/><path class="b2" d="M0 0V{-170*k:.1f}"/></svg><i class="hb" aria-hidden="true"></i>{f"<em{E} style=font-size:{uz}px>{X(un[i])}</em>" if un[i] else ""}{el("strong", "", X(txt[i]), f"font-size:{z}px")}<div style="width:{w:.0f}px;margin-left:{-w/2:.0f}px;top:{R_+22:.0f}px">{el("h3", "", nm[i], s1)}{el("p", "", nt[i], s2) if nt[i] else ""}</div></article>'
    alt = html.escape('; '.join(f'{plain(q["name"])} {fmt(q["value"], decimals([q["value"]]))}{q.get("unit") or ""}' for q in it))
    return head(c, d)+f'<div class="st-cockpit n{n}" style="--k:{k}" role="img" aria-label="{alt}">{o}</div>'

TORCH = {3: ('ring', 'cell', 'body'), 4: ('ring', 'cell', 'body', 'cap'), 5: ('ring', 'cup', 'cell', 'body', 'cap'), 6: ('ring', 'cup', 'led', 'cell', 'body', 'cap')}      # which parts are laid out
TBOX = dict(ring=(-133, 133, 194), cup=(-108, 118, 160), led=(-64, 64, 126), cell=(-168, 160, 104), body=(-222, 222, 140), cap=(-110, 110, 140))      # left, right, half height of each part
TJOIN = dict(ring=-174, cup=-165, led=-140, cell=-20, body=0, cap=196)      # where it sits while the torch is whole
@layout('exploded-view', '一样东西由哪三到六部分组成：一支拆开的手电筒，一件零件对着一部分，可以各带一个数（一碗面的钱花在哪几处），浅底', dict(title='text', items=('list', 3, 6, dict(name='text', value='text?', text='text?'))), film='t13')
def torch(c, d):
    it = d['items']; n = len(it); P = TORCH[n]; low = title_box(c, d)[1]; W = sum(TBOX[p][1]-TBOX[p][0] for p in P); k = min(1.34, (1712-24*(n-1))/W, (770-low-30)/2/200); gap = min(150, (1712-k*W)/(n-1)); x = 960-(k*W+gap*(n-1))/2; X0 = []
    for p in P: X0.append(x-TBOX[p][0]*k); x += (TBOX[p][1]-TBOX[p][0])*k+gap
    cy = low+34+194*k+(850-low-34-2*194*k-60)/2+14; mid = [a+(TBOX[p][0]+TBOX[p][1])/2*k for a, p in zip(X0, P)]; Y = [cy-(a-960)*.0356 for a in X0]; ly = max(y+TBOX[p][2]*k for y, p in zip(Y, P))+44
    ws = [min([2*(mid[i]-60)]+[2*(1860-mid[i])]+[abs(mid[i]-mid[j])*(1.0) for j in (i-1, i+1) if 0 <= j < n])-22 for i in range(n)]; f = c.f(700); big = any(q.get('value') for q in it)
    v, s0 = c.group('items[{}].value', [q.get('value') for q in it], ws, 68, 32, ls=c.z(0, -.01)) if big else ([''] * n, ''); nm, s1 = c.group('items[{}].name', [q['name'] for q in it], ws, 38 if big else 46, 24, 1 if big else 2, ls=c.z(0, -.01), lh=1.25); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], ws, 30, 22, 2, 400, lh=1.4)
    o = ''.join(f'<i class="pt" style="--x:{X0[i]:.1f}px;--y:{Y[i]:.1f}px;--j:{960+TJOIN[p]*k-X0[i]:.1f}px;z-index:{9-i}" data-part="{p}" aria-hidden="true"></i>' for i, p in enumerate(P))
    a = ''.join(f'<article style="left:{mid[i]:.1f}px;--i:{i}"><i style="top:{Y[i]+TBOX[p][2]*k+8:.1f}px;height:{ly-Y[i]-TBOX[p][2]*k-8:.1f}px" aria-hidden="true"></i><div style="top:{ly+14:.1f}px;width:{ws[i]:.0f}px;margin-left:{-ws[i]/2:.0f}px">{el("strong", "", v[i], s0) if v[i] else ""}{el("h3", "", nm[i], s1 or ("" if big else "font-size:46px"))}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>' for i, p in enumerate(P))
    return head(c, d)+f'<div class="st-torch" style="--k:{k:.4f}" data-n="{n}">{o}{a}</div>'

@layout('definition', '解释一个词：钢印章把词盖在页面上，下面一两句大白话说清是什么意思，可以举个例子，红底', dict(title='text', note='text?', text='text', example='text?'), tone='red', film='s13')
def stamp(c, d):
    t = d['title']; z, ln = c.fit('title', t, 548, 236 if c.zh else 190, 84, 1 if c.zh and '\n' not in t and len(t) <= 5 else 2, lh=1.08, ls=c.z(.02, -.015), title=True); nt, s1 = c.one('note', d['note'], 1000, 36, 24, 1, 400) if d.get('note') else ('', '')
    tx, s2 = c.one('text', d['text'], 960, 60, 36, 3, lh=1.4, ls=c.z(0, -.01)); ex, s3 = c.one('example', d['example'], 960, 36, 26, 2, 400, lh=1.5) if d.get('example') else ('', '')
    return f'<div class="st-word"><div class="fr">{el("h1", "", J(ln), f"font-size:{z}px")}</div>{el("p", "nt", nt, s1) if nt else ""}{el("h3", "", tx, s2)}{el("p", "ex", ex, s3) if ex else ""}</div><i class="st-seal-sh" aria-hidden="true"></i><i class="st-seal" aria-hidden="true"></i>'


# ---- pages 69-71: nails, a bicycle wheel, an aluminium case ----
@layout('histogram', '一群人（或一批东西）分布在四到十段里，看哪一段最多：一段一枚立着的钢钉，越高越多，最高的那枚是红的，浅底', dict(title='text', label='text', unit='text?', items=('list', 4, 10, dict(name='text', value='number', pick='bool?')), axis='text?'), film='n14')
def nails(c, d):
    it = d['items']; n = len(it); f = c.f(700); top = title_box(c, d)[1]+34; V = [q['value'] for q in it]
    if min(V) < 0: c.stop('"value" counts people or things; it cannot be below 0')
    if max(V) <= 0: c.stop('every "value" is 0; there is nothing to show')
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), V.index(max(V))); dec = decimals(V); vt = [fmt(v, dec) for v in V]; P = 1712/n; k = min(1.12, P/150); B = 884; T = top+66+92; H = B-T-22*k; X0 = 104+P/2
    for z in range(56, 25, -2):
        if max(width(t, f, z) for t in vt) <= P-14: break
    else: c.stop('the figures are too long to stand side by side; use a larger unit (万, 亿, k, M)')
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], P-12, 34, 22, 1, 400); lb, s2 = c.one('label', d['label'], 900, 32, 24); un, s3 = c.one('unit', d['unit'], 300, 32, 24, 1, 400) if d.get('unit') else ('', ''); ax, s4 = c.one('axis', d['axis'], 1000, 32, 24, 1, 400) if d.get('axis') else ('', '')
    o = ''.join(f'<article class="st-nail {"rd" if i == pk else ""}" data-v="{V[i]}" style="left:{X0+P*i:.1f}px;--h:{max(0, H*V[i]/max(V)):.1f}px;--i:{i}"><i class="ho" aria-hidden="true"></i><div class="nb" aria-hidden="true"><u><i class="sf"></i><i class="hd"></i></u></div><strong data-edit style="font-size:{z}px">{vt[i]}</strong><span data-edit style="{s1}">{nm[i]}</span></article>' for i in range(n))
    alt = html.escape('; '.join(f'{plain(q["name"])} {t}' for q, t in zip(it, vt)))
    return head(c, d)+f'<div class="st-nname" style="top:{top}px">{el("b", "", lb, s2)}{el("span", "", un, s3) if un else ""}</div><div class="st-planks" style="--k:{k:.4f};--b:{B}px" data-h="{H:.2f}" data-dec="{dec}" role="img" aria-label="{alt}"><i class="pl" aria-hidden="true"></i>{o}</div>'+(el('div', 'st-naxis', ax, s4) if ax else '')

@layout('hub-spokes', '一个中心连着四到八件事：一只自行车轮，红轴盖上写中心，一根红辐条指着一件事，左右各一半，黑底', dict(title='text', center='text', items=('list', 4, 8, dict(name='text', text='text?'))), tone='dark', film='w14')
def wheel(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; k = min(1., (1046-low-24)/2/408); cy = low+24+408*k; L = n//2; R_ = n-L; G = {2: [150], 3: [225], 4: [252, 84]}      # rows on each side, seen from the middle of the wheel
    ys = lambda m: {2: [-150, 150], 3: [-232, 0, 232], 4: [-264, -88, 88, 264]}[m]; S = [('l', y) for y in ys(L)]+[('r', y) for y in ys(R_)]; rim = 350; w = 960-408*k-104-70; o = rods = ''
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, 46, 28, ls=c.z(0, -.01), lh=1.25); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, 30, 22, 2, 400, lh=1.4); ce, s3 = c.one('center', d['center'], 176*k, 58*k, 26, 2, ls=c.z(0, -.01), lh=1.15)
    for i, (sd, y) in enumerate(S):
        a = math.asin(y/rim); x = rim*math.cos(a)*(1 if sd == 'r' else -1); deg = math.degrees(math.atan2(y, x)); X1 = 408*k+34; ye = y*k
        rods += f'<i class="ro" style="--a:{deg:.2f}deg;--i:{i}" aria-hidden="true"></i>'
        xr = math.sqrt(max(0, 404**2-y*y))*k+10; o += f'<article class="{sd}" style="top:{ye:.1f}px;--i:{i}"><u style="{"left" if sd == "r" else "right"}:{xr:.1f}px;width:{X1-xr:.1f}px" aria-hidden="true"></u><div style="{"left" if sd == "r" else "right"}:{X1+18:.1f}px;width:{w:.0f}px">{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>'
    return head(c, d)+f'<div class="st-bike" style="top:{cy:.1f}px;--k:{k:.4f}" data-n="{n}"><i class="wh" aria-hidden="true"></i>{rods}<i class="hu" aria-hidden="true"></i><div class="ce">{el("b", "", ce, s3 or f"font-size:{58*k:.0f}px")}</div>{o}</div>'

@layout('case-study', '一个案例：遇到什么问题、怎么做的、结果怎样；左边一只铝箱，红牌上写客户名，右边两三行经过，最下面一个大数字，浅底', dict(title='text', client='text', items=('list', 2, 3, dict(name='text', text='text')), value='text', label='text'), film='c14')
def aluminium(c, d):
    it = d['items']; n = len(it); f = c.f(700); low = title_box(c, d)[1]; k = min(.96, (1010-low-42)/860); gy = 1010; x0 = 800; w = 1816-x0
    cl, s0 = c.one('client', d['client'], 276*k, 62*k, 24, 2, ls=c.z(0, -.01), lh=1.12); nm, s1 = c.group('items[{}].name', [q['name'] for q in it], 170, 32, 24, 1, 400); tx, s2 = c.group('items[{}].text', [q['text'] for q in it], w-190, 46, 28, 1 if n == 3 else 2, ls=c.z(0, -.01), lh=1.35)
    v = d['value'].strip(); zs = [z for z in range(240, 119, -4) if width(v, f, z, -.02) <= w*.66]; zs or c.stop('"value" is for one short figure such as 38%, 3 倍 or 2.6x; put the words into "label"'); z = zs[0]; wv = width(v, f, z, -.02); lb, s3 = c.one('label', d['label'], w-wv-44, 44, 28, 2, ls=c.z(0, -.01), lh=1.3)
    y0 = low+44; yb = gy-z*1.02-14; P = min(150 if n == 3 else 215, (yb-y0-14)/n)
    o = ''.join(f'<article style="top:{y0+P*i:.1f}px;height:{P:.1f}px;--i:{i}"><i class="ln" aria-hidden="true"></i>{el("span", "", nm[i], s1)}{el("h3", "", tx[i], s2)}</article>' for i in range(n))
    return head(c, d)+f'<div class="st-trunk" style="--k:{k:.4f};top:{gy}px"><i class="sh" aria-hidden="true"></i><i class="bx" aria-hidden="true"></i><div class="tg">{el("b", "", cl, s0 or f"font-size:{62*k:.0f}px")}</div></div><div class="st-tale" style="left:{x0}px;width:{w}px">{o}<div class="rs" style="top:{yb:.0f}px"><strong data-edit style="font-size:{z}px">{X(v)}</strong>{el("p", "", lb, s3)}</div></div>'
SEEN.update({('case-study', 'value'): {1}})


# ---- pages 72-74: thermometers, a submarine, quiz buttons ----
@layout('target-bars', '三到六个目标各完成了几成：一个目标一支温度计，柱子升到几成就是几成，顶上那道线是 100%，红的是最要紧的那个，浅底', dict(title='text', unit='text?', items=('list', 3, 6, dict(name='text', value='number', goal='number', unit='text?', pick='bool?'))), film='t15')
def thermometers(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; side = n == 3; P = 1712/n; f = c.f(700)
    if any(q['goal'] <= 0 for q in it): c.stop('"goal" must be above 0: it is what the red line has to reach')
    if min(q['value'] for q in it) < 0: c.stop('"value" is how much is done so far; it cannot be below 0')
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    R_ = [q['value']/q['goal'] for q in it]; pk = next((i for i, q in enumerate(it) if q.get('pick')), R_.index(min(R_))); un = [q.get('unit') or d.get('unit') or '' for q in it]
    if side: k = min(1.06, (1020-low-44)/704); yb = 1020-92*k; w = P-184*k-34-22
    else: bg = 80 if n == 4 else 66; k = min(1.0, (912-low-54-bg*1.1)/704); yb = 912-92*k; w = P-26
    GAP = lambda u: '' if u[:1] in '%％‰°' else ' '
    dv = [decimals([q['value'], q['goal']]) for q in it]; av = [fmt(q['value'], a) for q, a in zip(it, dv)]; ag = [fmt(q['goal'], a) for q, a in zip(it, dv)]; pc = [str(round(r*100)) for r in R_]; big = 112 if side else bg
    big = next((z for z in range(big, 47, -2) if max(width(t+'%', f, z) for t in pc) <= w), 48); nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, 44 if side else 40, 24, 2 if side else 1, ls=c.z(0, -.01), lh=1.25)
    fs = next((z for z in range(34, 21, -1) if max(width(a+' / '+g+(GAP(u)+u if u else ''), c.f(400), z) for a, g, u in zip(av, ag, un)) <= w), None) or c.stop('"value", "goal" and "unit" are too long to stand under a thermometer; use a larger unit (万, 亿, k, M)')
    o = ''
    for i in range(n):
        x = 104+P*i+(92*k if side else P/2); h = max(0, min(1.13, R_[i]))
        o += f'<article class="st-thermo {"rd" if i == pk else ""}" data-dec="{dv[i]}" data-un="{X(un[i])}" style="left:{x:.1f}px;--h:{h:.5f};--i:{i}"><i class="pl" aria-hidden="true"></i>'+''.join(f'<span class="tk" style="top:{-75*k-400*k*v/100:.1f}px;font-size:{28*k:.1f}px" aria-hidden="true">{v}</span>' for v in (0, 25, 50, 75, 100))+f'<i class="ro" aria-hidden="true"></i><i class="bu" aria-hidden="true"></i><div class="tx {"sd" if side else "un"}" style="{"left:"+format(92*k+34, ".1f")+"px;bottom:"+format(-92*k+6, ".1f")+"px;width:"+format(w, ".0f")+"px" if side else ""}"><strong style="font-size:{big}px{"" if side else f";bottom:{612*k+14:.1f}px"}">{pc[i]}%</strong><h3 data-edit style="{s1}">{nm[i]}</h3><p style="font-size:{fs}px"><span class="va" data-edit>{av[i]}</span> / <span class="go" data-edit>{ag[i]}</span>{GAP(un[i])+X(un[i]) if un[i] else ""}</p></div></article>'
    alt = html.escape('; '.join(f'{plain(q["name"])} {p}%' for q, p in zip(it, pc)))
    return head(c, d)+f'<div class="st-ward" style="--k:{k:.4f};--b:{yb:.1f}px" role="img" aria-label="{alt}">{o}</div>'

@layout('above-below', '看得见的和看不见的：水面上只露出一根红色潜望镜，水下是一整艘潜水艇；上面写别人看见的，下面写背后花的功夫，黑底', dict(title='text', above_label='text', above=('texts', 1, 2), below_label='text', below=('texts', 2, 5)), tone='dark', film='s15')
def submarine(c, d):
    A, B = d['above'], d['below']; low = title_box(c, d)[1]; x0 = 1100; w = 1816-x0; n = len(B)
    l1, s1 = c.one('above_label', d['above_label'], w, 32, 24, 1, 400); l2, s2 = c.one('below_label', d['below_label'], w, 32, 24, 1, 400); a, s3 = c.group('above[{}]', A, w, 56 if len(A) == 1 else 48, 30, 2 if len(A) == 1 else 1, ls=c.z(0, -.01), lh=1.25); b, s4 = c.group('below[{}]', B, w, 48, 30, 1, ls=c.z(0, -.01), lh=1.3)
    ha = 52+sum(1.25*float(re.search(r'font-size:([\d.]+)', s3).group(1) if 'font-size' in s3 else 56 if len(A) == 1 else 48)*(t.count('<br')+1) for t in a)+(len(A)-1)*8; y = max(470, low+34+ha+40); y = min(y, 560); G = min(104, (1020-y-40-52)/n)
    return head(c, d)+f'<div class="st-water" style="top:{y:.0f}px" aria-hidden="true"><i class="wt"></i><i class="wl"></i></div><div class="st-sub" style="top:{y:.0f}px;--k:{min(.88, (1040-y-104)/408):.4f}" aria-hidden="true"><i class="sc"></i><i class="bo"></i></div><div class="st-seen" style="left:{x0}px;width:{w}px;top:{y-40-ha:.0f}px">{el("span", "", l1, s1)}{"".join(el("h2", "", t, s3) for t in a)}</div><div class="st-unseen" style="left:{x0}px;width:{w}px;top:{y+36:.0f}px;--g:{G:.1f}px">{el("span", "", l2, s2)}{"".join(f"""<article style="top:{52+G*i:.1f}px;height:{G:.1f}px;--i:{i}">{el("h3", "", t, s4)}</article>""" for i, t in enumerate(b))}</div>'

@layout('quiz', '一道选择题：标题是题目，两到四个选项各是一只抢答按钮，写了 answer 那一只会按下去变红，下面一句讲为什么，浅底', dict(title='text', items=('texts', 2, 4), answer='number?', note='text?'), film='b15')
def buzzers(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; a = d.get('answer')
    if a is not None and a not in range(1, n+1): c.stop(f'"answer" is the number of the right option, 1 to {n}')
    if d.get('note') and a is None: c.stop('"note" explains the answer; add "answer", or leave both out to ask the question first')
    P = 1712/n; k = min({2: 1.34, 3: 1.24, 4: 1.08}[n], (P-40)/370); nt, s2 = c.one('note', d['note'], 1500, 48, 30, 2, ls=c.z(0, -.01), lh=1.35) if d.get('note') else ('', ''); tx, s1 = c.group('items[{}]', it, P-44, 52, 30, 2, ls=c.z(0, -.01), lh=1.25)
    bot = 880 if nt else 1000; y = low+(bot-low)*.40+20*k; ty = y+168*k; o = ''
    for i in range(n):
        r = a == i+1; L = 'ABCD'[i]
        o += f'<article class="{"ok" if r else ""}" style="left:{104+P*(i+.5):.1f}px;top:{y:.1f}px;--i:{i}"><div class="bz up" aria-hidden="true"><i></i><b>{L}</b></div>'+(f'<div class="bz dn" aria-hidden="true"><i></i><b>{L}</b></div>' if r else '')+f'<h3 data-edit style="width:{P-44:.0f}px;margin-left:{-(P-44)/2:.0f}px;top:{ty-y:.1f}px;{s1}">{tx[i]}</h3></article>'
    return head(c, d)+f'<div class="st-quiz" style="--k:{k:.4f}">{o}</div>'+(f'<div class="st-reason"><i class="ln" aria-hidden="true"></i>{el("p", "", nt, s2)}</div>' if nt else '')


# ---- pages 75-77: a train, a receipt printer, road signs ----
@layout('quarter-plan', '三到五个阶段（四个季度、几个月）各做什么：一列火车往右开，一节车厢一个阶段，红的那节是最要紧的，浅底', dict(title='text', items=('list', 3, 5, dict(name='text', text='text', note='text?', pick='bool?'))), film='t16')
def train(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; P = 1712/n; R_ = min(664, low+420)
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), n-1); w = P-36; nm, s1 = c.group('items[{}].name', [q['name'] for q in it], P-(150 if n > 3 else 200), 42, 24); tx, s2 = c.group('items[{}].text', [q['text'] for q in it], w, 50 if n < 5 else 44, 30, 2, ls=c.z(0, -.01), lh=1.25); nt, s3 = c.group('items[{}].note', [q.get('note') for q in it], w, 32, 24, 3, 400, lh=1.45)
    o = ''.join(f'<article class="st-car {"nose" if i == n-1 else "mid"} {"rd" if i == pk else "st"} n{n}" style="left:{104+P*i:.1f}px;--w:{P:.2f}px;--i:{i}"><i class="bo" aria-hidden="true"></i>{el("b", "", nm[i], s1)}<div style="width:{w:.0f}px">{el("h3", "", tx[i], s2)}{el("p", "", nt[i], s3) if nt[i] else ""}</div></article>' for i in range(n))
    return head(c, d)+f'<div class="st-rail" style="top:{R_:.0f}px"><i class="rl" aria-hidden="true"></i>'+''.join(f'<i class="gw" style="left:{104+P*i:.1f}px" aria-hidden="true"></i>' for i in range(1, n))+f'{o}</div>'

@layout('bill', '一张账单：三到七笔钱一笔一行，最下面自动加出合计，一张小票从钢小票机里打出来，黑底', dict(title='text', items=('list', 3, 7, dict(name='text', value='number', note='text?')), unit='text?', total_label='text?', head='text?'), tone='dark', film='p16')
def receipt(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; V = [q['value'] for q in it]; dec = decimals(V); u = d.get('unit') or ''; f = c.f(700); pre = u in tuple('$€£¥'); amt = lambda v, k=None: (u if pre else '')+fmt(v, dec if k is None else k)+('' if pre or not u else ' '+plain(u)); k = 1.2; slot = 866; W_, pad = 800, 56; w = W_-2*pad; top = low+30; tot = round(sum(V), dec)
    hd, s0 = c.one('head', d['head'], w, 30, 22, 1, 400) if d.get('head') else ('', ''); th = 128; y0 = 34+(56 if hd else 0); top = max(top, slot-th-34-y0-88*n); y1 = slot-top-th-34; G = min(88, (y1-y0)/n)
    if G < 34: c.stop('there is no room for this many lines under a title this long; shorten the title or use fewer items')
    at = [amt(v) for v in V]; za = next((z for z in range(min(46, int(G*.72)), 21, -1) if max(width(t, f, z) for t in at) <= 300), None) or c.stop('the amounts are too long for a receipt; use a larger unit (万, 亿, k, M)'); wa = max(width(t, f, za) for t in at); nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w-wa-40-(170 if any(q.get('note') for q in it) else 0), za, 22, 1, 400); nt, s2 = c.group('items[{}].note', [q.get('note') for q in it], 170, 26, 20, 1, 400)
    tl, s3 = c.one('total_label', d.get('total_label') or c.z('合计', 'Total'), 220, 46, 28); tt = amt(tot); zt = next((z for z in range(92, 43, -2) if width(tt, f, z, -.01) <= w-250), None) or c.stop('the total is too long; use a larger unit (万, 亿, k, M)'); H = slot-top+60
    row = ''.join(f'<article style="top:{y0+G*i:.1f}px;height:{G:.1f}px;--i:{i}">{el("span", "", nm[i], s1 or f"font-size:{za}px")}{el("em", "", nt[i], s2) if nt[i] else ""}<b data-edit style="font-size:{za}px">{at[i]}</b></article>' for i in range(n))
    return head(c, d)+f'<div class="st-receipt" style="--k:{k};--y:{slot}px" data-dec="{dec}" data-pre="{X(u) if pre else ""}" data-suf="{"" if pre or not u else " "+X(plain(u))}"><div class="pp" style="top:{top:.0f}px;height:{H:.0f}px;--h:{H:.0f}px"><i class="bg" aria-hidden="true"></i>{el("small", "", hd, s0) if hd else ""}{row}<section style="top:{slot-top-th-24:.0f}px;height:{th}px"><i aria-hidden="true"></i>{el("h3", "", tl, s3)}<strong style="font-size:{zt}px">{tt}</strong></section></div><i class="mc" aria-hidden="true"></i></div>'

@layout('dos-donts', '该做的和别做的：两块路牌，左边黑底白勾、右边红底白杠，各列两到五条，浅底', dict(title='text', do_label='text?', do=('texts', 2, 5), dont_label='text?', dont=('texts', 2, 5)), film='r16')
def signs(c, d):
    low = title_box(c, d)[1]; gy = 1004; k = .84; cy = low+40+161*k; w = 500; L = [('yes', d.get('do_label') or c.z('这样做', 'Do'), d['do'], 'do'), ('no', d.get('dont_label') or c.z('别这样做', 'Don’t'), d['dont'], 'dont')]; o = ''; m = max(len(L[0][2]), len(L[1][2]))
    lb, s1 = c.group('do_label, dont_label [{}]', [q[1] for q in L], w, 76, 40, ls=c.z(0, -.02)); y0 = cy+100; G = min(118, (gy-y0+10)/m); al = L[0][2]+L[1][2]; tx, s2 = c.group('do, dont [{}]', al, w, 46, 28, 2 if G > 84 else 1, ls=c.z(0, -.01), lh=1.25); j = 0
    for i, (kind, _, T, fld) in enumerate(L):
        rows = ''.join(f'<article style="top:{y0+G*r-cy:.1f}px;height:{G:.1f}px;--r:{r}">{el("p", "", tx[j+r], s2)}</article>' for r in range(len(T))); j += len(T)
        o += f'<section class="st-sign {kind}" style="left:{104+158*k+i*886:.1f}px;top:{cy:.1f}px;--h:{gy-cy:.1f}px;--i:{i}"><i class="sh" aria-hidden="true"></i><div class="ob" aria-hidden="true"><i class="po"></i><i class="fo"></i><i class="fc"></i></div>{el("h2", "", lb[i], s1)}{rows}</section>'
    return head(c, d)+f'<div class="st-road" style="--k:{k}">{o}</div>'


# ---- pages 78-80: crushed cans, hand straps, an intercom ----
@layout('pareto-chart', '五到八项从多到少排好，看前几项占了大头：一项一只易拉罐，越多越高、越少压得越扁，合起来占八成的那几只是红的，浅底', dict(title='text', label='text', unit='text?', items=('list', 5, 8, dict(name='text', value='number'))), film='c17')
def cans(c, d):
    it = d['items']; n = len(it); f = c.f(700); top = title_box(c, d)[1]+34; V = [q['value'] for q in it]
    if min(V) < 0 or sum(V) <= 0: c.stop('"value" is how many; it cannot be below 0, and the total must be above 0')
    if V != sorted(V, reverse=True): c.stop('put "items" in order, the largest first; that is what this page is about')
    cum = []; t = 0
    for v in V: t += v; cum.append(t/sum(V))
    m = min(n-1, next(i for i, q in enumerate(cum) if q >= .795)+1); dec = decimals(V); vt = [fmt(v, dec) for v in V]; P = 1712/n; k = min(1.12, (P-26)/200); B = 900; T = top+36+70+84; Hm = B-T
    z = next((z for z in range(56, 25, -2) if max(width(t, f, z) for t in vt) <= P-16), None) or c.stop('the figures are too long to stand side by side; use a larger unit (万, 亿, k, M)')
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], P-14, 38, 24, 1 if n < 7 else 2, lh=1.2); lb, s2 = c.one('label', d['label'], 900, 32, 24); un, s3 = c.one('unit', d['unit'], 300, 32, 24, 1, 400) if d.get('unit') else ('', '')
    o = ''.join(f'<article class="st-can {"rd" if i < m else ""}" data-v="{V[i]}" style="left:{104+P*(i+.5):.1f}px;--h:{Hm*V[i]/max(V):.1f}px;--i:{i}"><i class="sh" aria-hidden="true"></i><div class="cn" aria-hidden="true"><i class="ft"></i><i class="bd"></i><i class="ld"></i></div><strong data-edit style="font-size:{z}px">{vt[i]}</strong><h3 data-edit style="{s1}">{nm[i]}</h3></article>' for i in range(n))
    alt = html.escape('; '.join(f'{plain(q["name"])} {t}' for q, t in zip(it, vt)))
    return head(c, d)+f'<div class="st-cname" style="top:{top}px;right:104px">{el("b", "", lb, s2)}{el("span", "", un, s3) if un else ""}</div><div class="st-shelf" style="--k:{k:.4f};--b:{B}px" data-h="{Hm:.2f}" data-m="{m}" data-dec="{dec}" role="img" aria-label="{alt}">{o}<div class="br" style="left:{104+10}px;width:{P*m-20:.1f}px;top:{T-92-58:.0f}px" aria-hidden="true"><i></i></div><div class="bt" style="left:{104+P*m/2:.1f}px;top:{T-92-58:.0f}px">{c.z(f"前 {m} 项占", f"Top {m} =" if m > 1 else "Top 1 =")} <em>{round(cum[m-1]*100)}%</em></div></div>'

@layout('journey', '一位客人（或一个用户）从头到尾的感受高低：四到七步，一步一只地铁吊环，吊得高是舒服、垂得低是难受，最低那只是红的，黑底', dict(title='text', items=('list', 4, 7, dict(name='text', level='number', text='text?'))), tone='dark', film='h17')
def straps(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; P = 1712/n; ry = low+70; L = [q['level'] for q in it]
    if min(L) < 1 or max(L) > 5: c.stop('"level" is how it feels, from 1 (awful) to 5 (great)')
    pk = L.index(min(L)); k = min(1.1, (P-50)/170); y1, y2 = ry+168*k, 760; Y = [y2-(y2-y1)*(v-1)/4 for v in L]; w = P-24
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, 46 if n < 6 else 40, 26, 1, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, 30, 22, 3, 400, lh=1.4)
    o = ''.join(f'<article class="st-strap {"rd" if i == pk else ""}" style="left:{104+P*(i+.5):.1f}px;--y:{Y[i]-ry:.1f}px;--i:{i}"><div class="hg" aria-hidden="true"><i class="bn"></i><i class="cl"></i><i class="rg"></i></div><div class="tx" style="width:{w:.0f}px;margin-left:{-w/2:.0f}px">{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</div></article>' for i in range(n))
    return head(c, d)+f'<div class="st-subway" style="--k:{k:.4f};top:{ry:.0f}px"><i class="rl" aria-hidden="true"></i>{o}</div>'

@layout('faq', '三到六个常问的问题和回答：右边一根钢管弯成的大问号，下面一颗红球，左边一格一问一答，浅底', dict(title='text', items=('list', 3, 6, dict(q='text', a='text'))), film='i17')
def query(c, d):
    it = d['items']; n = len(it); room = 1120; two = n > 3; m = math.ceil(n/2) if two else n; big = m < 3 or n == 3; z, ln = c.fit('title', d['title'], 1000 if big else room, c.z(137, 122) if big else c.z(96, 90), c.z(60, 54), 2, lh=1.18, ls=c.z(0, -.015), title=True); y0 = 88+len(ln)*z*1.18+(74 if big else 52); gap = 60; w = (room-gap)/2 if two else room; G = ((1034 if big else 1016)-y0)/m
    qs, s1 = c.group('items[{}].q', [q['q'] for q in it], w, c.z(54, 48) if big else 46, 30, 1 if m > 2 and not two else 2, ls=c.z(0, -.01), lh=1.26); zq = int(re.search(r'font-size:(\d+)', s1 or '')[1]) if 'font-size' in (s1 or '') else c.z(54, 48) if big else 46; lq = max(t.count('<br>')+1 for t in qs)
    ab = min(c.z(40, 36) if big else 32, max(26, round(zq*.84)))      # an answer is never as large as its question
    an, s2 = c.group('items[{}].a', [q['a'] for q in it], w, ab, 24, 4 if big else 2 if two else 1, 400, h=G-34-zq*1.26*lq-14-18, lh=1.46)
    cell = lambda i: f'<article style="left:{104+(w+gap)*(i % 2 if two else 0):.1f}px;top:{y0+G*(i//2 if two else i):.1f}px;width:{w:.1f}px;--i:{i}"><i class="ln" aria-hidden="true"></i>{el("h3", "", qs[i], s1 or f"font-size:{zq}px")}{el("p", "", an[i], s2 or f"font-size:{ab}px")}</article>'
    return f'<h2 class="st-title" data-edit style="top:88px;font-size:{z}px;line-height:1.18">{spans(ln)}</h2><div class="st-query" style="--k:1.19;left:1556px;top:548px" aria-hidden="true"><i class="bl"></i><i class="hk"></i></div><div class="st-qa">'+''.join(cell(i) for i in range(n))+'</div>'


# ---- pages 81-83: riveted plates, a bunch of keys, a staff badge ----
@layout('mix-bars', '几组东西各自由什么组成：二到五根一样长的钢条，每根按占比分成两到四段铆接的钢板，第一种是红的，浅底', dict(title='text', parts=('texts', 2, 4), items=('list', 2, 5, dict(name='text', values='numbers'))), film='p18')
def rivets(c, d):
    it = d['items']; n = len(it); m = len(d['parts']); f = c.f(700); low = title_box(c, d)[1]; C = ['rd', 'st', 'dk', 'bk'] if m > 2 else ['rd', 'dk']
    for i, q in enumerate(it):
        if len(q['values']) != m: c.stop(f'items[{i+1}].values needs {m} numbers, one for each of "parts", in the same order')
        if min(q['values']) < 0 or sum(q['values']) <= 0: c.stop(f'items[{i+1}].values cannot be below 0, and they cannot all be 0')
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], 280, 46, 28, 2, ls=c.z(0, -.01), lh=1.2); z1 = int(re.search(r'font-size:(\d+)', s1 or '')[1]) if 'font-size' in (s1 or '') else 46; nw = max(width(t, f, z1, c.z(0, -.01)) for q in nm for t in map(plain, q.split('<br>'))); x0 = 104+min(290, nw+8)+44; W = 1816-x0
    pt, s2 = c.group('parts [{}]', d['parts'], 1712/m-90, 34, 24, 1, 700); y0 = low+34+66; G = (1020-y0)/n; h = min(172, G*.76); k = h/150; z = round(h*.38); o = ''
    for i, q in enumerate(it):
        t = sum(q['values']); y = y0+G*i+(G-h)/2; s = ''
        for j, v in enumerate(q['values']):
            tx = f'{math.floor(v/t*100+.5)}%'; s += f'<div class="{C[j]}" style="flex-basis:{v/t*100:.5f}%;--j:{j}" data-v="{v/t:.7f}"><i class="l"></i><i class="m"></i><i class="r"></i><strong data-edit{"" if W*v/t >= width(tx, f, z)+14 else " hidden"} style="font-size:{z}px">{tx}</strong></div>'
        o += f'<article style="top:{y:.1f}px;height:{h:.1f}px;--i:{i}">{el("h3", "", nm[i], s1)}<i class="sh" style="left:{x0:.1f}px" aria-hidden="true"></i><section style="left:{x0:.1f}px;width:{W:.1f}px">{s}</section></article>'
    alt = html.escape('; '.join(f'{plain(q["name"])}: '+', '.join(f'{plain(p)} {v/sum(q["values"])*100:.0f}%' for p, v in zip(d['parts'], q['values'])) for q in it))
    return head(c, d)+f'<div class="st-pkey" style="top:{low+34}px">'+''.join(f'<span class="{C[j]}"><i></i>{el("b", "", pt[j], s2)}</span>' for j in range(m))+f'</div><div class="st-plates" style="--k:{k:.4f}" role="img" aria-label="{alt}">{o}</div>'

@layout('okr', '一个目标，靠哪几个结果来证明：一只钢圈挂二到五把钥匙，一把钥匙一个关键结果，最要紧的那把是红的，黑底', dict(title='text', items=('list', 2, 5, dict(name='text', goal='text?', text='text?', pick='bool?'))), tone='dark', film='k18')
def keyring(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), 0); k = .94; hx = 104+238*k; cy = low+20+(1030-low-20)/2; G = {2: 250, 3: 222, 4: 176, 5: 146}[n]; R_ = 572*k; o = ''; tx0 = hx+R_+56; w = 1816-tx0; f = c.f(700)
    gl, s2 = c.group('items[{}].goal', [q.get('goal') for q in it], 380, 84 if n < 5 else 72, 40, 1, ls=-.01); z = int(re.search(r'font-size:(\d+)', s2 or '')[1]) if 'font-size' in (s2 or '') else (84 if n < 5 else 72); gw = max([width(plain(t), f, z, -.01) for t in gl if t] or [0]); wn = w-(gw+50 if gw else 0)
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], wn, 52 if n < 5 else 46, 30, 1, ls=c.z(0, -.01)); nt, s3 = c.group('items[{}].text', [q.get('text') for q in it], wn, 32, 24, 1, 400); rows = ''
    for i, q in enumerate(it):
        y = G*(i-(n-1)/2); a = math.degrees(math.asin(y/R_)); o += f'<i class="ky v{i} {"rd" if i == pk else "st"}" style="--a:{a:.3f}deg;--i:{i};z-index:{9 if i == pk else i+1}"></i>'
        rows += f'<article class="{"rd" if i == pk else ""}" style="left:{tx0-hx:.1f}px;width:{w:.1f}px;top:{y-G/2:.1f}px;height:{G}px;--i:{i}"><div>{el("h3", "", nm[i], s1)}{el("p", "", nt[i], s3) if nt[i] else ""}</div>{el("strong", "", gl[i], s2) if gl[i] else ""}</article>'
    return head(c, d)+f'<div class="st-bunch" style="--k:{k};left:{hx:.1f}px;top:{cy:.1f}px"><div class="ks" aria-hidden="true"><i class="rg bk"></i>{o}<i class="rg ft"></i></div>{rows}</div>'

@layout('profile', '介绍一个人：右边一把钢管导演椅，红椅背上写名字和职位；有照片就换成红铭牌的钢相框；左边两到四件最能说明这个人的事，浅底', dict(title='text', name='text', role='text', team='text?', image='image?', items=('list', 2, 4, dict(value='text', text='text'))), film='b18')
def staff_chair(c, d):
    it = d['items']; n = len(it); f = c.f(700); room = 1000; z, ln = c.fit('title', d['title'], room, c.z(150, 138), c.z(64, 56), 3, lh=1.18, ls=c.z(0, -.015), title=True, h={2: 560, 3: 560, 4: 380}[n]); low = 88+len(ln)*z*1.18; cols = 2 if n == 4 else n; gap = 44; w = (room-gap*(cols-1))/cols; rows = 2 if n == 4 else 1; zb, zx = {2: (132, 42), 3: (112, 36), 4: (84, 32)}[n]
    va, s1 = c.group('items[{}].value', [q['value'] for q in it], w, zb, min(44, zb), 1, ls=-.01); zv = int(re.search(r'font-size:(\d+)', s1 or '')[1]) if 'font-size' in (s1 or '') else zb; G = min({2: 400, 3: 400, 4: 262}[n], (1012-low-36)/rows); tx, s2 = c.group('items[{}].text', [q['text'] for q in it], w, zx, 24, 4 if rows == 1 else 2, 400, lh=1.45, h=G-30-zv*1.15-12)
    zt = int(re.search(r'font-size:(\d+)', s2 or '')[1]) if 'font-size' in (s2 or '') else zx; H = 30+zv*1.15+12+zt*1.45*max(t.count('<br>')+1 for t in tx); y0 = 1012-H-(G if rows == 2 else 0)
    o = ''.join(f'<article style="left:{104+(w+gap)*(i % cols):.1f}px;top:{y0+G*(i//cols):.1f}px;width:{w:.1f}px;--i:{i}"><i class="ln" aria-hidden="true"></i><strong data-edit style="font-size:{zv}px">{va[i]}</strong>{el("p", "", tx[i], s2 or f"font-size:{zx}px")}</article>' for i in range(n))
    if d.get('image'):
        src, iw, ih = c.picture('image', d['image']); na, s3 = c.one('name', d['name'], 500, 84, 44, 1, ls=c.z(.02, -.02)); R = 510; pic = f'<img class="ph" src="{src}" alt="{html.escape(plain(d["name"]))}" draggable="false"><i class="fm" aria-hidden="true"></i>'
    else: na, s3 = c.one('name', d['name'], 540, 112, 52, 1, ls=c.z(.04, -.02)); R = 556; pic = '<i class="bd" aria-hidden="true"></i><i class="bk" aria-hidden="true"></i>'
    g, tm = c.f(400), d.get('team') or ''; zr = next((q for q in range(34, 23, -1) if width(plain(d['role']), g, q)+(26+width(plain(tm), g, q) if tm else 0) <= R), 0)      # the post and the small print stand on one line, in one size
    if not zr: c.stop('"role" and "team" together are too long for one line under the name; shorten one of them, or leave "team" out')
    ro = X(d['role']); te = X(tm); s4 = s5 = '' if zr == 34 else f'font-size:{zr}px'
    return f'<h2 class="st-title" data-edit style="top:88px;font-size:{z}px;line-height:1.18">{spans(ln)}</h2><div class="st-seat{" pic" if d.get("image") else ""}" style="left:1496px;top:{560 if d.get("image") else 642}px">{pic}<div class="nm">{el("b", "", na, s3)}<div>{el("span", "", ro, s4)}{el("small", "", te, s5) if te else ""}</div></div></div><div class="st-facts">{o}</div>'


# ---- pages 84-86: door bolts, an alarm clock, number plates ----
@layout('gantt', '几件事分别从几月做到几月：三到七件事，一件一根门插销，横跨它占的那几格，最要紧的那根是红的，浅底', dict(title='text', columns=('texts', 3, 12), items=('list', 3, 7, {'name': 'text', 'from': 'number', 'to': 'number', 'pick': 'bool?'})), film='d19')
def bolts(c, d):
    it = d['items']; n = len(it); N = len(d['columns']); f = c.f(700); low = title_box(c, d)[1]
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    for i, q in enumerate(it):
        if not (1 <= q['from'] <= N+.99 and q['to'] <= N and q['to']-q['from']+1 >= .4): c.stop(f'items[{i+1}]: "from" and "to" count the columns: 1 is the first one, {N} the last; "to" cannot be before "from"')
    LN = [q['to']-q['from']+1 for q in it]; pk = next((i for i, q in enumerate(it) if q.get('pick')), LN.index(max(LN)))
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], 330, 44, 26, 2 if n < 7 else 1, ls=c.z(0, -.01), lh=1.2); z1 = int(re.search(r'font-size:(\d+)', s1)[1]) if 'font-size' in s1 else 44; nw = max(width(t, f, z1, c.z(0, -.01)) for q in nm for t in map(plain, q.split('<br>'))); x0 = 104+min(340, nw+8)+40; cw = (1816-x0)/N
    co, s2 = c.group('columns [{}]', d['columns'], cw-10, 34, 20, 1, 700); y0 = low+34+72; G = (1024-y0)/n; k = min(1.15, G/136, min(LN)*cw/186)
    if k < .4: c.stop('the shortest item is too short to draw with this many columns; use fewer columns (quarters instead of months)')
    o = ''.join(f'<b data-edit style="left:{x0+cw*(j+.5):.1f}px;{s2}">{co[j]}</b>' for j in range(N))+''.join(f'<i class="vl" style="left:{x0+cw*j:.1f}px"></i>' for j in range(N+1))
    for i, q in enumerate(it):
        w = LN[i]*cw; o += f'<article class="{"rd" if i == pk else "st"}{"" if w >= 262*k else " no"}" style="top:{y0+G*(i+.5):.1f}px;--i:{i}" data-a="{q["from"]}" data-b="{q["to"]}">{el("h3", "", nm[i], s1)}<div class="bt" style="left:{x0+cw*(q["from"]-1):.1f}px;width:{w:.1f}px" aria-hidden="true"><i class="sh"></i><i class="l"></i><i class="m"></i><i class="r"></i></div></article>'
    alt = html.escape('; '.join(f'{plain(q["name"])}: {plain(d["columns"][min(N-1, int(q["from"]-1+1e-6))])} – {plain(d["columns"][min(N-1, max(0, math.ceil(q["to"]-1e-6)-1))])}' for q in it))
    return head(c, d)+f'<div class="st-gantt" style="--k:{k:.4f};--y:{y0-10:.0f}px;--h:{1024-y0+10:.0f}px" data-x="{x0:.2f} {cw:.4f} {y0:.2f} {G:.3f}" role="img" aria-label="{alt}">{o}</div>'

@layout('day-schedule', '一天的安排：四到八件事，写几点、做什么；左边一只双铃闹钟，指针指着要说的那件事的时间，黑底', dict(title='text', items=('list', 4, 8, dict(time='text', name='text', text='text?', pick='bool?'))), tone='dark', film='a19')
def alarm(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; f = c.f(700); k = min(.84, (1026-low-74)/867); cx = 104+330*k; cy = 1026-378*k; x0 = cx+330*k+92; w = 1816-x0; y0 = cy-489*k+6; G = (1030-y0)/n; T = []
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    for i, q in enumerate(it):
        m = re.search(r'(\d{1,2})\s*[:：.点时h]\s*(\d{2})?', q['time']) or re.search(r'(\d{1,2})()(?=\s*[ap]\.?m)', q['time'], re.I)
        if not m or int(m[1]) > 24 or int(m[2] or 0) > 59: c.stop(f'items[{i+1}].time: write the clock time, like 09:30')
        T.append((int(m[1]) % 12)*60+int(m[2] or 0))
    pk = next((i for i, q in enumerate(it) if q.get('pick')), 0); hr, mi = T[pk]*.5, T[pk] % 60*6; dist = lambda a, b: abs((a-b+180) % 360-180); se = max(range(0, 360, 30), key=lambda a: min(dist(a, hr), dist(a, mi), dist(a+180, hr), dist(a+180, mi), 45)+(a == 210))
    fs = lambda s, z: int(re.search(r'font-size:(\d+)', s)[1]) if 'font-size' in (s or '') else z; zt = min(60, int(G*.56)); tm, s1 = c.group('items[{}].time', [q['time'] for q in it], 250, zt, 30, 1, ls=-.01); zt = fs(s1, zt); tw = max(width(plain(t), f, zt, -.01) for t in tm)+54; said = any(q.get('text') for q in it); zn, zx = min(46, int(G*.46)), min(30, int(G*.34)); nw = 0
    if said:      # the note stands on the same line, in a column of its own; only when a note is too long for that does it go under the name
        try: nm, s2 = c.group('items[{}].name', [q['name'] for q in it], (w-tw)*.56, zn, 30, 1, ls=c.z(0, -.01)); nw = max(width(plain(t), f, fs(s2, zn), c.z(0, -.01)) for t in nm)+46; tx, s3 = c.group('items[{}].text', [q.get('text') for q in it], w-tw-nw, zx, 24, 1, 400)
        except Stop: nw = 0
    if said and not nw:
        if G < 92: c.stop('with this many rows there is no room for "text"; leave it out, or use fewer rows')
        nm, s2 = c.group('items[{}].name', [q['name'] for q in it], w-tw, zn := min(44, int(G*.36)), 28, 1, ls=c.z(0, -.01)); tx, s3 = c.group('items[{}].text', [q.get('text') for q in it], w-tw, zx := 28 if G > 125 else 24, 22, 1, 400)
    if not said: nm, s2 = c.group('items[{}].name', [q['name'] for q in it], w-tw, zn := min(52, int(G*.46)), 28, 1, ls=c.z(0, -.01)); tx, s3 = [''] * n, ''
    rows = ''.join(f'<article class="{"rd" if i == pk else ""}{" two" if said and not nw else ""}" style="left:{x0:.0f}px;width:{w:.0f}px;top:{y0+G*i:.1f}px;height:{G:.1f}px;--i:{i}"><i class="ln" aria-hidden="true"></i><strong data-edit style="width:{tw:.0f}px;font-size:{zt}px">{tm[i]}</strong><div>{el("h3", "", nm[i], (s2 or f"font-size:{zn}px")+(f";width:{nw:.0f}px" if nw else ""))}{el("p", "", tx[i], s3 or f"font-size:{zx}px") if tx[i] else ""}</div></article>' for i in range(n))
    return head(c, d)+f'<div class="st-clock" style="--k:{k:.4f};left:{cx:.1f}px;top:{cy:.1f}px" aria-hidden="true"><i class="bd"></i><i class="hh" style="--a:{hr:.2f}deg"></i><i class="mm" style="--a:{mi:.2f}deg"></i><i class="ss" style="--a:{se}deg"></i></div><div class="st-day">{rows}</div>'

WALL = {6: (3, 3), 7: (2, 3, 2), 8: (3, 2, 3), 9: (3, 3, 3), 10: (3, 4, 3), 11: (4, 3, 4), 12: (4, 4, 4)}
@layout('logo-wall', '合作伙伴、客户或供应商的名单：六到十二块钢车牌，一家一块，可以放标志，想突出的那家是红的，浅底', dict(title='text', items=('list', 6, 12, dict(name='text', image='image?', pick='bool?'))), film='l19')
def plates(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; R_ = WALL[n]; m = max(R_); top = low+30; H = 1024-top; r = len(R_); gy = 40 if r == 2 else 28; h = min((1712-(m-1)*30)/m/2.126, (H-gy*(r-1))/r); w = h*2.126; gx = (1712-m*w)/(m-1); k = w/404; y0 = top+(H-r*h-gy*(r-1))/2*(.8 if r == 2 else 1); f = c.f(700); i = 0; o = ''
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    z1 = int(h*.36); big = [not q.get('image') and '\n' not in q['name'] and width(plain(q['name']), f, z1*.86, c.z(.03, 0)) <= w*.80 for q in it]; fit = lambda want: c.group('items[{}].name', [q['name'] if not q.get('image') and big[j] == want else None for j, q in enumerate(it)], w*.82, z1, 26, 2, ls=c.z(.03, 0), lh=1.15, h=h*.66)      # a long name gets smaller letters of its own instead of shrinking the whole wall
    (n1, s1), (n2, s2) = fit(True), fit(False)
    for a, q in enumerate(R_):
        for b in range(q):
            x = 104+w/2+(w+gx)*(b+(m-q)/2); e = it[i]; y = y0+(h+gy)*a+h/2
            if e.get('image'):      # every logo covers the same area, so a wide one does not look bigger than a square one
                src, iw, ih = c.picture(f'items[{i+1}].image', e['image']); z = min((w*h*.17/(iw*ih))**.5, w*.70/iw, h*.52/ih); q_ = f'<img src="{src}" alt="{html.escape(plain(e["name"]))}" draggable="false" style="width:{iw*z:.1f}px;height:{ih*z:.1f}px">'
            else: q_ = el('b', '', n1[i] if big[i] else n2[i], (s1 if big[i] else s2) or f'font-size:{z1}px')
            o += f'<article class="{"rd" if e.get("pick") else "st"}" style="left:{x:.1f}px;top:{y:.1f}px;--w:{w:.0f}px;--i:{a+b}"><i aria-hidden="true"></i><div>{q_}</div></article>'; i += 1
    return head(c, d)+f'<div class="st-wall" style="--k:{k:.4f}">{o}</div>'

# ---- pages 87-89: a dartboard, a step ladder, a hotel key ----
@layout('focus-rings', '先做什么、再做什么、什么不做：一面三圈的飞镖盘，飞镖扎在红心上，红心是唯一要做成的事，中圈有余力再做，外圈不碰，黑底', dict(title='text', items=('list', 3, 3, dict(label='text', name='text', text='text?'))), tone='dark', film='f20')
def dartboard(c, d):
    it = d['items']; low = title_box(c, d)[1]; y0 = low+30; H = 1030-y0; k = min(1., H/829); cx, cy = 104+411*k, y0+H/2; g = min(252, H/3.05); x0 = cx+411*k+116; w = 1816-x0
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, 64, 34, 1, ls=c.z(0, -.01)); lb, s2 = c.group('items[{}].label', [q['label'] for q in it], w, 32, 24, 1, 400); tx, s3 = c.group('items[{}].text', [q.get('text') for q in it], w, 34, 24, 2, 400, h=g-150, lh=1.4); o = ''; xe = x0-34
    P = [[(74*k, -58*k), (74*k+g-58*k, -g), (xe-cx, -g)], [(198*k, 0), (xe-cx, 0)], [(math.sqrt((338*k)**2-g*g), g), (xe-cx, g)]]
    for i in range(3):
        p = ' '.join(f'{x+cx:.1f},{y+cy:.1f}' for x, y in P[i]); a, b = P[i][0]; o += f'<svg class="ln" viewBox="0 0 1920 1080" style="--i:{i}" aria-hidden="true"><polyline class="u" points="{p}"/><circle class="u" cx="{a+cx:.1f}" cy="{b+cy:.1f}" r="11"/><polyline points="{p}"/><circle cx="{a+cx:.1f}" cy="{b+cy:.1f}" r="8"/></svg><article style="left:{x0:.1f}px;top:{cy+(i-1)*g:.1f}px;width:{w:.1f}px;--i:{i}">{el("span", "", lb[i], s2)}{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s3) if tx[i] else ""}</article>'
    return head(c, d)+f'<div class="st-focus" style="--k:{k:.4f};--x:{cx:.1f}px;--y:{cy:.1f}px"><i class="bd" aria-hidden="true"></i>{o}<i class="da" aria-hidden="true"></i></div>'

@layout('maturity-levels', '一件事分三到五个级别，现在在哪一级：一架人字梯，从下往上爬，现在站的那级踏板是红的，浅底', dict(title='text', items=('list', 3, 5, dict(name='text', text='text?', now='bool?'))), film='l20')
def ladder(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; W = [i for i, q in enumerate(it) if q.get('now')]
    if len(W) != 1: c.stop('exactly one of "items" needs "now": true; that is the level you are on today. Write the levels from the lowest to the highest')
    p = W[0]; k = min(1.22, (1028-low-62)/671); by = 1028-64*k; cx = 104+278*k; x0 = cx+290*k+48; G = 609*k/n; f = c.f(700); nw = 92; w = 1816-x0-nw; said = any(q.get('text') for q in it); za, zb = {3: (60, 38), 4: (54, 34), 5: (46, 30)}[n] if said else ({3: 76, 4: 68, 5: 58}[n], 30); fs = lambda s, z: int(re.search(r'font-size:(\d+)', s)[1]) if 'font-size' in (s or '') else z; ew = 0
    if said:      # the name on the left, the note in a column of its own that reaches the right edge; only when the names are too long do the notes go under them
        try: nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w*.56, za, 36, 1, ls=c.z(0, -.01)); ew = max(width(plain(t), f, fs(s1, za), c.z(0, -.01)) for t in nm)+56; tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w-ew, zb, 28, 2, 400, lh=1.42)
        except Stop: ew = 0
    if not ew: nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w, za, 28, 1, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w, zb, 22, 1, 400) if said else (['']*n, '')
    a = b = ''
    for i, q in enumerate(it):
        t = .97*(i+1)/n; y = (29-628*t)*k; h = (249-115*t)*k; cl = 'rd' if i == p else 'st'; a += f'<div class="sp {cl}" style="left:{-h:.1f}px;width:{2*h:.1f}px;top:{y:.1f}px;--i:{i}" aria-hidden="true"><i class="l"></i><i class="m"></i><i class="r"></i></div>'
        b += f'<article class="{"rd" if i == p else "up" if i > p else ""}{"" if ew else " two"}" style="left:{h+12:.1f}px;width:{1816-cx-h-12:.1f}px;top:{y:.1f}px;height:{G:.1f}px;--i:{i}"><i class="ln" aria-hidden="true"></i><div style="left:{x0-cx-h-12:.1f}px"><em style="font-size:{round(za*1.5)}px;width:{nw}px" data-edit>{i+1}</em><section>{el("h3", "", nm[i], (s1 or f"font-size:{za}px")+(f";width:{ew:.0f}px" if ew else ""))}{el("p", "", tx[i], s2 or f"font-size:{zb}px") if tx[i] else ""}</section></div></article>'
    return head(c, d)+f'<div class="st-aframe" style="--k:{k:.4f};left:{cx:.1f}px;top:{by:.1f}px"><i class="fr" aria-hidden="true"></i>{a}{b}</div>'

@layout('event-info', '一场活动的时间地点：右边一串酒店老钥匙，牌子上写日期，左边是活动叫什么、什么时间、在哪、带什么，红底，只放白字', dict(title='text', code='text', note='text?', items=('list', 2, 4, dict(name='text', text='text'))), tone='red', film='h20')
def hotelkey(c, d):
    it = d['items']; n = len(it); f = c.f(700); room = 900; k = .96; ox, oy = 1430, 268; z, ln = tall(c, d, lambda a, b: room, c.z(108, 96), c.z(64, 56), 1.18, 2); y0 = 88+len(ln)*z*1.18+50; G = min(196, (1010-y0)/n); y0 += max(0, 1000-y0-G*n)*.45
    lb, s1 = c.group('items[{}].name', [q['name'] for q in it], 240, 34, 24, 1, 400); zl = int(re.search(r'font-size:(\d+)', s1 or '')[1]) if 'font-size' in (s1 or '') else 34; lw = max(width(plain(t), c.f(400), zl, 0) for t in lb)+44; tx, s2 = c.group('items[{}].text', [q['text'] for q in it], room-lw, 48, 28, 2, h=G-42, lh=1.3, ls=c.z(0, -.01))
    cd, s3 = c.one('code', d['code'], 390*k, 168, 72, 1, ls=-.02); nt, s4 = c.one('note', d['note'], 340*k, 40, 26, 1) if d.get('note') else ('', '')
    rows = ''.join(f'<article style="top:{y0+G*i:.1f}px;height:{G:.1f}px;width:{room}px;--i:{i}"><i class="ln" aria-hidden="true"></i><span data-edit style="width:{lw:.0f}px;{s1}">{lb[i]}</span>{el("h3", "", tx[i], s2)}</article>' for i in range(n))
    return f'<h2 class="st-title" data-edit style="top:88px;font-size:{z}px;line-height:1.18">{spans(ln)}</h2><div class="st-when">{rows}</div><div class="st-hotel" style="--k:{k};left:{ox}px;top:{oy}px"><i class="rg" aria-hidden="true"></i><i class="ky" aria-hidden="true"></i><i class="tg" aria-hidden="true"></i><i class="rg ft" aria-hidden="true"></i><div class="tx">{el("b", "", cd, s3)}{el("span", "", nt, s4) if nt else ""}</div></div>'

# ---- pages 90-92: a meat grinder, a laptop, binder clips ----
@layout('input-output', '放进去什么、出来什么：一台手摇绞肉机，上面二到四样东西顺着线掉进料斗，右边出来一到三个结果，浅底', dict(title='text', label='text?', inputs=('texts', 2, 4), items=('list', 1, 3, dict(name='text', value='text?'))), film='g21')
def grinder(c, d):
    it = d['items']; n = len(it); m = len(d['inputs']); low = title_box(c, d)[1]; f = c.f(700); k = min(.95, (1042-low-190)/712); cy = 1042-362*k; hx = 610; cx = hx+29*k; hy = cy-290*k; W = 1012; P = W/m
    ip, s1 = c.group('inputs [{}]', d['inputs'], P-34, 46, 28, 2, ls=c.z(0, -.01), lh=1.24); y0 = low+34; two = any('<br>' in t for t in ip); zi = int(re.search(r'font-size:(\d+)', s1 or '')[1]) if 'font-size' in (s1 or '') else 46; yb = y0+zi*1.24*(2 if two else 1); o = ''
    for i in range(m):
        x = hx+P*(i-(m-1)/2); e = hx+(x-hx)*.27; y1, y2 = yb+16, hy-14; h = y2-y1
        o += f'<svg class="in" viewBox="0 0 1920 1080" style="--i:{i}" aria-hidden="true"><path d="M{x:.1f} {y1:.1f}C{x:.1f} {y1+h*.62:.1f} {e:.1f} {y1+h*.42:.1f} {e:.1f} {y2-16:.1f}"/><path class="hd" d="M{e-11:.1f} {y2-18:.1f}h22L{e:.1f} {y2:.1f}z"/></svg><b data-edit style="left:{x:.1f}px;top:{y0:.0f}px;{s1}">{ip[i]}</b>'
    ox, oy = cx+262*k, cy+24*k; x0 = 1150; w = 1816-x0; G = {1: 200, 2: 176, 3: 156}[n]; lb = ''
    if d.get('label'): t, s4 = c.one('label', d['label'], w, 34, 24, 1, 400); lb = el('span', '', t, f'left:{x0}px;top:{oy-G*n/2-64:.1f}px;{s4}')
    vl, s3 = c.group('items[{}].value', [q.get('value') for q in it], w*.56, 84, 40, 1, ls=-.01); zv = int(re.search(r'font-size:(\d+)', s3 or '')[1]) if 'font-size' in (s3 or '') else 84; vw = max([width(plain(t), f, zv, -.01) for t in vl if t] or [0]); nm, s2 = c.group('items[{}].name', [q['name'] for q in it], w-(vw+36 if vw else 0), 50 if vw else 60, 30, 1 if vw else 2, ls=c.z(0, -.01), lh=1.24)
    for i in range(n):
        y = oy+G*(i-(n-1)/2); X = x0-34; o += f'<svg class="ot" viewBox="0 0 1920 1080" style="--i:{i}" aria-hidden="true"><path d="M{ox:.1f} {oy+(i-(n-1)/2)*34*k:.1f}C{ox+(X-ox)*.55:.1f} {oy+(i-(n-1)/2)*34*k:.1f} {ox+(X-ox)*.40:.1f} {y:.1f} {X-16:.1f} {y:.1f}"/><path class="hd" d="M{X-18:.1f} {y-11:.1f}v22L{X:.1f} {y:.1f}z"/></svg><article style="left:{x0}px;width:{w}px;top:{y-G/2:.1f}px;height:{G}px;--i:{i}">{el("h3", "", nm[i], s2 or ("" if vw else "font-size:60px"))}{el("strong", "", vl[i], s3) if vl[i] else ""}</article>'
    return head(c, d)+f'<div class="st-mill" style="--k:{k:.4f};--x:{cx:.1f}px;--y:{cy:.1f}px"><i class="gr" aria-hidden="true"></i>{o}{lb}</div>'

@layout('screenshot', '展示一个界面：红漆桌面上一台打开的笔记本电脑，屏幕里放用户的截图，左边写它好在哪，黑底', dict(title='text', image='image?', items=('list', 1, 4, dict(name='text', text='text?'))), tone='dark', film='u21')
def laptop(c, d):
    it = d['items']; n = len(it); room = 640; ox, oy = 1392, 752; z, ln = tall(c, d, lambda a, b: room, c.z(92, 84), c.z(56, 50), 1.2, 3); y0 = 88+len(ln)*z*1.2+54; G = min(210, (1000-y0)/n); y0 += max(0, 970-y0-G*n)*.4
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], 600, 46 if n > 2 else 56, 28, 1, ls=c.z(0, -.01)); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], 560, 32 if n > 2 else 38, 24, 2, 400, h=G-92, lh=1.42)
    s1, s2 = s1 or f'font-size:{46 if n > 2 else 56}px', s2 or f'font-size:{32 if n > 2 else 38}px'
    if d.get('image'): src, iw, ih = c.picture('image', d['image']); pic = f'<img src="{src}" alt="" draggable="false">'
    else: pic = '<i></i>'; c.notes.append(f'page {c.n} (screenshot): no "image", so a made-up sample screen is showing. Put the real screenshot in "image" (16:10 fills the screen), or use another layout.')
    rows = ''.join(f'<article style="top:{y0+G*i:.1f}px;height:{G:.1f}px;--i:{i}"><i class="ln" aria-hidden="true"></i>{el("h3", "", nm[i], s1)}{el("p", "", tx[i], s2) if tx[i] else ""}</article>' for i in range(n))
    return f'<h2 class="st-title" data-edit style="top:88px;font-size:{z}px;line-height:1.2">{spans(ln)}</h2><div class="st-lap" style="left:{ox}px;top:{oy}px" aria-hidden="true"><div class="sc">{pic}</div><i class="bd"></i></div><div class="st-perks">{rows}</div>'

@layout('action-items', '散会后谁在几号前做什么：二到五块钢夹板，一块一件事，最急的那块是红漆的，浅底', dict(title='text', items=('list', 2, 5, dict(date='text', name='text', who='text', pick='bool?'))), film='c21')
def boards(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), 0); gp = {2: 56, 3: 44, 4: 34, 5: 28}[n]; W = (1712-gp*(n-1))/n; xs = 104; k = {2: 1.06, 3: 1., 4: .84, 5: .70}[n]; py = low+54+30*k; H = 1016-py; pad = {2: 60, 3: 48, 4: 38, 5: 30}[n]; w = W-2*pad; Z = {2: 104, 3: 96, 4: 80, 5: 66}[n]
    dt, s1 = c.group('items[{}].date', [q['date'] for q in it], w, Z, 32, 1, ls=-.01); zd = int(re.search(r'font-size:(\d+)', s1 or '')[1]) if 'font-size' in (s1 or '') else Z; top = 124*k+44; rest = H-top-zd*1.2-166
    zb = {2: 80, 3: 64, 4: 50, 5: 40}[n]; zs = next((z for z in range(zb, 28, -1) if all(width(q['name'], c.f(700), z, 0) <= (2.6 if n < 4 else 3.5)*w for q in it)), 28); L_ = [q['name'] for q in it]      # large type on two to four lines, rather than small type on one
    try: nm, s2 = c.group('items[{}].name', L_, w, zb, max(28, int(zs*.84)), 4 if n < 4 else 5, ls=c.z(0, -.01), lh=1.3, h=rest)
    except Stop: nm, s2 = c.group('items[{}].name', L_, w, zb, 26, 4, ls=c.z(0, -.01), lh=1.3, h=rest)
    wh, s3 = c.group('items[{}].who', [q['who'] for q in it], w, 42 if n < 4 else 36 if n < 5 else 32, 24, 1, 400)
    o = ''.join(f'<article class="{"rd" if i == pk else "st"} p{n}" style="--s:{H/720:.4f};left:{xs+(W+gp)*i:.1f}px;top:{py:.1f}px;width:{W:.1f}px;height:{H:.1f}px;--p:{pad}px;--t:{top:.1f}px;--n:{top+zd*1.2+26:.1f}px;--i:{i}"><i class="pp" aria-hidden="true"></i><i class="rl" aria-hidden="true"></i><strong data-edit style="{s1 or f"font-size:{zd}px"}">{dt[i]}</strong>{el("h3", "", nm[i], s2 or f"font-size:{zb}px")}{el("p", "", wh[i], s3 or f"font-size:{42 if n < 4 else 36 if n < 5 else 32}px")}<i class="cp" aria-hidden="true"></i></article>' for i in range(n))
    return head(c, d)+f'<div class="st-clips" style="--k:{k}">{o}</div>'

# ---- pages 93-95: a wall calendar, a bridge, a machine plate ----
@layout('calendar', '一个月里哪几天有事：左边一本钢台历，程序按年月自动排日子，有事的那几天压着红磁扣，右边一天一条说明，黑底', dict(title='text', month='text', items=('list', 1, 6, dict(day='number', to='number?', name='text', text='text?'))), tone='dark', film='c22')
def monthpage(c, d):
    import calendar as cal
    it = d['items']; n = len(it); low = title_box(c, d)[1]; m = re.fullmatch(r'\s*(\d{4})\D(\d{1,2})\s*', d['month'])
    if not m or not 1 <= int(m[2]) <= 12 or not 1 <= int(m[1]): c.stop('"month" is written like 2027-01; the program lays the days out itself')
    yy, mm = int(m[1]), int(m[2]); wk = cal.Calendar(0 if c.zh else 6).monthdayscalendar(yy, mm); last = max(max(w) for w in wk); mark = {}
    for i, q in enumerate(it):
        a, b = q['day'], q.get('to') or q['day']
        if a != int(a) or b != int(b) or not 1 <= a <= b <= last: c.stop(f'items[{i+1}]: "day" (and "to") must be days of this month, 1 to {last}, the earlier one first')
        for x in range(int(a), int(b)+1): mark.setdefault(x, i)
    k = min(.97, (1034-low-22)/846); cx, cy = 104+522*k, 1034-417*k; px, py = 142, 550/len(wk); D_ = c.z('一二三四五六日', ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']); g = ''
    off = lambda j: j >= 5 if c.zh else j in (0, 6)
    for j in range(7): g += f'<b class="{"off" if off(j) else ""}" style="left:{(j-3)*px:.1f}px;top:-222px">{D_[j]}</b>'
    for r, w in enumerate(wk):
        for j, x in enumerate(w):
            if x: g += f'<em class="{"off" if off(j) else ""}" style="left:{(j-3)*px:.1f}px;top:{-172+py*(r+.5):.1f}px">{x}</em>'
    mg = ''.join(f'<div class="mg" style="left:{(j-3)*px:.1f}px;top:{-172+py*(r+.5):.1f}px;--i:{mark[x]};--s:{1 if len(wk) < 6 else .88}"><i></i><em>{x}</em></div>' for r, w in enumerate(wk) for j, x in enumerate(w) if x in mark)
    hd = c.z(f'{yy} 年 {mm} 月', f'{cal.month_name[mm]} {yy}'); x0 = 104+1044*k+74; w = 1816-x0; y0 = low+24; G = min({1: 360, 2: 280}.get(n, 210), (1034-y0)/n); y0 += max(0, 1034-y0-G*n)*.42
    wd = [c.z('周'+'一二三四五六日'[cal.weekday(yy, mm, int(q['day']))], cal.day_abbr[cal.weekday(yy, mm, int(q['day']))]) for q in it]; dy = [f'{int(q["day"])}'+(f'–{int(q["to"])}' if q.get('to') and q['to'] != q['day'] else '') for q in it]; f = c.f(700); zd = min({1: 150, 2: 112}.get(n, 84), int(G*.54)); dw = max(max(width(t, f, zd, -.01) for t in dy), 74)+34
    nm, s1 = c.group('items[{}].name', [q['name'] for q in it], w-dw, min({1: 64, 2: 54}.get(n, 46), int(G*.34)), 28, 2 if n < 5 else 1, ls=c.z(0, -.01), lh=1.24); tx, s2 = c.group('items[{}].text', [q.get('text') for q in it], w-dw, {1: 40, 2: 34}.get(n, 30) if n < 6 else 26, 22, 2 if n < 4 else 1, 400, lh=1.4); zn = min({1: 64, 2: 54}.get(n, 46), int(G*.34)); zt = {1: 40, 2: 34}.get(n, 30) if n < 6 else 26
    rows = ''.join(f'<article style="left:{x0:.0f}px;width:{w:.0f}px;top:{y0+G*i:.1f}px;height:{G:.1f}px;--i:{i}"><i class="ln" aria-hidden="true"></i><div class="dt" style="width:{dw:.0f}px"><strong data-edit style="font-size:{zd}px">{dy[i]}</strong><small data-edit>{wd[i] if dy[i].isdigit() else c.z("号", "")}</small></div><div>{el("h3", "", nm[i], s1 or f"font-size:{zn}px")}{el("p", "", tx[i], s2 or f"font-size:{zt}px") if tx[i] else ""}</div></article>' for i in range(n))
    return head(c, d)+f'<div class="st-month" style="--k:{k:.4f};left:{cx:.1f}px;top:{cy:.1f}px" aria-hidden="true"><div class="pg"><i class="bd"></i><strong>{hd}</strong>{g}</div>{mg}</div><div class="st-dates">{rows}</div>'

@layout('gap-bridge', '从现在到目标还差哪几步：两座桥墩，左边写现在、右边写目标，中间二到五段钢桥，一段一步，还没补上的那段是红的、悬在上面，浅底', dict(title='text', start=('obj', dict(name='text', value='text')), goal=('obj', dict(name='text', value='text')), items=('list', 2, 5, dict(name='text', text='text?', pick='bool?'))), film='g22')
def bridge(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; dy = max(low+290, 580); P = 1232/n
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), n-1); e = [d['start'], d['goal']]; f = c.f(700)
    vl, s1 = c.group(['start.value', 'goal.value'], [q['value'] for q in e], 620, 148, 64, 1, ls=-.02); lb, s2 = c.group(['start.name', 'goal.name'], [q['name'] for q in e], 620, 40, 26, 1, 400)
    nm, s3 = c.group('items[{}].name', [q['name'] for q in it], P-44, {2: 60, 3: 54, 4: 46, 5: 38}[n], 26, 2, ls=c.z(0, -.01), lh=1.26); tx, s4 = c.group('items[{}].text', [q.get('text') for q in it], P-30, 36 if n < 4 else 32 if n < 5 else 28, 22, 3, 400, lh=1.42); zz = {2: 60, 3: 54, 4: 46, 5: 38}[n]
    o = ''.join(f'<i class="sp n{n} {"rd" if i == pk else "st"}" style="left:{344+P*(i+.5):.1f}px;top:{dy:.0f}px;--i:{i}" aria-hidden="true"></i><article class="{"rd" if i == pk else ""}" style="left:{344+P*i+13:.1f}px;width:{P-26:.1f}px;top:{dy+182:.0f}px;--i:{i}">{el("h3", "", nm[i], s3 or f"font-size:{zz}px")}{el("p", "", tx[i], s4 or f"font-size:{36 if n < 4 else 32 if n < 5 else 28}px") if tx[i] else ""}</article>' for i in range(n))
    ends = ''.join(f'<div class="ed {"go" if j else ""}" style="top:{dy-70:.0f}px;--j:{j}">{el("span", "", lb[j], s2)}{el("strong", "", vl[j], s1)}</div>' for j in (0, 1))
    return head(c, d)+f'<div class="st-truss" style="--d:{dy:.0f}px"><i class="pr" style="left:224px" aria-hidden="true"></i><i class="pr" style="left:1696px" aria-hidden="true"></i>{o}{ends}</div>'

@layout('fact-sheet', '一张基本情况表：一块机器铭牌，红牌头写公司或项目的名字，下面四到八项名称和内容，黑底', dict(title='text', name='text', note='text?', items=('list', 4, 8, dict(name='text', value='text'))), tone='dark', film='n22')
def spec(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]; H = min(740, 1034-low-26); y = 1034-H; k = H/740; r = (n+1)//2; f = c.f(700); hb = 132*k; top = (30+132+22)*k; G = (H-top-34*k)/r
    nt, s2 = c.one('note', d['note'], 560, 36, 24, 1, 400) if d.get('note') else ('', ''); na, s1 = c.one('name', d['name'], 1712-60-2*52-(600 if nt else 0), 72, 36, 1, ls=c.z(.02, -.01))
    lb, s3 = c.group('items[{}].name', [q['name'] for q in it], 300, 34, 24, 1, 400); zl = int(re.search(r'font-size:(\d+)', s3 or '')[1]) if 'font-size' in (s3 or '') else 34; lw = max(width(plain(t), c.f(400), zl, 0) for t in lb)+40; cw = 760; zv = min(56, int(G*.44)); vl, s4 = c.group('items[{}].value', [q['value'] for q in it], cw-lw-40, zv, 28, 1, ls=c.z(0, -.01)); o = ''
    for i in range(n):
        a, b = divmod(i, r); x = 82+a*(cw+28); o += f'<article style="left:{x}px;top:{top+G*b:.1f}px;width:{cw}px;height:{G:.1f}px;--i:{i};--r:{b}">{"" if b == 0 else chr(60)+"i class=ln aria-hidden=true></i>"}<span data-edit style="width:{lw:.0f}px;{s3}">{lb[i]}</span>{el("strong", "", vl[i], s4 or f"font-size:{zv}px")}</article>'
    return head(c, d)+f'<div class="st-spec" style="top:{y:.0f}px;height:{H:.0f}px"><i class="bd" aria-hidden="true"></i><header style="top:{30*k:.1f}px;height:{hb:.1f}px">{el("b", "", na, s1)}{el("em", "", nt, s2) if nt else ""}</header>{o}</div>'

# ---- pages 96-99: steel speech bubbles, two pots, steel digits, a rose ----
def roomy(c, T, w, big, small, lines, h):
    """The largest type that fills the plate on several lines, rather than one small line."""
    f = c.f(700); k = dict(ls=c.z(.01, -.01), lh=1.36, h=h); q = [t for t in T if t]; z = next((z for z in range(big, small, -1) if all(width(t, f, z, 0) <= w*(int(h/z/1.36)-.45) for t in q)), small)
    try: return c.group('items[{}].text', T, w, big, max(small, int(z*.86)), lines, **k)
    except Stop: return c.group('items[{}].text', T, w, big, small, lines, **k)

@layout('testimonials', '几位客人各一句话：二到四块剪成对话气泡的钢板，一块一句，最想让人看的那句是红的，浅底', dict(title='text', items=('list', 2, 4, dict(text='text', name='text', role='text?', pick='bool?'))), film='s23')
def bubbles(c, d):
    it = d['items']; n = len(it); low = title_box(c, d)[1]
    if sum(bool(q.get('pick')) for q in it) > 1: c.stop('only one of "items" can have "pick": true')
    pk = next((i for i, q in enumerate(it) if q.get('pick')), 0); y0 = low+36; H = 1026-y0; big = H-112; half = (H-26)/2; sm = half-104; X = (104, 986); pos = {2: [(0, y0, big), (1, y0, big)], 3: [(0, y0, big), (1, y0, sm), (1, y0+half+26, sm)], 4: [(0, y0, sm), (1, y0, sm), (0, y0+half+26, sm), (1, y0+half+26, sm)]}[n]
    if n == 3: order = [pk]+[i for i in range(3) if i != pk]      # the red one always takes the large bubble
    else: order = list(range(n))
    tall_ = [i for i, p in zip(order, pos) if p[2] == big]; t1, s1 = roomy(c, [q['text'] if i in tall_ else None for i, q in enumerate(it)], 700, 92, 34, 6, big-90); t2, s2 = roomy(c, [None if i in tall_ else q['text'] for i, q in enumerate(it)], 722, 52, 28, 3, sm-44)
    nm, s3 = c.group('items[{}].name', [q['name'] for q in it], 330, 36, 26, 1); rl, s4 = c.group('items[{}].role', [q.get('role') for q in it], 330, 32, 24, 1, 400); o = ''
    for a, (i, (cx, y, h)) in enumerate(zip(order, pos)):
        b = h == big; o += f'<article class="{"rd" if i == pk else "st"} {"tl" if b else "sm"}" style="left:{X[cx]}px;top:{y:.1f}px;height:{h:.1f}px;--h:{h/(600 if b else 230):.4f};--i:{a}"><i aria-hidden="true"></i><div class="q">{el("h3", "", (t1 if b else t2)[i], (s1 if b else s2) or f"font-size:{92 if b else 52}px")}</div><p>{el("b", "", nm[i], s3)}{el("span", "", rl[i], s4) if rl[i] else ""}</p></article>'
    return head(c, d)+f'<div class="st-says">{o}</div>'

@layout('scale-up', '一个数翻了几倍：左边小钢锅是以前，右边大红锅是现在，两口锅的容积按真实倍数算，锅上写“20 倍”，浅底', dict(title='text', unit='text?', before=('obj', dict(name='text', value='number')), after=('obj', dict(name='text', value='number'))), film='p23')
def pots(c, d):
    a, b = d['before'], d['after']; low = title_box(c, d)[1]; f = c.f(700)
    if a['value'] <= 0 or b['value'] <= a['value']: c.stop('"before" must be above 0 and "after" must be larger; for a drop use another layout')
    r = b['value']/a['value']
    if r < 1.2: c.stop('less than 1.2 times: the two pots would look the same; use "dumbbell-chart" instead')
    if r > 200: c.stop('more than 200 times: the small pot would be too small to see; use "one-number" instead')
    dec = decimals([a['value'], b['value']]); t = fmt(round(r, 1) if r < 9.95 and abs(r-round(r)) > .049 else round(r), 1 if r < 9.95 and abs(r-round(r)) > .049 else 0); kb = min(2.12, (1010-low-16)/352, 1690/456/(1+r**(-1/3))); ks = kb/r**(1/3); gb, gs = 1010-39*kb, 1010-39*ks; bx = 1816-228*kb; sx = max(104+228*ks, 330); u = d.get('unit') or ''
    if c.zh and u and not re.match(r'[%‰°]', u): u_ = ' '+u
    else: u_ = u if u[:1] in ('%', '‰', '°') else (' '+u if u else '')
    big, s1 = c.one('times', t+c.z(' 倍', 'x'), 300*kb, 196*kb/2.12, 80, 1, ls=-.02); va, s2 = c.one('before.value', fmt(a['value'], dec)+u_, 460, 92, 44, 1, ls=-.01); na, s3 = c.one('before.name', a['name'], 460, 40, 26, 1, 400); vb, s4 = c.one('after.value', fmt(b['value'], dec)+u_, 244*kb, 60, 28, 1); nb, s5 = c.one('after.name', b['name'], 280*kb, 38, 26, 1, 400); top = gs-318*ks
    return head(c, d)+f'<div class="st-pots" data-r="{r:.6f}" data-dec="{dec}"><i class="pt st" style="left:{sx:.1f}px;top:{gs:.1f}px;--k:{ks:.4f}" aria-hidden="true"></i><i class="pt rd" style="left:{bx:.1f}px;top:{gb:.1f}px;--k:{kb:.4f}" aria-hidden="true"></i><div class="a" style="left:{sx:.1f}px;top:{top-22:.1f}px">{el("span", "", na, s3)}{el("strong", "", va, s2)}</div><div class="b" style="left:{bx:.1f}px;top:{gb-70*kb:.1f}px"><span data-edit style="{s5}">{nb}</span><b data-edit style="{s1 or f"font-size:{196*kb/2.12:.0f}px"}">{big}</b>{el("strong", "", vb, s4)}</div></div>'

LEFT, RIGHT = (192, 125, 188, 190, 207, 185, 197, 185, 196, 197), (192, 125, 188, 190, 206, 185, 197, 185, 196, 197)      # how far each steel digit reaches from its middle
@layout('chapter', '章节页：很大的镜面钢数字立在黑亮的地面上，侧边是红漆；写上全部章名，别的章就是后面一排暗钢小数字，看得出讲到哪了，黑底', dict(title='text', number='number', note='text?', chapters=('texts?', 2, 6)), tone='dark', film='d23')
def chapter(c, d):
    v = d['number']; L_ = d.get('chapters') or []
    if v != int(v) or not 1 <= v <= 99: c.stop('"number" is the number of the chapter, 1 to 99')
    if L_ and v > len(L_): c.stop('"chapters" lists every chapter of the talk in order, so "number" must be one of them')
    pair = lambda v, k: (lambda a, b: (a, b, LEFT[a]*k, (RIGHT[a]+LEFT[b]+14)*k, (LEFT[a]+RIGHT[a]+LEFT[b]+RIGHT[b]+14)*k))(*[int(x) for x in f'{int(v):02d}'])
    def put(v, k, x, yb, cl, i, more=''):      # two digits standing on the line yb, and the same two upside down in the floor
        a, b, l, dx, w = pair(v, k); y = yb-272*k; return f'<div class="st-chap {cl}" style="--k:{k:.4f};--i:{i};left:{x+l:.1f}px;top:{y:.1f}px" aria-hidden="true">'+''.join(f'<i class="d{q} {r}" style="left:{u:.1f}px;top:{-u*.0295:.1f}px;--j:{j}"></i>' for r in ('rf', 'up') for j, (q, u) in enumerate(((a, 0), (b, dx))))+f'</div>{more}'
    if not L_:
        k = 1.17; w0 = pair(v, k)[4]; x0 = round(104+w0+84); w = 1816-x0; z, ln = c.fit('title', d['title'], w, c.z(132, 112), c.z(68, 58), 3, lh=1.18, ls=c.z(0, -.015), title=True); nt, s1 = c.one('note', d['note'], w, 40, 28, 3, 400, lh=1.5) if d.get('note') else ('', '')
        return f'<i class="st-floor" style="--x:{104+w0/2:.0f}px;--y:846px;--w:{w0:.0f}px" aria-hidden="true"></i>'+put(v, k, 104, 846, 'on', 0)+f'<div class="st-sect" style="left:{x0}px;width:{w}px;top:530px"><h1 data-edit style="font-size:{z}px">{J(ln)}</h1>{el("p", "", nt, s1) if nt else ""}</div>'
    n = len(L_); z, ln = c.fit('title', d['title'], 1712, c.z(148, 128), c.z(76, 64), 2, lh=1.16, ls=c.z(0, -.015), title=True); nt, s1 = c.one('note', d['note'], 1712, 42, 28, 1, 400) if d.get('note') else ('', ''); low = 84+len(ln)*z*1.16+(80 if nt else 0); yb = 896; kc = min(1.0, (yb-low-76)/552); gap = 104; W0 = pair(v, kc)[4]; rest = [i+1 for i in range(n) if i+1 != v]; ko = (1712-W0-gap*(n-1))/sum(pair(i, 1)[4] for i in rest)
    if ko > .44: ko = .44 if n > 2 else .6; gap = (1712-W0-sum(pair(i, ko)[4] for i in rest))/(n-1)
    sm, s2 = c.group('chapters[{}]', [None if i+1 == v else t for i, t in enumerate(L_)], min(pair(i, ko)[4] for i in rest)+gap-44, 34, 22, 2, 400, lh=1.35); x = 104; o = ''; fl = ''
    for i in range(1, n+1):
        k = kc if i == v else ko; W = pair(i, k)[4]
        if i == v: fl = f'<i class="st-floor" style="--x:{x+W/2:.0f}px;--y:{yb}px;--w:{W:.0f}px" aria-hidden="true"></i>'
        o += put(i, k, x, yb if i == v else yb-26, 'on' if i == v else 'off', i-1, '' if i == v else f'<span class="st-chn" data-edit style="--i:{i-1};left:{x:.1f}px;top:{yb+34}px;{s2 or "font-size:34px"}">{sm[i-1]}</span>'); x += W+gap
    return fl+o+f'<div class="st-sect up"><h1 data-edit style="font-size:{z}px">{J(ln)}</h1>{el("p", "", nt, s1) if nt else ""}</div>'

@layout('thanks', '道谢：右边一枝钢片剪成、镶着亮边的红玫瑰，左边很大的字，下面一两行话，浅底', dict(title='text', note='text?'), film='r23')
def rose(c, d):
    z, ln = c.fit('title', d['title'], 900, c.z(300, 220), c.z(110, 96), 3, lh=1.12, ls=c.z(.02, -.02), title=True, h=640); nt, s1 = c.one('note', d['note'], 860, 46, 30, 3, 400, lh=1.5) if d.get('note') else ('', '')
    return f'<div class="st-rose" style="--k:.90;left:1446px;top:544px" aria-hidden="true"><i></i></div><div class="st-bow"><h1 data-edit style="font-size:{z}px">{J(ln)}</h1>{el("p", "", nt, s1) if nt else ""}</div>'
