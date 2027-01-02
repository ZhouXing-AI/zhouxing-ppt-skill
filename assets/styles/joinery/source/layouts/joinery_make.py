# -*- coding: utf-8 -*-
"""Turns source/pages.json into the slides of a Joinery deck. Checks every field first and says exactly what to change; standard library only.
python3 source/layouts/joinery_make.py                      in a deck project: check pages.json without building
python3 source/layouts/joinery_make.py --list               every layout and what it is for
python3 source/layouts/joinery_make.py --show cover trend   fields, how much text fits and an example of these layouts"""
import copy, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import joinery_core as J, joinery_pages_a, joinery_pages_b, joinery_pages_c, joinery_pages_d, joinery_pages_e, joinery_pages_f
import joinery_fit as FIT
from joinery_core import LAYOUTS, Stop, Ctx, F
ORDER = json.load(open(f'{J.HERE}/joinery_pictures.json', encoding='utf-8'))      # layout → the wooden parts its picture is drawn with

def need(f): return not f.opt
def check(c, spec, d, at=''):
    if not isinstance(d, dict): c.stop(f'"{at.rstrip(".") or "page"}" must be an object with fields: {", ".join(spec)}')
    for k in d:
        if k not in spec and not (at == '' and k in ('layout', 'note')): c.stop(f'unknown field "{at}{k}"'+c.near(k, spec)+f'. This layout takes: {", ".join(x+("" if need(f) else " (optional)") for x, f in spec.items())}')
    for k, f in spec.items():
        x = d.get(k); n = at+k
        if isinstance(x, str): d[k] = x = x.strip(' \t\r\n\u3000')
        if x is None or x == '' or x == []:
            d.pop(k, None)
            if need(f): c.stop(f'"{n}" is missing: {f.doc}')
            continue
        d[k] = value(c, f, x, n)
def value(c, f, x, n):
    if f.kind in ('text', 'art', 'photo', 'one'):
        if isinstance(x, (int, float)) and not isinstance(x, bool): x = J.num(x)
        if not isinstance(x, str): c.stop(f'"{n}" must be text')
        if f.kind == 'one' and x not in f.of: c.stop(f'"{n}" is "{x}"'+c.near(x, f.of)+f'; choose one of: {", ".join(f.of)}')
        if re.search(r'<[a-zA-Z/][^>]*>', x): c.stop(f'"{n}" contains HTML; write plain text (\\n for a line break)')
        return x
    if f.kind == 'num':
        if isinstance(x, str):
            m = re.fullmatch(r'\s*([+\-−–]?)\s*(\d[\d,]*(?:\.\d+)?)\s*[%％]?\s*', x)
            if not m: c.stop(f'"{n}" is "{x}"; write a plain number')
            x = float(m[2].replace(',', ''))*(-1 if m[1] and m[1] != '+' else 1)
        if isinstance(x, bool) or not isinstance(x, (int, float)) or x != x or abs(x) > 1e12: c.stop(f'"{n}" must be a number')
        if f.lo is not None and x < f.lo or f.hi is not None and x > f.hi: c.stop(f'"{n}" is {J.num(x)}; it must be {"" if f.lo is None else "%s or more" % J.num(f.lo) if f.hi is None else "from %s to %s" % (J.num(f.lo), J.num(f.hi))}')
        return x
    if not isinstance(x, list):
        if f.kind == 'texts' and isinstance(x, str): x = [x]
        else: c.stop(f'"{n}" must be a list')
    if f.kind != 'nums' and not f.lo <= len(x) <= f.hi: c.stop(f'"{n}" has {len(x)} entries; this layout takes {f.lo}{"" if f.lo == f.hi else "–%d" % f.hi}. '+('Keep the most important ones, or split the page into two.' if len(x) > f.hi else 'Add more, or pick another layout.'))
    if f.kind == 'list':
        for i, y in enumerate(x): check(c, f.of, y, f'{n}[{i+1}].')
        return x
    g = F('num' if f.kind == 'nums' else 'text', f.doc, f.lo if f.kind == 'nums' else None, f.hi if f.kind == 'nums' else None); out = []
    for i, y in enumerate(x):
        if y is None or y == '': c.stop(f'"{n}[{i+1}]" is empty; write something or remove it')
        out.append(value(c, g, y, f'{n}[{i+1}]'))
    return out

