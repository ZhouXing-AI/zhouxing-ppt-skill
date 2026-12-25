"""100 页计划第一批（12-17）——备选封面两种、备选目录两种、会议议程、联系方式、团队照片墙、人物画像、满版照片、合作伙伴标志墙；
第 2–4 章过渡页各换一种排法（第 1 章不动）。文案在 indigo_text（键名见 pages()），照片来源见 licenses/Photos-Pexels.txt。"""
import math, re
from indigo_base import P
from indigo_text import T
from indigo_a import INK, MUT, RED, BG, em, fit, BGI
from indigo_b import tw, deco, ORDER
from indigo_c import nlines
LINE = '#C9D6E6'
L = lambda zh, en: en if T['lang'] == 'en' else zh          # 图片说明直接按语言写


def PIC(k, x, y, w, h, alt='', r='', cls='abs reveal'):
    """图片：object-fit:cover 裁切；r 是圆角（'50%' 是圆）。导出 PPTX 时圆角、圆形都保留，在 WPS 里右键换图，形状不变。"""
    st = f'left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;object-fit:cover' + (f';border-radius:{r}' if r else '')
    return f'<img class="{cls}" style="{st}" src="{{{{{k}}}}}" alt="{alt}">'


def lines_h(t, size, w, lh):
    """一段字（可带 <br>）排出来有多高"""
    return sum(nlines(x, size, w) for x in t.split('<br>')) * size * lh


# ---------- 封面 ----------
def cover_dark(k, title, sub, who):
    """深底大字：夜里一整面丝线铺成的山丘，红线顺着丝线通到山顶；标题居中压在天上。标题按宽度自动缩。"""
    F = min(176 if T['lang'] != 'en' else 160, int(1560 / max(.1, tw(title, 1))))
    s = BGI('b1horizon', L('深蓝夜空下，一整面丝线铺成的山丘，一根红线顺着丝线通到山顶', 'A hill of fine indigo threads under a night-blue sky, one red thread running to the top'))
    y = 190; s += P(0, y, 'reveal', k, 1920, 'p', 'font-size:32px;line-height:1.4;letter-spacing:.24em;text-align:center;color:#9DBBE6')
    y += 74; s += P(0, y, 'reveal', title, 1920, 'h1', f'font-size:{F}px;line-height:1.2;text-align:center;color:#fff' + (';letter-spacing:.06em' if T['lang'] != 'en' else ''))
    y += round(F * 1.2) + 26; s += P(0, y, 'reveal', sub, 1920, 'p', 'font-size:48px;line-height:1.4;text-align:center;color:#DCE8F7')
    y += 96; s += P(0, y, 'reveal', who, 1920, 'p', 'font-size:30px;line-height:1.5;text-align:center;color:#8FAED8')
    return s


def cover_split(k, title, sub, who):
    """左右分屏：右半是照片（右键可换），左半竖着写标题；一根红线从标题下面一直伸进照片里。标题行数按 <br> 和宽度自动算。"""
    zh = T['lang'] != 'en'; F = 136 if zh else 128; w = 760
    s = PIC('c1drying', 960, 0, 960, 1080, L('竹竿上晾着三幅刚染好的靛蓝布', 'Three lengths of freshly dyed indigo cloth drying on a bamboo pole'), cls='abs')      # 12-24 换图：原来那张（b1clips）偏暗偏脏
    s += P(120, 150, 'sub reveal', k, w, 'p', 'font-size:30px;letter-spacing:.12em')
    y = 250; s += P(114, y, 'reveal', title, w + 40, 'h1', f'font-size:{F}px;line-height:1.2')
    y += round(lines_h(title, F, w + 40, 1.2)) + 56
    s += deco(0, 0, 1920, 1080, f'<line x1="120" x2="1240" y1="{y}" y2="{y}" stroke="{RED}" stroke-width="6"/>')
    s += P(120, y + 44, 'reveal', sub, w, 'p', f'font-size:46px;line-height:1.4;color:{INK}')
    s += P(120, 880, 'sub reveal', who, w, 'p', 'font-size:30px;line-height:1.6')
    return s


