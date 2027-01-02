# -*- coding: utf-8 -*-
"""Joinery layouts 30–49: agenda, chapter, people, quotes, one big number, pictures, timelines, loops, layers, trade-offs, checklists."""
from joinery_core import *

@layout('folding-ruler', '目录：一把折成蛇形的木尺，一节写一章', 'as-agenda', title=TL, sub=SB, items=F('list', '每一章，从上到下', 3, 8, dict(name=NM, text=TX)))
def folding_ruler(c, p): return scene(c, p, 'as-ruler', ('一把折成蛇形的木尺，一节写一章', 'A wooden folding ruler with one chapter on each part'), rows(p['items'], 'as-chap', lambda q, i: el('b', i+1)+el('h3', q['name'])+el('p', q.get('text'))))

@layout('chapter-number', '章节页：一个比人还高的红漆木数字', 'as-opener', title=TL, sub=SB, number=F('num', '第几章', 1, 12), label=F('text', '木座旁边的小字，不写就是“第 2 章”', opt=True))
def chapter_number(c, p):
    n = whole(c, 'number', p['number']); return scene(c, p, 'as-figure', (f'一个比人还高的红漆木数字 {n}，立在木座上', f'A red wooden number {n} taller than a person, on a wooden base'), el('p', p.get('label') or c.z(f'第 {n} 章', f'Chapter {n}'), ' class="as-nth"'))

@layout('rowboat', '介绍团队：3–8 个木头小人坐在同一条红船上', 'as-crewed', title=TL, sub=SB, items=F('list', '每一个人', 3, 8, dict(name=F('text', '名字'), text=F('text', '做什么', opt=True))))
def rowboat(c, p): return scene(c, p, 'as-crew', (f'一条红色木船，船上坐着 {len(p["items"])} 个木头小人', f'A red wooden boat with {len(p["items"])} wooden people on board'), rows(p['items'], 'as-mate', NT))

@layout('quote-marks', '一句原话：一对木头引号夹着那句话', 'as-quoted', title=F('text', '那句话，写 \\n 断行，不用写引号'), by=F('text', '谁说的', opt=True))
def quote_marks(c, p): return scene(c, p, 'as-marks', ('两个木头直角一左一右，合成一对引号', 'Two wooden corners that form a pair of quotation marks'), el('p', p.get('by'), ' class="as-voice"'))

@layout('counter', '一个大数字：木头计数器，滚筒转到那个数', 'as-counted', title=TL, sub=SB, value=F('num', '那个数，最多 7 位', 0, 9999999), unit=F('text', '单位', opt=True))
def counter(c, p):
    t = raw(p['value']); D = []
    for ch in t: D[-1:] = [D[-1]+ch] if ch == '.' else D[-1:]+[ch]
    return scene(c, p, 'as-counter', (f'一台木头计数器停在 {t}', f'A wooden counter that reads {t}'), '<div class="as-tally">'+''.join(el('b', d) for d in D)+'</div>'+el('p', p.get('unit'), ' class="as-unit"'))

@layout('two-chairs', '一问一答：红椅子和蓝椅子面对面，你一句我一句，2–4 句', 'as-asking', title=TL, sub=SB, items=F('texts', '一句一块木牌，红的先说，轮流来', 2, 4), left=F('text', '红椅子是谁', opt=True), right=F('text', '蓝椅子是谁', opt=True))
def two_chairs(c, p): return scene(c, p, 'as-talk', ('一把红椅子和一把蓝椅子面对面，中间是一问一答的木牌', 'A red chair and a blue chair face each other with speech boards between them'), ''.join(el('p', s, ' class="as-say"') for s in p['items'])+''.join(el('p', p.get(k), ' class="as-who"') for k in ('left', 'right')))

@layout('weights', '2–5 个关键数字：一排木砝码从大到小', 'as-weighty', title=TL, sub=SB, items=F('list', '每个数字，最要紧的放第一个', 2, 5, dict(value=F('text', '数字，如 18、¥399'), unit=F('text', '单位', opt=True), text=F('text', '这个数说明什么', opt=True))))
def weights(c, p): return scene(c, p, 'as-scale37', (joint([q['value']+(q.get('unit') or '')+(q.get('text') or '') for q in p['items']], True), joint([' '.join(filter(None, (q['value'], q.get('unit'), q.get('text')))) for q in p['items']], False)), rows(p['items'], 'as-mass', lambda q, i: big2(q['value'], q.get('unit'))+el('p', q.get('text'))))

