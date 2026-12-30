# -*- coding: utf-8 -*-
"""Turns source/pages.json into the slides of a Warm deck. Checks every field first and says exactly what to change; standard library only.
python3 source/layouts/warm_make.py                    in a deck project: check pages.json without building
python3 source/layouts/warm_make.py --list             every layout and what it is for
python3 source/layouts/warm_make.py --show cover ring  fields, limits and an example of these layouts"""
import base64, difflib, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import warm_core as W, warm_tone as tone, warm_a, warm_b, warm_c, warm_d, warm_e, warm_f, warm_g, warm_h, warm_i
from warm_core import LAYOUTS, Stop, Ctx, PAPER, bg
def bad(c, m): c.stop(m)
def check(c, spec, d, at=''):
    if not isinstance(d, dict): c.stop(f'"{at or "page"}" must be an object with fields: {", ".join(spec)}')
    for k in d:
        if k not in spec and not (at == '' and k in ('layout', 'paper')): c.stop(f'unknown field "{at}{k}"'+Ctx.near(k, spec)+f'. This layout takes: {", ".join(x+("" if need(v) else " (optional)") for x, v in spec.items())}')
    for k, v in spec.items():
        x = d.get(k); f = at+k
        if isinstance(x, str) and x != x.strip(' \t\r\n\u3000'): d[k] = x = x.strip(' \t\r\n\u3000')      # blank text counts as not written
        if x is None or x == '' or x == []:
            if need(v): c.stop(f'"{f}" is missing')
            continue
        kind = v if isinstance(v, str) else v[0]; kind = kind.rstrip('?')
        if kind in ('text', 'art', 'file'):
            if isinstance(x, (int, float)) and not isinstance(x, bool) and kind == 'text': d[k] = x = f'{x:,}' if x > 9999 else str(x)
            if not isinstance(x, str): c.stop(f'"{f}" must be text')
            if kind == 'text': glyphs(c, f, x)
            if kind == 'art' and re.search(r'[/.]', x): d[k] = c.own(f, x)
            if k == 'unit' and len(x) > c.z(8, 18): c.stop(f'"{f}" is "{x[:24]}"; a unit is one short word, up to {c.z(8, 18)} characters')
        elif kind == 'one':
            if isinstance(x, int) and not isinstance(x, bool): d[k] = x = str(x)
            if x not in v[1]: c.stop(f'"{f}" is "{x}"'+Ctx.near(x, v[1])+f'; choose one of: {", ".join(v[1])}')
        elif kind in ('list', 'texts'):
            if kind == 'texts' and isinstance(x, str): d[k] = x = [x]
            if not isinstance(x, list): c.stop(f'"{f}" must be a list')
            if not v[1] <= len(x) <= v[2]: c.stop(f'''"{f}" has {len(x)} entries; this layout takes {v[1]}{'' if v[1] == v[2] else '–%d' % v[2]}. '''+('Keep the most important ones, or split the page into two.' if len(x) > v[2] else 'Add more, or pick another layout.'))
            for i, y in enumerate(x):
                if kind == 'list': check(c, v[3], y, f'{f}[{i+1}].')
                elif not isinstance(y, str): c.stop(f'"{f}[{i+1}]" must be text')
                elif not y.strip(): c.stop(f'"{f}[{i+1}]" is empty; write something or remove it')
                else: glyphs(c, f'{f}[{i+1}]', y)
        elif kind == 'cells':
            if not isinstance(x, list) or any(not isinstance(y, (bool, str, int, float)) for y in x): c.stop(f'"{f}" must be a list of true, false or short text')
            d[k] = [y if isinstance(y, bool) else str(y) for y in x]
def need(v): return not (v if isinstance(v, str) else v[0]).endswith('?') and not (isinstance(v, tuple) and v[0] == 'one')
def glyphs(c, f, x):
    if c.L == 'en' and W.HAN.search(x): c.stop(f'"{f}" has Chinese characters, but the English version embeds no Chinese font. Make a new project with create_deck.py --style warm --lang zh-CN instead')
