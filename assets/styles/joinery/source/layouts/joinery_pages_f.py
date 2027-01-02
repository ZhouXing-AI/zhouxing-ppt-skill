# -*- coding: utf-8 -*-
"""Joinery layouts 75–99: ideas, value chains, goals, letters, words people said, prices, tables, parts, countdowns, risks, questions, contact."""
import joinery_qr as QR
from joinery_core import *

@layout('mind-tree', '从一个词想开去：树桩写标题，长出 4–8 根树枝，枝头挂叶子木牌', 'as-branched', title=F('text', '写在树桩上，两行，每行 3–6 个字'), sub=F('text', '树桩上的小字', opt=True), items=F('list', '每片叶子', 4, 8, dict(name=NM, text=TX)), hot=F('text', '红叶子是哪片，写名称', opt=True))
def mind_tree(c, p): return scene(c, p, 'as-tree76', ('正中一片树桩，往两边长出树枝，枝头挂着叶子形的木牌', 'A slice of a tree trunk with branches on both sides and leaf-shaped tags'), rows(p['items'], 'as-leaf76', NT, HOT(c.hot('hot', p, p['items'], -1))))

@layout('arrow', '一环接一环，哪一环最多（价值链、各步工时）：大木箭锯成 3–7 段，数最大的那段是红色；厚薄只看得出先后，不按比例', 'as-linked', title=TL, sub=SB, items=F('list', '从左下到右上', 3, 7, dict(name=NM, value=F('text', '数字带单位，如 12 元、¥12；没有数就写两三个字'), text=TX)), total=F('list', '箭头上的合计', 1, 1, dict(name=F('text', '如 一把赚'), value=F('text', '如 115 元')), opt=True), hot=F('text', '不按最大的数，自己指定红的那段，写名称', opt=True))
def arrow(c, p):
    I = p['items']; V_ = [figure(q['value']) for q in I]; s = ''
    if p.get('total'):
        t = figure(p['total'][0]['value']); k = None if None in V_ else r4(sum(V_))
        if t is not None and k is not None and abs(t-k) > 1e-6: c.stop(f'"total" says {p["total"][0]["value"]}, but the parts add up to {num(k)}')
        s = f' data-sum="{raw(t)}"' if t is not None and k is not None else ''
    return scene(c, p, 'as-arrow77', (joint([f'{q["name"]} {q["value"]}' for q in I], True),)*2, rows(I, 'as-link77', lambda q, i: el('h3', q['name'])+el('b', q['value'])+el('p', q.get('text')), HOT(c.hot('hot', p, I, -1)))+rows(p.get('total', []), 'as-goal77', lambda q, i: el('h3', q['name'])+el('b', q['value'])), attrs=s)

@layout('smile', '两头高、中间低（微笑曲线），别的弧形起伏也行：一根弯木条，3–7 处', 'as-smiled', title=TL, sub=SB, items=F('list', '从左到右', 3, 7, dict(name=NM, value=F('text', '数字带单位，如 92%'))), hot=F('texts', '哪几处钉红木钉，写名称；不写就是最高的那处', 1, 3, opt=True))
def smile(c, p):
    I = p['items']; N = [q['name'] for q in I]; H = p.get('hot', [])
    for i, q in enumerate(I):
        if figure(q['value']) is None: c.stop(f'"items[{i+1}].value" is "{q["value"]}"; it needs a number, like 92%')
    for h in H:
        if h not in N: c.stop(f'"hot" has "{h}"'+c.near(h, N)+f'; it must be one of: {", ".join(N)}')
    return scene(c, p, 'as-smile78', (joint([f'{q["name"]} {q["value"]}' for q in I], True),)*2, rows(I, 'as-dip78', lambda q, i: el('b', q['value'])+el('h3', q['name']), lambda q, i: ' data-hot' if q['name'] in H else ''))

@layout('target', '一个目标、1–5 个关键结果（OKR）：木靶上的箭，越靠近红心做得越满', 'as-aimed', title=TL, sub=SB, items=F('list', '每个关键结果', 1, 5, dict(name=F('text', '要做到什么'), value=F('num', '做到了百分之几', 0, 100), text=TX)))
def target(c, p): return scene(c, p, 'as-target79', alt2(c, p['items'], '一个大木靶，箭扎在离红心远近不同的地方', 'A big wooden target with arrows at different distances from the centre', '%'), rows(p['items'], 'as-kr79', lambda q, i: '<i></i>'+el('b', num(q['value'])+'%')+NT(q, i)+'<i></i>'))

