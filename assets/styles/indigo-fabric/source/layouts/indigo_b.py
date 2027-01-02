"""第 31 页起新加的 20 页。图表都是原生的（indigo_chart 写 XML），网页上的 SVG 按 WPS 的画法算位置。文案在 indigo_text 里（键名见 pages()）。"""
import json, math
import indigo_art
import indigo_art
from indigo_base import P
from indigo_text import T
import indigo_chart as C
from indigo_a import INK, MUT, RED, BG, em, fit, big, BGI, IMG, H, HB, TR, automax
LINE = '#9DB0C8'
_TW = {}
def tw(t, size):
    """真实字宽（像素）：中文按 SongText、其他按 BodoniText 量（图表里的字就是这两种）。对齐版心用这个，比 em() 估得准。"""
    from indigo_metrics import width
    return sum(width('SongText' if ord(c) > 0x2E80 else 'BodoniText', c) for c in str(t)) * size / 100
def money(v): return v / T['div'] if T['div'] != 1 else v
def show(v): return T['show'](v)
def fig(x, y, w, h, xr, svg, pics, lab, cls='abs reveal', up=0):
    """原生图表 + 网页上看的 SVG。pics：图表里用到的贴图键，SVG 里对应的 <image data-pic="键">。up：PPTX 里的图框比网页上往上多出几像素（刻度顶要留一点余量时用）"""
    xml, rows = xr
    spec = json.dumps(dict(xml=xml, sheet=rows, pics=pics, **({'up': up} if up else {})), ensure_ascii=False).replace('&', '&amp;').replace("'", '&#39;')
    return (f"<figure class='{cls}' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px' role='img' aria-label='{lab}' data-chart2='{spec}'>"
            f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' style='overflow:visible'>{svg}</svg></figure>")
def cols(n, W, gap, ns=1, ov=0):
    """簇状柱：类别宽、柱宽、第 i 类第 j 组柱子左边 x（和 WPS 一样：间隙按柱宽的百分比算）"""
    cw = W / n; k = ns - (ns - 1) * ov / 100; bw = cw / (k + gap / 100); gw = bw * k
    return cw, bw, (lambda i, j=0: cw * i + (cw - gw) / 2 + j * bw * (1 - ov / 100))
def pat(id_, key, href, x, y, w, h):
    """平铺贴图：从 (x, y) 起一块 w×h 往外铺（WPS 的“层叠”是从柱子根部往上铺）"""
    return (f'<pattern id="{id_}" patternUnits="userSpaceOnUse" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}">'
            f'<image data-pic="{key}" href="{{{{{href}}}}}" width="{w:.2f}" height="{h:.2f}" preserveAspectRatio="none"/></pattern>')
def txt(x, y, t, size, color=INK, anchor='middle', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" style="font-size:{size}px{extra}">{t}</text>'
def legend(items, y=98, right=1800, size=32, real=False):
    """右上角图例：[(贴图键, 字)]，从右往左排。real=True 时字宽用真实字体量（英文长词按估的会伸出版心几个像素；12-24 只有第 16 页用上，别的页没动）"""
    s = ''; x = right
    for k, t in reversed(items):
        w = math.ceil(tw(t, size) * 1.01) if real else em(t) * size; x -= w; s += P(round(x), y, 'sub reveal', t, None, 'p', f'font-size:{size}px'); x -= 44
        if not k: continue
        s += f'<img class="abs reveal" style="left:{x:.0f}px;top:{y + 8}px;width:32px;height:32px;object-fit:cover;border-radius:3px" src="{{{{{k}}}}}" alt="">'; x -= 40
    return s

UID = [0]
def bars(key, href, rects):
    """网页上的柱子：丝线贴图按柱子大小拉伸（和 PPTX 里“拉伸”填充一样，竖丝拉长看不出变形）。
    同一张图只嵌一次（symbol + use），不然每根柱子都带一份图，文件会大好几 MB。"""
    UID[0] += 1; i = f'sy{UID[0]}'
    return (f'<defs><symbol id="{i}" viewBox="0 0 100 100" preserveAspectRatio="none"><image data-pic="{key}" href="{{{{{href}}}}}" width="100" height="100" preserveAspectRatio="none"/></symbol></defs>'
            + ''.join(f'<use class="cbar" href="#{i}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"/>' for x, y, w, h in rects))
def deco(x, y, w, h, svg, cls='abs reveal'):
    """图表外面的装饰（目标线之类）：单独一张 SVG，导出时变成 PPTX 里的线和字"""
    return f"<svg class='{cls}' style='left:{x}px;top:{y}px;overflow:visible' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{svg}</svg>"

def qtr(cats, a, b, names, lab, x=120, y=236, w=1680, h=790, top=72, gap=70, ov=-6):
    """季度对比：去年浅色丝、今年深靛蓝丝，两组并排，底下一根红线。原生簇状柱，丝线贴图拉伸填充，改数字柱子跟着变；纵轴顶自动。"""
    A, B = [money(v) for v in a], [money(v) for v in b]; n = len(cats); ph = h - 76; P_ = ph - top; mx = automax(max(A + B)); cw, bw, X = cols(n, w, gap, 2, ov)
    xr = C.bar(cats, [dict(name=names[0], vals=A, fill=dict(pic='a'), labels=dict(size=34, pos='outEnd', color=MUT, fmt=T['fmt'])),
                      dict(name=names[1], vals=B, fill=dict(pic='b'), labels=dict(size=40, pos='outEnd', color=INK, fmt=T['fmt'], each=[dict(i=n - 1, color=RED)]))],
               (0, top / h, 1, P_ / h), dict(line=RED, lineW=5, size=36, color=MUT), gap=gap, overlap=ov)
    s = ''
    for j, (V, k, src) in enumerate(((A, 'a', 'stripa'), (B, 'b', 'stripb'))):
        s += bars(k, src, [(X(i, j), ph - P_ * v / mx, bw, P_ * v / mx) for i, v in enumerate(V)])
        s += ''.join(txt(X(i, j) + bw / 2, ph - P_ * v / mx - 18, show(v), 40 if j else 34, (RED if i == n - 1 else INK) if j else MUT) for i, v in enumerate(V))
    s += f'<line x1="0" x2="{w}" y1="{ph}" y2="{ph}" stroke="{RED}" stroke-width="5"/>' + ''.join(txt(cw * (i + .5), ph + 54, c, 36, MUT) for i, c in enumerate(cats))
    return fig(x, y, w, h, xr, s, ['a', 'b'], lab)

def cum(cats, vals, prev, lab, fmts, x=60, y=236, w=1800, h=780, top=170, m=60, mr=60):
    """累计增长：一幅斜纹布从 1 月往 12 月越染越深（原生面积图，贴图拉伸），顶边一根红线，每个月一针（白点红圈，上面写到这个月攒了几家），
    12 月那针是红的、字最大；去年的累计是一道白色疏缝（虚线）。不画红底线——红线只有顶上这一根。
    布左右对齐版心（120–1800，和标题、右上角小字一样）；末尾两个标签往左收进版心：大字右边对齐红点，去年的字放在虚线末端左上方、白字。"""
    n = len(cats); ph = h - 70; P_ = ph - top; pw = w - m - mr; mx = automax(max(vals + prev)); Y = lambda v: ph - P_ * v / mx; Xc = lambda i: m + pw * i / (n - 1)
    o1 = 14 - tw(fmts[3](vals[-1]), 64) / 2; o2 = -24 - tw(fmts[4](prev[-1]), 30) / 2   # 两个末尾标签中心相对点的横向偏移（像素）
    # 去年的字：两根线末端离得够远就放虚线上方（贴着虚线），太近就放虚线下方；去年比今年高（虚线跑到布外面）就换成深色
    gap = Y(prev[-1]) - Y(vals[-1]); out = any(p_ > v for p_, v in zip(prev, vals)); dc = '#7F97B5' if out else '#FFFFFF'
    # 12-24：字放哪只看末尾。原来只要有一个月去年比今年高，两个字就都按“虚线在布外面”摆：中间某个月掉下去时大字被挪进布里、压着别的字；末尾很低时大字掉到布外面看不见
    hi = prev[-1] > vals[-1]; up = gap >= 80 or hi; pc = MUT if hi else '#FFFFFF'; inside = hi and ph - Y(vals[-1]) >= 130; big = max(vals + prev) >= 1000
    ly = (16 if up else 12) / h; by = Y(prev[-1]) + (-11 if up else 50)   # by：网页上这行字的基线（按 WPS 实测）
    # 去年比今年高时，去年的字在虚线上方，今年的大字就挪到红点下方、布里面，白字
    dp = C.places(vals, prev)      # 带小数时每个月的数统一写这么多位（网页和图表一样）
    lab_c = dict(size=28, pos='t', color=MUT, fmt=C.code('#,##0' if big else '0', dp), each=[dict(i=n - 1, size=64, color='#FFFFFF' if inside else RED, fmt=fmts[0], **(dict(pos='b', ly=28 / h, lx=(o1 - 26) / w) if inside else dict(lx=o1 / w)))])
    lab_p = dict(size=30, pos='t' if up else 'b', color=pc, fmt=fmts[1], each=[dict(i=i, delete=1) for i in range(n - 1)] + [dict(i=n - 1, lx=o2 / w, ly=ly)])
    xr = C.area(cats, dict(name=lab, vals=vals, fill=dict(pic='a')), (m / w, top / h, pw / w, P_ / h), dict(size=28, color=MUT, min=0),
                top=dict(color=RED, w=5, shadow=True, labels=lab_c, marker=dict(size=7, fill='#FFFFFF', line=(RED, 3)), dpts=[dict(i=n - 1, size=14, fill=RED, line=('#FFFFFF', 4))]),
                more=[dict(name=fmts[2], vals=prev, color=dc, w=3, dash='dash', labels=lab_p)])
    pts = ' '.join(f'{Xc(i):.1f},{Y(v):.1f}' for i, v in enumerate(vals))
    s = (f'<defs><clipPath id="cuma"><polygon points="{Xc(0):.1f},{ph} {pts} {Xc(n - 1):.1f},{ph}"/></clipPath></defs>'
         f'<g class="cbar"><g clip-path="url(#cuma)"><image data-pic="a" href="{{{{cumdenim}}}}" x="{m}" y="{Y(max(vals)):.1f}" width="{pw}" height="{ph - Y(max(vals)):.1f}" preserveAspectRatio="none"/></g></g>'
         f'<polyline points="{" ".join(f"{Xc(i):.1f},{Y(v):.1f}" for i, v in enumerate(prev))}" fill="none" stroke="{dc}" stroke-width="3" stroke-dasharray="12 9" stroke-linecap="round"/>'
         f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round" style="filter:drop-shadow(0 4px 4px #0A2D6445)"/>'
         + ''.join(f'<circle cx="{Xc(i):.1f}" cy="{Y(v):.1f}" r="{5.8 if i < n - 1 else 12}" fill="{"#FFFFFF" if i < n - 1 else RED}" stroke="{RED if i < n - 1 else "#FFFFFF"}" stroke-width="{2.5 if i < n - 1 else 4}"/>' for i, v in enumerate(vals))
         + ''.join(txt(Xc(i), Y(v) - 26, C.num(v, dp, big) if dp or big else f'{v:g}', 28, MUT) for i, v in enumerate(vals[:-1]))
         + txt(Xc(n - 1) + o1 - (26 if inside else 0), Y(vals[-1]) + (113 if inside else -44), fmts[3](vals[-1]), 64, '#FFFFFF' if inside else RED) + txt(Xc(n - 1) + o2, by, fmts[4](prev[-1]), 30, pc)
         + ''.join(txt(Xc(i), ph + 50, c, 28, MUT) for i, c in enumerate(cats)))
    return fig(x, y, w, h, xr, s, ['a'], lab)

def bridge(cats, vals, lab, fmts, x=120, y=236, w=1680, h=790, top=40, gap=30):      # 12-24：柱子加宽（gap 46 → 30）
    """从营收到利润（瀑布）：第一根是营收（深丝），中间每项成本从上面“剪”下来（浅丝），最后剩下的是利润（深丝）。
    原生堆积柱：下面一组透明垫底，垫底和利润都是表格公式，改任何一项都会重算。"""
    V = [money(v) for v in vals]; n = len(cats); base = [0]; top_ = V[0]
    for v in V[1:-1]: top_ -= v; base.append(round(top_, 4))
    base.append(0); V[-1] = round(top_, 4); ph = h - 76; P_ = ph - top; mx = automax(V[0]); cw, bw, X = cols(n, w, gap)
    f = {(1, 1): '0'}
    for r in range(2, n): f[(r, 1)] = f'C{r}-C{r + 1}' if r == 2 else f'B{r}-C{r + 1}'
    f[(n, 1)] = '0'; f[(n, 2)] = f'B{n}'
    pts = {0: dict(pic='a'), n - 1: dict(pic='a'), **{i: dict(pic='b') for i in range(1, n - 1)}}
    thin = {i: P_ * V[i] / mx for i in range(1, n - 1) if P_ * V[i] / mx < 54}      # 12-24：格子比字还矮的（原来数字压着格子上下都露头），数字挪到格子上面
    L = dict(size=38, pos='ctr', color=INK, fmt=T['fmt'], each=[dict(i=0, color='#FFFFFF'), dict(i=n - 1, color='#FFFFFF')] + [dict(i=i, fmt=C.code(fmts[0], len(T['fmt'].split('.')[1]) if '.' in T['fmt'] else 0), **(dict(lx=0, ly=-(thin[i] / 2 + 32) / h) if i in thin else {})) for i in range(1, n - 1)])      # 减项的格式和别的数一样多位小数
    xr = C.bar(cats, [dict(name=fmts[1], vals=base, hidden=1), dict(name=lab, vals=V, fill=dict(pic='b'), pts=pts, labels=L)],
               (0, top / h, 1, P_ / h), dict(line=RED, lineW=5, size=36, color=MUT, min=0), grouping='stacked', gap=gap, f=f)
    s = ''; key = lambda i: 'a' if i in (0, n - 1) else 'b'; box_ = lambda i: (X(i), ph - P_ * (base[i] + V[i]) / mx, bw, P_ * V[i] / mx)
    s += bars('a', 'stripb', [box_(i) for i in (0, n - 1)]) + bars('b', 'stripa', [box_(i) for i in range(1, n - 1)])
    for i, (b0, v) in enumerate(zip(base, V)):
        bx = X(i); y1 = ph - P_ * (b0 + v) / mx; y0 = ph - P_ * b0 / mx
        s += txt(bx + bw / 2, (y1 - 14) if i in thin else (y0 + y1) / 2 + 13, (show(v) if i in (0, n - 1) else '-' + show(v)), 38, '#FFFFFF' if i in (0, n - 1) else INK)
    s += f'<line x1="0" x2="{w}" y1="{ph}" y2="{ph}" stroke="{RED}" stroke-width="5"/>' + ''.join(txt(cw * (i + .5), ph + 54, c, 36, MUT) for i, c in enumerate(cats))
    return fig(x, y, w, h, xr, s, ['a', 'b'], lab)

def rank(names, vals, lab, top=None, x=120, y=232, w=1680, h=770, L=None, gap=64, fs=40, fw=1800, hl=None, total=None):
    """前几大客户：每家一束横着拉开的丝，拉多长就是多少。原生条形图（从上往下排），丝线贴图拉伸。
    左右对齐版心：名字左边在 x，最长那条连数字正好收在 x + w（1800）。轴顶是自动的（改大不截），落在版心外面也没关系——图框放宽到 fw。
    12-24 改过：几家是并列的，默认都用同一种深色（top=None；原来前 3 名深、其余浅，深浅没有含义，要那样传 top=3）；hl = 第几根的数字写成红的（默认都不红，原来是第 0 根）；
    total = (全年总数, 说明) 时，右下角空着的地方写一个红色的大数“这几家合计占全年的百分之几”，说明里的 {s} 换成合计。最后两行右边放不下就不写。那个大数是普通文字，改了图表里的数要自己改它。"""
    V = [money(v) for v in vals]; n = len(names); fs = fit(names, 480, fs); L = L or round(max(tw(a, fs) for a in names) + 34); mx = automax(max(V)); vm = max(V); top = n if top is None else min(top, n)
    pw = min(fw - L, (w - L - 18 - tw(show(vm), 40)) * mx / vm); cw, bw, _ = cols(n, h, gap)
    xr = C.bar(names, [dict(name=lab, vals=V, fill=dict(pic='a' if top >= n else 'b'), pts={i: dict(pic='a') for i in range(top)} if top < n else {},
                            labels=dict(size=40, pos='outEnd', color=INK, fmt=T['fmt'], each=[dict(i=hl, color=RED)] if hl is not None else []))],
               (L / fw, 0, pw / fw, 1), dict(rev=1, line=None, size=fs, color=INK, off=100, min=0), dir='bar', gap=gap)
    bx_ = lambda i: (L, cw * i + (cw - bw) / 2, pw * V[i] / mx, bw); s = bars('a', 'hstripb', [bx_(i) for i in range(top)]) + (bars('b', 'hstripa', [bx_(i) for i in range(top, n)]) if n > top else '')
    if n <= top: UID[0] += 1      # 没有浅色那组时也占一个贴图编号：别的页的内部编号（sy…）才不会跟着往前挪一位，整套里只有这一页变
    for i, v in enumerate(V):
        by = cw * i + (cw - bw) / 2; bl = pw * v / mx
        s += txt(L + bl + 18, by + bw / 2 + 14, show(v), 40, RED if i == hl else INK, 'start') + txt(L - 34, by + bw / 2 + fs * .35, names[i], fs, INK, 'end')
    extra = ''
    if total and n >= 3:
        num = f'{sum(vals) / total[0] * 100:.1f}%'; cap = total[1].replace('{s}', show(sum(V)))
        import indigo_fit as FT
        if tw(FT.plain(cap), 34) > 780: raise FT.too_long('the text in "total"', 780, 34)
        need = max(tw(num, 120) * 1.06, tw(cap, 34) * 1.03) + 80
        used = max(L + pw * V[i] / mx + 18 + tw(show(V[i]), 40) for i in range(n) if cw * i + (cw + bw) / 2 > cw * n - (cw - bw) / 2 - 198)      # 和那块字上下挨着的几行（5 行时是最后两行，3 行时只有最后一行）连数字占到哪
        if used + need <= w:
            yb = y + cw * n - (cw - bw) / 2      # 最后一根的下边：说明那行字的底边对着它
            extra = (P(x + w - 800, round(yb - 46 - 140), 'wn reveal', num, 800, 'p', f'font-size:120px;line-height:128px;text-align:right;color:{RED}')
                     + P(x + w - 800, round(yb - 46), 'sub reveal', cap, 800, 'p', 'text-align:right'))
        else:      # 样稿里是放不下就不写；Skill 里用户写了 total 却悄悄不画会让人摸不着头脑，停下来说清楚
            from indigo_schema import PageError
            raise PageError('no room for "total": the bottom bars and their numbers reach too far right, so the big percentage would sit on top of them. Put the shortest bars last, shorten the text in "total", or leave "total" out and say it in "note"')
    return fig(x, y, fw, h, xr, s, ['a', 'b'] if top < n else ['a'], lab) + extra

def pcts(vals):
    """环形图每段的百分数，算法和 WPS 一样：各自四舍五入；加起来不是 100 时，从舍入误差最大的那一段起补 1 或减 1，一样大的先动排在前面的。
    12-24 在 WPS 里用 12 组数试出来的（80/60/40 显示 45、33、22；1/1/1 显示 34、33、33；16.5/16.5/67 显示 16、17、67）。
    原来网页各算各的（44、33、22），导出以后 WPS 里是 45%，两边对不上。样稿四段正好 100，不受影响。"""
    tot = sum(vals); p = [v / tot * 100 for v in vals]; r = [math.floor(x + .5 + 1e-9) for x in p]; d = 100 - sum(r)
    while d:
        s = 1 if d > 0 else -1; i = max(range(len(p)), key=lambda k: (round((p[k] - r[k]) * s, 6), -k)); r[i] += s; d -= s
    return r
def mixfs(cats, vals, d=820, hole=54):
    """环形图每一段上的字号。先按弧长定（最大 36，样稿四段都是 36），再看“名称 + 百分数”两行字是不是真的落在这块扇面里：
    名字长、扇面窄时接着缩，最小到 30（Skill 的字号下限：参考信息不小于 30）；30 还出界，这一段返回 None（Skill 的检查会停下来，说名字最多能写几个字，或这一段太窄）。
    12-24 下午第一版最小缩到 24：演练里“企业团购 6%”“门店订货系统 44%”缩得很小，看着像出了错，不如停下来让 AI 把名字改短。
    12-24 上午只按弧长缩，没量名字有多宽：6% 的一段弧长够 36 号字，四个字的名字却比扇面宽，最后一个字压到了旁边的深色布上。"""
    tot = sum(vals); R0 = d / 2; r0 = R0 * hole / 100; rm = (R0 + r0) / 2; out = []; a = 0; PC = pcts(vals)
    for j, (c, v) in enumerate(zip(cats, vals)):
        b = a + v / tot; f0 = max(24, min(36, int(36 * math.pi * (R0 + r0) * v / tot / 100))); mid = (a + b) * math.pi; mx_, my_ = rm * math.sin(mid), -rm * math.cos(mid)
        def ok(f):
            k = f / 36
            for t, yb in ((c, my_ - 6 * k), (f'{PC[j]}%', my_ + 38 * k)):      # 两行字各自的外框四个角，都要在扇面里（离边 4–5px）
                hw = tw(t, f) / 2 + 5
                for px in (mx_ - hw, mx_ + hw):
                    for py in (yb - .80 * f, yb + .12 * f):
                        r = math.hypot(px, py)
                        if not r0 + 4 <= r <= R0 - 4: return False
                        ang = math.atan2(px, -py) % (2 * math.pi); pad = math.asin(min(1, 5 / r))
                        if b - a < .999 and not a * 2 * math.pi + pad <= ang <= b * 2 * math.pi - pad: return False
            return True
        out.append(next((f for f in range(f0, 29, -1) if ok(f)), None)); a = b
    return out
def mix(cats, vals, lab, x=940, y=196, d=820, hole=54):
    """客户结构：多段圆环，每段一种布，从深到浅，段上写“名称 百分比”。原生圆环图，改数字各段跟着变。"""
    n = len(cats); tot = sum(vals); K = 'abcdef'[:n]; fills = [dict(pic=k) for k in K]
    src = ['fab1', 'fab2', 'fab6', 'fab4', 'fab5', 'fab3'][:n] if n > 4 else ['fab1', 'fab2', 'fab4', 'fab5'][:n]; dark = [k in ('fab1', 'fab2') for k in src]   # 从深到浅；深的两种写白字
    R0 = d / 2; r0 = R0 * hole / 100; cx = cy = d / 2; s = ''; a = 0; PC = pcts(vals)
    FS = [f or 30 for f in mixfs(cats, vals, d, hole)]      # 12-24：窄的一段字缩小，按真实字宽算，不压到两边的布上（放不下的由 Skill 的检查拦住）
    E_ = [dict(i=i, **(dict(color=INK) if not dark[i] else {}), **(dict(size=FS[i]) if FS[i] < 36 else {})) for i in range(n)]
    xr = C.donut(cats, vals, lab, fills, (0, 0, 1, 1), hole=hole, line=('#FFFFFF', 5),
                 labels=dict(size=36, color='#FFFFFF', fmt='0%', show=dict(CatName=1, Percent=1), sep='\n', each=[e for e in E_ if len(e) > 1]))
    pt = lambda t, r: (cx + r * math.sin(t * 2 * math.pi), cy - r * math.cos(t * 2 * math.pi))
    for i, v in enumerate(vals):
        b = a + v / tot; (x1, y1), (x2, y2), (x3, y3), (x4, y4) = pt(a, R0), pt(b, R0), pt(b, r0), pt(a, r0); g = int(b - a > .5)
        path = f'M{x1:.1f} {y1:.1f}A{R0} {R0} 0 {g} 1 {x2:.1f} {y2:.1f}L{x3:.1f} {y3:.1f}A{r0} {r0} 0 {g} 0 {x4:.1f} {y4:.1f}Z'
        s += (f'<clipPath id="m{i}"><path d="{path}"/></clipPath><image data-pic="{K[i]}" href="{{{{{src[i]}}}}}" x="0" y="0" width="{d}" height="{d}" preserveAspectRatio="xMidYMid slice" clip-path="url(#m{i})"/>'
              f'<path d="{path}" fill="none" stroke="#fff" stroke-width="5"/>')
        mx_, my_ = pt((a + b) / 2, (R0 + r0) / 2); c = '#FFFFFF' if dark[i] else INK
        # 12-24：五六段时才会用到的两块中间色的布（fab6、fab3）花纹深浅跳得厉害，深色字压在上面看不清：给字描一圈浅色的边。四段以内用不到这两块布，样稿没变
        ex = ';paint-order:stroke;stroke:#D6E6F8;stroke-opacity:.62;stroke-width:7px;stroke-linejoin:round' if src[i] in ('fab6', 'fab3') else ''
        s += txt(mx_, my_ - 6 * FS[i] / 36, cats[i], FS[i], c, extra=ex) + txt(mx_, my_ + 38 * FS[i] / 36, f'{PC[i]}%', FS[i], c, extra=ex); a = b
    return fig(x, y, d, d, xr, s, list(K), lab)

def kpi(items, lab, labels, x=120, y=236, w=1680, h=740, L=None, top=56, gap=100, mx=None, fs=40, fw=1800):
    """指标完成度：每项一条裁缝软尺，拉到几成就是完成了几成，一节 = 10%；红色短线标出目标 100%（画在两条尺子的空隙里，不挡数字）。
    原生条形图，贴图“层叠并缩放”。轴顶固定（软尺按 10% 一节，顶不能自动变），按数据定：最大值往上取整到 10% 再多留一节，超过会被截掉。
    左右对齐版心：名字左边在 x，最长那把尺子连数字正好收在 x + w（1800）；轴顶可以落在版心外面，图框放宽到 fw。"""
    n = len(items); names = [a for a, _ in items]; V = [v for _, v in items]; fs = fit(names, 420, fs); L = L or round(max(tw(a, fs) for a in names) + 34); vm = max(V); mx = mx or max(110, math.ceil(vm / 10) * 10 + 10); dp = C.places(V)
    pw = min(fw - L, (w - L - 18 - tw(f'{C.num(vm, dp)}%', 40)) * mx / vm); ph = h - top; cw, bw, _ = cols(n, ph, gap); best = V.index(max(V))
    xr = C.bar(names, [dict(name=lab, vals=V, fill=dict(pic='a'), mode='stackScale', unit=10,
                            labels=dict(size=40, pos='outEnd', color=INK, fmt=C.code('0"%"', dp), each=[dict(i=i, color=RED if i == best else MUT if v < 100 else INK) for i, v in enumerate(V)]))],
               (L / fw, top / h, pw / fw, ph / h), dict(rev=1, line=None, size=fs, color=INK, max=mx, min=0), dir='bar', gap=gap)
    seg = pw * 10 / mx; d = s = ''
    for i, v in enumerate(V):
        by = top + cw * i + (cw - bw) / 2; bl = pw * v / mx
        d += pat(f'k{i}', 'a', 'tape', L, by, seg, bw)
        s += f'<rect class="cbar" x="{L}" y="{by:.2f}" width="{bl:.2f}" height="{bw:.2f}" fill="url(#k{i})"/>' + txt(L + bl + 18, by + bw / 2 + 14, f'{C.num(v, dp)}%', 40, RED if i == best else MUT if v < 100 else INK, 'start') + txt(L - 34, by + bw / 2 + 14, names[i], fs, INK, 'end')
    tx = L + pw * 100 / mx; g = cw - bw
    marks = ''.join(f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{top + cw * i - g / 2 + 8:.1f}" y2="{top + cw * i + g / 2 - 8:.1f}" stroke="{RED}" stroke-width="4"/>' for i in range(1, n + 1))
    return fig(x, y, fw, h, xr, f'<defs>{d}</defs>{s}', ['a'], lab) + deco(x, y, fw, h, marks + txt(tx, top - 26, labels[0], 32, RED))

def swatches(items, top=318):
    """新品布样卡：几块狗牙边的布样排一排，一根红色疏缝线从左到右穿过去；下面写名字、织法、下单次数。3–6 块。"""
    n = len(items); g = 70 if n < 5 else 48; S = min(400, (1680 - g * (n - 1)) / n); X0 = (1920 - n * S - (n - 1) * g) / 2; q = S * 640 / 560; s = ''
    F = fit([a for a, *_ in items], S - 10, 52); G = fit([b for _, b, *_ in items], S - 10, 32, 24)
    for i, (a, b, c, k) in enumerate(items):
        x = X0 + i * (S + g); s += IMG(f'swc{k}', x - (q - S) / 2, top - (q - S) / 2, q, q, '')
        s += P(round(x), round(top + S + 44), 'reveal', a, None, 'p', f'font-size:{F}px;line-height:1.3;color:{INK}') + P(round(x), round(top + S + 44 + F * 1.3 + 8), 'sub reveal', b, None, 'p', f'font-size:{G}px')
        s += P(round(x), round(top + S + 44 + F * 1.3 + 8 + G * 1.5 + 18), 'wn reveal', big(c, 64), None, 'p', f'font-size:64px;line-height:72px;color:{RED if i == 0 else INK}')
    return s + IMG('stitchh', 0, top + 34, 1920, 107, '', 'abs reveal')

def radar(cats, cur, prev, names, lab, x=700, y=196, w=1180, h=860, cx=560, cy=409, Rr=345, mx=10, lo=30, edge=1800):      # 12-24：圈从 320 放大到 345、标签离圈 40 → 30（原来 cy=430 Rr=320 lo=40）；右边最长的标签伸出版心（edge）时整个圈往左让
    """能力雷达：今年的一圈贴深色布、红边；去年的一圈是白色虚线压在布上。原生雷达图，改分数形状跟着变；满分固定 10。"""
    n = len(cats)
    over = max(x + cx + (Rr + lo) * math.sin(2 * math.pi * i / n) + tw(c, 34) * 1.02 for i, c in enumerate(cats) if math.sin(2 * math.pi * i / n) >= .2) - edge if n > 1 else 0
    limL = lambda i: -60 if y + cy - (Rr + lo) * math.cos(2 * math.pi * i / n) + 12 < 440 else 8      # 左边的标签最远能写到哪（相对图框左边）：图例那一截（页面 440 以上）左边是空的，可以伸出去 60；再往下左边是两组大数和说明，只能到图框边
    if over > 0:
        free = min([cx + (Rr + lo) * math.sin(2 * math.pi * i / n) - limL(i) - tw(c, 34) * 1.02 for i, c in enumerate(cats) if math.sin(2 * math.pi * i / n) <= -.2] or [0])      # 左边标签还空着多少
        cx -= min(math.ceil(over), max(0, math.floor(free)))
    plot = ((cx - Rr) / w, (cy - Rr) / h, 2 * Rr / w, 2 * Rr / h)
    xr = C.radar(cats, [dict(name=names[1], vals=cur, fill=dict(pic='a'), line=(RED, 5)), dict(name=names[0], vals=prev, fill=None, line=('#DCE9F8', 4, True, 'dash'))],
                 plot, dict(min=0, max=mx, unit=2, grid='#C5D3E4', spoke='#C5D3E4', size=34, color=INK, hideCats=1))
    pt = lambda i, v: (cx + Rr * v / mx * math.sin(2 * math.pi * i / n), cy - Rr * v / mx * math.cos(2 * math.pi * i / n))
    poly = lambda V: ' '.join('%.1f,%.1f' % pt(i, v) for i, v in enumerate(V))
    s = ''.join(f'<polygon points="{poly([k] * n)}" fill="none" stroke="#C5D3E4" stroke-width="1.5"/>' for k in range(2, mx + 1, 2))
    s += ''.join(f'<line x1="{cx}" y1="{cy}" x2="%.1f" y2="%.1f" stroke="#C5D3E4" stroke-width="1.5"/>' % pt(i, mx) for i in range(n))
    P_ = [pt(i, v) for i, v in enumerate(cur)]; bx = (min(a for a, _ in P_), min(b for _, b in P_), max(a for a, _ in P_), max(b for _, b in P_))
    s += (f'<defs><clipPath id="rdc"><polygon points="{poly(cur)}"/></clipPath></defs><g class="cbar"><image data-pic="a" href="{{{{fab1}}}}" x="{bx[0]:.1f}" y="{bx[1]:.1f}" width="{bx[2] - bx[0]:.1f}" height="{bx[3] - bx[1]:.1f}" preserveAspectRatio="none" clip-path="url(#rdc)"/></g>'
          f'<polygon points="{poly(cur)}" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round"/><polygon points="{poly(prev)}" fill="none" stroke="#DCE9F8" stroke-width="4" stroke-dasharray="14 10"/>')
    t_ = ''
    for i, c in enumerate(cats):
        a = 2 * math.pi * i / n; lx, ly = cx + (Rr + lo) * math.sin(a), cy - (Rr + lo) * math.cos(a); an = 'middle' if abs(math.sin(a)) < .2 else 'start' if math.sin(a) > 0 else 'end'
        room = lx - limL(i) if an == 'end' else edge - x - lx if an == 'start' else 1e9; fs = 34      # 轴多了（8 个）正左、正右那根轴的名字会伸出图外、压到左边的字：先缩小，再不行折成两行
        two = None
        if tw(c, fs) > room:
            fs = max(24, int(34 * room / tw(c, 34)))
            if fs < 28 and ' ' in c:
                two = min((c.rsplit(' ', 1), c.split(' ', 1)), key=lambda q: max(tw(q[0], 34), tw(q[1], 34))); fs = max(24, min(34, int(34 * room / max(tw(two[0], 34), tw(two[1], 34)))))
        yy = ly + 12 + (-14 if math.cos(a) > .8 else 22 if math.cos(a) < -.8 else 0)
        if two:
            h1, h2 = two
            t_ += txt(lx, yy - fs * .6, h1, fs, INK, an) + txt(lx, yy + fs * .6, h2, fs, INK, an)
        else: t_ += txt(lx, yy, c, fs, INK, an)
    return fig(x, y, w, h, xr, s, ['a'], lab) + deco(x, y, w, h, t_)

def tiers(pts, lab, words, xfmt, x=120, y=186, w=1680, h=854, L=None, T_=64, B=80, xr_=(0, 8), yr_=(0, 60), scale=135, cut=(4, 20), fw=1800):
    """客户分层：横轴合作几年，竖轴营收涨了多少，气泡大小是营收。气泡是线团：合作 5 年以上深色、3–4 年中间、2 年以内浅色，涨得最快的一家红色。
    原生气泡图，改数字气泡跟着挪、跟着变大小；坐标轴固定（0–8 年、0–60%），两条虚线把图分成四块，超出范围的点会跑到图外。
    左右对齐版心：竖轴的字左边在 x，横轴右端在 x + w（1800）；横轴名字（合作年数）不放在轴右边，写在右上角小字里。名字放右边会出版心的气泡，名字改放左边。"""
    L = L or round(max(tw(words[1], 30), tw(f'{yr_[1]}%', 30)) + 16); pw, ph = w - L, h - T_ - B; n = len(pts)
    X = lambda v: L + pw * (v - xr_[0]) / (xr_[1] - xr_[0]); Y = lambda v: T_ + ph * (1 - (v - yr_[0]) / (yr_[1] - yr_[0]))
    best = max(range(n), key=lambda i: pts[i][2]); key = lambda i: 'r' if i == best else 'd' if pts[i][1] >= 5 else 'm' if pts[i][1] >= 3 else 'l'
    src = dict(r='yarnr', d='yarn95', m='yarn6', l='yarn22'); used = sorted(set(key(i) for i in range(n)))
    P_ = [dict(name=a, x=b, y=c, size=money(d), fill=dict(pic=key(i))) for i, (a, b, c, d) in enumerate(pts)]
    big_ = max(p['size'] for p in P_); D = lambda v: .25 * min(pw, ph) * scale / 100 * math.sqrt(v / big_)
    for p in P_:
        if X(p['x']) + D(p['size']) / 2 + 12 + tw(p['name'], 32) > w: p['lpos'] = 'l'
        elif X(p['x']) < X(cut[0]) < X(p['x']) + D(p['size']) / 2 + 20 + tw(p['name'], 32) and X(p['x']) - D(p['size']) / 2 - 12 - tw(p['name'], 32) > L: p['lpos'] = 'l'      # 名字会压到竖虚线：放左边
    xr = C.bubble(P_, (L / fw, T_ / h, pw / fw, ph / h), dict(xmin=xr_[0], xmax=xr_[1], ymin=yr_[0], ymax=yr_[1], xshow=1, yshow=1, xunit=1, yunit=10, xfmt=xfmt, yfmt='0"%"', xline=(RED, 5), ygrid='#DCE5F0', size=30, color=MUT),
                  scale=scale, labels=dict(size=32, pos='r', color=INK, show=dict(SerName=1)))
    s = ''.join(f'<line x1="{L}" x2="{L + pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#DCE5F0" stroke-width="1.5"/>' + txt(L - 16, Y(v) + 10, f'{v}%', 30, MUT, 'end') for v in range(yr_[0], yr_[1] + 1, 10))
    s += f'<line x1="{L}" x2="{L + pw}" y1="{Y(yr_[0])}" y2="{Y(yr_[0])}" stroke="{RED}" stroke-width="5"/>' + ''.join(txt(X(v), Y(yr_[0]) + 44, xfmt.replace('0', str(v), 1).replace('"', ''), 30, MUT) for v in range(xr_[0], xr_[1] + 1))
    for i in sorted(range(n), key=lambda i: -P_[i]['size']):
        p = P_[i]; d = D(p['size']); s += f'<image class="cbar" data-pic="{key(i)}" href="{{{{{src[key(i)]}}}}}" x="{X(p["x"]) - d / 2:.1f}" y="{Y(p["y"]) - d / 2:.1f}" width="{d:.1f}" height="{d:.1f}"/>'
    for p in P_: s += (txt(X(p['x']) - D(p['size']) / 2 - 12, Y(p['y']) + 11, p['name'], 32, INK, 'end') if p.get('lpos') == 'l' else txt(X(p['x']) + D(p['size']) / 2 + 12, Y(p['y']) + 11, p['name'], 32, INK, 'start'))
    dk = (f'<line x1="{X(cut[0]):.1f}" x2="{X(cut[0]):.1f}" y1="{T_}" y2="{Y(yr_[0]) - 4:.1f}" stroke="#9DB0C8" stroke-width="3" stroke-dasharray="12 10"/>'
          f'<line x1="{L}" x2="{L + pw}" y1="{Y(cut[1]):.1f}" y2="{Y(cut[1]):.1f}" stroke="#9DB0C8" stroke-width="3" stroke-dasharray="12 10"/>'
          + txt(X(cut[0]) - 24, T_ + 44, words[2], 34, RED, 'end') + txt(L + pw - 20, Y(yr_[0]) - 28, words[3], 34, MUT, 'end')
          + txt(L - 16, T_ - 36, words[1], 30, MUT, 'end'))
    return fig(x, y, fw, h, xr, s, used, lab) + deco(x, y, fw, h, dk)

def labels(items, xc=800, top=258, bot=946):
    """大事记：一条竖着的罗纹带贯穿全页（底图 c1-tape，带子中心在 xc），每件事一块白织唛横缝在带子上（织唛上一个词），左边月份，右边事情。3–8 件。
    12-24 改过：带子从 700 挪到 800，字放大一号，整块左右居中；最后一行下面留的空和标题上面一样多。织唛的大小跟着行距走，行距小了就缩一点，上下两块不挨着。"""
    n = len(items); st = min(170, (bot - top) / max(1, n - 1)); y0 = (top + bot) / 2 - st * (n - 1) / 2; s = ''; lh = min(150, st - 10); lw = lh * 300 / 140; en = T['lang'] == 'en'
    F = fit([c for _, _, c, *_ in items], lw * (.57 if en else .66), 38, 22); wd = 1800 - xc - 230; G = max(30, min(48, int(48 * wd * .97 / max(tw(d, 48) for *_, d, _ in items)))); E = 32; M = 80 if st >= 130 else 68      # 右边那句话按真实字宽一起缩（英文用 em() 估会偏窄，折成两行压到下面的小字）
    from indigo_c import nlines
    import indigo_fit as FT
    if FT.one_line([c for _, _, c, *_ in items], 22, lw * .84, 22) is None: raise FT.too_long('the word on a label', lw * .84, 22)
    E = FT.keep([e for *_, e in items], E, wd - 2, 26, 'the line under an event')
    k_ = (st - 12) / (G * 1.3 + 6 + E * 1.5)
    if k_ < 1: G = max(28, int(G * k_)); E = max(24, int(E * k_))      # 7、8 件时行距小：名字和小字一起缩，别顶到下一件
    for i, (m, u, c, d, e) in enumerate(items):
        y = y0 + st * i; s += IMG('wlabel', xc - lw / 2, y - lh / 2, lw, lh, '')
        s += P(round(xc - lw * .42), round(y - F * .7), 'reveal', c, round(lw * .84), 'p', f'font-size:{F}px;line-height:{round(F * 1.4)}px;text-align:center;color:{INK};letter-spacing:.08em')
        s += P(xc - 690, round(y - M * .64), 'wn reveal', f'{m}<small>{(" " + u) if u else ""}</small>', 470, 'p', f'font-size:{M}px;line-height:{round(M * 1.1)}px;text-align:right;color:{RED if i == n - 1 else INK}')
        nl = nlines(d, G, wd * .97); bh = nl * G * 1.3 + 6 + E * 1.5
        if nl > 1 and bh > st - 8: raise FT.too_long('an event name', wd * .97, G, max(1, int((st - 8 - 6 - E * 1.5) / (G * 1.3))))      # 缩到 30 还放不下才会折两行，小字跟着往下让
        s += P(xc + 230, round(y - bh / 2), 'reveal', d, wd, 'p', f'font-size:{G}px;line-height:1.3;color:{INK}') + P(xc + 232, round(y - bh / 2 + nl * G * 1.3 + 6), 'sub reveal', e, wd - 2, 'p', f'font-size:{E}px')
    return s

def fishp(head, items, YS=620, Ln=340, gap=400, xc=840, xh=1420):
    """原因分析：鱼骨绣（3–6 根分支，底图 fish3–6）。分支从左往右一列一列排，每列上一根、下一根；上面的字压在分支末端上方，下面的在下方。"""
    n = len(items); Cn = (n + 1) // 2; s = BGI(f'c1fish{n}', '一幅鱼骨绣：红绳当主骨，红线绣的鱼头，几根靛蓝鱼骨针的分支')      # 12-24：整幅左移 60、鱼头改成鱼骨针（底图 c1-fish3…6，tools/jw_fix1224.sh fish）；这里的 xc、xh 要和渲染参数一致
    EX = lambda i: xc + gap * (i - (Cn - 1) / 2) - Ln / 2; lim = lambda k: min(370, 2 * (EX(k // 2) - 120))      # 一句话最宽 370；最左那列两头都要留在版心里（左边到 120）
    G = max(24, min(30, int(min(30 * lim(k) / tw(w, 30) for k, (_, w) in enumerate(items))))); dy = Ln * math.sin(math.radians(60))
    for k, (c, w) in enumerate(items):
        i, dn = k // 2, k % 2; ex = EX(i); nl = 1 if tw(w, G) <= 372 else 2
        if dn: y0 = YS + dy + 20; s += P(round(ex - 195), round(y0), 'reveal', c, 390, 'p', f'font-size:44px;line-height:56px;text-align:center;color:{INK}') + P(round(ex - 190), round(y0 + 60), 'sub reveal', w, 380, 'p', f'font-size:{G}px;line-height:1.35;text-align:center')
        else: y1 = YS - dy - 16 - nl * G * 1.35; s += P(round(ex - 195), round(y1 - 60), 'reveal', c, 390, 'p', f'font-size:44px;line-height:56px;text-align:center;color:{INK}') + P(round(ex - 190), round(y1), 'sub reveal', w, 380, 'p', f'font-size:{G}px;line-height:1.35;text-align:center')
    return s + P(xh + 150, YS - 100, 'wn reveal', head[0], 1800 - xh - 150, 'p', f'font-size:112px;line-height:112px;color:{RED}') + P(xh + 154, YS + 26, 'reveal', head[1], 1800 - xh - 154, 'p', f'font-size:34px;line-height:1.35;color:{INK}')

def versus(heads, rows, x=120, top=214, w=1680, nw=470):
    """和同行比：表格，第一列是我们（底下垫一条浅靛蓝），每行最好的那格旁边一个红线绣的勾。2–4 家、3–7 行。"""
    k, n = len(heads), len(rows); cw = (w - nw) / k; rh = min(150, 740 / n); y0 = top + 86; s = ''
    s += f'<div class="abs reveal" style="left:{x + nw:.0f}px;top:{top - 24}px;width:{cw:.0f}px;height:{86 + 24 + rh * n:.0f}px;background:#E6EEF8;border-radius:6px"></div>'
    for j, h_ in enumerate(heads):
        s += P(round(x + nw + cw * j), top, 'reveal' if j == 0 else 'sub reveal', h_, round(cw), 'p', f'font-size:34px;line-height:48px;text-align:center;color:{INK if j == 0 else MUT}')
    F = fit([r[0] for r in rows], nw - 30, 40, 26)
    for r, (nm, vals, best) in enumerate(rows):
        y = y0 + rh * r; s += ''.join(f'<div class="abs reveal" style="left:{x}px;top:{yy:.0f}px;width:{w}px;height:2px;background:#C5D3E4"></div>' for yy in ((y, y + rh) if r == n - 1 else (y,)))
        s += P(x, round(y + rh / 2 - F * .68), 'reveal', nm, nw - 20, 'p', f'font-size:{F}px;line-height:1.3;color:{INK}')
        for j, v in enumerate(vals):
            fs = 52 if j == 0 else 44; cx = x + nw + cw * (j + .5)
            s += P(round(cx - cw / 2), round(y + rh / 2 - fs * .62), 'wn reveal', v, round(cw), 'p', f'font-size:{fs}px;line-height:1.2;text-align:center;color:{INK if j == 0 else MUT}')
            if j == best: s += IMG('check', cx + em(v) * fs * .5 + 14, y + rh / 2 - 40, 64, 64, '')
    return s

def dumb(items, heads, lab, x=120, y=236, w=1680, h=774, L=None, T_=0, B=0, xr_=(60, 100), unit=10, D=88, fw=1800, axis=False, NS=46, AS=58, BS=38, yp=.5):      # 12-24：珠子 68 → 84、字放大一号、行距拉开铺满；axis=False 不写底下那排刻度（原来 y=210 h=810 T_=20 B=80 D=68 axis=True yp=1，字号 40 / 44 / 32）；yp = 第一行上面、最后一行下面各留几行的高：.5 就是每行占一样高的一格
    """改进前后：横着的哑铃图（原生气泡图 + 误差线）。浅色绣点是改进前，深色是改进后，中间红线。3–7 项；坐标轴固定 60%–100%。
    左右对齐版心：最长的名字左边在 x，轴的右端（100%）在 x + w（1800）；轴右端的刻度字和接近 100% 的数字会伸到版心外一点，图框放宽到 fw。"""
    import indigo_fit as FT; NS = FT.keep([it[0] for it in items], NS, w * .45 - D / 2 - 14, 30, 'the name of an item')      # Skill：名字太长先缩，缩到 30 还要占掉图宽的 45% 以上就停
    L = L or round(max(tw(it[0], NS) for it in items) + D / 2 + 14); pw, ph = w - L, h - T_ - B; n = len(items); D = min(D, ph / (n - 1 + 2 * yp) * .62); scale = round(D / (.25 * min(pw, ph)) * 100); D = .25 * min(pw, ph) * scale / 100
    # Skill：横轴的范围跟着数走。左边那个数要和名字隔开 24，右边那个数要收在版心里；样稿的 60–100 放得下就不动，放不下按数取整（两头各留半格），还不够就一格格往外放
    vs = [v for it in items for v in it[1:3]]; dec = any(v != int(v) for v in vs); pct = lambda v: f'{v:.1f}%' if dec else f'{int(v)}%'
    okL = lambda lo, hi: all((min(p, q) - lo) * pw / (hi - lo) >= tw(pct(min(p, q)), BS if q >= p else AS) + 24 for _, p, q in items)
    okR = lambda lo, hi: all((hi - max(p, q)) * pw / (hi - lo) >= D / 2 + 12 + tw(pct(max(p, q)), AS if q >= p else BS) for _, p, q in items)
    if not (okL(*xr_) and okR(*xr_)):
        sp = (max(vs) - min(vs)) / 2 or 1; st = 10 ** math.floor(math.log10(sp)); st *= 5 if sp >= 5 * st else 2 if sp >= 2 * st else 1
        lo = st * math.floor((min(vs) - st / 2) / st); hi = st * math.ceil((max(vs) + st / 2) / st)
        for _ in range(400):
            gl, gr = okL(lo, hi), okR(lo, hi)
            if gl and gr: break
            if not gl: lo -= st
            if not gr: hi += st
        if lo < 0 <= min(vs) and okL(0, hi) and okR(0, hi): lo = 0      # 百分数：能不出负数、不过 100 就不出（轴上的字不显示，用户在 PPT 里把轴打开时好看些）
        if hi > 100 >= max(vs) and okL(lo, 100) and okR(lo, 100): hi = 100
        xr_ = (lo, hi); unit = st
    X = lambda v: L + pw * (v - xr_[0]) / (xr_[1] - xr_[0]); Y = lambda yy: T_ + ph * (1 - (yy - 1 + yp) / (n - 1 + 2 * yp))
    xr = C.dumbbell2(items, heads, (L / fw, T_ / h, pw / fw, ph / h), dict(xmin=xr_[0], xmax=xr_[1], unit=unit, fmt='0.0"%"' if dec else '0"%"', size=30, color=MUT, hide=not axis, ypad=yp), scale, (RED, 8), ('sdota', 'sdotb'),
                     dict(bsize=BS, bcolor=MUT, asize=AS, acolor=INK, nsize=NS, ncolor=INK, nwrap='none'))      # 12-24 WPS：行名不许折行。数据标签超过图宽的两成 WPS 会自己折成两行（字放大到 46 以后 On-time delivery 就折了）
    s = ''.join(txt(X(v), T_ + ph + 46, f'{v}%', 30, MUT) for v in range(xr_[0], xr_[1] + 1, unit)) if axis else ''; dk = ''
    for i, (nm, b, a) in enumerate(items):
        yy = Y(n - i); dk += f'<line x1="{X(xr_[0]):.1f}" x2="{X(xr_[1]):.1f}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="#DCE5F0" stroke-width="2"/>'
        s += f'<line x1="{X(b):.1f}" x2="{X(a):.1f}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
        s += ''.join(f'<image class="cbar" data-pic="{k}" href="{{{{{k}}}}}" x="{X(v) - D / 2:.1f}" y="{yy - D / 2:.1f}" width="{D:.1f}" height="{D:.1f}"/>' for k, v in (('sdota', b), ('sdotb', a)))
        dn = -1 if a < b else 1      # Skill：往回走的（后 < 前）两个数换边，都写在珠子外侧
        s += txt(X(b) - dn * (D / 2 + 12), yy + BS * .35, pct(b), BS, MUT, 'end' if dn > 0 else 'start') + txt(X(a) + dn * (D / 2 + 12), yy + AS * .35, pct(a), AS, INK, 'start' if dn > 0 else 'end') + txt(X(xr_[0]) - D / 2 - 12, yy + NS * .35, nm, NS, INK, 'end')
    return deco(x, y, fw, h, dk) + fig(x, y, fw, h, xr, s, ['sdota', 'sdotb'], lab)

def steps(items, x0=280, x1=1745, D=1.8, tl=.40, k0=3, k1=12, cz=3.4):      # 12-24：x0、x1 从 360、1560 放到 280、1745（底图 c1-stairs3…5 同步重渲），红线两头正好落在版心两边
    """三步走：叠好的布一摞比一摞高（底图 stairs3–5，和渲染用同一套尺寸算出每摞顶在页面上哪里），字写在每摞上方。"""
    n = len(items); th = math.atan2(cz, 16); W = (x1 - x0) / n; zb = (-4.6 + D / 2 * math.sin(th)) / math.cos(th); s = BGI(f'c1stairs{n}', '叠好的布一摞比一摞高、一摞比一摞深，一根红线顺着台阶爬上去')
    F = fit([b for _, b, _ in items], W - 30, 48, 30); G = fit([c for *_, c in items], 2 * (W - 30), 28, 22)
    for i, (a, b, c) in enumerate(items):
        K = round(k0 + (k1 - k0) * i / max(1, n - 1)); zt = zb + tl * K; yb = 540 - 100 * (D / 2 * math.sin(th) + zt * math.cos(th)) - 34
        nl = 1 if em(c) * G <= W - 30 else 2; xl = round(x0 + W * i + 8)
        s += P(xl, round(yb - nl * G * 1.4), 'sub reveal', c, round(W - 24), 'p', f'font-size:{G}px;line-height:1.4')
        s += P(xl, round(yb - nl * G * 1.4 - F * 1.25 - 6), 'reveal', b, round(W - 16), 'p', f'font-size:{F}px;line-height:1.25;color:{RED if i == n - 1 else INK}')
        s += P(xl, round(yb - nl * G * 1.4 - F * 1.25 - 54), 'sub reveal', a, round(W - 16), 'p', 'font-size:28px;letter-spacing:.06em')
    return s

def tags(items, labels, unit, top=262, k=1.15, gap=40):
    """重点项目：一排白卡纸吊牌（2–5 个，两种绳子轮着用），牌上写项目、负责人、完成时间。吊牌图 360×640，按 k 倍放大；卡片在图里 x 50–310、y 210–610。"""
    n = len(items); k = min(k, (1680 - (n - 1) * gap) / ((n - 1) * 360 + 260)); top += 320 * (1.15 - k); tw = 360 * k; x0 = 960 - (n * tw + (n - 1) * gap) / 2; s = ''; F = fit([a for a, *_ in items], 220 * k, 40, 28); cw = round(230 * k)
    for i, (a, b, c) in enumerate(items):
        x = x0 + i * (tw + gap); cx = x + 180 * k; s += IMG(f'tag{i % 2 + 1}', x, top, tw, 640 * k, '')
        s += P(round(cx - cw / 2), round(top + 292 * k), 'reveal', a, cw, 'p', f'font-size:{F}px;line-height:1.3;text-align:center;color:{INK}')
        s += f'<div class="abs reveal" style="left:{cx - 90 * k:.0f}px;top:{top + 412 * k:.0f}px;width:{180 * k:.0f}px;height:2px;background:#DCE5F0"></div>'
        s += P(round(cx - cw / 2), round(top + 426 * k), 'sub reveal', labels[0], cw, 'p', 'font-size:24px;line-height:32px;text-align:center;letter-spacing:.06em')
        s += P(round(cx - cw / 2), round(top + 426 * k + 34), 'reveal', b, cw, 'p', f'font-size:30px;line-height:40px;text-align:center;color:{INK}')
        s += P(round(cx - cw / 2), round(top + 510 * k), 'wn reveal', f'{c}<small>{unit}</small>', cw, 'p', f'font-size:68px;line-height:76px;text-align:center;color:{RED}')
    return s

def quarters(cats, series, tname, lab, x=120, y=236, w=1680, h=790, top=70, gap=80):
    """目标拆到季度：原生堆积柱（三段各贴一种丝：深靛蓝、红、浅），顶上合计是公式；纵轴顶自动。"""
    S = [(nm, [money(v) for v in vs], k, src) for nm, vs, k, src in series]; n = len(cats); tot = [sum(s_[1][i] for s_ in S) for i in range(n)]
    ph = h - 76; P_ = ph - top; mx = automax(max(tot)); cw, bw, X = cols(n, w, gap)
    lab_ = [dict(size=32, pos='ctr', color='#FFFFFF', fmt=T['fmt'] + ';;'), dict(size=30, pos='ctr', color='#FFFFFF', fmt=T['fmt'] + ';;'), None]
    xr = C.stack_total(cats, [dict(name=nm, vals=v, fill=dict(pic=k), labels=lab_[j]) for j, (nm, v, k, _) in enumerate(S)], dict(name=tname, labels=dict(size=40, pos='t', color=INK, fmt=T['fmt'])),
                       (0, top / h, 1, P_ / h), dict(line=RED, lineW=5, size=36, color=MUT), gap=gap)
    s = ''; base = [0] * n
    for j, (nm, v, k, src) in enumerate(S):
        s += bars(k, src, [(X(i), ph - P_ * (base[i] + v[i]) / mx, bw, P_ * v[i] / mx) for i in range(n)])
        if lab_[j]: s += ''.join(txt(X(i) + bw / 2, ph - P_ * (base[i] + v[i] / 2) / mx + 11, show(v[i]), lab_[j]['size'], '#FFFFFF') for i in range(n) if v[i])
        base = [base[i] + v[i] for i in range(n)]
    s += ''.join(txt(X(i) + bw / 2, ph - P_ * tot[i] / mx - 20, show(round(tot[i], 1) if T['div'] != 1 else tot[i]), 40, INK) for i in range(n))
    s += f'<line x1="0" x2="{w}" y1="{ph}" y2="{ph}" stroke="{RED}" stroke-width="5"/>' + ''.join(txt(cw * (i + .5), ph + 54, c, 36, MUT) for i, c in enumerate(cats))
    return fig(x, y, w, h, xr, s, [k for *_, k, _ in S], lab)

def todo(heads, rows, x=120, top=230, w=1680):
    """行动清单：编号、事项、对应原因、负责人、时间、完成（绣的方框，做完的打红勾）。3–7 行。"""
    n = len(rows); rh = min(140, 760 / n); y0 = top + 64; wo = max(240, round(max(tw(r[2], 34) for r in rows) * 1.15 + 20)); k_ = wo - 240      # 负责人一栏按最长的名字放宽，从事项那栏让出来
    C_ = [x, x + 120, x + 860 - k_, x + 1110 - k_, x + 1370, x + 1580]; s = ''
    for j, h_ in enumerate(heads): s += P(round(C_[j + 1] if j < 4 else C_[5] - 10), top, 'sub reveal', h_, 240 if j < 4 else 120, 'p', 'font-size:28px;letter-spacing:.06em' + (';text-align:center' if j == 4 else ''))
    F = fit([r[0] for r in rows], (700 - k_) / 1.1, 42, 28)
    for r, (a, b, c, d, done) in enumerate(rows):
        y = y0 + rh * r; m = y + rh / 2
        s += f'<div class="abs reveal" style="left:{x}px;top:{y:.0f}px;width:{w}px;height:2px;background:#C5D3E4"></div>'
        s += P(x, round(m - 34), 'wn reveal', f'{r + 1:02d}', 110, 'p', f'font-size:52px;line-height:64px;color:#9DB0C8')
        s += P(C_[1], round(m - F * .66), 'reveal', a, 720 - k_, 'p', f'font-size:{F}px;line-height:1.3;color:{INK}')
        s += P(C_[2], round(m - 20), 'sub reveal', b, 230, 'p', 'font-size:30px;line-height:40px')
        s += P(C_[3], round(m - 22), 'reveal', c, wo, 'p', f'font-size:34px;line-height:44px;color:{INK}')
        s += P(C_[4], round(m - 26), 'wn reveal', d, 200, 'p', f'font-size:40px;line-height:52px;color:{INK}')
        s += IMG('cbox', C_[5], m - 40, 80, 80, '') + (IMG('check', C_[5] + 10, m - 52, 76, 76, '') if done else '')
    return s + f'<div class="abs reveal" style="left:{x}px;top:{y0 + rh * n:.0f}px;width:{w}px;height:2px;background:#C5D3E4"></div>'

def _page_季度对比(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, nm, A, B, l = t['qtr']
    d['季度对比'] = sec('季度对比', V + qtr(c, A, B, nm, l) + H(a, 1100) + legend([('swstripa', nm[0]), ('swstripb', nm[1]), (None, b)]))
    return d['季度对比']

def _page_累计(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, v, pv, l, fm = t['cum']
    d['累计'] = sec('累计新客户', V + cum(c, v, pv, l, fm) + H(a, 1300) + TR(b))
    return d['累计']

def _page_利润桥(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, v, l, fm, n2 = t['bridge']
    d['利润桥'] = sec('从营收到利润', V + bridge(c, v, l, fm) + H(a, 1400) + TR(b, 1400)
                                                          + P(1290, 300, 'wn reveal', n2[0], 510, 'p', 'font-size:120px;line-height:128px;text-align:right;color:#F0391D') + P(1290, 440, 'sub reveal', n2[1], 510, 'p', 'text-align:right'))
    return d['利润桥']

def _page_客户排行(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, v, l, *sm = t['rank']
    d['客户排行'] = sec('前五大客户', V + rank(c, v, l, total=sm[0] if sm else None) + H(a, 1300) + TR(b, 1300))
    return d['客户排行']

def _page_客户结构(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, v, l, ctr, notes = t['mix']
    d['客户结构'] = sec('客户行业分布', V + mix(c, v, l) + P(940, 196 + 410 - 96, 'wn reveal', big(ctr[0], 112), 820, 'p', 'text-align:center;font-size:112px;line-height:120px') + P(940, 196 + 410 + 34, 'sub reveal', ctr[1], 820, 'p', 'text-align:center')
                             + H(a, 1300) + TR(b) + ''.join(P(120, 400 + 270 * i, 'wn reveal', big(x_, 88), None, 'p', 'font-size:88px;line-height:96px') + P(122, 400 + 270 * i + 108, 'sub reveal', y_, 700, 'p') for i, (x_, y_) in enumerate(notes)))
    return d['客户结构']

def _page_指标(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, L, l, lb = t['kpi']
    d['指标'] = sec('指标完成', V + kpi(L, l, lb) + H(a, 1300) + TR(b))
    return d['指标']

def _page_大数字(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, e = t['bignum']
    q = 300 if t['lang'] != 'en' else 280
    d['大数字'] = sec('一个大数字', BGI('veilh') + indigo_art.ART('main', 'colour-fan', 920, 140, 880, 830, t['lang'] == 'en') + P(124, 300, 'sub reveal', a, 760, 'p', 'font-size:40px')
                           + P(100, 366, 'big reveal', f'{b}<small> {c}</small>', None, 'p', f'font-size:{q}px') + P(124, 366 + q + 40, 'sub reveal', e, 660, 'p', 'font-size:36px'))
    return d['大数字']

def _page_布样(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, L = t['swatch']
    d['布样'] = sec('新品布样', V + swatches(L) + H(a, 1500))
    return d['布样']

def _page_雷达(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, c, cu, pv, nm, l, notes = t['radar']
    lg = (f'<svg class="abs reveal" style="left:120px;top:300px" width="60" height="120" viewBox="0 0 60 120"><rect x="0" y="6" width="56" height="32" fill="#1D4F9C" stroke="{RED}" stroke-width="4"/><line x1="0" x2="56" y1="92" y2="92" stroke="#9DB0C8" stroke-width="4" stroke-dasharray="12 8"/></svg>'
              + P(200, 292, 'sub reveal', nm[1], None, 'p') + P(200, 374, 'sub reveal', nm[0], None, 'p'))
    from indigo_c import nlines
    import indigo_fit as FT
    nts = []; yy = 0
    for x_, y_ in notes:
        fs = 112 if any(ch.isdigit() for ch in x_) else 96; wv = tw(FT.plain(x_), fs)
        if wv > 560: fs = int(fs * 560 / wv)
        if fs < 64: raise FT.too_long('the value of a note', 560, 64)
        nts.append((yy, x_, y_, fs)); yy += 128 + nlines(y_, 36, 560) * 54 + 68
    y0 = min(492, 1004 - (yy - 68))
    if y0 < 440: raise FT.too_long('the line under a note', 560, 36, 2 if len(notes) > 1 else 5)      # 再长就顶到上面的图例了
    d['雷达'] = sec('能力评估', V + radar(c, cu, pv, nm, l) + H(a, 1300) + TR(b) + lg
                    + ''.join(P(120, y0 + q, 'wn reveal', big(x_, 112), None, 'p', f'font-size:{fs}px;line-height:120px') + P(122, y0 + q + 128, 'sub reveal', y_, 560, 'p') for q, x_, y_, fs in nts))
    return d['雷达']

def _page_客户分层(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, pts, l, wd, xf = t['tiers']
    d['客户分层'] = sec('客户分层', V + tiers(pts, l, wd, xf) + H(a, 1300) + TR(t['tiers_tr'], 1000))
    return d['客户分层']

def _page_荣誉(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, n_, u_, L = t['honor']
    k = len(L)
    F = fit([x_ for x_, _ in L], 880, 52)
    gap = min(190, 620 / max(1, k))
    d['荣誉'] = sec('荣誉', BGI('honor', '一朵靛蓝缎带花，中间一圈红线，下面两条燕尾飘带，飘带两边各织一道白') + HB(a, 1040) + P(1314, 330, 'wn reveal', n_, 252, 'p', 'font-size:150px;line-height:150px;text-align:center')
                        + P(1314, 480, 'sub reveal', u_, 252, 'p', 'text-align:center;font-size:30px')
                        + ''.join(f'<div class="abs reveal" style="left:120px;top:{round(350 + gap * i - 26)}px;width:880px;height:2px;background:#C5D3E4"></div>' * (i > 0) + P(120, round(350 + gap * i), 'reveal', x_, 900, 'p', f'font-size:{F}px;line-height:1.3;color:{INK}')
                                  + P(122, round(350 + gap * i + F * 1.3 + 10), 'sub reveal', y_, 900, 'p') for i, (x_, y_) in enumerate(L)))
    return d['荣誉']

def _page_大事记(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, L = t['events']
    d['大事记'] = sec('大事记', BGI('c1tape', '一条靛蓝罗纹带从上到下，正中织着一根红线') + labels(L) + H(a, 600))
    return d['大事记']

def _page_原因(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, hd, L = t['fish']
    d['原因'] = sec('原因分析', fishp(hd, L) + H(a, 1300))
    return d['原因']

def _page_同行(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, hs, L = t['versus']
    d['同行'] = sec('和同行比', V + versus(hs, L) + H(a, 1100) + TR(b, 1100))
    return d['同行']

def _page_改进(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, hs, L, l, lg = t['dumb']
    d['改进'] = sec('指标进步', V + dumb(L, hs, l) + H(a, 1100) + legend([('sdota', lg[0]), ('sdotb', lg[1])]))
    return d['改进']

def _page_三步(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, L = t['steps']
    d['三步'] = sec('三步走', steps(L) + H(a, 1300))
    return d['三步']

def _page_重点项目(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, lb, u, L = t['tags']
    d['重点项目'] = sec('重点项目', V + tags(L, lb, u) + H(a, 1500))
    return d['重点项目']

def _page_季度目标(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, c, nm, vs, tn, l = t['qtarget']
    srs = [(nm[0], vs[0], 'b', 'stripb'), (nm[1], vs[1], 'r', 'stripr'), (nm[2], vs[2], 'a', 'stripa')]
    d['季度目标'] = sec('目标拆到季度', V + quarters(c, srs, tn, l) + H(a, 1000) + legend([('swstripb', nm[0]), ('swstripr', nm[1]), ('swstripa', nm[2])]))
    return d['季度目标']

def _page_行动(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b, hs, L = t['todo']
    d['行动'] = sec('行动清单', V + todo(hs, L) + H(a, 1200) + TR(b, 1200))
    return d['行动']

def _page_提问(sec):
    C.LANG[0] = 'en-US' if T['lang'] == 'en' else 'zh-CN'
    V = BGI('veilh')
    t = T
    d = {}
    a, b = t['ask']
    d['提问'] = sec('欢迎提问', BGI('t4cloth0') + indigo_art.ART('main', 'question', 1040, 90, 760, 900, t['lang'] == 'en') + P(114, 392, 'reveal', a, 1000, 'h1', 'font-size:136px;line-height:1.2;color:#fff') + P(120, 584, 'reveal', b, 900, 'p', 'font-size:38px;line-height:1.5;color:#B9CDEB'), True)
    return d['提问']
PAGES = {'季度对比': _page_季度对比, '累计': _page_累计, '利润桥': _page_利润桥, '客户排行': _page_客户排行, '客户结构': _page_客户结构, '指标': _page_指标, '大数字': _page_大数字, '布样': _page_布样, '雷达': _page_雷达, '客户分层': _page_客户分层, '荣誉': _page_荣誉, '大事记': _page_大事记, '原因': _page_原因, '同行': _page_同行, '改进': _page_改进, '三步': _page_三步, '重点项目': _page_重点项目, '季度目标': _page_季度目标, '行动': _page_行动, '提问': _page_提问}
MEDIA = {**{k: f't-{k[1:]}.jpg' for k in ('tdeep', 'therr', 'tbask', 'tdia', 'tlight', 'traw')}, 'tape': 'tape.jpg', 'swstripa': 'sw-stripa.jpg', 'swstripb': 'sw-stripb.jpg', 'hstripa': 'hstrip-a.jpg', 'hstripb': 'hstrip-b.jpg', 'cumdenim': 'cumdenim.jpg', **{f'swc{k}': f'swc-{k}.png' for k in range(1, 7)}, 'yarn22': 'yarn.22.png', 'yarn6': 'yarn.6.png', 'yarn95': 'yarn.95.png', 'yarnr': 'yarnr.png', 'honor': 'honor.jpg', 'wlabel': 'wlabel.png', 'sdota': 'sdota.png', 'sdotb': 'sdotb.png', 'check': 'check.png', 'tag1': 'tag1.png', 'tag2': 'tag2.png', 'cbox': 'cbox.png', 'stripr': 'strip-r.jpg', 'swstripr': 'sw-stripr.jpg'}
ORDER = ('封面 目录 个人 绣章 摘要 大格 正文 历程 过渡1 营收 热力图 双轴 五年 累计 构成 份额 明细 手风琴 客户结构 分区域 布层 客户排行 漏斗 阶梯 流向 利润桥 预算 量筒 比率 点阵 大数字 过渡2 排名 '
         '便当格 布片 大事记 垂布 棋盘 案例 杂志 评价 标志墙 满意度 荣誉 三窗 满版照片 前后 染缸 拱形 循环 辐射 按期率 客户分层 画像 雷达 团队 分支 分层 照片墙 一句话 过渡3 自评 折角 问题 原因 '
         '改进 截图放大 风险 风险矩阵 同行 四格 韦恩 竖排 过渡4 两栏 目标 四字 圆层 季度目标 三步 计划 方案 分工 甘特 进度表 路线 任务板 八件事 绣绷 长布 问答 提问 附录 结束 封面B 封面C 目录B '
         '目录C 议程 联系').split()