# ---------- 目录 ----------
CARDS = ['b1card1', 'b1card2', 'b1card3', 'b1card4']
def menu_cards(items, title, red=0, top=236, bottom=1000, gap=28, blue='b1card3'):
    """竖卡片：3–5 章，每章一张竖着的布卡片，都是同一种蓝布（blue）；red 那章用红布（做章节进度时，把它改成正要开始的那章）。
    章名按卡片宽度一起缩，一句话放不下自动换行；底下是大号章号。
    12-24：原来几张卡从本白排到深靛蓝，可几章是并列的，深浅没有含义，改成同一种蓝；想要原来那样传 blue=None。"""
    n = len(items); w = (1680 - gap * (n - 1)) / n; h = bottom - top
    F = fit([a for a, _ in items], w - 80, 52); G = 30 if w > 330 else 28; q = 170 if n < 5 else 150
    blues = iter(CARDS); s = P(120, 84, 'reveal', title, 1300, 'h2')
    for i, (a, b) in enumerate(items):
        x = 120 + i * (w + gap); key = 'b1cardr' if i == red else blue or next(blues); light = key == 'b1card1'
        c1, c2 = (INK, MUT) if light else ('#FFFFFF', '#D6E4F6')
        s += PIC(key, x, top, w, h, L('一张竖着的布卡片', 'A tall fabric card'), '18px')
        s += P(round(x + 40), top + 48, 'ti reveal', a, round(w - 80), 'p', f'font-size:{F}px;color:{c1}')
        if b: s += P(round(x + 40), top + 48 + round(F * 1.4) * max(nlines(a_, F, (w - 80) * .97) for a_, _ in items) + 10, 'reveal', b, round(w - 80), 'p', f'font-size:{G}px;line-height:1.5;color:{c2}')
        s += P(round(x + 34), bottom - 40 - q, 'no reveal', f'{i + 1:02d}', None, 'p', f'font-size:{q}px;line-height:{q}px;color:{c1}')
    return s


def menu_list(items, word, page, top=236, bottom=1000, pw=520):
    """大字列表：最左边一条满高竖幅照片（络筒机上一排线筒，机架的红留着；右键可换），中间特大“目录”二字（英文一行），
    一根红线竖着隔开，右边一行一章：章号、章名、一句话、从第几页开始（按页面顺序自动算）。行高按章数自动分（3–8 章）。"""
    n = len(items); rh = (bottom - top) / n; zh = T['lang'] != 'en'; xw = pw + 80; xr = xw + (330 if zh else 360); xn = xr + 60; xt = xn + 150; W = 1800 - 200 - xt
    G = 30 if rh >= 120 else 26 if rh >= 105 else 24; sub = any(b for _, b in items)
    F = min(52, int(W / max(em(a) for a, _ in items)), int((rh - 14 - (G * 1.5 + 4 if sub else 0)) / 1.4)); q = min(88, round(rh * .5))      # 章多了（7、8 章）行矮，章名和一句话都缩一号
    s = PIC('b1menuph', 0, 0, pw, 1080, L('纺纱厂络筒机上一排排白色线筒，机架是红的', 'Rows of white yarn cones on a winding machine, its frame painted red'), cls='abs')
    import indigo_fit as FT
    if zh:
        ls = [x for x in re.split(r'<br\s*/?>', word)]; fw = min(250, int((xr - xw - 16) / max(.1, max(FT.tw(FT.plain(x), 1, True) for x in ls))))      # 一行一两个字，栏宽 330
        if fw < 120 or len(ls) * fw * 1.12 > bottom - 130: raise FT.PageError('the big word in the middle is too long: it stands one or two characters a line, at most 6 lines (write "目<br>录"). Shorten it')
    else:
        fw = next((f for f in range(76, 49, -2) if max(FT.tw(x, f, True) for x in FT.plain(word).split() or ['']) <= 340 and len(FT.wrap(word, f, 340, True)) * f * 1.1 <= 600), None)
        if fw is None: raise FT.too_long('the big word in the middle', 340, 50, 4)
    s += (P(xw - 8, 130, 'sc reveal', word, None, 'p', 'font-size:250px;line-height:1.12;letter-spacing:0'.replace('250px', f'{fw}px')) if zh else P(xw, 150, 'sc reveal', word, 340, 'p', 'font-size:76px;line-height:1.1'.replace('76px', f'{fw}px')))
    F = FT.keep([a for a, _ in items], F, W, 26, 'a chapter name', True)
    d = f'<line x1="{xr}" x2="{xr}" y1="{top}" y2="{bottom}" stroke="{RED}" stroke-width="5"/>'
    for i, (a, b) in enumerate(items):
        y = top + i * rh; d += f'<line x1="{xn}" x2="1800" y1="{y + rh:.0f}" y2="{y + rh:.0f}" stroke="{LINE}" stroke-width="2"/>'
        nb = len(FT.wrap(b, G, W, False)) if b else 0      # 一句话折成几行
        if nb > 1 and F * 1.4 + nb * G * 1.5 + 4 > rh - 12: raise FT.too_long('the line under a chapter name', W, G, 1)
        hb = F * 1.4 + (nb * G * 1.5 + 4 if b else 0); yt = y + (rh - hb) / 2
        s += P(xn, round(y + (rh - q * 1.05) / 2), 'no reveal', f'{i + 1:02d}', None, 'p', f'font-size:{q}px;line-height:{round(q * 1.05)}px')
        s += P(xt, round(yt), 'ti reveal', a, W, 'p', f'font-size:{F}px')
        if b: s += P(xt + 2, round(yt + F * 1.4 + 4), 'sub reveal', b, W, 'p', f'font-size:{G}px')
        p = T['_sections'][i] if i < len(T['_sections']) else ''
        if p: s += P(1600, round(y + (rh - 56) / 2), 'nu reveal', page(p), 200, 'p', f'font-size:44px;line-height:56px;text-align:right;color:{MUT}')
    return s + deco(0, 0, 1920, 1080, d)