@layout('letter', '一段长文、一封信、一个故事：木写字板夹着信纸', 'as-noted', title=TL, paragraphs=F('texts', '一段一条，一共 60–260 个字最好看', 1, 5), sign=F('text', '落款', opt=True))
def letter(c, p): return scene(c, p, 'as-board80', ('一块写字板，红色木夹子夹着一张信纸，旁边放着一支红铅笔', 'A clipboard with a red wooden clip, a letter and a red pencil beside it'), '<div class="as-note80">'+''.join(el('p', t) for t in p['paragraphs'])+el('h3', p.get('sign'), ' class="as-sign80"')+'</div>')

@layout('folding-screen', '2–4 位客户或同事的话：一扇木屏风站满整页，一折写一位', 'as-folded', title=F('text', '写在红色那一折上，两行'), items=F('list', '每个人', 2, 4, dict(text=F('text', '说的话，不用写引号'), name=F('text', '谁说的'), role=F('text', '是什么人', opt=True))))
def folding_screen(c, p): return scene(c, p, 'as-screen81', (f'一扇木屏风，{len(p["items"])} 折上各写着一段话', f'A wooden folding screen with {len(p["items"])} quotes'), rows(p['items'], 'as-leaf81', lambda q, i: el('p', q['text'])+el('h3', q['name'])+el('small', q.get('role'))))

@layout('circled', '一句话占满整页，红铅笔圈出最要紧的几个字', 'as-circled', title=F('text', '那句话，1–4 行，用 \\n 断行；要圈的字放在两个星号中间，如 要看*十年以后*'), by=F('text', '谁说的', opt=True))
def circled(c, p):
    t = p['title']; k = t.count('*')
    if k < 2 or k % 2: c.stop('put the words to circle between two asterisks in "title", for example: 要看*十年以后*')
    if any(q.count('*') % 2 for q in t.split('\n')): c.stop('the circled words must stay on one line; move the \\n outside the asterisks')
    m = re.findall(r'\*([^*]+)\*', t); return scene(c, p, 'as-pen82', (f'一支红铅笔圈出了“{"、".join(m)}”', f'A red pencil circles the words “{", ".join(m)}”'), el('p', p.get('by'), ' class="as-by82"'), title=lambda q: re.sub(r'\*([^*]+)\*', r'<mark>\1</mark>', E(q)))

@layout('portrait', '介绍一个人：一个很大的木头人占满右半页，左边 1–4 条', 'as-known', title=F('text', '名字和身份，写 \\n 断成两行'), sub=SB, items=F('list', '关于 TA 的几件事', 1, 4, dict(value=F('text', '大字，如 214 张'), name=F('text', '说明什么'))), doll=F('num', '用哪个木头人：0 短发、1 丸子头、2 毛线帽和围裙、3 齐耳短发、4 草帽、5 卷发、6 白帽红围巾、7 蓝贝雷帽；样子见主题 previews 里的 dolls.webp', 0, 7, opt=True))
def portrait(c, p): return scene(c, p, 'as-who83', ('一个很大的木头人', 'A very large wooden doll'), rows(p['items'], 'as-fact83', lambda q, i: el('b', q['value'])+el('h3', q['name'])), attrs=f' data-who="{whole(c, "doll", p.get("doll", 2))}"')

@layout('windows', '3–6 个常见问题：蓝木墙上大小不一的木窗，一扇一问一答', 'as-housed', title=TL, items=F('list', '回答长的窗户自动大一点', 3, 6, dict(name=F('text', '问'), text=F('text', '答'))))
def windows(c, p): return scene(c, p, 'as-wall84', (f'一面蓝色木板墙，{len(p["items"])} 扇木窗都打开着', f'A blue wooden wall with {len(p["items"])} open windows'), rows(p['items'], 'as-pane84', NT))

@layout('two-words', '讲清一对词：两大块木头扣在一起，一边一个词', 'as-defined', title=TL, sub=F('text', '解释，两三句', opt=True), items=F('list', '左边一个词，右边一个词', 2, 2, dict(name=F('text', '大字，中文 1–3 个字'), text=F('text', '底下的小字，如读音', opt=True))))
def two_words(c, p): return scene(c, p, 'as-joint85', (f'一蓝一红两大块木头扣在一起，写着“{p["items"][0]["name"]}”和“{p["items"][1]["name"]}”', f'A blue and a red block locked together: {p["items"][0]["name"]} and {p["items"][1]["name"]}'), rows(p['items'], 'as-half85', lambda q, i: el('b', q['name'])+el('small', q.get('text'))))