def page(p, n, lang, base, log=None):
    p = copy.deepcopy(p); k = p.get('layout') if isinstance(p, dict) else None; c = Ctx(lang, n, k or '?', base)
    if k not in LAYOUTS: c.stop(f'layout "{k}" does not exist'+c.near(k, LAYOUTS)+f'. Layouts: {", ".join(LAYOUTS)}')
    L = LAYOUTS[k]; check(c, L['fields'], p); FIT.check(c, k, L['fields'], p); body = re.sub(r'style="[^"]*"', lambda m: re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', m[0]), L['fn'](c, p)); t = p['title'].replace('\n', '' if c.zh else ' ').replace('*', '' if k == 'circled' else '*')
    if re.search(r'\{[^{}]{1,30}\}', re.sub(r'<[^>]*>', '', body)): c.stop('a {…} is left on the page; only "sub", "callout" and the fields that say so may use {…}')
    if log is not None: log.append((n, k, t, dict(c.facts), c.notes))
    return f'<section class="slide as-key {L["cls"]}" data-page="{n}" data-title="{J.E(t)}" data-layout-id="{k}" data-tone="light" data-nav-tone="{"brand" if k == "statement" else "light"}">\n {body}\n</section>'
def render(pages, lang, base='.', log=None):
    out, wrong = [], []
    for i, p in enumerate(pages):
        try: out.append(page(p, i+1, lang, base, log))
        except Stop as e: wrong.append(str(e))
    if wrong: raise Stop('\n'.join(wrong)+('\n(Entries are counted from 1: [2] is the second one.)' if any(']' in w for w in wrong) else ''))
    return out
def pictures(pages):
    """Only the wooden parts and films that the layouts in use need."""
    art, film = {}, []
    for k in LAYOUTS:
        P = [p for p in pages if p.get('layout') == k]
        need = ORDER[k].get('art', [])
        if k == 'chapter-number': need = [a for a in need if a[2:] in {str(int(p['number'])) for p in P}]      # only the numerals in use
        if P: art.update(dict.fromkeys(need)); film += ORDER[k].get('film', []) if any(not p.get('art') for p in P) else []
    return ''.join(f'<script type="text/plain" id="as-film-{f}">@@zx:b64:source/media/{f}.mp4@@</script>\n' for f in film)+'<script id="joinery-art">window.JOINERY_ART={'+','.join(f'"{k}":"data:image/webp;base64,@@zx:b64:source/media/{k}.webp@@"' for k in art)+'};</script>'
def load(project):
    try: pages = json.load(open(f'{project}/source/pages.json', encoding='utf-8'))
    except json.JSONDecodeError as e: raise ValueError(f'source/pages.json is not valid JSON: {e}. Inside text, write \\" for a straight quotation mark and \\n for a line break.') from None
    if not isinstance(pages, list) or not pages: raise ValueError('source/pages.json must be a list with one entry per page: [{"layout": "cover", "title": "…"}, …]')
    return pages
def make(project, log=None):
    """Called by build_deck.py on every build."""
    project = str(project); lang = json.load(open(f'{project}/deck.json', encoding='utf-8'))['lang']; pages = load(project)
    try: slides = render(pages, 'zh' if lang.startswith('zh') else 'en', f'{project}/source', log)
    except Stop as e: raise ValueError('source/pages.json needs a change:\n'+str(e)) from None
    return {'slides': '\n'.join(slides), 'styles': pictures(pages)}

# ------------------------------------------------------------------ help for whoever writes the pages
def longest(p, path, lang, base):
    """The longest text that still fits at one place of the example page, found by trying."""
    unit = '木料拼接成型稳固耐用' if lang == 'zh' else 'maker '
    def ok(n):
        q = copy.deepcopy(p); d = q
        for k in path[:-1]: d = d[k]
        old = d[path[-1]]; s = (unit*(n//len(unit)+1))[:n].strip(); s = s.replace(' ', 'e', s.count(' ')-max(0, len(s)//7)) if lang != 'zh' else s
        d[path[-1]] = s
        for k in ('hot',):      # names that are referred to elsewhere follow along
            if q.get(k) == old: q[k] = s
        for r in q.get('items', []) if isinstance(q.get('items'), list) else []:
            if isinstance(r, dict) and r.get('back') == old: r['back'] = s
        for r in q.get('flows', []): r.update({k: s for k in ('source', 'target') if r[k] == old})
        try: page(q, 1, lang, base); return True
        except Stop: return False
    if not ok(2): return None
    a, b = 2, 240
    while a < b:
        m = (a+b+1)//2
        if ok(m): a = m
        else: b = m-1
    return a
def fields(spec, ind=''):
    kinds = {'text': '文字', 'num': '数字', 'nums': '一串数字', 'texts': '一串文字', 'art': '图片路径', 'photo': '图片路径', 'one': '选一个', 'list': '列表'}; o = []
    for k, f in spec.items():
        r = (f' {J.num(f.lo)}–{J.num(f.hi)}' if f.hi is not None else f' ≥{J.num(f.lo)}' if f.lo is not None and f.kind == 'num' else '') if f.kind in ('num', 'nums') else f' {f.lo}–{f.hi} 项' if f.kind in ('texts', 'list') and f.lo != f.hi else f' {f.lo} 项' if f.kind in ('texts', 'list') else f'：{"、".join(f.of)}' if f.kind == 'one' else ''
        o.append(f'{ind}- `{k}`{"（可不写）" if f.opt else ""}：{f.doc}（{kinds[f.kind]}{r}）'); o += fields(f.of, ind+'  ') if f.kind == 'list' else []
    return o
def show(k, lang):
    L = LAYOUTS[k]; ex = json.load(open(f'{J.HERE}/joinery_examples.json', encoding='utf-8')); p = ex[lang][k]; base = f'{J.HERE}/..'; caps = {}
    def walk(d, spec, path, name):
        for q, f in spec.items():
            v = d.get(q) if isinstance(d, dict) else None
            if v is None: continue
            if f.kind == 'text' and q not in ('unit', 'hot', 'back', 'source', 'target', 'x', 'size'): caps.setdefault(name+q, []).append(longest(p, path+[q], lang, base))
            elif f.kind == 'texts': caps.setdefault(name+q, []).extend(longest(p, path+[q, i], lang, base) for i in range(len(v)))
            elif f.kind == 'list': [walk(e, f.of, path+[q, i], name+q+'.') for i, e in enumerate(v)]
    fit = FIT.most(k, lang, L['fields'], p)
    if not fit: walk(p, L['fields'], [], '')
    u = '字' if lang == 'zh' else '个字母'; log = []; page(p, 1, lang, base, log); facts = log[0][3]
    cap = '；'.join(f'`{a}` '+(f'{min(b)}' if min(b) == max(b) else f'{min(b)}–{max(b)}')+f' {u}' for a, b in ((a, [x for x in b if x]) for a, b in caps.items()) if b)
    return f'## `{k}`\n\n{L["use"]}。\n\n'+'\n'.join(fields(L['fields']))+f'\n\n'+(f'最多大约能写：\n\n{fit}\n\n这是放得下的极限，写到一半左右最好看。' if fit else f'照下面这个例子的条数，最多大约：{cap}。条数越多，每项能写的字越少。')+(f'\n\n文字里能用的数（程序算好的）：'+'、'.join(f'`{{{a}}}` = {b}' for a, b in facts.items())+'。' if facts else '')+f'\n\n```json\n{json.dumps(p, ensure_ascii=False)}\n```\n'
if __name__ == '__main__':
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8')
    root = os.path.abspath(f'{J.HERE}/../..'); meta = f'{root}/deck.json'; lang = 'zh' if (json.load(open(meta, encoding='utf-8')).get('lang', 'en') if os.path.isfile(meta) else 'en').startswith('zh') else 'en'
    if '--list' in sys.argv: print('\n'.join(f'{k:16} {L["use"]}' for k, L in LAYOUTS.items())); sys.exit()
    if '--show' in sys.argv:
        for k in sys.argv[sys.argv.index('--show')+1:]: print(show(k, lang) if k in LAYOUTS else f'No layout "{k}"'+Ctx.near(k, LAYOUTS)+'. --list prints all of them.')
        sys.exit()
    log = []
    try: make(root, log)
    except ValueError as e: sys.exit(str(e))
    print(len(log), 'pages ok')
    for n, k, t, facts, notes in log:
        if facts or notes: print(f'  {n:2} {k}: '+', '.join(f'{{{a}}} = {b}' for a, b in facts.items())+''.join(f'  [{x}]' for x in notes))
