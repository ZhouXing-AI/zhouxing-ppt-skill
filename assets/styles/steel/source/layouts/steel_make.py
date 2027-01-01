# -*- coding: utf-8 -*-
"""Turns source/pages.json into the slides of a Steel deck. Checks every field first and says exactly what to change; standard library only.
python3 source/layouts/steel_make.py                       in a deck project: check pages.json without building
python3 source/layouts/steel_make.py --list                every layout and what it is for
python3 source/layouts/steel_make.py --show timeline cover  fields, limits and an example of these layouts"""
import html, json, os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import steel_core as S, steel_a, steel_b, steel_c, steel_d
from steel_core import LAYOUTS, Stop, Ctx
def need(v): return not (v if isinstance(v, str) else v[0]).endswith('?')
def number(c, f, x):
    """1280, 4.6, "1,280" and "42%" are all fine; anything else is refused with a hint."""
    if isinstance(x, bool): c.stop(f'"{f}" must be a number')
    if isinstance(x, (int, float)): return x
    m = re.fullmatch(r'\s*([-−+]?\d[\d,]*(?:\.\d+)?)\s*[%％]?\s*', x) if isinstance(x, str) else None
    if not m: c.stop(f'"{f}" must be a plain number, not {json.dumps(x, ensure_ascii=False)[:40]}; units go into "unit"')
    t = m[1].replace(',', '').replace('−', '-'); return float(t) if '.' in t else int(t)
def text(c, f, x):
    if c.L == 'en' and S.HAN.search(x) and not c.n: return
    if len(x) > 1200: c.stop(f'"{f}" is a whole paragraph ({len(x)} characters); a slide takes a sentence or two')
def check(c, spec, d, at=''):
    if not isinstance(d, dict): c.stop(f'"{at.rstrip(".") or "page"}" must be an object with fields: {", ".join(spec)}')
    for k in d:
        if k not in spec and not (at == '' and k == 'layout'): c.stop(f'unknown field "{at}{k}"'+Ctx.near(k, spec)+f'. This place takes: {", ".join(x+("" if need(v) else " (optional)") for x, v in spec.items())}')
    for k, v in spec.items():
        x = d.get(k); f = at+k
        if isinstance(x, str): d[k] = x = re.sub(r'[ \t\r\u3000]*\n[ \t\r\u3000]*', '\n', x).strip()      # blank text counts as not written
        if x is None or x == '' or x == []:
            if need(v): c.stop(f'"{f}" is missing')
            d.pop(k, None) if x != '' or k not in ('unit', 'gain_unit', 'total_unit') else None; continue
        kind = (v if isinstance(v, str) else v[0]).rstrip('?')
        if kind in ('text', 'art', 'image'):
            if isinstance(x, (int, float)) and not isinstance(x, bool) and kind == 'text': d[k] = x = S.fmt(x, S.decimals([x]))
            if not isinstance(x, str): c.stop(f'"{f}" must be text')
            text(c, f, x)
            if k == 'unit' and len(x) > c.z(6, 16): c.stop(f'"{f}" is "{x[:24]}"; a unit is one short word, up to {c.z(6, 16)} characters')
        elif kind == 'number': d[k] = number(c, f, x)
        elif kind == 'bool':
            if not isinstance(x, bool): c.stop(f'"{f}" must be true or false')
        elif kind == 'numbers':
            if not isinstance(x, list): c.stop(f'"{f}" must be a list of numbers')
            d[k] = [number(c, f'{f}[{i+1}]', y) for i, y in enumerate(x)]
        elif kind == 'obj': check(c, v[1], x, f+'.')
        elif kind in ('list', 'texts', 'texts*'):
            if not isinstance(x, list): c.stop(f'"{f}" must be a list')
            if kind != 'texts*' and not v[1] <= len(x) <= v[2]: c.stop(f'"{f}" has {len(x)} entries; this layout takes {v[1]}{"" if v[1] == v[2] else "–%d" % v[2]}. '+('Keep the most important ones, or split the page into two.' if len(x) > v[2] else 'Add more, or pick another layout.'))
            for i, y in enumerate(x):
                if kind == 'list': check(c, v[3], y, f'{f}[{i+1}].'); continue
                if isinstance(y, (int, float)) and not isinstance(y, bool): x[i] = y = S.fmt(y, S.decimals([y]))
                if not isinstance(y, str): c.stop(f'"{f}[{i+1}]" must be text')
                if not y.strip(): c.stop(f'"{f}[{i+1}]" is empty; write something, "–" for nothing, or remove it')
                x[i] = y.strip(); text(c, f'{f}[{i+1}]', y)
