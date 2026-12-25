"""第四批“结构图”3 页（12-17 加）：层级金字塔（织带摞起来）、循环（布贴弯箭头围一圈）、项目进度表（原生表格 + 原生进度条）。
文案在 indigo_text（键名见 pages()）。背景图是渲染好的图片，已经合成在页面底色上。"""
import math
from indigo_base import P
from indigo_text import T
import indigo_chart as C
from indigo_a import INK, MUT, RED, big, BGI, H, TR
from indigo_b import fig, bars, deco, tw, txt
from indigo_c import nlines
LINE = '#B8C8DC'

def pyramid(items, xl=120, xr=1020, yt=262, yb=1000, gp=28, wt=.34, tx=1110):
    """层级：几条织带摞成金字塔（3–5 层，各有一张图），顶上一层红。每层右边一根细引线连到说明。第一层的标题用大号数字字体。"""
    n = len(items); hb = (yb - yt - gp * (n - 1)) / n; cx = (xl + xr) / 2; W0 = xr - xl
    s = BGI(f'pyr{n}', f'{n} 条织带一层层摞成金字塔，下宽上窄，顶上一条是红的'); d = ''
    F = 52 if n < 5 else 46; G = 30 if n < 5 else 28
    for i, (a, b) in enumerate(items):
        wf = W0 * (wt + (1 - wt) * i / max(1, n - 1)); ym = yt + i * (hb + gp) + hb / 2; x0 = cx + wf / 2 + 26
        d += f'<line x1="{x0:.0f}" x2="{tx - 30}" y1="{ym:.0f}" y2="{ym:.0f}" stroke="{RED if i == 0 else LINE}" stroke-width="2"/>'
        h1 = F * 1.25; tot = h1 + 8 + G * 1.5
        s += P(tx, round(ym - tot / 2), 'reveal', a, 690, 'p', f'font-size:{F}px;line-height:{round(h1)}px;color:{RED if i == 0 else INK}')
        s += P(tx + 2, round(ym - tot / 2 + h1 + 8), 'sub reveal', b, 690, 'p', f'font-size:{G}px;line-height:1.5')
    return s + deco(0, 0, 1920, 1080, d)

def cycle(items, center, cx=960, cy=640, Ro=316, Ri=208, colw=464):
    """循环：3–5 块剪成弯箭头的布贴围一圈（各有一张图），顺时针，最后一块红。说明分左右两栏，各用一根细引线连到对应那块布；圈中间写一句。"""
    n = len(items); ph0 = {3: 0, 4: 45, 5: 0}.get(n, 45); s = BGI(f'cyc{n}', f'{n} 块剪成弯箭头的靛蓝斜纹布围成一圈，边上缝着白色小针脚，最后一块是红的'); d = ''
    right = cx + Ro + 60; left = cx - Ro - 60
    for k, (a, b) in enumerate(items):
        ph = math.radians(ph0 + 360 * k / n); sx, cy_ = math.sin(ph), math.cos(ph); red = k == n - 1
        ax, ay = cx + (Ro + 14) * sx, cy - (Ro + 14) * cy_; yl = min(950, max(300, cy - (Ro + 40) * cy_))
        R_ = sx >= -1e-6 if abs(sx) > .2 else True
        x_end = right - 18 if R_ else left + 18
        d += f'<polyline points="{ax:.0f},{ay:.0f} {x_end:.0f},{yl:.0f}" fill="none" stroke="{RED if red else LINE}" stroke-width="2"/>'
        F = 46; G = 28; h1 = F * 1.25; tot = h1 + 6 + G * 1.5 * 2
        al = 'left' if R_ else 'right'; x = right if R_ else left - colw
        s += P(round(x), round(yl - h1 / 2), 'reveal', a, colw, 'p', f'font-size:{F}px;line-height:{round(h1)}px;text-align:{al};color:{RED if red else INK}')
        s += P(round(x), round(yl + h1 / 2 + 6), 'sub reveal', b, colw, 'p', f'font-size:{G}px;line-height:1.5;text-align:{al}')
    s += P(cx - Ri + 30, cy - 66, 'reveal', center, 2 * (Ri - 30), 'p', 'font-size:48px;line-height:66px;text-align:center;color:#33496A')
    return s + deco(0, 0, 1920, 1080, d)