@layout('easel', '放一张大图、截图或图纸：木画架夹着它', 'as-framed', title=F('text', '标题，写 \\n 断行，最多四行'), sub=SB, photo=F('photo', '那张图'), alt=F('text', '图里是什么', opt=True))
def easel(c, p): return scene(c, p, 'as-stand', ('一个木画架，红色托条上固定着一块画板', 'A wooden easel with a board held by red clips'), photo(c, 'photo', p['photo'], p.get('alt')))

@layout('photo-shelf', '放 3–6 张图：木格展示架，一格一张', 'as-shelved', title=TL, sub=SB, items=F('list', '每一张', 3, 6, dict(name=F('text', '图下面的名字', opt=True), photo=F('photo', '图'))))
def photo_shelf(c, p): return scene(c, p, 'as-shelf39', ('一个木格展示架，每格立着一张图', 'A wooden shelf with one picture in each bay'), rows(p['items'], 'as-pic39', lambda q, i: photo(c, f'items[{i+1}].photo', q['photo'], q.get('name'))+el('h3', q.get('name'))))

@layout('sliding-door', '两张图前后对比：木推拉门左边是以前，右边是现在', 'as-slid', title=TL, sub=SB, items=F('list', '左边一张，右边一张', 2, 2, dict(name=NM, text=TX, photo=F('photo', '图'))))
def sliding_door(c, p): return scene(c, p, 'as-slide40', ('一扇木推拉门拉到左边，露出右边红框的门洞', 'A wooden sliding door pulled to the left beside an opening with a red frame'), rows(p['items'], 'as-gate', lambda q, i: photo(c, f'items[{i+1}].photo', q['photo'], q['name'], '<i></i>')+NT(q, i)))

@layout('hooks', '3–8 个时间点发生了什么：一排木挂钩，每个挂一块牌子', 'as-hung', title=TL, sub=SB, items=F('list', '每个时间点，从左到右', 3, 8, dict(when=F('text', '大字上面的小字，如 去年', opt=True), value=F('text', '时间，写得短，如 3、Mar、2024'), unit=F('text', '跟在时间后面的小字，如 月、年', opt=True), text=TX)))
def hooks(c, p): return scene(c, p, 'as-pegs41', ('一块长木板上一排木挂钩，每个钩子挂着一块木牌', 'A row of wooden pegs, each with a tag on a string'), rows(p['items'], 'as-day', lambda q, i: el('small', q.get('when'))+big2(q['value'], q.get('unit'))+el('p', q.get('text'))))

@layout('ring', '3–6 步转一圈又回到开头：弯木接成一个圆', 'as-looped', title=TL, sub=SB, core=F('text', '圆心里的话，写 \\n 断成两行', opt=True), items=F('list', '每一步，顺时针', 3, 6, dict(name=NM, text=TX)))
def ring(c, p):
    core = [q.strip() for q in (p.get('core') or '').split('\n') if q.strip()]
    return scene(c, p, 'as-loop42', (f'{len(p["items"])} 段弯木头首尾相接，拼成一个圆圈', f'{len(p["items"])} bent pieces of wood joined into a ring'), (f'<p class="as-core"{ED}>'+''.join(f'<span>{E(q)}</span>' for q in core)+'</p>' if core else '')+rows(p['items'], 'as-turn', lambda q, i: el('b', i+1)+NT(q, i)))

@layout('gears', '3–5 个环节一个带动一个：木齿轮从小到大咬在一起', 'as-geared', title=TL, sub=SB, items=F('list', '从最小的齿轮到最大的红齿轮', 3, 5, dict(name=NM, text=TX)))
def gears(c, p): return scene(c, p, 'as-train43', ('几只木齿轮从小到大咬在一起，一路往右上排，最大的是红色', 'Wooden gears that grow from small to large up to the right; the largest is red'), rows(p['items'], 'as-gear', NT))

@layout('bowls', '从里到外 3–5 层：从上往下看一套木碗，最里面是最要紧的', 'as-nested', title=TL, sub=SB, items=F('list', '从最里面往外', 3, 5, dict(name=NM, text=TX)))
def bowls(c, p): return scene(c, p, 'as-nest44', ('从正上方看一套木碗，最里面一只是红色', 'A nest of wooden bowls seen from above; the inner one is red'), rows(p['items'], 'as-bowl', NT))