COIN = {'$': ('美元', 'USD'), '€': ('欧元', 'EUR'), '£': ('英镑', 'GBP'), '¥': ('元', 'CNY'), '￥': ('元', 'CNY')}
BEHIND = {'results-chart', 'before-after-chart', 'resource-allocation', 'response-trend', 'demand-ranking', 'cohort-funnel', 'improvement-waterfall', 'resource-sankey', 'outcome-summary', 'goal-progress', 'kpi-gauges', 'target-bars', 'scale-up', 'x-out-of-y'}      # the unit stands right after the figure
def coin(c, k, p):
    """"$" belongs in front of a figure. Where the figure is text it goes there; where the unit always stands behind the figure it becomes USD (美元)."""
    front = {'one-number': (('value', 'unit'),), 'formula': (('value', 'unit'), ('result', 'result_unit'))}.get(k)
    def walk(d):
        for a, b in front or ():
            u = str(d.get(b) or '')
            if u[:1] in COIN and a in d and str(d[a])[:1] not in COIN: d[a] = u[0]+str(d[a]); d[b] = u[1:].strip(); d[b] or d.pop(b)
        for f in ('unit', 'gain_unit', 'total_unit'):
            u = d.get(f)
            if k in BEHIND and isinstance(u, str) and u[:1] in COIN:
                w, r = COIN[u[0]][0 if c.zh else 1], u[1:].strip(); d[f] = r+w if c.zh else (r+' '+w if r else w); c.notes.append(f'page {c.n} ({k}): the unit "{u}" would stand behind the figure here, so it is written as "{d[f]}"')
        for v in d.values():
            for q in v if isinstance(v, list) else [v]: isinstance(q, dict) and walk(q)
    walk(p)
NOTES = []
def page(p, n, lang, base):
    """One entry of pages.json → (slide HTML, letters of the films it plays)."""
    p = json.loads(json.dumps(p)); k = p.get('layout') if isinstance(p, dict) else None; c = Ctx(lang, n, k or '?', base); c.cls = ''
    if k not in LAYOUTS: c.stop(f'layout "{k}" does not exist'+Ctx.near(k, LAYOUTS)+f'. Layouts: {", ".join(LAYOUTS)}')
    L = LAYOUTS[k]; check(c, L['fields'], p); coin(c, k, p); c.tone = tone = L['tone']; body = L['fn'](c, p); NOTES.extend(c.notes); t = html.escape(S.plain(p['title']).rstrip('。.'))
    cls = 'slide st-key'+('' if k in ('cover', 'statement', 'red-statement', 'customer-quote', 'q-and-a', 'closing') else ' st-inner')+(' st-night' if tone == 'dark' and k != 'statement' else '')+(' '+c.cls if c.cls else '')
    return f'<section class="{cls}" data-title="{t}" data-layout-id="{k}" data-tone="{tone}"{" data-nav-tone=red" if tone == "red" else ""} data-film="{L["film"]}"{" data-still=1" if c.still else ""}>\n{body}\n</section>', [] if c.still else c.films