def render(pages, lang, lib, base='.', first=1):
    out, wrong = [], []
    for i, p in enumerate(pages):
        try: out.append(page(p, first+i, lang, lib, base))
        except Stop as e: wrong.append(str(e))
    if wrong: raise Stop('\n'.join(wrong)+('\n(Entries are counted from 1: [2] is the second one.)' if any(']' in w.split(' is ')[0] for w in wrong) else ''))
    return out
def page(p, n, lang, lib, base):
    p = json.loads(json.dumps(p)); k = p.get('layout') if isinstance(p, dict) else None; c = Ctx(lang, n, k or '?', lib, base)
    if k not in LAYOUTS: c.stop(f'layout "{k}" does not exist'+Ctx.near(k, LAYOUTS)+f'. Layouts: {", ".join(LAYOUTS)}')
    L = LAYOUTS[k]; check(c, L['fields'], p); pp = p.get('paper') or L['paper']; dark = PAPER[L['paper']][1]; pool = [q for q, v in PAPER.items() if v[1] == dark]
    if pp not in pool: c.stop(f'"paper" is "{pp}"; this layout takes: {", ".join(pool)}')
    fill, dk, blobs = PAPER[pp]; blobs = W.corners(n, pp, L['small']) if L.get('small') else blobs; body = L['fn'](c, p); t = html.escape(p['title'].replace('\n', '' if lang == 'zh' else ' '))
    return tone.section(f'<section class="slide warm wx wp warm-{k}-page" data-tone="{"dark" if dk else "light"}" data-title="{t}" data-layout-id="{k}">\n{bg(1000+n, fill, *blobs, dark=bool(dk))}{body}\n</section>')      # final colours: see warm_tone.py

def library(project):
    """The artwork library of the project, with every picture as a data URL."""
    out = {}
    for a in json.load(open(f'{project}/graphics/catalog.json', encoding='utf-8'))['assets']:
        f = a['data_url'].split('@@zx:b64:')[1].split('@@')[0]; out[a['id']] = {**a, 'data_url': 'data:image/svg+xml;base64,'+base64.b64encode(open(f'{project}/{f}', 'rb').read()).decode()}
    return out
def make(project):
    """Called by build_deck.py on every build."""
    project = str(project); meta = json.load(open(f'{project}/deck.json', encoding='utf-8'))
    try: pages = json.load(open(f'{project}/source/pages.json', encoding='utf-8'))
    except json.JSONDecodeError as e: raise ValueError(f'source/pages.json is not valid JSON: {e}. Inside text, write \\" for a straight quotation mark and \\n for a line break.') from None
    if not isinstance(pages, list) or not pages: raise ValueError('source/pages.json must be a list with one entry per page: [{"layout": "cover", "title": "…"}, …]')
    try: slides = render(pages, 'zh' if meta['lang'].startswith('zh') else 'en', library(project), f'{project}/source')
    except Stop as e: raise ValueError('source/pages.json needs a change:\n'+str(e)) from None
    return {'slides': '\n'.join(slides), 'styles': ''}
if __name__ == '__main__':
    if '--show' in sys.argv:
        parts = {t.split('`')[1]: '## '+t.strip() for t in ('\n'+open(f'{W.HERE}/warm_fields.md', encoding='utf-8').read()).split('\n## ')[1:]}
        lang = json.load(open(f'{W.HERE}/../../deck.json', encoding='utf-8')).get('lang', 'en'); eng = {} if lang.startswith('zh') else json.load(open(f'{W.HERE}/warm_english.json', encoding='utf-8'))
        for k in sys.argv[sys.argv.index('--show')+1:]: print((parts.get(k) or '')+(f'\nEnglish example:\n\n```json\n{json.dumps(eng[k], ensure_ascii=False)}\n```' if k in parts and k in eng else '') or f'No layout "{k}"'+Ctx.near(k, parts)+'. --list prints all of them.', end='\n\n')
        sys.exit()
    if '--list' in sys.argv: print('\n'.join(f'{k:16} {L["use"]}' for k, L in LAYOUTS.items())); sys.exit()
    try: print(make(os.path.abspath(f'{W.HERE}/../..'))['slides'].count('<section class="slide'), 'pages ok')
    except ValueError as e: sys.exit(str(e))
