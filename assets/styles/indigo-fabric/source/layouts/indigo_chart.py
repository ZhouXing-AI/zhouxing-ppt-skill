"""第 31 页起的新图表：图表 XML 在这里直接写好（元素顺序按 OOXML 规定），导出时 JS 只把 {{PIC:键}} 换成图片编号、按 sheet 写内嵌表格。
网页上看的 SVG 也在各页函数里按同样的布局算，和 WPS 画出来的对齐。
  bar()    柱状 / 条形：簇状、堆积；整组或单根贴图（拉伸 / 平铺 / 层叠并缩放）；可藏起一组当垫底（瀑布图）
  area()   面积图（贴一整张布）+ 顶边一根线
  donut()  多段圆环，每段一种布，标签写“名称 百分比”
  radar()  雷达图
  bubble() 气泡图，一个客户一组，气泡贴图
  dumbbell() 前后对比：两组点（贴图），中间用“高低点连线”连起来（竖着的，没在 WPS 试过）
  stack_total() 堆积柱 + 顶上的合计（一根不画线的折线，只留标签；合计是公式）
  dumbbell2() 横着的前后对比：气泡图，一项一组三个点（前、后、名字位置），前后之间用误差线连起来
"""
from xml.sax.saxutils import escape
LANG = ['zh-CN']
NS = ('xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
E = lambda px: round(px * 6350)
def X(s): return escape(str(s), {'"': '&quot;'})
# 数字格式跟着数走（12-24）：写 107.5 就显示 107.5，网页和导出的图表一样，不悄悄取整。样稿里这些数都是整数，所以样稿不变。
def places(*groups):
    """这些数最多带几位小数，0–2（再多的由 Skill 的规则拦下，这里只管格式）"""
    from decimal import Decimal
    d = 0
    for g in groups:
        for v in (g if isinstance(g, (list, tuple)) else [g]):
            if isinstance(v, float) and not v.is_integer(): d = max(d, -Decimal(repr(v)).normalize().as_tuple().exponent)
    return min(d, 2)
def code(fmt, d):
    """图表的数字格式改成 d 位小数：'0"%"' → '0.0"%"'，'"去年 "0" 家"' → '"去年 "0.0" 家"'（引号里的字不动）；d = 0 原样返回"""
    if not d: return fmt
    import re
    parts = re.split(r'("[^"]*")', fmt)
    for i in range(len(parts) - 1, -1, -1):
        if parts[i] and not parts[i].startswith('"') and '0' in parts[i]:
            q = re.sub(r'\.0+', '', parts[i]); j = q.rindex('0'); parts[i] = q[:j + 1] + '.' + '0' * d + q[j + 1:]; break
    return ''.join(parts)
def num(v, d=0, big=False):
    """网页上写的数：d = 0 照原样（整数），d > 0 统一写 d 位小数（和图表里的格式一样）；big 时加千分位（12,800）"""
    if d: return f'{v:,.{d}f}' if big else f'{v:.{d}f}'
    if big: return f'{int(v) if float(v).is_integer() else v:,}'
    return f'{v}'
def col(i):
    s = ''
    i += 1
    while i: i, r = divmod(i - 1, 26); s = chr(65 + r) + s
    return s
def ref(c, r1, r2=None): return f'Sheet1!${col(c)}${r1}' + (f':${col(c)}${r2}' if r2 else '')
def hexa(c): return c.lstrip('#').upper()
def solid(c, a=1): return f'<a:solidFill><a:srgbClr val="{hexa(c)}">' + (f'<a:alpha val="{round(a * 100000)}"/>' if a < .995 else '') + '</a:srgbClr></a:solidFill>'
def fill(f):
    """None 不填；'#色' 或 ('#色', 透明度)；dict(pic=键, tile=(横缩放, 竖缩放)) 贴图"""
    if f is None: return '<a:noFill/>'
    if isinstance(f, str): return solid(f)
    if isinstance(f, tuple): return solid(*f)
    t = f.get('tile')
    return (f'<a:blipFill><a:blip r:embed="{{{{PIC:{f["pic"]}}}}}"/>' +
            (f'<a:tile tx="0" ty="0" sx="{round(t[0] * 100000)}" sy="{round(t[1] * 100000)}" flip="none" algn="bl"/>' if t else '<a:stretch><a:fillRect/></a:stretch>') + '</a:blipFill>')
def ln(c=None, w=0, cap=False, dash=None):
    if not c or not w: return '<a:ln><a:noFill/></a:ln>'
    return f'<a:ln w="{E(w)}"' + (' cap="rnd"' if cap else '') + f'>{solid(c) if isinstance(c, str) else solid(*c)}' + (f'<a:prstDash val="{dash}"/>' if dash else '') + ('<a:round/>' if cap else '') + '</a:ln>'
def sppr(f=None, line=None, shadow=False):
    return '<c:spPr>' + fill(f) + (ln(*line) if line else ln()) + (
        '<a:effectLst><a:outerShdw blurRad="38100" dist="25400" dir="5400000" algn="t" rotWithShape="0"><a:srgbClr val="0A2D64"><a:alpha val="45000"/></a:srgbClr></a:outerShdw></a:effectLst>' if shadow else '') + '</c:spPr>'
def txpr(px, color, b=0, rot=None, wrap=None):
    return (f'<c:txPr><a:bodyPr{"" if rot is None else f" rot={chr(34)}{rot}{chr(34)} vert={chr(34)}horz{chr(34)}"}{f" wrap={chr(34)}{wrap}{chr(34)}" if wrap else ""}/><a:lstStyle/><a:p><a:pPr><a:defRPr sz="{round(px * 50)}" b="{b}">{solid(color)}'
            f'<a:latin typeface="+mn-lt"/><a:ea typeface="+mn-ea"/></a:defRPr></a:pPr><a:endParaRPr lang="{LANG[0]}"/></a:p></c:txPr>')
def picopt(mode='stretch', unit=None):
    return f'<c:pictureOptions><c:pictureFormat val="{mode}"/>' + (f'<c:pictureStackUnit val="{unit}"/>' if unit else '') + '</c:pictureOptions>'
def strref(f, vals):
    return f'<c:strRef><c:f>{f}</c:f><c:strCache><c:ptCount val="{len(vals)}"/>' + ''.join(f'<c:pt idx="{i}"><c:v>{X(v)}</c:v></c:pt>' for i, v in enumerate(vals)) + '</c:strCache></c:strRef>'
def numref(f, vals, fmt='General'):
    return f'<c:numRef><c:f>{f}</c:f><c:numCache><c:formatCode>{X(fmt)}</c:formatCode><c:ptCount val="{len(vals)}"/>' + ''.join(
        f'<c:pt idx="{i}"><c:v>{v}</c:v></c:pt>' for i, v in enumerate(vals) if v is not None) + '</c:numCache></c:numRef>'
SHOW = ('LegendKey', 'Val', 'CatName', 'SerName', 'Percent', 'BubbleSize')
def flags(**on): return ''.join(f'<c:show{k} val="{1 if on.get(k) else 0}"/>' for k in SHOW)
def lay(e):
    """单个标签挪位置：lx / ly 是相对默认位置的偏移，按整张图的宽 / 高算比例（用户拖动标签时 PowerPoint 也是这么存的）"""
    return f'<c:layout><c:manualLayout><c:x val="{e.get("lx", 0):.5f}"/><c:y val="{e.get("ly", 0):.5f}"/></c:manualLayout></c:layout>' if ('lx' in e or 'ly' in e) else ''
def dlbls(L, pos=True):
    """L = dict(size, color, pos, fmt, show=dict(Val=1…), sep, each=[dict(i, color, fmt, delete)])；没有 L 就不显示。
    标签一律不折行（12-24 起是默认；要折行写 L['wrap']='square'）：标签比图宽的两成还宽时 WPS 会自己把它折成两行，“12,800” 会断成 “12,80 / 0”。
    样稿里的数字都短、碰不到，但在 PPT 里把数字改大就会碰到；网页上的字本来就是一行，所以图表里也一行。"""
    if not L: return '<c:dLbls>' + flags() + '</c:dLbls>'
    def one(color, fmt, size=None, pos_=None):
        return (f'<c:numFmt formatCode="{X(fmt or L.get("fmt", "#,##0"))}" sourceLinked="0"/>' + '<c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>' + txpr(size or L['size'], color or L.get('color', '#0A2148'), L.get('b', 0), wrap=L.get('wrap', 'none')) +
                (f'<c:dLblPos val="{pos_ or L["pos"]}"/>' if pos and (pos_ or L.get('pos')) else '') + flags(**L.get('show', {'Val': 1})) + (f'<c:separator>{X(L["sep"])}</c:separator>' if L.get('sep') else ''))
    each = ''.join(f'<c:dLbl><c:idx val="{e["i"]}"/>' + ('<c:delete val="1"/>' if e.get('delete') else lay(e) + one(e.get('color'), e.get('fmt'), e.get('size'), e.get('pos'))) + '</c:dLbl>' for e in L.get('each', []))
    return '<c:dLbls>' + each + one(None, None) + '</c:dLbls>'
def layout(p): return ('<c:layout><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/>'
                       f'<c:x val="{p[0]:.5f}"/><c:y val="{p[1]:.5f}"/><c:w val="{p[2]:.5f}"/><c:h val="{p[3]:.5f}"/></c:manualLayout></c:layout>')
def catax(a, pos):
    return (f'<c:catAx><c:axId val="111"/><c:scaling><c:orientation val="{"maxMin" if a.get("rev") else "minMax"}"/></c:scaling><c:delete val="{1 if a.get("hideCats") else 0}"/><c:axPos val="{pos}"/>'
            '<c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="low"/>' + sppr(None, (a.get('line'), a.get('lineW', 2)) if a.get('line') else None)
            + txpr(a.get('size', 30), a.get('color', '#48607F')) + '<c:crossAx val="222"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="' + str(a.get('off', 100)) + '"/><c:noMultiLvlLbl val="0"/></c:catAx>')
def valax(a, pos, axid=222, cross=111, between='between'):
    sc = f'<c:scaling><c:orientation val="{"maxMin" if a.get("vrev") else "minMax"}"/>' + (f'<c:max val="{a["max"]}"/>' if a.get('max') is not None else '') + (f'<c:min val="{a["min"]}"/>' if a.get('min') is not None else '') + '</c:scaling>'
    return (f'<c:valAx><c:axId val="{axid}"/>{sc}<c:delete val="{1 if a.get("hideVals", True) else 0}"/><c:axPos val="{pos}"/>' +
            (f'<c:majorGridlines>{sppr(None, (a["grid"], a.get("gridW", 1.5)))}</c:majorGridlines>' if a.get('grid') else '') +
            f'<c:numFmt formatCode="{X(a.get("fmt", "#,##0"))}" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/><c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>'
            + txpr(a.get('vsize', 28), a.get('vcolor', '#48607F')) + f'<c:crossAx val="{cross}"/><c:crosses val="autoZero"/><c:crossBetween val="{between}"/>' + (f'<c:majorUnit val="{a["unit"]}"/>' if a.get('unit') else '') + '</c:valAx>')
def space(plot, body, extra=''):
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + f'<c:chartSpace {NS}><c:date1904 val="0"/><c:roundedCorners val="0"/><c:chart><c:autoTitleDeleted val="1"/><c:plotArea>' + layout(plot) + body +
            '<c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr></c:plotArea><c:plotVisOnly val="1"/><c:dispBlanksAs val="gap"/></c:chart><c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>'
            '<c:txPr><a:bodyPr/><a:lstStyle/><a:p><a:pPr><a:defRPr><a:latin typeface="+mn-lt"/><a:ea typeface="+mn-ea"/></a:defRPr></a:pPr><a:endParaRPr lang="' + LANG[0] + '"/></a:p></c:txPr>'
            '<c:externalData r:id="rId1"><c:autoUpdate val="0"/></c:externalData></c:chartSpace>')