# ---------- 会议议程 ----------
def agenda(title, place, heads, rows, panel, top=236, bottom=1000):
    """会议议程：左边原生表格（时间、议题、发言人，4–8 行；茶歇灰字，重点那场红字），右边一张深靛蓝布卡写日期。行高按行数自动分。"""
    n = len(rows); hh = 72; rh = min(136, (bottom - top - hh) / n); W = [230, 620, 330]; F = round(min(40, rh * .34))
    def td(c, t, st, r):
        bd = f'border-top:1.5px solid {LINE}' if r else 'border-top:0 none transparent'
        return f'<td style="width:{W[c]}px;{bd};text-align:left;padding:0;{st}">{t}</td>'
    b = ''
    for r, (tm, topic, who, kind) in enumerate(rows):
        col = RED if kind == 'key' else MUT if kind == 'break' else INK
        b += (f'<tr style="height:{rh:.1f}px">' + td(0, f'<span class="nu">{tm}</span>', f'font-size:{F}px;color:{RED if kind == "key" else INK if kind != "break" else MUT}', r)
              + td(1, topic, f'font-size:{F}px;color:{col}', r) + td(2, who, f'font-size:{F - 6}px;color:{"#33496A" if kind != "break" else MUT}', r) + '</tr>')
    th = lambda c, t: f'<th style="width:{W[c]}px;text-align:left;padding:0;color:{MUT};font-size:28px;border-bottom:2px solid {INK}">{t}</th>'
    s = f'<table class="abs tb reveal" style="left:120px;top:{top}px;width:{sum(W)}px"><tr style="height:{hh}px">' + ''.join(th(c, t) for c, t in enumerate(heads)) + f'</tr>{b}</table>'
    m, day, wk, tm = panel; x, w = 1380, 420
    s += PIC('b1card4', x, top, w, bottom - top, L('一张深靛蓝的布卡片', 'A deep indigo fabric card'), '18px')
    import indigo_fit as FT; fm = FT.keep([m], 36, w - 96, 30, 'the month on the date card'); fk = FT.keep([wk], 34, w - 96, 30, 'the day on the date card'); ft = FT.keep([tm], 40, w - 96, 32, 'the time on the date card', True)
    s += P(x + 48, top + 56, 'reveal', m, w - 96, 'p', f'font-size:{fm}px;line-height:1.4;color:#D6E4F6')
    s += P(x + 36, top + 120, 'no reveal', day, None, 'p', 'font-size:300px;line-height:300px;color:#fff')
    s += deco(0, 0, 1920, 1080, f'<line x1="{x + 48}" x2="{x + 168}" y1="{top + 470}" y2="{top + 470}" stroke="{RED}" stroke-width="6"/>')
    s += P(x + 48, top + 506, 'reveal', wk, w - 96, 'p', f'font-size:{fk}px;line-height:1.5;color:#fff')
    s += P(x + 48, top + 562, 'nu reveal', tm, w - 96, 'p', f'font-size:{ft}px;line-height:1.4;color:#fff')
    s += P(x + 48, round(bottom - 52 - lines_h(place, 30, w - 96, 1.5)), 'reveal', place, w - 96, 'p', 'font-size:30px;line-height:1.5;color:#D6E4F6')
    return s