@layout('fence', '3–6 条约定、禁令或原则：木篱笆从左到右越来越高，一根写一条', 'as-fenced', title=TL, items=F('list', '从左到右', 3, 6, dict(name=F('text', '那一条，大字'), text=TX)))
def fence(c, p): return scene(c, p, 'as-fence86', (f'{len(p["items"])} 根尖顶木条组成的篱笆，越往右越高', f'A picket fence of {len(p["items"])} boards that get taller to the right'), rows(p['items'], 'as-slat86', lambda q, i: '<i></i>'+NT(q, i)))

@layout('stalls', '2–4 个价格方案：木头小摊，推荐的那个最大、站在最前面', 'as-priced', title=TL, items=F('list', '每个方案', 2, 4, dict(name=NM, price=F('text', '价钱，如 399 元'), texts=F('texts', '包含什么，一条一行', 1, 3, opt=True))), hot=F('text', '推荐哪个，写名称；不写就都一样大', opt=True))
def stalls(c, p): return scene(c, p, 'as-stall87', (joint([f'{q["name"]} {q["price"]}' for q in p['items']], True),)*2, rows(p['items'], 'as-plan87', lambda q, i: el('h3', q['name'])+el('b', q['price'])+''.join(el('p', t) for t in q.get('texts', [])), HOT(c.hot('hot', p, p['items'], -1))))

@layout('lattice-table', '一张普通表格，字和数都行：木格窗，2–6 列、2–8 行', 'as-tabled', title=TL, sub=SB, columns=F('texts', '表头', 2, 6), items=F('list', '每一行', 2, 8, dict(cells=F('texts', '这一行的每一格，和表头一样多', 2, 6))), hot=F('text', '哪一行是红色，写它第一格的字', opt=True))
def lattice_table(c, p):
    I = p['items']; n = len(p['columns']); same_length(c, I, 'cells', n, 'columns'); k = c.hot('hot', p, [dict(name=q['cells'][0]) for q in I], -1); row = lambda L, a='': f'<div class="as-row88"{a}>'+''.join(el('p', t) for t in L)+'</div>'
    return scene(c, p, 'as-grid88', ('一扇大木格窗，每个格子里写着表格的一项', 'A wooden lattice window with one table cell in each pane'), row(p['columns'])+''.join(row(q['cells'], ' data-hot' if i == k else '') for i, q in enumerate(I)))

TOOLS = ['mallet', 'saw', 'square', 'plane', 'chisel', 'brush', 'pencil', 'clamp', 'tape', 'drill', 'sand', 'ruler']
@layout('tool-wall', '5–12 样工具或手艺活的物料清单：蓝色工具墙，每样挂在自己的白影子里', 'as-tooled', title=TL, sub=SB, items=F('list', '每一样', 5, 12, dict(tool=F('one', '画哪一件：木槌、手锯、直角尺、刨子、凿子、刷子、铅笔、木夹、卷尺、手摇钻、砂纸、木尺', of=TOOLS), name=NM, text=TX, missing=F('one', 'yes 就只剩白影子，表示被借走了', of=['yes', 'no'], opt=True))))
def tool_wall(c, p): return scene(c, p, 'as-tools89', ('蓝色工具墙上挂着工具，每样都在自己的白影子里', 'A blue tool wall; every tool hangs in front of its own white outline'), rows(p['items'], 'as-tool89', NT, lambda q, i: f' data-tool="{q["tool"]}"'+(' data-out' if q.get('missing') == 'yes' else '')))

PARTS = ['base', 'stem', 'ball', 'ring', 'cup', 'bulb', 'shade']
@layout('lamp-parts', '一件东西由 3–7 块组成：拆散的木台灯沿斜线排开，一块一条说明。讲别的东西时当比喻用', 'as-apart', title=TL, sub=SB, items=F('list', '从左下到右上', 3, 7, dict(part=F('one', '画哪一块：底座、灯杆、圆球、木环、托碗、灯泡、灯罩', of=PARTS), name=NM, text=TX)))
def lamp_parts(c, p): return scene(c, p, 'as-lamp90', ('一盏木台灯沿着斜线拆散，每块写着名字', 'A wooden lamp taken apart along a diagonal, each part with its name'), rows(p['items'], 'as-bit90', NT, lambda q, i: f' data-part="{q["part"]}"'))