def head(i, name):
    return f'<c:ser><c:idx val="{i}"/><c:order val="{i}"/><c:tx>{strref(ref(i + 1, 1), [name])}</c:tx>'
def table(cats, series, f=None):
    """内嵌表格：第一列类别，后面每组一列；f = {(行, 列): 公式}（行列都从 0 数，0 行是表头）"""
    rows = [[''] + [s['name'] for s in series]] + [[c] + [s['vals'][i] for s in series] for i, c in enumerate(cats)]
    for (r, c), x in (f or {}).items(): rows[r][c] = dict(f=x, v=rows[r][c])
    return rows

def bar(cats, series, plot, ax, dir='col', grouping='clustered', gap=60, overlap=None, f=None):
    """series: dict(name, vals, fill, pts={i: fill}, mode='stretch'|'stack'|'stackScale', unit, labels, hidden)"""
    n = len(cats); S = ''
    for i, s in enumerate(series):
        po = picopt(s.get('mode', 'stretch'), s.get('unit')) if (isinstance(s.get('fill'), dict) or any(isinstance(v, dict) for v in s.get('pts', {}).values())) else ''
        S += head(i, s['name']) + sppr(None if s.get('hidden') else s.get('fill'), s.get('line')) + '<c:invertIfNegative val="0"/>' + po
        S += ''.join(f'<c:dPt><c:idx val="{j}"/><c:invertIfNegative val="0"/><c:bubble3D val="0"/>{sppr(v, s.get("line"))}{po if isinstance(v, dict) else ""}</c:dPt>' for j, v in sorted(s.get('pts', {}).items()))
        S += dlbls(None if s.get('hidden') else s.get('labels')) + f'<c:cat>{strref(ref(0, 2, n + 1), cats)}</c:cat><c:val>{numref(ref(i + 1, 2, n + 1), s["vals"])}</c:val></c:ser>'
    ov = overlap if overlap is not None else (100 if grouping != 'clustered' else 0)
    body = (f'<c:barChart><c:barDir val="{dir}"/><c:grouping val="{grouping}"/><c:varyColors val="0"/>{S}<c:gapWidth val="{gap}"/>' + (f'<c:overlap val="{ov}"/>' if len(series) > 1 or grouping != 'clustered' else '') +
            '<c:axId val="111"/><c:axId val="222"/></c:barChart>' + catax(ax, 'l' if dir == 'bar' else 'b') + valax(ax, 'b' if dir == 'bar' else 'l'))
    return space(plot, body), table(cats, series, f)