LAP = {'b-in': ' data-lap="2.4"', 'b-lp': ' data-lap="20"'}      # the ribbon never stops: its two films overlap and change over on the same frame
def render(pages, lang, base='.'):
    out, films, wrong = [], [], []
    for i, p in enumerate(pages):
        try: s, f = page(p, 1+i, lang, base); out.append(s); films += [x for x in f if x not in films]
        except Stop as e: wrong.append(str(e))
    if wrong: raise Stop('\n'.join(wrong)+('\n(Entries are counted from 1: [2] is the second one.)' if any(']' in w for w in wrong) else ''))
    if any(p['layout'] == 'resource-sankey' for p in pages): out += [f'<script type="text/plain" id="steel-{n}">@@zx:b64:source/media/{n}.webp@@</script>' for n in ('rod_st', 'rod_rd', 'rod_barst', 'rod_barrd')]      # the tubes are redrawn when a number changes
    return out+[f'<script type="text/plain" id="steel-film-{f}-{k}"{LAP.get(f+"-"+k, "")}>@@zx:b64:source/media/{f}_{k}.mp4@@</script>' for f in films for k in ('in', 'lp')]
def styles(used):
    """steel.css holds one section per layout; only the sections in use travel into the deck, each with its pictures."""
    css = open(f'{S.HERE}/steel.css', encoding='utf-8').read(); parts = re.split(r'/\* ==== ([\w-]+) ====.*?\*/\n', css); out = [b for k, b in zip(parts[1::2], parts[2::2]) if k == 'all' or k in used]
    return re.sub(r'IM\((\w+)\)', lambda m: f'url(data:image/webp;base64,@@zx:b64:source/media/{m[1]}.webp@@)', ''.join(out))
def load(project):
    try: pages = json.load(open(f'{project}/source/pages.json', encoding='utf-8'))
    except json.JSONDecodeError as e: raise ValueError(f'source/pages.json is not valid JSON: {e}. Inside text, write \\" for a straight quotation mark and \\n for a line break.') from None
    if not isinstance(pages, list) or not pages: raise ValueError('source/pages.json must be a list with one entry per page: [{"layout": "cover", "title": "…"}, …]')
    return pages
def make(project):
    """Called by build_deck.py on every build."""
    project = str(project); meta = json.load(open(f'{project}/deck.json', encoding='utf-8')); pages = load(project)
    del NOTES[:]
    try: slides = render(pages, 'zh' if meta['lang'].startswith('zh') else 'en', f'{project}/source')
    except Stop as e: raise ValueError('source/pages.json needs a change:\n'+str(e)) from None
    for x in dict.fromkeys(NOTES): print('note:', x, file=sys.stderr)
    return {'slides': '\n'.join(slides), 'styles': styles({p['layout'] for p in pages})}
