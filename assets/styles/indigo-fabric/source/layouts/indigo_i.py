"""流向图（丝线）、点阵占比（10×10 编织布）、四字方针（整幅靛蓝布），以及给浅底页垫的那层丝底。"""
from indigo_base import P
from indigo_text import T
import indigo_chart as C, indigo_threads as TH
from indigo_a import INK, MUT, RED, fit, BGI
from indigo_b import tw, deco, fig
from indigo_f import L
from indigo_h import hdr

MEDIA = dict(t3leads='b4-leads.jpg', t3indigo='b4-indigo.jpg', t3bh='b4-bh.jpg', t3bv='b4-bv.jpg', t3rh='b4-rh.jpg', t3rv='b4-rv.jpg', t3wh='b4-wh.jpg', t3wv='b4-wv.jpg',
             t4years='b4-years.jpg', t4loomq='b4-loomq.jpg', t4patch='b4-patch.png', t4cloth0='b4-cloth0.jpg', t4cloth1='b4-cloth1.jpg', t4sr='b4-sr.jpg', **{f't4s{i}': f'b4-s{i}.jpg' for i in range(5)})
VEIL = ('份额', '产品', '预算', '标志墙', '画像', '分层', '照片墙', '截图', '风险矩阵', '方案', '附录', '议程', '便当格', '目录B')      # 垫上全套通用的浅丝底


def veil(k, h):
    if k in VEIL and 'class="bg"' not in h: i = h.index('>') + 1; h = h[:i] + BGI('veilh') + h[i:]
    return h


RENDERED = ([120, 60, 140, 80], [38, 72, 290], [[11, 25, 84], [15, 20, 25], [4, 12, 124], [8, 15, 57]], (1, 0))      # 样稿这组数有渲染好的图；别的数由 indigo_threads 现画


def spread(cs, gap, lo, hi):
    """标签的中心：挨得太近就往外推开，彼此至少隔 gap"""
    c = list(cs)
    for i in range(1, len(c)): c[i] = max(c[i], c[i - 1] + gap)
    c[-1] = min(c[-1], hi)
    for i in range(len(c) - 2, -1, -1): c[i] = min(c[i], c[i + 1] - gap)
    return [max(v, lo + i * gap) for i, v in enumerate(c)]


def sankey(title, tr, src, dst, flows, hi, note):
    """流向图：左边几束丝线分开，重新并成右边几束，越粗数越大，最值得说的那一股是红的。
    底图按数据画（indigo_threads），是一张图片；名字和数字是可以改的文字。换了数要重新打包，线才会跟着变。"""
    g = TH.geo(src, dst, flows); z = ''; k = 1 if T['lang'] != 'en' else 1.1; xa, xb = 318, 1668
    need = lambda ns: max(tw(a, 1) for a, _ in ns) * k; n0, n1 = need(src), need(dst); lo = 24 if T['lang'] == 'en' else 26
    if (xa - 148) / n0 < lo: xa = min(570, round(148 + n0 * 30))      # 名字长：线束往里让
    if (1772 - xb) / n1 < lo: xb = max(1410, round(1772 - n1 * 30))
    W0, X1 = xa - 138, xb + 28; W1 = 1800 - X1; F0, F1 = min(34, int((W0 - 10) / n0)), min(34, int(W1 / n1))
    if min(F0, F1) < 24:
        from indigo_schema import PageError
        bad = max(src if F0 < F1 else dst, key=lambda a: tw(a[0], 1))[0]; raise PageError(f'the name "{bad}" is too long for the space beside the threads; shorten it')
    def lab(x, w, c, nm, v, F, al, col):
        return P(x, round(c - 52), 'sub reveal', nm, w, 'p', f'font-size:{F}px;line-height:44px;white-space:nowrap{al}') + P(x, round(c - 10), 'wn reveal', str(v), w, 'p', f'font-size:56px;line-height:62px{al};color:{col}')
    mid = lambda ns: spread([t + h / 2 for t, h in ns], 92, 210, 950)
    for (nm, v), c in zip(src, mid(g['src'])): z += lab(110, W0, c, nm, v, F0, ';text-align:right', INK)
    for j, ((nm, v), c) in enumerate(zip(dst, mid(g['dst']))): z += lab(X1, W1, c, nm, v, F1, '', RED if j == hi[1] else INK)
    if ([v for _, v in src], [v for _, v in dst], [list(f) for f in flows], tuple(hi)) == RENDERED and (xa, xb) == (318, 1668):
        s = BGI('t3leads', L('四束丝线分流成三束，一条线索是一根线；老客户介绍来又签下的那一股是红的', 'Four bundles of silk regroup into three, one thread per lead; the referrals that signed are red'))
    else:
        uri, (x, y, w, h) = TH.paint(g, hi, xa, xb); alt = L('几束丝线分开，重新并成另外几束，越粗数越大，红的是重点那一股', 'Bundles of silk part and regroup: the thicker the bundle, the larger the number; the key one is red')
        s = BGI('veilh') + f'<img class="abs reveal" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px" src="{uri}" alt="{alt}">'
    return s + hdr(title) + z + P(xa, 966, 'sub reveal', note, xb - xa, 'p', 'font-size:30px;line-height:1.5')