def area(cats, s, plot, ax, top=None, more=()):
    """一组面积（贴一张布），top = dict(color, w) 顶边再画一根线（同一组数），可带标签；more = 另外几根线（各自一列数）"""
    n = len(cats)
    A = (head(0, s['name']) + sppr(s['fill']) + (picopt('stretch') if isinstance(s['fill'], dict) else '') + dlbls(None) +
         f'<c:cat>{strref(ref(0, 2, n + 1), cats)}</c:cat><c:val>{numref(ref(1, 2, n + 1), s["vals"])}</c:val></c:ser>')
    body = f'<c:areaChart><c:grouping val="standard"/><c:varyColors val="0"/>{A}<c:axId val="111"/><c:axId val="222"/></c:areaChart>'
    if top:
        L = (head(0, s['name']).replace('<c:idx val="0"/><c:order val="0"/>', '<c:idx val="1"/><c:order val="1"/>') + sppr(None, (top['color'], top['w'], True), top.get('shadow')) +
             ('<c:marker><c:symbol val="none"/></c:marker>' if not top.get('marker') else f'<c:marker><c:symbol val="circle"/><c:size val="{top["marker"]["size"]}"/>{sppr(top["marker"]["fill"], top["marker"].get("line"))}</c:marker>') +
             ''.join(f'<c:dPt><c:idx val="{j}"/><c:marker><c:symbol val="none"/></c:marker><c:bubble3D val="0"/></c:dPt>' for j in top.get('nomark', [])) +
             ''.join(f'<c:dPt><c:idx val="{d["i"]}"/><c:marker><c:symbol val="circle"/><c:size val="{d["size"]}"/>{sppr(d["fill"], d.get("line"))}</c:marker><c:bubble3D val="0"/></c:dPt>' for d in top.get('dpts', [])) +
             dlbls(top.get('labels')) + f'<c:cat>{strref(ref(0, 2, n + 1), cats)}</c:cat><c:val>{numref(ref(1, 2, n + 1), s["vals"])}</c:val><c:smooth val="0"/></c:ser>')
        for k, m in enumerate(more):
            L += (head(k + 1, m['name']).replace(f'<c:idx val="{k + 1}"/><c:order val="{k + 1}"/>', f'<c:idx val="{k + 2}"/><c:order val="{k + 2}"/>') + sppr(None, (m['color'], m['w'], True, m.get('dash'))) +
                  '<c:marker><c:symbol val="none"/></c:marker>' + dlbls(m.get('labels')) + f'<c:cat>{strref(ref(0, 2, n + 1), cats)}</c:cat><c:val>{numref(ref(k + 2, 2, n + 1), m["vals"])}</c:val><c:smooth val="0"/></c:ser>')
        body += f'<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>{L}<c:marker val="1"/><c:axId val="111"/><c:axId val="222"/></c:lineChart>'
    ax = dict(ax); between = 'midCat'
    body += catax(ax, 'b') + valax(ax, 'l', between=between)
    return space(plot, body), table(cats, [s, *more])