# ---------- 结束·联系方式 ----------
def contact(title, sub, qrs, info, y=400):
    """结束页（带联系方式）：大字居中，1–2 张二维码卡片，一根红线从左到右穿过卡片后面；底下一行电话、邮箱、地址。
    二维码是图片，在 PPTX 里右键“更改图片”换成自己的。"""
    n = len(qrs); cw, ch, gap = 340, 430, 96; x0 = 960 - (n * cw + (n - 1) * gap) / 2
    s = BGI('t4cloth1', L('一幅深靛蓝的布，一根红线横缝过去，从卡片后面穿过', 'Deep indigo cloth with a red running stitch passing behind the cards')) + P(0, 150, 'reveal', title, 1920, 'h1', 'font-size:120px;line-height:1.25;text-align:center;color:#fff')
    s += P(0, 312, 'sub reveal', sub, 1920, 'p', 'font-size:38px;text-align:center;color:#C3D8F2')
    d = ''.join(f'<rect x="{x0 + i * (cw + gap):.0f}" y="{y}" width="{cw}" height="{ch}" rx="6" fill="#FFFFFF"/>' for i in range(n))
    s += deco(0, 0, 1920, 1080, d)
    G = fit([c for _, c in qrs], cw - 40, 30)      # 说明放不下就一起缩小
    for i, (k, cap) in enumerate(qrs):
        x = x0 + i * (cw + gap)
        s += PIC(k, x + 40, y + 40, cw - 80, cw - 80, L('示例二维码，换成你自己的', 'Sample QR code: replace with your own'))
        s += P(round(x), y + cw + 10, 'reveal', cap, cw, 'p', f'font-size:{G}px;line-height:1.5;text-align:center;color:{INK}')
    import indigo_fit as FT; F = FT.keep([info], 30, 1720, 24, 'the contact line')
    s += P(0, 920, 'sub reveal', info, 1920, 'p', f'font-size:{F}px;text-align:center;color:#C3D8F2')
    return s