ST = dict(done=('a', 'hs1', INK), on=('b', 'hs2', '#4A75B0'), late=('r', 'hsr', RED))
def status(heads, rows, names, top=250, bottom=1010, BT=46, LS=30):      # 12-24：进度条从 30 加粗到 BT=46，条尾的数从 26 放大到 LS=30
    """项目进度表：原生表格（项目、负责人、计划完成、进度、状态），进度那一栏是叠在表格上的原生条形图——
    深色一段是完成了多少（按状态：完成深靛蓝、进行中中蓝、延期红），浅色一段是剩下的（表格里公式 = 100 − 完成），条尾写数（百分号写在表头：WPS 里“100%”会被挤成两行）。改进度，条就跟着变。行数 3–8。"""
    n = len(rows); hh = 76; rh = min(128, (bottom - top - hh) / n); F = round(min(36, rh * .34))
    while 1:
        wo = max(220, round(max(tw(r[1], F - 4) for r in rows) * 1.15 + 36)); W = [560 - (wo - 220), wo, 240, 440, 220]      # 负责人一栏按最长的名字放宽，从项目名那栏让出来
        PR = 28 if max(tw(r[0], F) for r in rows) > W[0] - 28 else 0
        if not PR or max(nlines(r[0], F, W[0] - PR) for r in rows) * F * 1.2 <= rh - 8: break
        if F <= 26: import indigo_fit as FT; raise FT.too_long('a project name', W[0] - PR, F, max(1, int((rh - 8) / (F * 1.2))))
        F -= 2
    def td(c, t, st, r):
        bd = 'border-top:1.5px solid #D5DFEC' if r else 'border-top:0 none transparent'
        return f'<td style="width:{W[c]}px;{bd};text-align:left;padding:{f"0 {PR}px 0 0" if PR and not c else 0};{st}">{t}</td>'
    b = ''
    for r, (nm, ow, due, pc, sk) in enumerate(rows):
        col = ST[sk][2]
        b += (f'<tr style="height:{rh:.1f}px">' + td(0, nm, f'font-size:{F}px;color:{INK}', r) + td(1, ow, f'font-size:{F - 4}px;color:#33496A', r) + td(2, f'<span class="nu">{due}</span>', f'font-size:{F - 4}px;color:#33496A', r)
              + td(3, '', '', r) + td(4, f'<span style="color:{col}">●</span>　{names[sk]}', f'font-size:{F - 4}px;color:{col}', r) + '</tr>')
    th = lambda c, t: f'<th style="width:{W[c]}px;text-align:left;padding:0;color:{MUT};font-size:28px;border-bottom:2px solid {INK}">{t}</th>'
    o = f'<table class="abs tb reveal" style="left:120px;top:{top}px;width:1680px"><tr style="height:{hh}px">' + ''.join(th(c, t) for c, t in enumerate(heads)) + f'</tr>{b}</table>'
    # 进度条：原生堆积条形图，盖在“进度”那一栏上
    x = 120 + sum(W[:3]); w = W[3] - 40; y = top + hh; h = round(rh * n); gap = max(60, round((rh / BT - 1) * 100)); keys = sorted({ST[sk][0] for *_, sk in rows})
    done = [pc for *_, pc, _ in rows]; nm_ = [a for a, *_ in rows]
    zh = T['lang'] != 'en'
    xr = C.bar(nm_, [dict(name='完成' if zh else 'Done', vals=done, fill=dict(pic=ST[rows[0][4]][0]), pts={i: dict(pic=ST[sk][0]) for i, (*_, sk) in enumerate(rows)},
                          labels=dict(size=LS, pos='inEnd', color='#FFFFFF', fmt=C.code('0', C.places(done)))),
                     dict(name='剩下（自动算）' if zh else 'Remaining', vals=[100 - v for v in done], fill=dict(pic='t'))],
               (0, 0, 1, 1), dict(hideCats=1, rev=1, max=100, min=0), dir='bar', grouping='stacked', gap=gap,
               f={(i + 1, 2): f'100-B{i + 2}' for i in range(n)})
    bt = rh / (1 + gap / 100); sv = ''
    for k in keys:
        R_ = [(0, rh * i + (rh - bt) / 2, w * pc / 100, bt) for i, (*_, pc, sk) in enumerate(rows) if ST[sk][0] == k]; sv += bars(k, {v[0]: v[1] for v in ST.values()}[k], R_)
    sv += bars('t', 'hs4', [(w * pc / 100, rh * i + (rh - bt) / 2, w * (100 - pc) / 100, bt) for i, (*_, pc, sk) in enumerate(rows) if pc < 100])
    sv += ''.join(txt(w * pc / 100 - 14, rh * i + rh / 2 + LS * .35, C.num(pc, C.places(done)), LS, '#FFFFFF', 'end') for i, (*_, pc, sk) in enumerate(rows))
    return o + fig(x, y, w, h, xr, sv, keys + ['t'], '各项目进度' if zh else 'Project progress')