def donut(cats, vals, name, fills, plot, hole=58, labels=None, angle=0, line=None):
    n = len(cats)
    S = (head(0, name) + sppr(None) + ''.join(f'<c:dPt><c:idx val="{i}"/><c:bubble3D val="0"/>{sppr(fl, line)}</c:dPt>' for i, fl in enumerate(fills)) +
         dlbls(labels, pos=False) + f'<c:cat>{strref(ref(0, 2, n + 1), cats)}</c:cat><c:val>{numref(ref(1, 2, n + 1), vals)}</c:val></c:ser>')
    body = f'<c:doughnutChart><c:varyColors val="1"/>{S}<c:firstSliceAng val="{angle}"/><c:holeSize val="{hole}"/></c:doughnutChart>'
    return space(plot, body), table(cats, [dict(name=name, vals=vals)])

def radar(cats, series, plot, ax):
    """series: dict(name, vals, fill, line=(色, 粗), labels)；ax: min/max/unit/grid/size/color；ax['hideCats']=1 不写四周的名字（名字由页面另外用文本框写：
    WPS 自己写的话，名字一长它就把整个圈缩小、挪到图框正中，太长的还会截成“…”，和网页对不上）"""
    n = len(cats); S = ''
    for i, s in enumerate(series):
        S += head(i, s['name']) + sppr(s.get('fill'), s.get('line')) + '<c:marker><c:symbol val="none"/></c:marker>' + dlbls(s.get('labels'), pos=False) + \
             f'<c:cat>{strref(ref(0, 2, n + 1), cats)}</c:cat><c:val>{numref(ref(i + 1, 2, n + 1), s["vals"])}</c:val></c:ser>'
    a = dict(ax)
    cat = (f'<c:catAx><c:axId val="111"/><c:scaling><c:orientation val="minMax"/></c:scaling><c:delete val="0"/><c:axPos val="b"/>' +
           (f'<c:majorGridlines>{sppr(None, (a["grid"], a.get("gridW", 1.5)))}</c:majorGridlines>' if a.get('grid') else '') +
           '<c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="' + ('none' if a.get('hideCats') else 'nextTo') + '"/>' + sppr(None, (a['spoke'], a.get('spokeW', 1.5)) if a.get('spoke') else None) +
           txpr(a.get('size', 32), a.get('color', '#0A2148')) + '<c:crossAx val="222"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="100"/><c:noMultiLvlLbl val="0"/></c:catAx>')
    body = f'<c:radarChart><c:radarStyle val="filled"/><c:varyColors val="0"/>{S}<c:axId val="111"/><c:axId val="222"/></c:radarChart>' + cat + valax(dict(a, hideVals=True), 'l', between='between')
    return space(plot, body), table(cats, series)