DIMS = dict(h='总高', w='总宽', sh='坐高', bh='靠背高', d='总深', ah='扶手高', sw='坐板宽', sd='坐板深')
@layout('blueprint', '尺寸图：只画得出主题这把木椅，内容不是椅子就别用', 'as-drafted', title=TL, sub=F('text', '写清单位', opt=True), items=F('list', '每个尺寸', 3, 8, dict(at=F('one', '量哪里：'+'、'.join(f'{k} {v}' for k, v in DIMS.items()), of=list(DIMS)), value=F('text', '数'), name=F('text', '叫什么'))), notes=F('list', '图签里的几格', 1, 4, dict(name=F('text', '小字'), text=F('text', '大字')), opt=True))
def blueprint(c, p):
    if len({q['at'] for q in p['items']}) < len(p['items']): c.stop('two entries have the same "at"')
    return scene(c, p, 'as-draft91', ('一张图纸：木椅的正面、侧面和从上往下看，标着尺寸', 'A drawing of a wooden chair from the front, the side and above, with its sizes'), rows(p['items'], 'as-dim91', lambda q, i: el('b', q['value'])+el('small', q['name']), lambda q, i: f' data-at="{q["at"]}"')+rows(p.get('notes', []), 'as-note91', lambda q, i: el('small', q['name'])+el('b', q['text'])))

def one_kind(c, I, key, what):
    """Either every entry brings its own picture or none does."""
    k = sum(bool(q.get('art')) for q in I)
    if 0 < k < len(I): c.stop(f'write "art" on all {len(I)} entries or on none; {what} and your own pictures do not mix')
    return k > 0
@layout('line-up', '2–4 款并排比：新旧款、几个型号，推荐的那款更大，规格写在脚下', 'as-lined', title=TL, items=F('list', '从左到右', 2, 4, dict(name=NM, texts=F('texts', '一条一行', 1, 3, opt=True), chair=F('one', '不放自己的图时画哪把椅子：a 原木、b 奶白、c 红靠背蓝坐板、d 蓝靠背红坐板', of=list('abcd'), opt=True), art=F('art', '自己的图，要放就每一款都放', opt=True))), hot=F('text', '推荐哪款，写名称', opt=True))
def line_up(c, p):
    I = p['items']; mine = one_kind(c, I, 'art', 'the theme\'s chairs'); return scene(c, p, 'as-stage92', (f'{len(I)} 款并排站在木台子上', f'{len(I)} models side by side on a wooden stage'), rows(I, 'as-model92', lambda q, i: (own(c, f'items[{i+1}].art', q['art'], q['name']) if mine else '')+el('h3', q['name'])+''.join(el('p', t) for t in q.get('texts', [])), lambda q, i: f' data-chair="{q.get("chair") or "abcd"[i]}"'+(' data-hot' if i == c.hot('hot', p, I, -1) else '')))

TOYS = ['top', 'pot', 'whale', 'bird', 'mush', 'duck']
@layout('plinths', '3–6 件作品、商品或成果摆在高低展台上，最要紧的一件最大、站得最高', 'as-shown', title=TL, sub=SB, items=F('list', '从左到右', 3, 6, dict(name=NM, text=TX, toy=F('one', '不放自己的图时画哪件小木头：陀螺、笔筒、鲸鱼、小鸟、蘑菇、小鸭', of=TOYS, opt=True), art=F('art', '自己的图，要放就每一件都放', opt=True))), hot=F('text', '最大的是哪件，写名称；不写就一样大', opt=True))
def plinths(c, p):
    I = p['items']; mine = one_kind(c, I, 'art', 'the theme\'s toys'); k = c.hot('hot', p, I, -1); return scene(c, p, 'as-plinths93', ('高高低低的木头展台，一台一件', 'Wooden plinths of different heights with one piece on each'), rows(I, 'as-toy93', lambda q, i: (own(c, f'items[{i+1}].art', q['art'], q['name']) if mine else '')+NT(q, i), lambda q, i: f' data-toy="{q.get("toy") or TOYS[i]}"'+(' data-hot' if i == k else '')))

@layout('shavings', '整页大字的过渡页：红底，木刨子推出一条长长的刨花绕过整页', 'as-shaved', title=F('text', '那句话，1–3 行'), sub=F('text', '一句说明', opt=True))
def shavings(c, p): return scene(c, p, 'as-curl94', ('一把蓝色木刨子推出一条长长的刨花，绕过整页', 'A blue wooden plane pushes out one long curl of wood around the page'), '')