# ---------- 人 ----------
def wall(title, tr, people, top=236, bottom=1000):
    """团队照片墙：6–12 人，4 列（9–10 人 5 列，11–12 人 6 列），照片下面一行名字 + 职务；第一位（负责人）名字是红的。
    照片高度按行数自动缩，照片都能在 PPTX 里右键换。人像要先统一：头一样大、眼睛在同一高度、头顶不切。"""
    n = len(people); c = 4 if n <= 8 else 5 if n <= 10 else 6; rows = math.ceil(n / c); gx, gy, tx = 36, 40, 78
    w = (1680 - gx * (c - 1)) / c; ph = min(w / 1.384, (bottom - top - gy * (rows - 1)) / rows - tx); F = 40 if c == 4 else 34; G = 28 if c == 4 else 24      # 照片 786×568：抠图后按眼睛对齐、脸一样大
    one = all(tw(nm, F) * 1.08 + 18 + tw(role, G) * 1.1 <= w for nm, role in people)      # 名字 + 职务放得下一行就并排，有一个放不下就全部改成职务在名字下面（名字长短不一也整齐）
    if not one: tx += round(G * 1.4); ph = min(w / 1.384, (bottom - top - gy * (rows - 1)) / rows - tx)
    s = P(120, 84, 'reveal', title, 1100, 'h2') + P(1100, 98, 'sub reveal', tr, 700, 'p', 'text-align:right')
    for i, (nm, role) in enumerate(people):
        r, k = divmod(i, c); x = 120 + k * (w + gx); y = top + r * (ph + tx + gy)
        s += PIC(f'b1team{i % 8 + 1}', x, y, w, ph, L(f'{nm}的照片', f'Photo of {nm}'), '10px')
        s += P(round(x), round(y + ph + 18), 'ti reveal', nm, None, 'p', f'font-size:{F}px;line-height:1.4' + (f';color:{RED}' if i == 0 else ''))
        if one: s += P(round(x + tw(nm, F) * 1.08 + 18), round(y + ph + 18 + F * 1.4 - G * 1.5 - 2), 'sub reveal', role, None, 'p', f'font-size:{G}px')
        else: s += P(round(x), round(y + ph + 18 + F * 1.4), 'sub reveal', role, round(w), 'p', f'font-size:{G}px;line-height:1.4')
    return s


def persona(title, labs, items, top=236, bottom=1000):
    """人物画像：2–3 类客户各一栏——圆头像、称呼和年龄城市、一句原话、想要什么、最烦什么（红点）。栏与栏之间一根细竖线。
    字多了整栏一起缩小（最小到 0.72 倍），直到最长的那一栏放得下。"""
    n = len(items); gap = 72; w = (1680 - gap * (n - 1)) / n; zh = T['lang'] != 'en'
    def lay(k):
        d_ = round(200 * min(1, k * 1.1)); hs = round(150 * k); out = []; yend = 0
        TF = fit([a for a, *_ in items], w - d_ - 62, round(42 * k)) if zh else round(38 * k); Q = round((46 if zh else 40) * k); B = round(36 * k) if zh else round(33 * k)
        ths = [TF * 1.35 * nlines(a, TF, w - d_ - 58) for a, *_ in items]; hq = max(lines_h(q_, Q, w, 1.5) for _, _, q_, *_ in items); hl = [max(sum(round(lines_h(t, B, w - 30, 1.5)) + round(10 * k) for t in it[3 + j]) for it in items) for j in (0, 1)]      # 各栏同一行对齐：按最高的那栏留高
        for i, (tag, meta, quote, want, pain) in enumerate(items):
            x = 120 + i * (w + gap); o = dict(x=x, d=d_, TF=TF, Q=Q, B=B, hs=hs)
            th = ths[i]; o['y0'] = top + hs + 12; o['th'] = th
            y = top + hs + max(d_ * .5, 12 + max(ths) + 45) + round(40 * k); o['yq'] = y; y += round(hq) + round(44 * k); o['ys'] = []
            for j, L_ in enumerate((want, pain)):
                ys = [y]; y += round(56 * k); y2 = y
                for t in L_: ys.append(y2); y2 += round(lines_h(t, B, w - 30, 1.5)) + round(10 * k)
                o['ys'].append(ys); y += hl[j] + round(40 * k)
            out.append(o); yend = max(yend, y - round(40 * k))
        return out, yend
    k = 1.0
    while True:
        out, yend = lay(k)
        if yend <= bottom or k <= .72: break
        k -= .04
    s = P(120, 84, 'reveal', title, 1500, 'h2'); d = ''; heads = ''
    for i, ((tag, meta, quote, want, pain), o) in enumerate(zip(items, out)):
        x, d_, TF, Q, B = o['x'], o['d'], o['TF'], o['Q'], o['B']
        if i: d += f'<line x1="{x - gap / 2:.0f}" x2="{x - gap / 2:.0f}" y1="{top}" y2="{bottom}" stroke="{LINE}" stroke-width="2"/>'
        s += PIC(('fab5', 'fab3', 'fab2')[i % 3], x, top, w, o['hs'], L('一条布样', 'A strip of cloth'), '4px'); d += f'<circle cx="{x + 28 + d_ / 2:.0f}" cy="{top + o["hs"]:.0f}" r="{d_ / 2 + 8:.0f}" fill="{BG}"/>'; heads += PIC(f'b1persona{i + 1}', x + 28, top + o['hs'] - d_ / 2, d_, d_, L(f'{tag}的头像', f'Portrait: {tag}'), '50%')
        s += P(round(x + d_ + 56), round(o['y0']), 'ti reveal', tag, round(w - d_ - 56), 'p', f'font-size:{TF}px;line-height:1.35')
        s += P(round(x + d_ + 58), round(o['y0'] + o['th'] + 2), 'sub reveal', meta, round(w - d_ - 58), 'p', 'font-size:30px')
        s += P(round(x), o['yq'], 'ti reveal', quote, round(w), 'p', f'font-size:{Q}px;line-height:1.5;color:{INK}')
        for j, (lab, L_, ys) in enumerate(zip(labs, (want, pain), o['ys'])):
            s += P(round(x), ys[0], 'reveal', lab, None, 'p', f'font-size:28px;letter-spacing:.12em;color:{RED if j else MUT}')
            for t, y in zip(L_, ys[1:]):
                d += f'<circle cx="{x + 7:.0f}" cy="{y + B * .75:.0f}" r="6" fill="{RED if j else INK}"/>'
                s += P(round(x + 30), y, 'reveal', t, round(w - 30), 'p', f'font-size:{B}px;line-height:1.5;color:{INK}')
    return s + deco(0, 0, 1920, 1080, d) + heads