def bubble(points, plot, ax, scale=100, labels=None, cols=('X', 'Y', 'Size')):
    """points: dict(name, x, y, size, fill)；一个点一组，组名就是标签"""
    rows = [[''] + list(cols)] + [[p['name'], p['x'], p['y'], p['size']] for p in points]; S = ''
    for i, p in enumerate(points):
        r = i + 2
        S += (f'<c:ser><c:idx val="{i}"/><c:order val="{i}"/><c:tx>{strref(ref(0, r), [p["name"]])}</c:tx>' + sppr(p['fill'], p.get('line')) + '<c:invertIfNegative val="0"/>' +
              dlbls(labels and dict(labels, each=[], pos=p.get('lpos', labels.get('pos'))), pos=True) + f'<c:xVal>{numref(ref(1, r, r), [p["x"]])}</c:xVal><c:yVal>{numref(ref(2, r, r), [p["y"]])}</c:yVal><c:bubbleSize>{numref(ref(3, r, r), [p["size"]])}</c:bubbleSize><c:bubble3D val="0"/></c:ser>')
    a = dict(ax)
    def vax(axid, cross, pos, mn, mx, hide, unit=None, fmt='General', line=None, grid=None):
        return (f'<c:valAx><c:axId val="{axid}"/><c:scaling><c:orientation val="minMax"/>' + (f'<c:max val="{mx}"/>' if mx is not None else '') + (f'<c:min val="{mn}"/>' if mn is not None else '') + '</c:scaling>'
                f'<c:delete val="{1 if hide else 0}"/><c:axPos val="{pos}"/>' + (f'<c:majorGridlines>{sppr(None, (grid, 1.5))}</c:majorGridlines>' if grid else '') +
                f'<c:numFmt formatCode="{X(fmt)}" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/>' + (sppr(None, line) if line else '<c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>') +
                txpr(a.get('size', 28), a.get('color', '#48607F')) + f'<c:crossAx val="{cross}"/><c:crosses val="autoZero"/><c:crossBetween val="midCat"/>' + (f'<c:majorUnit val="{unit}"/>' if unit else '') + '</c:valAx>')
    body = (f'<c:bubbleChart><c:varyColors val="0"/>{S}<c:bubble3D val="0"/><c:bubbleScale val="{scale}"/><c:showNegBubbles val="0"/><c:sizeRepresents val="area"/><c:axId val="111"/><c:axId val="222"/></c:bubbleChart>' +
            vax(111, 222, 'b', a['xmin'], a['xmax'], not a.get('xshow'), a.get('xunit'), a.get('xfmt', 'General'), a.get('xline'), a.get('xgrid')) +
            vax(222, 111, 'l', a['ymin'], a['ymax'], not a.get('yshow'), a.get('yunit'), a.get('yfmt', 'General'), a.get('yline'), a.get('ygrid')))
    return space(plot, body), rows

def dumbbell(cats, series, plot, ax, link):
    """两组点：series = [前, 后]，每组 dict(name, vals, marker=dict(size, fill), labels)；link = (色, 粗) 两点之间的线"""
    n = len(cats); S = ''
    for i, s in enumerate(series):
        m = s['marker']
        S += head(i, s['name']) + '<c:spPr><a:ln w="19050"><a:noFill/></a:ln></c:spPr>' + f'<c:marker><c:symbol val="circle"/><c:size val="{m["size"]}"/>{sppr(m["fill"])}</c:marker>' + \
             dlbls(s.get('labels')) + f'<c:cat>{strref(ref(0, 2, n + 1), cats)}</c:cat><c:val>{numref(ref(i + 1, 2, n + 1), s["vals"])}</c:val><c:smooth val="0"/></c:ser>'
    body = (f'<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>{S}<c:hiLowLines>{sppr(None, (link[0], link[1], True))}</c:hiLowLines><c:marker val="1"/><c:axId val="111"/><c:axId val="222"/></c:lineChart>' +
            catax(ax, 'b') + valax(ax, 'l'))
    return space(plot, body), table(cats, series)

def lit(vals, fmt='General'):
    return f'<c:numLit><c:formatCode>{X(fmt)}</c:formatCode><c:ptCount val="{len(vals)}"/>' + ''.join(f'<c:pt idx="{k}"><c:v>{v}</c:v></c:pt>' for k, v in enumerate(vals)) + '</c:numLit>'