@layout('hourglass', '倒计时：木沙漏，上面还剩几颗红木珠就是还剩几天', 'as-dwindled', title=F('text', '什么事，写 \\n 断行，最多三行'), sub=SB, value=F('num', '还剩多少，最多 120', 0, 120), unit=F('text', '数字后面的字，如 天后、天', opt=True), all=F('num', '一共多少：多出来的已经漏到下面；不写就是还没开始漏', 1, 120, opt=True))
def hourglass(c, p):
    v = whole(c, 'value', p['value']); a = whole(c, 'all', p.get('all', max(1, v)))
    if a < v: c.stop(f'"all" is {a}, less than "value" ({v})')
    return scene(c, p, 'as-glass95', (f'一只木沙漏，上面还剩 {v} 颗红木珠', f'A wooden hourglass with {v} red beads left in the top'), f'<div class="as-left95" data-all="{a}">{el("b", num(v))}{el("small", p.get("unit"))}</div>')

@layout('block-tower', '2–5 条风险：很高的叠叠木塔，抽出来的红木头一块写一条', 'as-risky', title=TL, sub=SB, items=F('list', '从上到下', 2, 5, dict(name=F('text', '怕什么'), text=F('text', '怎么办', opt=True))))
def block_tower(c, p): return scene(c, p, 'as-tower96', (f'一座叠叠木塔，{len(p["items"])} 块红木头被抽了出来', f'A tower of wooden blocks with {len(p["items"])} red ones pulled out'), rows(p['items'], 'as-pull96', NT))

@layout('telescope', '近期、中期、远期：木望远镜 2–4 节，越往后越粗，最后一节是红色', 'as-scoped', title=TL, sub=SB, items=F('list', '从近到远', 2, 4, dict(name=F('text', '什么时候'), text=F('text', '做成什么', opt=True))))
def telescope(c, p): return scene(c, p, 'as-scope97', (f'一支 {len(p["items"])} 节的木望远镜架在三脚架上，最粗的那节是红色', f'A wooden telescope with {len(p["items"])} sections on a tripod; the thickest one is red'), rows(p['items'], 'as-tube97', NT))

@layout('question-mark', '向全场提 1–3 个问题：弯木大问号占满左半页', 'as-asked', title=TL, items=F('texts', '每个问题', 1, 3))
def question_mark(c, p): return scene(c, p, 'as-ask98', ('一根弯木做成的大问号，底下的圆点是一颗蓝色木球', 'A large question mark made of bent wood; its dot is a blue wooden ball'), ''.join(f'<div class="as-q98">{el("h3", t)}</div>' for t in p['items']))

@layout('stamp', '联系方式和二维码：木印章刚盖出一个码', 'as-stamped', title=TL, sub=SB, url=F('text', '扫码打开的网址，程序自己画码', opt=True), code=F('photo', '现成的二维码图片（微信群、小程序码这类）', opt=True), under=F('text', '码底下的一句话', opt=True), items=F('list', '左下角的地址、时间、电话', 1, 4, dict(name=F('text', '小标题', opt=True), text=F('text', '内容')), opt=True))
def stamp(c, p):
    if bool(p.get('url')) == bool(p.get('code')): c.stop('write either "url" (the page draws the code) or "code" (a picture of the code), one of them')
    if p.get('url'):
        try: R = QR.matrix(p['url'])
        except Exception: c.stop(f'"url" is too long for a code ({len(p["url"].encode())} bytes); use a short link')
        n = len(R); s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n*20}" height="{n*20}" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h{n}v{n}H0z"/><path fill="#2B2623" d="'+''.join(f'M{x} {y}h1v1h-1z' for y, a in enumerate(R) for x, b in enumerate(a) if b)+'"/></svg>'; src = 'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
    else: src = c.photo('code', p['code'])[0]
    return scene(c, p, 'as-stamp99', ('一枚红把手的木印章刚从纸上抬起来，纸上印好了一个二维码', 'A wooden stamp with a red handle has just left a QR code on the paper'), f'<img class="as-code99" src="{src}" alt="{c.z("二维码", "QR code")}">'+el('p', p.get('under'), ' class="as-under99"')+rows(p.get('items', []), 'as-info99', lambda q, i: el('h3', q.get('name'))+el('p', q['text'])))

@layout('packing-crate', '谢谢、寄出去、交付：木条箱装好了零件，正面钉着收件标签', 'as-sent', title=F('text', '一行大字，居中'), sub=F('text', '一句话', opt=True), label=F('list', '箱子上的标签', 1, 1, dict(name=F('text', '大字，如 收件人：你'), text=TX)))
def packing_crate(c, p): return scene(c, p, 'as-crate100', ('一只木条箱装着拆开的椅子零件，正面钉着收件标签', 'A slatted crate packed with chair parts and a label on the front'), rows(p['label'], 'as-label100', NT))