# ---------- 图片 ----------
def photo(title, cap):
    """满版照片：一整页照片（右键可换），左下角一层往外淡出的深蓝，字写在上面；标题上面一小段红线。字从下往上排，标题行数自动算。"""
    F = 64; h = lines_h(title, F, 1300, 1.35); yb = 1080 - 110 - 46; yt = yb - 30 - h
    s = BGI('c1loom', L('织机上一只缠着靛蓝线的木梭，压在刚织好的深蓝布上', 'A wooden shuttle wound with indigo thread, resting on freshly woven deep blue cloth on a loom'))      # 12-24 换图：原来那张车间照片（b1mill）人和机器挤满了、没有主角
    s += '<img class="bg" src="{{b1shade}}" alt="">'
    s += deco(0, 0, 1920, 1080, f'<line x1="120" x2="240" y1="{yt - 40:.0f}" y2="{yt - 40:.0f}" stroke="{RED}" stroke-width="6"/>')
    s += P(120, round(yt), 'reveal', title, 1300, 'h2', f'font-size:{F}px;line-height:1.35;color:#fff')
    s += P(122, round(yb), 'reveal', cap, 1000, 'p', 'font-size:30px;line-height:1.5;color:#B9CDE8')
    return s


_SZ = {}
def logo_size(n):
    if n not in _SZ:
        from indigo_metrics import image_size; import indigo_env; _SZ[n] = image_size(indigo_env.ROOT / 'source/media' / n)
    return _SZ[n]