@layout('overlap', '2–3 样东西哪里一样、哪里不一样：圆木片叠在一起，叠住的地方是红色', 'as-lapped', title=TL, sub=SB, items=F('list', '每一片', 2, 3, dict(name=NM, texts=F('texts', '只有它有的，一条一行', 1, 3, opt=True))), both=F('list', '叠住的地方写什么', 1, 1, dict(name=NM, texts=F('texts', '大家都有的', 1, 2, opt=True))))
def overlap(c, p): return scene(c, p, 'as-lap45', ('几片圆木片叠在一起，叠住的地方是红色', 'Round wooden discs that overlap; the shared part is red'), rows(p['items'], 'as-set', lambda q, i: el('h3', q['name'])+el('p', '\n'.join(q.get('texts', []))))+rows(p['both'], 'as-both', lambda q, i: el('h3', q['name'])+el('p', '\n'.join(q.get('texts', [])))))

@layout('rainbow', '由基础到顶层 3–6 层：拱形积木一层罩一层', 'as-arched', title=TL, sub=SB, items=F('list', '从最里面的基础往外', 3, 6, dict(name=NM, text=TX)))
def rainbow(c, p): return scene(c, p, 'as-arch46', ('拱形积木一层罩一层，从里到外', 'Arched wooden blocks stacked one over another'), rows(p['items'], 'as-tier', NT))

@layout('float', '看得见的和看不见的：木球浮在水里，一小截露在外面，大半在水下', 'as-afloat', title=TL, sub=SB, above=F('list', '水面上的那一样', 1, 1, dict(name=NM, text=TX)), items=F('list', '水下的，2–5 样', 2, 5, dict(name=NM, text=TX)))
def floating(c, p): return scene(c, p, 'as-float47', ('一只大木球浮在水里，红色的一小截露出水面，大半在水下', 'A big wooden ball floats in water; only its red top shows'), rows(p['above'], 'as-above', NT)+rows(p['items'], 'as-below', NT))

@layout('sliders', '在两头之间怎么取舍：3–6 条木滑槽，旋钮推到哪儿就偏哪儿', 'as-tuned', title=TL, sub=SB, items=F('list', '每一条', 3, 6, dict(left=F('text', '左头叫什么'), right=F('text', '右头叫什么'), value=F('num', '偏向右头多少：0 是全在左头，100 是全在右头', 0, 100), text=F('text', '为什么这样定', opt=True))))
def sliders(c, p): return scene(c, p, 'as-tune48', ('几根带长槽的木条，每根上面一个红色旋钮', 'Wooden slots, each with a red knob pushed to one side'), rows(p['items'], 'as-slider', lambda q, i: el('h3', q['left'])+el('h3', q['right'])+el('p', q.get('text'))+'<div class="as-knob"></div>', lambda q, i: f' style="--v:{raw(q["value"])}"'))

@layout('two-crates', '两种做法逐条对照：左右两只木箱，2–5 条，更好的那边刷成红色', 'as-crated', title=TL, left=F('text', '左箱是哪种做法'), right=F('text', '右箱是哪种做法'), items=F('list', '每一条', 2, 5, dict(name=F('text', '比什么'), left=F('text', '左边怎么样'), right=F('text', '右边怎么样'), better=F('one', '哪边更好；差不多就写 none', of=['left', 'right', 'none']))))
def two_crates(c, p): return scene(c, p, 'as-crate49', ('左右两只敞着盖的木条箱，正面一条横板写一项，更好的那一边是红色', 'Two open crates; each slat compares one point and the better side is red'), f'<div class="as-lids">{el("h3", p["left"])}{el("h3", p["right"])}</div>'+rows(p['items'], 'as-vs', lambda q, i: el('h4', q['name'])+el('p', q['left'], ' class="l"')+el('p', q['right'], ' class="r"'), lambda q, i: {'left': ' data-win="l"', 'right': ' data-win="r"'}.get(q['better'], '')))

@layout('switches', '检查清单：4–8 个木头开关，做完的拨上去露出红漆', 'as-flicked', title=TL, sub=SB, items=F('list', '每一项', 4, 8, dict(name=NM, done=F('one', '做完没有', of=['yes', 'no']))), label=F('text', '右上角“6/8”下面的小字', opt=True))
def switches(c, p):
    I = p['items']; k = sum(q['done'] == 'yes' for q in I); c.facts.update(done=str(k), all=str(len(I)), left=str(len(I)-k))
    return scene(c, p, 'as-flip50', (f'一排木头开关，{len(I)} 个里有 {k} 个拨上去了', f'Wooden switches, {k} of {len(I)} turned on'), f'<div class="as-ratio50">{el("strong", f"{k}/{len(I)}")}{el("p", p.get("label") or c.z("已经做好", "Done"))}</div>'+rows(I, 'as-flip', lambda q, i: el('h3', q['name'])+'<div class="as-tog"></div>', lambda q, i: f' style="--on:{int(q["done"] == "yes")}"'))