def dumbbell2(items, heads, plot, ax, scale, link, pics, lab):
    """横着的哑铃：items = [(名字, 前, 后)]，从上往下排。一项一组（组名 = 名字），三个点：
    0 改进前（贴图 pics[0]，左边标数）、1 改进后（贴图 pics[1]，右边标数）、2 名字位置（不画，横坐标 = 轴最小值，左边标组名，所以名字都左对齐在轴外）。
    前后之间的线是 0 号点往右的误差线，长度在表格里用公式“后 − 前”算，改了前后两个数线就跟着变。竖坐标、气泡大小是写死的（不在表格里）。
    表格：名字 | 前 | 后 | 名字位置 | 提升（公式）| 0 | 0
    有往回走的（后 < 前，比如投诉率降了）：那一项两个数换边写（小的写左边、大的写右边，都在珠子外侧）；整张图的线改成“谁小从谁往右画”，
    表格后三格换成 MAX(后−前, 0) | MAX(前−后, 0) | 0（线长不会是负数，哪个软件打开都一样）。没有往回走的，和原来一字不差。"""
    n = len(items); a = dict(ax); f = a.get('fmt', 'General'); rows = [[''] + list(heads) + ['', '']]; S = ''; back = any(af < b for _, b, af in items)
    def lbl(k, pos, size, color, show, wrap=None):      # wrap='none'：这个标签不折行
        return (f'<c:dLbl><c:idx val="{k}"/><c:numFmt formatCode="{X(f)}" sourceLinked="0"/><c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>' + txpr(size, color, wrap=wrap or 'none')
                + f'<c:dLblPos val="{pos}"/>' + flags(**show) + '</c:dLbl>')
    dpt = lambda k, p: f'<c:dPt><c:idx val="{k}"/><c:invertIfNegative val="0"/><c:bubble3D val="0"/>' + sppr(dict(pic=p)) + '</c:dPt>'
    for i, (nm, b, af) in enumerate(items):
        r = i + 2; y = n - i; dn = af < b; plus = [max(af - b, 0), max(b - af, 0), 0] if back else [af - b, 0, 0]
        rows.append([nm, b, af, a['xmin'], dict(f=f'MAX(C{r}-B{r},0)', v=plus[0]), dict(f=f'MAX(B{r}-C{r},0)', v=plus[1]), 0] if back else [nm, b, af, a['xmin'], dict(f=f'C{r}-B{r}', v=af - b), 0, 0])
        S += (f'<c:ser><c:idx val="{i}"/><c:order val="{i}"/><c:tx>{strref(ref(0, r), [nm])}</c:tx>' + sppr(None) + '<c:invertIfNegative val="0"/>' + dpt(0, pics[0]) + dpt(1, pics[1])
              + '<c:dLbls>' + lbl(0, 'r' if dn else 'l', lab['bsize'], lab['bcolor'], dict(CatName=1)) + lbl(1, 'l' if dn else 'r', lab['asize'], lab['acolor'], dict(CatName=1)) + lbl(2, 'l', lab['nsize'], lab['ncolor'], dict(SerName=1), lab.get('nwrap')) + flags() + '</c:dLbls>'
              + f'<c:errBars><c:errDir val="x"/><c:errBarType val="plus"/><c:errValType val="cust"/><c:noEndCap val="1"/><c:plus>{numref(f"Sheet1!$E${r}:$G${r}", plus)}</c:plus>'
              + sppr(None, (link[0], link[1], True)) + '</c:errBars>'
              + f'<c:xVal>{numref(f"Sheet1!$B${r}:$D${r}", [b, af, a["xmin"]], f)}</c:xVal><c:yVal>{lit([y, y, y])}</c:yVal><c:bubbleSize>{lit([1, 1, 1])}</c:bubbleSize><c:bubble3D val="0"/></c:ser>')
    def vax(axid, cross, pos, mn, mx, hide, unit=None, fm='General'):
        return (f'<c:valAx><c:axId val="{axid}"/><c:scaling><c:orientation val="minMax"/><c:max val="{mx}"/><c:min val="{mn}"/></c:scaling><c:delete val="{1 if hide else 0}"/><c:axPos val="{pos}"/>'
                f'<c:numFmt formatCode="{X(fm)}" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/><c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>'
                + txpr(a.get('size', 28), a.get('color', '#48607F')) + f'<c:crossAx val="{cross}"/><c:crosses val="min"/><c:crossBetween val="midCat"/>' + (f'<c:majorUnit val="{unit}"/>' if unit else '') + '</c:valAx>')
    body = (f'<c:bubbleChart><c:varyColors val="0"/>{S}<c:bubble3D val="0"/><c:bubbleScale val="{scale}"/><c:showNegBubbles val="0"/><c:sizeRepresents val="area"/><c:axId val="111"/><c:axId val="222"/></c:bubbleChart>'
            + vax(111, 222, 'b', a['xmin'], a['xmax'], bool(a.get('hide')), a.get('unit'), f) + vax(222, 111, 'l', 1 - a.get('ypad', 1), n + a.get('ypad', 1), True))      # ax['hide']=True：横轴也不显示（和竖轴一样整根关掉）；ax['ypad']：第一行上面、最后一行下面各留几行（默认 1）
    return space(plot, body), rows