def logos(title, tr, names, new, top=236, bottom=1000, gap=20):
    """合作伙伴标志墙：6–24 个标志，3/4/5/6 列自动选；每个标志放在一块浅色方块正中，按“看上去一样大”缩放（面积相同，太宽太高再收），
    不是一样高——长条字标和方形图标放在一起才匀。今年新签的：方块左上角缝一块红色小布标（白字“新签”，里面一圈白色针脚），方块本身换成白底（原来只有一小段红线，不明显）。
    右上角写“今年新签 N 家”，N 自动数。标志都是图片，在 PPTX 里右键换成真的（这里是虚构品牌）。"""
    n = len(names); c = 3 if n <= 6 else 4 if n <= 12 else 5 if n <= 15 else 6; rows = math.ceil(n / c)
    cw = (1680 - gap * (c - 1)) / c; ch = (bottom - top - gap * (rows - 1)) / rows; TA = cw * ch * .24
    tg, tr = tr      # tg：布标上的字；tr：右上角那句，{n} 换成新签几家
    s = P(120, 84, 'reveal', title, 1200, 'h2') + P(1200, 98, 'sub reveal', tr.format(n=len(new)), 600, 'p', 'text-align:right'); d = ''
    TF = 22; tgw = round(tw(tg, TF) * (1.15 if T['lang'] != 'en' else 1.3) + 32); tgh = 40
    en = '-en' if T['lang'] == 'en' else ''; sz = [logo_size(f'b1-logo{i % 12 + 1}{en}.png') for i in range(n)]
    for i, nm in enumerate(names):
        r, k = divmod(i, c); x = 120 + k * (cw + gap); y = top + r * (ch + gap); w0, h0 = sz[i]
        f = min(math.sqrt(TA / (w0 * h0)), cw * .78 / w0, ch * .56 / h0); lw, lh = w0 * f, h0 * f
        d += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="14" fill="{"#FFFFFF" if i in new else "#EDF2F8"}"' + (f' stroke="#F6C9BF" stroke-width="2"' if i in new else '') + '/>'
        if i in new:      # 红色小布标：一块红布，里面一圈白色针脚，白字
            d += f'<rect x="{x + 20:.1f}" y="{y + 20:.1f}" width="{tgw}" height="{tgh}" rx="4" fill="{RED}"/><rect x="{x + 24:.1f}" y="{y + 24:.1f}" width="{tgw - 8}" height="{tgh - 8}" rx="2" fill="none" stroke="#FFFFFF" stroke-opacity=".75" stroke-width="1.4" stroke-dasharray="5 4"/>'
            s += P(round(x + 20), round(y + 20), 'sub', tg, tgw, 'p', f'font-size:{TF}px;line-height:{tgh}px;text-align:center;color:#FFFFFF;letter-spacing:.08em')
        s += PIC(f'b1logo{i % 12 + 1}{en.replace("-", "")}', x + (cw - lw) / 2, y + (ch - lh) / 2, lw, lh, L(f'{nm}的标志（虚构品牌）', f'{nm} logo (fictional brand)'))
    return deco(0, 0, 1920, 1080, d) + s


# ---------- 章节过渡 2–4：同一组丝筒，换三种排法 ----------
TH = 822      # 丝筒图上红线从左边进来的高度（页面像素）
def sect2(k, title, line):
    """左右分屏：左边浅底，右边是丝筒图的右半；红线从左边一路画过来，接上图里的红线。大章号就坐在这根线上。"""
    F = min(112, int(720 / em(title)))
    s = PIC('b1sect2r', 883, 0, 1037, 1080, L('一个丝筒的特写，红线绕在上面', 'Close-up of a thread spool with a red thread wound round it'), cls='abs')
    s += deco(0, 0, 1920, 1080, f'<path d="M0 {TH} C 300 826 640 818 886 805.5" fill="none" stroke="{RED}" stroke-width="9"/>')
    s += P(120, 150, 'sc reveal', title, 740, 'p', f'font-size:{F}px')
    s += P(124, 150 + round(F * 1.3) + 26, 'reveal', line, 700, 'p', f'font-size:38px;line-height:1.5;color:{MUT}')
    s += P(96, TH - 366, 'sn reveal', str(k), None, 'p', f'color:{INK}')
    return s


def sect3(k, title, line):
    """镜像：丝筒在左，字全部靠右对齐。"""
    F = min(128, int(900 / em(title)))
    return (BGI('b1sect3m', L('一个丝筒的特写，红线绕在上面', 'Close-up of a thread spool with a red thread wound round it'))
            + P(1100, 150, 'sn reveal', str(k), 712, 'p', 'text-align:right') + P(900, 596, 'sc reveal', title, 900, 'p', f'font-size:{F}px;text-align:right')
            + (P(900, 884, 'tu reveal', line, 896, 'p', 'font-size:40px;text-align:right') if line else ''))