def story(title, paras, facts, x=1010, top=300, w=790):
    """左图右文：左半页一只白搪瓷染缸，一幅布正从染液里提起来（从本白往下一层比一层深），右半页标题、两段话、底下三个数。"""
    s = BGI('vat', '一只白搪瓷染缸，一幅布正从靛蓝染液里提起来，从本白往下一层比一层深，布边一根红线')
    s += P(x, 84, 'reveal', title, w, 'h2'); y = top
    for F0, F1 in ((36, 32), (34, 30), (32, 28), (30, 26)):      # 段落太长：一起缩，直到底下三个数上面放得下
        if top + sum(nlines(p, F0 if i == 0 else F1, w) * (F0 if i == 0 else F1) * 1.75 + 30 for i, p in enumerate(paras)) - 30 <= 750: break
    else:
        from indigo_schema import PageError
        raise PageError('the paragraphs are too long to fit above the numbers, even at the smallest size; shorten them or use fewer paragraphs')
    for i, p in enumerate(paras):
        F = F0 if i == 0 else F1; s += P(x, y, 'reveal', p, w, 'p', f'font-size:{F}px;line-height:1.75;color:{INK if i == 0 else "#33496A"}'); y += nlines(p, F, w) * F * 1.75 + 30
    k = len(facts); q = 88
    for i, (a, b) in enumerate(facts):
        xx = x + i * w // k; s += P(xx, 780, 'wn reveal', big(a, q), None, 'p', f'font-size:{q}px;line-height:{round(q * 1.08)}px;color:{RED if i == k - 1 else INK}') + P(xx + 2, 780 + round(q * 1.08) + 12, 'sub reveal', b, w // k - 20, 'p', 'font-size:30px')
    return s

def ribbon(text):
    """整页大图 + 一句话：一整幅长丝布在风里扭成一道大弧（左边本白、右边深靛蓝，布边一根红线），一句话放在左上，和别页标题对齐。"""
    return BGI('silkwave', '一整幅长丝布在风里扭成一道大弧，从左边本白一路染到右边深靛蓝，布边一根红线') + P(120, 190, 'reveal', text, 1500, 'p', 'font-size:64px;line-height:1.55;color:' + INK)

def _page_金字塔(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, L = t['pyr']
    d['金字塔'] = sec('目标层级', pyramid(L) + H(a, 1500))
    return d['金字塔']

def _page_循环(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, L, c = t['cyc']
    d['循环'] = sec('工作循环', cycle(L, c) + H(a, 1000) + TR(b, 1150))
    return d['循环']

def _page_进度表(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, hs, L, nm = t['status']
    d['进度表'] = sec('项目进度', V + status(hs, L, nm) + H(a, 1000) + TR(b, 1150))
    return d['进度表']

def _page_染缸(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, ps, fs = t['story']
    d['染缸'] = sec('左图右文', story(a, ps, fs))
    return d['染缸']

def _page_长布(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    d['长布'] = sec('整页大图', ribbon(t['ribbon']))
    return d['长布']
PAGES = {'金字塔': _page_金字塔, '循环': _page_循环, '进度表': _page_进度表, '染缸': _page_染缸, '长布': _page_长布}

MEDIA = dict(hs4='hs4.jpg', vat='vat.jpg', silkwave='silkwave.jpg', **{f'pyr{n}': f'pyr{n}.jpg' for n in (3, 4, 5)}, **{f'cyc{n}': f'cyc{n}.jpg' for n in (3, 4, 5)})