def facts(p):
    """What the program worked out for one page, to hold against the wording of the title."""
    p = json.loads(json.dumps(p)); c = Ctx('en', 1, p['layout'], '.'); check(c, LAYOUTS[p['layout']]['fields'], p); coin(c, p['layout'], p)
    k, it, u = p['layout'], p.get('items') or [], p.get('unit') or ''; u = ' '+u if u[:1].isascii() and u[:1].isalpha() else u; ty = LAYOUTS[k]['fields'].get('items'); num = isinstance(ty, tuple) and len(ty) > 3 and str(ty[3].get('value', '')).startswith('number'); V = [number(Ctx('en', 1, k, '.'), 'value', q['value']) for q in it if 'value' in q] if num else []      # on some pages "value" is a phrase, not a number
    f = lambda x, plus=False: S.fmt(round(x, 2), S.decimals([round(x, 2)]), plus); nm = lambda i: S.plain(it[i]['name']); pct = lambda a, b: f'{(b/a-1)*100:+.0f}%' if a else 'from zero'
    N = lambda q, a: number(Ctx('en', 1, k, '.'), a, q[a]); top = lambda W: W.index(max(W))
    if k == 'results-chart': return f'{nm(0)} → {nm(-1)}: {f(V[-1]-V[0], True)}{" points" if u in ("%", "％") else u} ({pct(V[0], V[-1])}); highest {nm(top(V))} {f(max(V))}{u}'
    if k == 'response-trend': return f'{nm(0)} → {nm(-1)}: {f(V[0])} → {f(V[-1])}{u} ({pct(V[0], V[-1])}); highest {nm(top(V))}, lowest {nm(V.index(min(V)))}'
    if k == 'resource-allocation': return f'total {f(sum(V))}{u}; '+', '.join(f'{nm(i)} {v/sum(V)*100:.1f}%' for i, v in enumerate(V))
    if k == 'monthly-chart': i = next((j for j, q in enumerate(it) if q.get('pick')), top(V)); m = sum(V)/len(V); return f'highest {nm(top(V))} {f(max(V))}{u}, lowest {nm(V.index(min(V)))} {f(min(V))}{u}; average {f(m)}; {nm(i)} is {f((V[i]/m-1)*100, True)}% against the average; total {f(sum(V))}{u}'
    if k == 'goal-progress': v, g = N(p, 'value'), N(p, 'goal'); return f'{f(v)} of {f(g)}{u} = {v/g*100:.1f}%; '+(f'{f(g-v)}{u} still to go' if v < g else f'{f(v-g)}{u} beyond the goal' if v > g else 'goal reached')
    if k == 'share-chart': V = [N(q, 'value') for q in p['items']]; return ', '.join(f'{q["name"]} {f(v)} = {v/sum(V)*100:.0f}%' for q, v in zip(p['items'], V))+f'; total {f(sum(V))}'
    if k == 'dumbbell-chart': g = [N(q, 'after')-N(q, 'before') for q in it]; return '; '.join(f'{nm(i)} {f(x, True)}{u}' for i, x in enumerate(g))+f'; rose: {sum(x > 0 for x in g)} of {len(g)}; largest rise {nm(top(g))}'+(f', largest fall {nm(g.index(min(g)))}' if min(g) < 0 else '')
    if k == 'line-chart': V = [N(q, 'value') for q in it]; return f'{nm(0)} {f(V[0])} → {nm(len(V)-1)} {f(V[-1])}{u} = {f(V[-1]-V[0], True)}{u}'+(f' ({(V[-1]-V[0])/V[0]*100:+.0f}%)' if V[0] > 0 else '')+f'; highest {nm(top(V))} {f(max(V))}, lowest {nm(V.index(min(V)))} {f(min(V))}'
    if k == 'x-out-of-y': v, n = N(p, 'value'), N(p, 'total'); return f'{f(v)} of {f(n)}{u} = {v/n*100:.0f}%; {f(n-v)} left'
    if k == 'paired-bars': return '; '.join(f'{nm(i)} {f(N(q, "before"))} → {f(N(q, "after"))}{u}'+(f' ({(N(q, "after")/N(q, "before")-1)*100:+.0f}%)' if N(q, 'before') else '') for i, q in enumerate(it))+f'; total {f(sum(N(q, "before") for q in it))} → {f(sum(N(q, "after") for q in it))}{u}'
    if k == 'stacked-columns': A, B = [N(q, 'base') for q in it], [N(q, 'top') for q in it]; return '; '.join(f'{nm(i)} {f(x+y)}{u} ({(y/(x+y) if x+y else 0)*100:.0f}% {p["top_label"]})' for i, (x, y) in enumerate(zip(A, B)))+f'; all together {f(sum(A)+sum(B))}{u}, {sum(B)/max(sum(A)+sum(B), 1e-9)*100:.0f}% {p["top_label"]}'
    if k == 'big-percent': v = N(p, 'value'); return f'{f(v)}% {p["label"]}; the rest is {f(round(100-v, 2))}%'
    if k == 'mirror-bars': g = [N(q, 'right')-N(q, 'left') for q in it]; j = top([abs(x) for x in g]); return f'{p["right_label"]} minus {p["left_label"]}: '+'; '.join(f'{nm(i)} {f(x, True)}{u}' for i, x in enumerate(g))+f'; widest gap {nm(j)}'
    if k == 'weak-link' and it[0].get('value') is not None: V = [N(q, 'value') for q in it]; j = top(V); return f'total {f(sum(V))}; largest {nm(j)} {f(V[j])}'+(f' = {V[j]/sum(V)*100:.0f}% of the total' if sum(V) else '')
    if k == 'formula':
        g = [float(re.sub(r'[^\d.]', '', q['value']) or 0) for q in it]; o = {'+': lambda a, b: a+b, '-': lambda a, b: a-b, '−': lambda a, b: a-b, '÷': lambda a, b: a/b if b else 0, '/': lambda a, b: a/b if b else 0}; hi = [[g[0], '+']]; mul = lambda t: t not in '+-−'
        for q, x in zip(it[1:], g[1:]): t = str(q['op']).strip(); hi[-1].__setitem__(0, o.get(t, lambda a, b: a*b)(hi[-1][0], x)) if mul(t) else hi.append([x, t])
        v = 0
        for x, t in hi: v = v+x if t == '+' else v-x
        return 'worked out from the figures as written: '+' '.join(f'{q.get("op", "")} {q["value"]}{q.get("unit", "")}'.strip() for q in it)+f' = {v:g} (units not converted); the page says {p["result"]}{p.get("result_unit") or ""}'
    if k == 'checklist': o = [j+1 for j, q in enumerate(it) if q.get('done') is False]; return f'{len(it)-len(o)} of {len(it)} done'+(f'; still open: {", ".join(map(str, o))}' if o else '') if any('done' in q for q in it) else 'no state given: a plain list'
    if k == 'demand-ranking': o = sorted(range(len(V)), key=lambda i: -V[i]); return 'order: '+', '.join(f'{nm(i)} {f(V[i])}{u}' for i in o)
    if k == 'cohort-funnel': loss = [a-b for a, b in zip(V, V[1:])]; i = top(loss); return f'{f(V[-1]/V[0]*100)}% reach the end; largest drop {nm(i)} → {nm(i+1)}: {f(loss[i])}{u}; kept at each step: '+', '.join(f'{b/a*100:.0f}%' if a else '–' for a, b in zip(V, V[1:]))
    if k == 'improvement-waterfall': a = N(p['start'], 'value'); return f'{f(a)} {f(sum(V), True)} = {f(a+sum(V))}{u}; largest step {nm(top([abs(v) for v in V]))}'
    if k == 'before-after-chart': a, b = [sum(N(q, x) for q in it)/len(it) for x in ('before', 'after')]; return f'average {f(a)} → {f(b)} ({f(b-a, True)})'+(' – the page shows your own "overall" instead' if p.get('overall') else '')
    if k == 'capability-radar': g = [N(q, 'target')-N(q, 'now') for q in it]; return f'largest gap {nm(top(g))}: {f(max(g))}'
    if k == 'feedback-distribution': W = [number(Ctx('en', 1, k, '.'), 'values', q['values'][-1]) for q in it]; return f'"{S.plain(p["kinds"][-1])}" is highest for {nm(top(W))}: {f(max(W))}%'
    if k == 'resource-sankey': R = [[number(Ctx('en', 1, k, '.'), 'values', v) for v in q['values']] for q in p['sources']]; return 'from '+', '.join(f'{S.plain(q["name"])} {f(sum(r))}{u}' for q, r in zip(p['sources'], R))+'; to '+', '.join(f'{S.plain(q["name"])} {f(sum(c))}{u}' for q, c in zip(p['to'], zip(*R)))
    if k == 'multi-line': W = [[number(Ctx('en', 1, k, '.'), 'values', v) for v in q['values']] for q in it]; return '; '.join(f'{nm(i)} {f(w[0])} → {f(w[-1])}{u} ({pct(w[0], w[-1])})' for i, w in enumerate(W))+f'; ahead at the end: {nm(top([w[-1] for w in W]))}'
    if k == 'mix-bars': W = [[number(Ctx('en', 1, k, '.'), 'values', v) for v in q['values']] for q in it]; return '; '.join(f'{nm(i)} '+' / '.join(f'{v/sum(w)*100:.0f}%' for v in w) for i, w in enumerate(W))+f'; largest share of {S.plain(p["parts"][0])}: {nm(top([w[0]/sum(w) for w in W]))}'
    if k == 'pareto-chart':
        t, m = 0, 0
        while m < len(V)-1 and t < .795*sum(V): t += V[m]; m += 1
        return f'total {f(sum(V))}{u}; the red ones are the first {m} = {t/sum(V)*100:.0f}%'
    if k == 'histogram': return f'total {f(sum(V))}{u}; highest {nm(top(V))} {f(max(V))} = {max(V)/max(sum(V), 1e-9)*100:.0f}%'
    if k == 'target-bars': return '; '.join(f'{nm(i)} {f(N(q, "value"))} of {f(N(q, "goal"))} = {N(q, "value")/N(q, "goal")*100:.0f}%' for i, q in enumerate(it) if N(q, 'goal'))
    if k == 'kpi-gauges': g = [(i, N(q, 'value')-N(q, 'target')) for i, q in enumerate(it) if q.get('target') is not None]; return '; '.join(f'{nm(i)} {f(x, True)} against its target' for i, x in g)
    if k == 'scatter-plot': X, Y = [N(q, 'x') for q in it], [N(q, 'y') for q in it]; return f'highest {S.plain(p["y_label"])}: {nm(top(Y))} {f(max(Y))}; highest {S.plain(p["x_label"])}: {nm(top(X))} {f(max(X))}'
    if k == 'bill': return f'total {f(sum(V))}{u}; largest {nm(top(V))} = {max(V)/max(sum(V), 1e-9)*100:.0f}%'
    if k == 'scale-up': a, b = N(p['before'], 'value'), N(p['after'], 'value'); return f'{f(a)} → {f(b)}{u} = {b/a:.4g} times' if a > 0 else ''
    if k == 'gantt': C_ = [S.plain(x) for x in p['columns']]; return '; '.join(f'{nm(i)} {C_[int(q["from"])-1]}–{C_[int(q["to"])-1]}' for i, q in enumerate(it))
    if k == 'touchpoint-heatmap': R = [[number(Ctx('en', 1, k, '.'), 'values', v) for v in q['values']] for q in p['rows']]; m = [sum(r)/len(r) for r in R]; return f'row averages: '+', '.join(f'{S.plain(q["name"])} {f(x)}' for q, x in zip(p['rows'], m))
    return ''