def sect4(k, title, line):
    """居中对称：丝筒在正中间，左边大章号，右边章名和一句话。"""
    F = min(96, int(430 / em(title))); y = 300
    return (BGI('b1sect4c', L('一个丝筒立在正中间，红线绕在上面', 'A thread spool standing in the centre, a red thread wound round it'))
            + P(150, 190, 'sn reveal', str(k), 400, 'p', 'text-align:left') + P(1360, y + 60, 'sc reveal', title, 440, 'p', f'font-size:{F}px')
            + (P(1362, y + 60 + round(F * 1.3) + 20, 'tu reveal', line, 440, 'p', 'font-size:36px') if line else ''))


def _page_过渡2(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['过渡2'] = sec('章节过渡 2', sect2(*t['section']))
    return d['过渡2']

def _page_过渡3(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['过渡3'] = sec('章节过渡 3', sect3(*t['section']), True)
    return d['过渡3']

def _page_过渡4(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['过渡4'] = sec('章节过渡 4', sect4(*t['section']), True)
    return d['过渡4']

def _page_封面B(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['封面B'] = sec('备选封面 · 深底', cover_dark(*t['cover2']), True)
    return d['封面B']

def _page_封面C(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['封面C'] = sec('备选封面 · 左右分屏', cover_split(*t['cover3']))
    return d['封面C']

def _page_目录B(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['目录B'] = sec('备选目录 · 卡片', menu_cards(M, t['contents']))
    return d['目录B']

def _page_目录C(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['目录C'] = sec('备选目录 · 列表', menu_list(M, *t['menuw']))
    return d['目录C']

def _page_议程(sec):
    t = T
    d = {}
    M = t.get('menu')
    a, b, hs, rows, pn = t['agenda']
    d['议程'] = sec('会议议程', agenda(a, b, hs, rows, pn) + P(120, 84, 'reveal', a, 1200, 'h2'))
    return d['议程']

def _page_联系(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['联系'] = sec('联系方式', contact(*t['contact']), True)
    return d['联系']

def _page_照片墙(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['照片墙'] = sec('团队照片墙', wall(*t['wall']))
    return d['照片墙']

def _page_画像(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['画像'] = sec('人物画像', persona(*t['persona']))
    return d['画像']

def _page_满版照片(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['满版照片'] = sec('满版照片', photo(*t['photo']), True)
    return d['满版照片']

def _page_标志墙(sec):
    t = T
    d = {}
    M = t.get('menu')
    d['标志墙'] = sec('合作伙伴', logos(*t['logos']))
    return d['标志墙']
PAGES = {'过渡2': _page_过渡2, '过渡3': _page_过渡3, '过渡4': _page_过渡4, '封面B': _page_封面B, '封面C': _page_封面C, '目录B': _page_目录B, '目录C': _page_目录C, '议程': _page_议程, '联系': _page_联系, '照片墙': _page_照片墙, '画像': _page_画像, '满版照片': _page_满版照片, '标志墙': _page_标志墙}


MEDIA = dict(b1horizon='b1-horizon.jpg', b1shade='b1-shade.png', b1sect2r='b1-sect2r.jpg', b1sect3m='b1-sect3m.jpg', b1sect4c='b1-sect4c.jpg',
             b1cardr='b1-cardr.jpg', **{f'b1card{i}': f'b1-card{i}.jpg' for i in (1, 2, 3, 4)}, **{f'b1team{i}': f'b1-team{i}.jpg' for i in range(1, 9)},
             **{f'b1persona{i}': f'c1-persona{i}.jpg' for i in (1, 2, 3)}, **{f'b1logo{i}': f'b1-logo{i}.png' for i in range(1, 13)}, **{f'b1logo{i}en': f'b1-logo{i}-en.png' for i in range(1, 13)},
             b1menuph='b1-menuph.jpg', b1qr1='b1-qr1.png', b1qr2='b1-qr2.png', b1qr1en='b1-qr1-en.png', b1qr2en='b1-qr2-en.png')