def dots(title, sub, now, last, bignum, keys, note, S=780, x=120, y=230):
    """点阵占比：一整块 10×10 的编织布，一格是 1%。深靛蓝 = 去年就有的，红 = 今年多出来的，没染的白 = 没有的。
    原生散点图，点用编织格的图片（方形标记）；横丝在上、竖丝在上两种格子交替，所以分六组。改 K2（去年）、K3（今年）两个数，格子跟着变色。"""
    zh = T['lang'] != 'en'; nm = [a for a, _ in keys]; pk = ['t3bh', 't3bv', 't3rh', 't3rv', 't3wh', 't3wv']; cs = S / 10
    names = [n + s for n in nm for s in (('（横丝）', '（竖丝）') if zh else (' (weft)', ' (warp)'))]; rows = [['#', 'x', 'y'] + names + ['', '']]; G = [[] for _ in range(6)]
    for k in range(1, 101):
        r, c = divmod(k - 1, 10); yv = 10 - r; g = 0 if k <= last else 1 if k <= now else 2; me = g * 2 + (r + c) % 2; R_ = k + 1
        test = [f'A{R_}<=$K$2', f'AND(A{R_}>$K$2,A{R_}<=$K$3)', f'A{R_}>$K$3']; fs = [f'IF(AND({test[j // 2]},MOD(B{R_}+C{R_},2)={1 - j % 2}),C{R_},NA())' for j in range(6)]      # x+y = (c+1)+(10-r)，奇偶和 r+c 相反
        rows.append([k, c + 1, yv] + [dict(f=fs[j], v=yv) if j == me else dict(f=fs[j], v='#N/A', t='e') for j in range(6)] + ([('去年' if zh else 'Last year'), last] if k == 1 else [('今年' if zh else 'This year'), now] if k == 2 else ['', '']))
        for j in range(6): G[j].append(yv if j == me else None)
    xs = [(k - 1) % 10 + 1 for k in range(1, 101)]
    ser = ''.join(f'<c:ser><c:idx val="{j}"/><c:order val="{j}"/><c:tx>{C.strref(C.ref(3 + j, 1), [names[j]])}</c:tx><c:spPr><a:ln w="19050"><a:noFill/></a:ln></c:spPr>'
                  f'<c:marker><c:symbol val="square"/><c:size val="{round(cs / 2)}"/>{C.sppr(dict(pic=pk[j]))}</c:marker>' + C.dlbls(None) +
                  f'<c:xVal>{C.numref("Sheet1!$B$2:$B$101", xs)}</c:xVal><c:yVal>{C.numref(f"Sheet1!${C.col(3 + j)}$2:${C.col(3 + j)}$101", G[j])}</c:yVal><c:smooth val="0"/></c:ser>' for j in range(6))
    ax = lambda i, c, p: (f'<c:valAx><c:axId val="{i}"/><c:scaling><c:orientation val="minMax"/><c:max val="10.5"/><c:min val="0.5"/></c:scaling><c:delete val="1"/><c:axPos val="{p}"/>'
                          f'<c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="none"/><c:crossAx val="{c}"/><c:crosses val="autoZero"/><c:crossBetween val="midCat"/></c:valAx>')
    xml = C.space((0, 0, 1, 1), f'<c:scatterChart><c:scatterStyle val="lineMarker"/><c:varyColors val="0"/>{ser}<c:axId val="111"/><c:axId val="222"/></c:scatterChart>' + ax(111, 222, 'b') + ax(222, 111, 'l'))
    sv = '<defs>' + ''.join(f'<symbol id="wv{k}" viewBox="0 0 100 100"><image data-pic="{k}" href="{{{{{k}}}}}" width="100" height="100"/></symbol>' for k in pk) + '</defs>'
    for k in range(100):
        r, c = divmod(k, 10); g = 0 if k + 1 <= last else 1 if k + 1 <= now else 2; sv += f'<use href="#wv{pk[g * 2 + (r + c) % 2]}" x="{c * cs:.1f}" y="{r * cs:.1f}" width="{cs + .4:.1f}" height="{cs + .4:.1f}"/>'
    a, u, b = bignum; X0 = x + S + 120; W = 1800 - X0
    s = hdr(title) + fig(x, y, S, S, (xml, rows), sv, pk, sub)
    s += P(X0 - 8, y - 10, 'sn reveal', a + f'<small style="font-size:150px;letter-spacing:0">{u}</small>', None, 'p', 'font-size:300px;line-height:300px')
    s += P(X0, y + 306, 'ti reveal', b, W, 'p', 'font-size:40px') + P(X0, y + 366, 'sub reveal', sub, W, 'p', f'font-size:32px;color:{RED}')
    yy = y + 462; ic = ''
    for i, (t_, v) in enumerate(keys):
        ic += f'<img class="abs reveal" style="left:{X0}px;top:{yy + 3}px;width:38px;height:38px" src="{{{{{pk[i * 2]}}}}}" alt="">'
        s += P(X0 + 60, yy, 'reveal', t_, W - 220, 'p', f'font-size:30px;line-height:44px;color:{INK}') + P(X0 + W - 180, yy, 'reveal', v, 180, 'p', f'font-size:30px;line-height:44px;text-align:right;color:{INK}'); yy += 60
    from indigo_g import dlines
    return s + ic + P(X0, round(y + S - dlines(note, 28, W) * 42), 'sub reveal', note, W, 'p', 'font-size:28px;line-height:42px')