def stack_total(cats, series, total, plot, ax, gap=60):
    """堆积柱，顶上标合计：合计放在表格最后一列（=SUM 公式），用一根看不见的折线只显示标签。改任何一段，柱子和合计都跟着变。"""
    xml, rows = bar(cats, series, plot, ax, grouping='stacked', gap=gap); n = len(cats); k = len(series)
    rows[0].append(total['name'])
    for i in range(n): rows[i + 1].append(dict(f=f'SUM(B{i + 2}:{col(k)}{i + 2})', v=sum(s['vals'][i] for s in series)))
    L = (head(k, total['name']) + '<c:spPr><a:ln><a:noFill/></a:ln></c:spPr><c:marker><c:symbol val="none"/></c:marker>' + dlbls(total['labels'])
         + f'<c:cat>{strref(ref(0, 2, n + 1), cats)}</c:cat><c:val>{numref(ref(k + 1, 2, n + 1), [r[-1]["v"] for r in rows[1:]])}</c:val><c:smooth val="0"/></c:ser>')
    lc = f'<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>{L}<c:marker val="1"/><c:axId val="111"/><c:axId val="222"/></c:lineChart>'
    i = xml.index('<c:catAx>'); return xml[:i] + lc + xml[i:], rows

def lineser(i, s, n, col_=None):
    """一根折线的 <c:ser>：s = dict(name, vals, color, w, dash, shadow, smooth, marker=dict(size, fill, line), dpts=[dict(i, size, fill, line)], labels)"""
    m = s.get('marker')
    return (head(i, s['name']) + sppr(None, (s['color'], s.get('w', 4), True, s.get('dash')), s.get('shadow')) +
            ('<c:marker><c:symbol val="none"/></c:marker>' if not m else f'<c:marker><c:symbol val="circle"/><c:size val="{m["size"]}"/>{sppr(m["fill"], m.get("line"))}</c:marker>') +
            ''.join(f'<c:dPt><c:idx val="{d["i"]}"/><c:marker><c:symbol val="circle"/><c:size val="{d["size"]}"/>{sppr(d["fill"], d.get("line"))}</c:marker><c:bubble3D val="0"/></c:dPt>' for d in s.get('dpts', [])) +
            dlbls(s.get('labels')) + f'<c:cat>{strref(ref(0, 2, n + 1), CATS[0])}</c:cat><c:val>{numref(ref(col_ or i + 1, 2, n + 1), s["vals"], s.get("fmt", "General"))}</c:val><c:smooth val="{1 if s.get("smooth") else 0}"/></c:ser>')
CATS = [[]]
def lines(cats, series, plot, ax, bars=None, ax2=None, gap=60, between=None):
    """折线图（几根都行）。bars = 柱子组（照 bar() 的写法），给了 ax2 时折线画在右边的次坐标轴上（左右两根轴各管各的刻度）。"""
    n = len(cats); CATS[0] = cats; body = ''; k = 0
    if bars:
        xml, _ = bar(cats, bars, plot, ax, gap=gap); i0 = xml.index('<c:barChart>'); i1 = xml.index('</c:barChart>') + len('</c:barChart>'); body += xml[i0:i1]; k = len(bars)
    L = ''.join(lineser(k + j, s, n) for j, s in enumerate(series)); sec = ax2 is not None
    body += f'<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>{L}<c:marker val="1"/>' + ('<c:axId val="333"/><c:axId val="444"/>' if sec else '<c:axId val="111"/><c:axId val="222"/>') + '</c:lineChart>'
    bt = between or ('between' if bars else 'midCat')
    # 有次坐标轴时，主、次两根值轴都不能删（WPS 会把画在“删掉的轴”上的系列挪到留下的那根上），只把刻度字藏起来
    body += catax(ax, 'b') + (valax(dict(ax, hideVals=False), 'l', between=bt).replace('<c:tickLblPos val="nextTo"/>', '<c:tickLblPos val="none"/>') if sec else valax(ax, 'l', between=bt))
    if sec:
        body += ('<c:catAx><c:axId val="333"/><c:scaling><c:orientation val="minMax"/></c:scaling><c:delete val="1"/><c:axPos val="b"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/>'
                 '<c:crossAx val="444"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="100"/><c:noMultiLvlLbl val="0"/></c:catAx>')
        # 次坐标轴不能删（WPS 里删了，折线就退回主坐标轴），改成不显示刻度字
        body += valax(dict(ax2, hideVals=False), 'r', 444, 333).replace('<c:crosses val="autoZero"/>', '<c:crosses val="max"/>').replace('<c:tickLblPos val="nextTo"/>', '<c:tickLblPos val="none"/>')
    return space(plot, body), table(cats, (bars or []) + series)

