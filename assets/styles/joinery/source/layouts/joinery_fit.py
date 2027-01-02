# -*- coding: utf-8 -*-
"""How much text fits in layouts 30–99. joinery_limits.json was measured in a browser: for every layout, language and number of entries, all texts on the page
were made longer until something became too small, ran into its neighbour, or left its piece of wood. Widths are in em (one Chinese character = 1)."""
import json, os
from joinery_core import HERE, width
LIMITS = json.load(open(f'{HERE}/joinery_limits.json', encoding='utf-8'))
SKIP = ('hot', 'time', 'url', 'code', 'photo', 'art', 'figures')
def em(s): return width(s, 'sans4', 1)
def shape(spec, d, at=''):
    """Number of entries of every list on the page, e.g. 'items5 texts3'. Lists inside entries count with the longest one."""
    o = {}
    for k, f in spec.items():
        if f.kind in ('list', 'texts') and f.lo != f.hi and k not in ('cells', 'hot', 'figures'):
            for x in (d if isinstance(d, list) else [d]):
                if x.get(k): o[k] = max(o.get(k, 0), len(x[k]))
        if f.kind == 'list':
            for x in (d if isinstance(d, list) else [d]):
                for a, b in shape(f.of, x.get(k) or []).items(): o[a] = max(o.get(a, 0), b)
    return o
def key(o): return ' '.join(f'{k}{n}' for k, n in o.items()) or '-'
def texts(spec, d, name='', path=''):
    """Every free text on the page: (field, where it stands, text)."""
    for k, f in spec.items():
        v = d.get(k)
        if v is None or k in SKIP: continue
        if f.kind == 'text': yield name+k, path+k, v
        elif f.kind == 'texts': yield from ((name+k, f'{path}{k}[{i+1}]', x) for i, x in enumerate(v) if isinstance(x, str))
        elif f.kind == 'list':
            for i, x in enumerate(v): yield from texts(f.of, x, f'{name}{k}.', f'{path}{k}[{i+1}].')
def table(k, lang, spec, p):
    """The limits for exactly this many entries; if that number was not measured, the next larger one."""
    T = LIMITS.get(k, {}).get(lang)
    if not T: return None, None
    o = shape(spec, p); s = key(o)
    if s in T: return T[s], o
    def parts(s): return {} if s == '-' else {q.rstrip('0123456789'): int(q[len(q.rstrip('0123456789')):]) for q in s.split()}
    C = [(sum(abs(parts(t).get(a, 0)-n) for a, n in o.items()), t) for t in T if all(parts(t).get(a, 0) >= n for a, n in o.items())] or [(0, list(T)[-1])]
    return T[min(C)[1]], o
JOIN = set('rowboat counter two-chairs weights photo-shelf sliding-door hooks overlap sliders two-crates xylophone yarn-board hundred spools shuttles island card-rack sundial marble-run fork shelf-plan swot toy-house balance letter stalls lattice-table line-up'.split())      # titles here go on one line whenever they fit, even if written with \n
def lines(s): return [q.strip() for q in s.replace('*', '').split('\n') if q.strip()] or ['']
def room(t, field, s):
    """(width this text needs, width there is, longest word, longest word there is room for)"""
    L = lines(s); w = max(map(em, L)); n = len(L)
    lim = t.get(f'{field}/{n}') if f'{field}/1' in t else t.get(field)
    if lim is None and f'{field}/1' in t: return w*n, max(v*int(a.rsplit('/', 1)[1]) for a, v in t.items() if a.startswith(field+'/')), 0, 99
    if f'{field}/1' not in t: w *= n
    word = max(em(q) for q in ' '.join(L).split()) if ' '.join(L).split() else 0
    return w, 999 if lim is None else lim, word, t.get(field+'|word', 99)
def roomier(T, o, field, w):
    """Would this text fit with fewer entries?"""
    for s, t in T.items():
        if s == '-': continue
        m = {q.rstrip('0123456789'): int(q[len(q.rstrip('0123456789')):]) for q in s.split()}
        if all(m.get(a, 0) <= b for a, b in o.items()) and any(m.get(a, 0) < b for a, b in o.items()) and t.get(field, 0) >= w: return True
    return False
def chars(w, zh): return int(w/(1.004 if zh else .53)+1e-6)
def check(c, k, spec, p):
    t, o = table(k, c.L, spec, p)
    if not t: return
    n = ', '.join(f'{b} {a}' for a, b in o.items())
    for field, where, s in texts(spec, p):
        w, lim, word, wl = room(t, field, s); u = 'characters' if c.zh else 'letters'
        if w > lim+.3: c.stop(f'"{where}" is too long: "{" / ".join(lines(s))[:40]}" takes about {chars(w, c.zh)} {u}{" a line" if len(lines(s)) > 1 else ""}, and about {chars(lim, c.zh)} fit here{f" with {n}" if n else ""}. Shorten it'+(', or use fewer entries' if n and '.' in field and roomier(LIMITS[k][c.L], o, field, w) else '')+(' or break it into lines with \\n' if field+'/2' in t and len(lines(s)) == 1 else ''))
        if not c.zh and word > wl+.2: c.stop(f'"{where}" has the word "{max(s.split(), key=len)}", which is too long for this place ({chars(wl, False)} letters at most). Use a shorter word')
NAMES = {'items': '项', 'texts': '行小字', 'paragraphs': '段', 'columns': '列', 'periods': '格时间', 'points': '个点', 'jobs': '件事', 'cells': '格', 'notes': '格备注', 'left_items': '条在左', 'right_items': '条在右'}
def most(k, lang, spec, p):
    """For --show: how many characters fit with few and with many entries."""
    T = LIMITS.get(k, {}).get(lang)
    if not T: return ''
    zh = lang == 'zh'; S = list(T); pick = [S[0]]+([S[len(S)//2]] if len(S) > 4 else [])+([S[-1]] if len(S) > 1 else []); o = []
    for s in pick:
        q = []
        for f, w in T[s].items():
            if f.endswith('|word'): continue
            a, _, n = f.partition('/')
            if n and n != '1' and w < (3.5 if zh else 5): continue      # 这么多行放不下
            q.append(f'`{a}`'+(f' 写 {n} 行时每行' if n and n != '1' else ' 写一行时' if n else '')+f' {min(300, chars(w, zh))}'+(f'（一个词最多 {chars(T[s][a+"|word"], zh)}）' if not zh and T[s].get(a+'|word', 99) < min(9, w-.6) else ''))
        name = '、'.join(f'{d} {NAMES.get(a, a)}' for a, d in ((x.rstrip('0123456789'), x[len(x.rstrip('0123456789')):]) for x in s.split())) if s != '-' else ''
        o.append('- '+(name+'：' if name else '')+'，'.join(q))
    return '\n'.join(o)+('\n\n标题一行放得下时就只写一行，写了 `\\n` 也会并起来。' if k in JOIN else '')+('\n\n（一个汉字算 1，数字和字母约半个）' if zh else '\n\n（单位是字母，空格也算）')