def words(title, items, ly=740):
    """四字方针：整幅深靛蓝布，3–5 个白色大字（英文是一个词，按栏宽自动缩），一根红线一针一针从底下缝过去。"""
    n = len(items); st = 1680 / n; zh = T['lang'] != 'en'
    F = min(340, int((st - 60) / max(1, *(tw(a, 1) for a, *_ in items)))) if zh else min(170, int((st - 64) / max(tw(a, 1) for a, *_ in items) / 1.04))
    G = fit([b for _, b, _ in items], st - 40, 44); D = fit([c for *_, c in items], st - 40, 30)
    s = BGI('t3indigo', L('整幅深靛蓝的斜纹布，一根红线一针一针横缝过去', 'A length of deep indigo twill with a red running stitch across it')) + P(120, 84, 'reveal', title, 1500, 'h2', 'color:#fff')
    for i, (a, b, c) in enumerate(items):
        x = 120 + st * i
        s += P(round(x - (8 if zh else 4)), round(ly - 52 - F * (1.04 if zh else .98)), 'sc reveal', a, None, 'p', f'font-size:{F}px;line-height:1;letter-spacing:0;color:#fff')
        s += P(round(x), ly + 48, 'ti reveal', b, round(st - 40), 'p', f'font-size:{G}px;color:#fff')
        s += P(round(x), ly + 48 + round(G * 1.4) + 10, 'sub reveal', c, round(st - 40), 'p', f'font-size:{D}px;color:#C3D8F2')
    return s


def _page_流向(sec): return sec('流向图', sankey(*T['sankey']))
def _page_点阵(sec): return sec('点阵占比', dots(*T['dotm']))
def _page_四字(sec): return sec('四字方针', words(*T['motto']), True)
PAGES = {'流向': _page_流向, '点阵': _page_点阵, '四字': _page_四字}
