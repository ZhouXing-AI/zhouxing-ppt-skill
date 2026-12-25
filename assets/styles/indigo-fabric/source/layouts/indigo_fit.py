"""字长了怎么办：每页排好以后再量一遍标题、标题右边的小字和不折行的单行字。
比样稿多出行、撞上右边的小字、跑出右边界时，先把字缩小一点（标题最多缩到约八成，小字最小 30px）；还放不下就停下来，说清楚大约能写多少字。
每个版式的标题、右上小字能占几行，取中英文样稿里多的那个，记在 indigo_fitplan.json（维护时用 measure() 从样稿量出来）。"""
import json, pathlib, re
from indigo_metrics import width
from indigo_schema import PageError

_F = pathlib.Path(__file__).with_name('indigo_fitplan.json')
PLAN = json.loads(_F.read_text()) if _F.exists() else {}
TITLE_CLS = {'yr', 'big', 'nm', 'mo', 'no', 'ti', 'rt', 'wn', 'fx', 'sn', 'sc', 'nu'}      # 用标题字体的类（见 indigo_core.styles）
NUM = r'-?\d+(?:\.\d+)?'
EL = re.compile(rf'<(h1|h2|h3|p|div) class="abs ([^"]*)" style="(left:{NUM}px;top:{NUM}px;(?:width:({NUM})px;|white-space:nowrap;)([^"]*))"( data-title=1)?>(.*?)</\1>', re.S)
OWN = {'badge-columns', 'stat-quilt', 'photo-panes', 'folded-corner', 'hoop-number', 'accordion', 'pinned-notes', 'hanging-list', 'checker-swatches', 'arch-steps', 'screen-zoom', 'ring-layers', 'before-after'}      # 这些版式自己排标题（indigo_k.heading；before-after 是 indigo_a.half_title）
EDGE = 1872          # 单行字最多到这里（画布 1920，右边留 48）


def plain(t):
    return re.sub(r'<[^>]+>', '', t).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&#39;', "'").replace('&nbsp;', ' ')


def tw(t, size, title):
    a, b = ('SongTitle', 'Bodoni') if title else ('SongText', 'BodoniText')
    return sum(width(a if ord(c) > 0x2E80 else b, c) for c in t) * size / 100


def wrap(t, size, w, title):
    """按网页的折法估每行多宽：中文按字断、英文按词断，<br> 强制换行。返回每行的宽度"""
    out = []
    for part in re.split(r'<br\s*/?>', t):
        x = 0
        for tok in re.findall(r'[A-Za-z0-9%¥$€£.,:;\'’\-–()/&+×·]+ ?|\s|.', plain(part)):
            d = tw(tok, size, title); sp = tw(' ', size, title) if tok.endswith(' ') else 0
            if x + d - sp > w and x > 0: out.append(x); x = d if tok.strip() else 0
            else: x += d
        out.append(x)
    return out


def _size(style, default):
    m = re.search(rf'font-size:({NUM})px', style)
    return float(m[1]) if m else default


def _restyle(el, style, **kv):
    for k, v in kv.items():
        k = k.replace('_', '-')
        style = re.sub(rf'(^|;){k}:[^;]*', rf'\g<1>{k}:{v}', style) if re.search(rf'(^|;){k}:', style) else style.rstrip(';') + f';{k}:{v}'
    return el.replace(f'style="{el_style(el)}"', f'style="{style}"', 1)


def el_style(el): return re.search(r'style="([^"]*)"', el)[1]


SMALL = {'wn': 48, 'rt': 120, 'big': 60, 'mo': 40}      # .wn small 之类：大数字里的小单位（见 indigo_core.styles）
def span_w(t, F0, cls, ttl):
    """一行字的宽：里面 <small>/<span> 的部分按它自己的字号量"""
    w = 0; pos = 0
    for m in re.finditer(r'<(small|span)([^>]*)>(.*?)</\1>', t, re.S):
        w += tw(plain(t[pos:m.start()]), F0, ttl)
        f = re.search(rf'font-size:({NUM})px', m[2]); c = re.search(r'class="([^"]*)"', m[2])
        size = float(f[1]) if f else 36 if c and 'gx' in c[1].split() else next((v for k, v in SMALL.items() if k in cls), F0 * .5) if m[1] == 'small' else F0
        w += tw(plain(m[3]), size, ttl and not (c and 'gx' in c[1].split())); pos = m.end()
    return w + tw(plain(t[pos:]), F0, ttl)


def _chars(w, size, lines, lang):
    return max(1, int(w / size * (1.9 if lang == 'en' else 1)) * lines)


def items(html):
    return [dict(el=m[0], tag=m[1], cls=m[2].split(), style=m[3], w=float(m[4]) if m[4] else None, extra=m[5], title=bool(m[6]), text=m[7],
                 x=float(re.match(rf'left:({NUM})', m[3])[1]), y=float(re.search(rf'top:({NUM})', m[3])[1])) for m in EL.finditer(html)]


def head(els):
    """页标题和与它同一排、右对齐的小字"""
    t = next((e for e in els if e['tag'] == 'h2' and e['title']), None)
    if not t: return None, []
    band = [n for n in els if n['tag'] == 'p' and 'sub' in n['cls'] and 'text-align:right' in n['extra'] and n['w'] and abs(n['y'] - t['y']) <= 60 and n['x'] > t['x'] + 200]
    return t, band