def rings(names, vals, fills, plot, hole=36, line=None, gap=None, cats=None):
    """同心圆环：一个指标一圈（names[0] 在最里面）。每圈几段：完成、没完成（表格里用公式 = 100 − 完成）、
    给了 gap 再加一段留白（比如 100/3，这样 100% 正好是 3/4 圈，左上角空出来写字）。fills[i] = 各段填充，None = 不填（透出底下的图）。改完成率，圈就跟着变。"""
    k = 3 if gap else 2; zh = LANG[0].startswith('zh'); cats = list(cats or (('完成', '未完成', '留白') if zh else ('Done', 'Remaining', 'Gap'))[:k]); S = ''
    V = [[v, round(100 - v, 4)] + ([gap] if gap else []) for v in vals]
    for i, (nm, vv, fl) in enumerate(zip(names, V, fills)):
        fl = list(fl) + [None] * (k - len(fl))
        S += (head(i, nm) + sppr(None) + ''.join(f'<c:dPt><c:idx val="{j}"/><c:bubble3D val="0"/>{sppr(f_, line)}</c:dPt>' for j, f_ in enumerate(fl)) +
              dlbls(None, pos=False) + f'<c:cat>{strref(ref(0, 2, k + 1), cats)}</c:cat><c:val>{numref(ref(i + 1, 2, k + 1), vv)}</c:val></c:ser>')
    body = f'<c:doughnutChart><c:varyColors val="1"/>{S}<c:firstSliceAng val="0"/><c:holeSize val="{hole}"/></c:doughnutChart>'
    rows = table(cats, [dict(name=nm, vals=vv) for nm, vv in zip(names, V)], {(2, i + 1): f'100-{col(i + 1)}2' for i in range(len(names))})
    return space(plot, body), rows

def shadow(dir=5400000, blur=38100, dist=25400, a=45, color='0A2D64'):
    """线、面的投影。dir：0 往右、5400000 往下、16200000 往上（60000 分之一度）"""
    return f'<a:effectLst><a:outerShdw blurRad="{blur}" dist="{dist}" dir="{dir}" algn="ctr" rotWithShape="0"><a:srgbClr val="{color}"><a:alpha val="{round(a * 1000)}"/></a:srgbClr></a:outerShdw></a:effectLst>'
def layers(cats, series, plot, ax, axlab=None):
    """几层布叠着的面积图（不是堆积：每层都从横轴画到自己的数）。series 从后往前排，每层
    dict(name, vals, fill, line=(色, 粗), shadow=dict(…), marker=dict(size, fill, line), labels, fmt)：面积和它顶边那根线用表格里同一列数，改一个数，布和线一起动。
    axlab = dict(name, size, color, ly, each)：横轴的字不用坐标轴自己的（头尾两个会伸出版心），改用一根看不见的线的数据标签来写（显示类别名），每个字可以单独挪；
    这根线的数全是 0，在表格最后一列。"""
    n = len(cats); k = len(series); A = L = ''
    cat = f'<c:cat>{strref(ref(0, 2, n + 1), cats)}</c:cat>'
    hd = lambda idx, c, name: f'<c:ser><c:idx val="{idx}"/><c:order val="{idx}"/><c:tx>{strref(ref(c, 1), [name])}</c:tx>'
    for i, s in enumerate(series):
        val = f'<c:val>{numref(ref(i + 1, 2, n + 1), s["vals"], s.get("fmt", "General"))}</c:val>'
        A += hd(i, i + 1, s['name']) + sppr(s['fill']) + (picopt('stretch') if isinstance(s['fill'], dict) else '') + dlbls(None) + cat + val + '</c:ser>'
        m = s.get('marker'); c_, w_ = s['line']
        L += (hd(k + i, i + 1, s['name']) + '<c:spPr><a:noFill/>' + ln(c_, w_, True) + (shadow(**s['shadow']) if s.get('shadow') else '') + '</c:spPr>'
              + ('<c:marker><c:symbol val="none"/></c:marker>' if not m else f'<c:marker><c:symbol val="circle"/><c:size val="{m["size"]}"/>{sppr(m["fill"], m.get("line"))}</c:marker>')
              + dlbls(s.get('labels')) + cat + val + '<c:smooth val="0"/></c:ser>')
    rows = table(cats, [dict(name=s['name'], vals=s['vals']) for s in series])
    if axlab:
        z = [ax.get('min') or 0] * n; rows[0].append(axlab['name'])
        for r in rows[1:]: r.append(z[0])
        L += (hd(2 * k, k + 1, axlab['name']) + '<c:spPr><a:ln><a:noFill/></a:ln></c:spPr><c:marker><c:symbol val="none"/></c:marker>'
              + dlbls(dict(size=axlab.get('size', 32), color=axlab.get('color', '#48607F'), pos='b', show=dict(CatName=1), each=axlab.get('each', [])))
              + cat + f'<c:val>{numref(ref(k + 1, 2, n + 1), z)}</c:val><c:smooth val="0"/></c:ser>')
    body = (f'<c:areaChart><c:grouping val="standard"/><c:varyColors val="0"/>{A}<c:axId val="111"/><c:axId val="222"/></c:areaChart>'
            f'<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>{L}<c:marker val="1"/><c:axId val="111"/><c:axId val="222"/></c:lineChart>'
            + catax(dict(ax, hideCats=1) if axlab else ax, 'b') + valax(ax, 'l', between='midCat'))
    return space(plot, body), rows