if __name__ == '__main__':
    P = os.path.abspath(f'{S.HERE}/../..')
    if '--show' in sys.argv:
        parts = {t.split('`')[1]: '## '+t.strip() for t in ('\n'+open(f'{S.HERE}/steel_fields.md', encoding='utf-8').read()).split('\n## ')[1:]}
        lang = json.load(open(f'{P}/deck.json', encoding='utf-8')).get('lang', 'en') if os.path.isfile(f'{P}/deck.json') else 'zh-CN'; eng = {} if lang.startswith('zh') else json.load(open(f'{S.HERE}/steel_english.json', encoding='utf-8'))
        for k in sys.argv[sys.argv.index('--show')+1:]: print((parts[k]+(f'\nEnglish example:\n\n```json\n{json.dumps(eng[k], ensure_ascii=False)}\n```' if k in eng else '') if k in parts else f'No layout "{k}"'+Ctx.near(k, parts)+'. --list prints all of them.'), end='\n\n')
        sys.exit()
    if '--list' in sys.argv: print('\n'.join(f'{k:22} {L["use"]}' for k, L in LAYOUTS.items())); sys.exit()
    try:
        print(sum(s.startswith('<section') for s in make(P)['slides'].split('\n')), 'pages ok. Worked out by the program – check the titles against it:')
        for i, p in enumerate(load(P)):
            if facts(p): print(f'  {i+1:2} {p["layout"]:22} {facts(p)}')
    except ValueError as e: sys.exit(str(e))