def measure(html):
    """样稿这一页：标题几行、右上小字几行（维护时生成 indigo_fitplan.json 用）"""
    t, band = head(items(html))
    r = {}
    if t and t['w']: r['title'] = len(wrap(t['text'], _size(t['extra'], 56), t['w'], True))
    if band: r['note'] = max(len(wrap(n['text'], _size(n['extra'], 36), n['w'], False)) for n in band)
    return r


def fit(html, layout, lang, where):
    if not PLAN: return html
    plan = PLAN.get(layout, {}); rep = {}
    els = items(html); t, band = (None, []) if layout in OWN else head(els)
    if t:
        lim_n = plan.get('note', 1)
        for n in band:      # 右上小字：比样稿多出行就缩，最小 30px（参考信息的下限）
            F0 = _size(n['extra'], 36)
            if len(wrap(n['text'], F0, n['w'], False)) <= lim_n: continue
            F = next((f for f in range(int(F0) - 2, 29, -2) if len(wrap(n['text'], f, n['w'], False)) <= lim_n), None)
            if F is None:
                raise PageError(f'the note at the top right is too long: about {_chars(n["w"], 30, lim_n, lang)} characters fit. Shorten it')
            n['F'] = F; rep[n['el']] = _restyle(n['el'], n['style'], font_size=f'{F}px')
        F0 = _size(t['extra'], 56); W0 = t['w'] or (EDGE - t['x']); lim = plan.get('title', 1) if t['w'] else 1
        room = min([W0] + [n['x'] + n['w'] - max(wrap(n['text'], n.get('F', _size(n['extra'], 36)), n['w'], False)) - 48 - t['x'] for n in band])
        L = wrap(t['text'], F0, W0, True)
        if len(L) > lim or max(L) > room + 1:
            ok = lambda f: (lambda L_: len(L_) <= lim and max(L_) <= room + 1)(wrap(t['text'], f, room, True))
            F = next((f for f in range(int(F0), int(F0 * .8) - 1, -2) if ok(f)), None)
            if F is None:
                raise PageError(f'the title is too long for this layout: about {_chars(room, F0 * .8, lim, lang)} characters fit'
                                f'{" on " + str(lim) + " lines" if lim > 1 else " on one line"}. Shorten it (move the detail into the page), or pick a layout with more room')
            st = re.sub(rf'width:{NUM}px;', f'width:{room:.0f}px;', t['style'], 1) if t['w'] else t['style']
            rep[t['el']] = _restyle(t['el'], st, font_size=f'{F}px')
    for e in els:      # 不折行的单行字：跑出右边就缩，最多缩到八成
        if e['w'] is not None or e['title'] or 'text-align' in e['extra'] or e['el'] in rep or '<br' in e['text']: continue
        F0 = _size(e['extra'], 0)
        if not F0: continue
        ttl = bool(TITLE_CLS & set(e['cls'])) or e['tag'] in ('h1', 'h2')
        s = plain(e['text']); W = lambda f: span_w(e['text'], f, e['cls'], ttl)
        if e['x'] + W(F0) <= EDGE: continue
        room = EDGE - e['x']
        F = next((f for f in range(int(F0), int(F0 * .8) - 1, -1) if W(f) <= room), None)
        if F is None:
            raise PageError(f'"{s[:40]}" is too long: it runs off the right of the slide. About {_chars(room, F0 * .8, 1, lang)} characters fit; shorten it')
        rep[e['el']] = _restyle(e['el'], e['style'], font_size=f'{F}px')
    for a, b in rep.items(): html = html.replace(a, b, 1)
    return html


def one_line(texts, F, w, lo, title=False):
    """一组字都要排成一行、宽不超过 w：放不下就一起缩（最小 lo）。返回字号；缩到 lo 还放不下返回 None"""
    for f in range(int(F), int(lo) - 1, -1):
        if all(tw(plain(t), f, title) <= w for t in texts): return f
    return None


def too_long(what, w, lo, lines=1, lang=None):
    """放不下时的提示：大约能写多少字"""
    from indigo_text import T
    lang = lang or T.get('lang')
    return PageError(f'{what} is too long: about {_chars(w, lo, lines, lang)} characters fit{" on one line" if lines == 1 else f" on {lines} lines"}. Shorten it')


def keep(texts, F, w, lo, what, title=False):
    """one_line，放不下就停下来"""
    f = one_line(texts, F, w, lo, title)
    if f is None: raise too_long(what, w, lo)
    return f


if __name__ == '__main__':      # 加了版式、改了样稿以后重新量：python3 source/layouts/indigo_fit.py（在主题文件夹里运行）
    import sys, indigo_env
    theme = pathlib.Path(__file__).resolve().parents[2]; indigo_env.ROOT = theme
    import indigo_drive
    PLAN.clear(); plan = {}
    for lang, f in (('en', theme / 'source/pages.json'), ('zh', theme / 'locales/zh-CN/source/pages.json')):
        pages = json.loads(f.read_text()) + json.loads(f.with_name('spare-pages.json').read_text())
        for p, h in zip(pages, indigo_drive.build(pages, lang)):
            d = plan.setdefault(p['layout'], {})
            for k, v in ({} if p['layout'] in OWN else measure(h)).items(): d[k] = max(d.get(k, 0), v)
    _F.write_text(json.dumps({k: v for k, v in sorted(plan.items()) if v}, ensure_ascii=False, indent=0, sort_keys=True))
    print('indigo_fitplan.json:', sum(1 for v in plan.values() if v), 'layouts')
