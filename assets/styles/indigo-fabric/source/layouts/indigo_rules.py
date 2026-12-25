"""每种版式能放多少、哪些要一样长、哪些写名字（程序换成第几个）。写错就停下来，说清楚第几页、哪个字段、怎么改。
数量范围来自每个版式的设计（底图按数量各画了一张、行距按数量分），超出就排不下或没有对应的图。"""
import json, re
from indigo_schema import PageError

def _get(page, path):
    """'items' → [列表]；'items[].parts' → [(第几条, 列表), …]"""
    if '[].' not in path: return [(None, page.get(path))]
    a, b = path.split('[].', 1)
    return [(i, x.get(b) if isinstance(x, dict) else None) for i, x in enumerate(page.get(a) or [])]
def _where(path, i):
    a, *b = path.split('[].')
    return f'"{a}"' if i is None else f'"{a}" entry {i + 1}, "{b[0]}"'

# 数量：版式 → {字段: (最少, 最多)}
COUNT = {
    'contents': {'items': (2, 6)}, 'contents-cards': {'items': (3, 5)}, 'contents-list': {'items': (3, 8)},
    'profile': {'paragraphs': (1, 3), 'facts': (2, 4)}, 'duties': {'items': (3, 6)}, 'summary': {'items': (2, 5)},
    'dashboard': {'cards': (3, 6), 'months': (3, 12)}, 'prose': {'paragraphs': (1, 4)}, 'history': {'items': (8, 16)},
    'revenue-chart': {'values': (3, 12)}, 'quarter-columns': {'categories': (2, 8), 'series': (2, 2)},
    'bar-line': {'categories': (4, 12), 'groups': (2, 2), 'series': (2, 2)}, 'spool-columns': {'categories': (3, 7)},
    'cumulative-line': {'categories': (3, 12)}, 'stacked-band': {'items': (2, 6)}, 'share-shift': {'categories': (3, 5), 'series': (2, 5)},
    'product-table': {'rows': (6, 12), 'header': (6, 6)}, 'products': {'items': (3, 4)},
    'donut': {'categories': (2, 6), 'notes': (1, 2)}, 'woven-table': {'rows': (3, 7), 'header': (5, 5)},
    'multi-line': {'categories': (4, 8), 'groups': (1, 3), 'series': (2, 5)}, 'multi-area': {'categories': (4, 8), 'groups': (1, 3), 'series': (2, 5)}, 'rank-bars': {'categories': (3, 8)},
    'funnel': {'items': (3, 5)}, 'stair-numbers': {'items': (2, 5)},
    'sankey': {'sources': (2, 5), 'outcomes': (2, 3)}, 'bridge': {'categories': (3, 8)},
    'budget': {'items': (3, 8), 'header': (4, 4), 'legend': (3, 3)}, 'kpi-bars': {'items': (3, 7), 'labels': (1, 1)},
    'rate-rings': {'items': (4, 4)}, 'dot-matrix': {'items': (3, 3)}, 'ring-wins': {'items': (2, 4)},
    'bento': {'items': (5, 9)}, 'points': {'items': (3, 8)}, 'events': {'items': (3, 8)}, 'long-list': {'items': (10, 20)},
    'swatches': {'items': (3, 6)}, 'case': {'facts': (2, 4)}, 'feature': {'paragraphs': (2, 6)},
    'logo-wall': {'names': (6, 24)}, 'likert': {'scale': (4, 4), 'items': (3, 7)}, 'honors': {'items': (2, 4)},
    'photos': {'items': (2, 5)}, 'before-after': {'items': (2, 5), 'labels': (2, 2)}, 'image-story': {'paragraphs': (1, 3), 'facts': (2, 4)},
    'flow': {'items': (3, 6)}, 'cycle': {'items': (3, 5)}, 'hub': {'items': (4, 8)}, 'pins': {'categories': (4, 8)},
    'bubbles': {'items': (3, 10), 'labels': (4, 4)}, 'personas': {'items': (2, 3), 'labels': (2, 2), 'items[].wants': (1, 3), 'items[].pains': (1, 3)},
    'radar': {'axes': (5, 8), 'series': (2, 2), 'notes': (1, 2)}, 'rope-team': {'items': (3, 6)},
    'org': {'groups': (2, 5), 'groups[].members': (1, 4)}, 'layers': {'items': (3, 5), 'items[].parts': (2, 6)},
    'photo-wall': {'people': (6, 12)}, 'self-review': {'items': (2, 4)},
    'strengths-gaps': {'strengths': (1, 4), 'gaps': (1, 4), 'labels': (2, 2)}, 'tangle-fix': {'items': (2, 4)},
    'fishbone': {'items': (3, 6)}, 'dumbbell': {'items': (3, 7), 'labels': (4, 4), 'legend': (2, 2)},
    'screenshot': {'items': (2, 4)}, 'risks': {'items': (2, 4)},
    'risk-matrix': {'items': (4, 8), 'axes': (2, 2), 'rows': (3, 3), 'columns': (3, 3)},
    'versus': {'players': (2, 4), 'items': (3, 7)}, 'swot': {'items': (4, 4), 'items[].points': (2, 3)},
    'venn': {'items': (3, 3)}, 'two-columns': {'columns': (2, 2), 'columns[].paragraphs': (1, 3)},
    'goal': {'items': (1, 4)}, 'motto': {'items': (3, 5)}, 'pyramid': {'items': (3, 5)},
    'quarter-stack': {'categories': (2, 4), 'series': (3, 3)}, 'three-steps': {'items': (3, 5)},
    'plan': {'items': (2, 6)}, 'options': {'items': (2, 4), 'items[].points': (3, 5)},
    'projects': {'items': (2, 5), 'labels': (2, 2)}, 'gantt': {'items': (4, 10), 'months': (12, 12), 'quarters': (4, 4)},
    'status-table': {'items': (3, 8), 'header': (5, 5)}, 'knots': {'items': (3, 7)}, 'todo': {'items': (3, 7), 'header': (5, 5)},
    'grid': {'items': (4, 9)}, 'needs': {'items': (2, 4)}, 'qa': {'items': (2, 4)}, 'glossary': {'items': (8, 16)},
    'agenda': {'items': (4, 8), 'header': (3, 3)}, 'contact': {'codes': (1, 2)},
    'heatmap': {'columns': (4, 12), 'rows': (3, 6)}, 'gauges': {'items': (3, 6)}, 'rank-lines': {'periods': (4, 8), 'items': (3, 6)},
    'branches': {'teams': (2, 5), 'teams[].members': (1, 3)}, 'duty-matrix': {'people': (3, 7), 'items': (3, 6)}, 'route': {'items': (3, 6)}, 'board': {'columns': (2, 4), 'columns[].items': (0, 5)},
    'badge-columns': {'items': (3, 5)}, 'stat-quilt': {'cards': (4, 6), 'months': (3, 12)}, 'photo-panes': {'items': (2, 4), 'pictures': (3, 3)}, 'folded-corner': {'strengths': (2, 4), 'gaps': (1, 2), 'labels': (2, 2)},
    'hoop-number': {'items': (2, 2)}, 'accordion': {'items': (2, 5)}, 'pinned-notes': {'items': (3, 6)}, 'hanging-list': {'columns': (3, 6), 'columns[].items': (1, 5)}, 'checker-swatches': {'items': (3, 5)},
    'arch-steps': {'items': (3, 7)}, 'screen-zoom': {'items': (2, 4)}, 'ring-layers': {'items': (3, 3)},
}
# 一样长：(字段, 要和它一样长的字段)
SAME = {
    'stat-quilt': [('cards[].trend', 'months')],
    'dashboard': [('cards[].trend', 'months')], 'revenue-chart': [('targets', 'values'), ('months', 'values')],
    'quarter-columns': [('previous', 'categories'), ('current', 'categories')], 'bar-line': [('bars', 'categories'), ('line', 'categories')],
    'spool-columns': [('values', 'categories')], 'cumulative-line': [('values', 'categories'), ('previous', 'categories')],
    'share-shift': [('series[].values', 'categories')], 'donut': [('values', 'categories')],
    'multi-line': [('series[].values', 'categories')], 'multi-area': [('series[].values', 'categories')], 'rank-bars': [('values', 'categories')],
    'sankey': [('flows', 'sources'), ('flows[]', 'outcomes')], 'bridge': [('values', 'categories')],
    'likert': [('items[].values', 'scale')], 'pins': [('values', 'categories')],
    'radar': [('current', 'axes'), ('previous', 'axes')], 'layers': [('path', 'items')],
    'heatmap': [('rows[].values', 'columns')], 'rank-lines': [('items[].ranks', 'periods')],
    'versus': [('items[].values', 'players')], 'quarter-stack': [('values', 'series'), ('values[]', 'categories')],
}
# 数值范围
RANGE = {
    'plan': {'items[].month': (1, 12)}, 'knots': {'items[].month': (1, 12)}, 'status-table': {'items[].progress': (0, 100)},
    'ring-wins': {'value': (0, 100)}, 'dot-matrix': {'value': (0, 100), 'previous': (0, 100)}, 'pins': {'values[]': (0, 100)},
    'section-spool': {'number': (1, 4)}, 'section-sky': {'number': (1, 99)}, 'section-dark': {'number': (1, 99)}, 'section-cones': {'number': (1, 99)},
    'gantt': {'items[].start': (1, 12), 'items[].length': (1, 12)}, 'kpi-bars': {'items[].value': (0, 999)},
    'gauges': {'items[].value': (10, 200)}, 'route': {'items[].month': (1, 12)}, 'rank-lines': {'items[].swatch': (1, 6)},
    'screen-zoom': {'items[].x': (0, 100), 'items[].y': (0, 100)},
    'rate-rings': {'items[].value': (0, 100)}, 'likert': {'items[].values[]': (0, 100)},
    'radar': {'current[]': (0, 10), 'previous[]': (0, 10)},      # 雷达满分固定 10：写成百分制（85）会画到图外面
    'bubbles': {'items[].x': (0, 8), 'items[].y': (0, 60)},      # 气泡图的两根轴是固定的（0–8 年、0–60%），超出去的点画在图外面看不见
}
# 只能写这几种
ENUM = {
    'agenda': {'items[].kind': ('', 'break', 'key')}, 'bento': {'items[].style': ('', 'big', 'red', 'photo')},
    'status-table': {'items[].state': ('done', 'on', 'late')}, 'swatches': {'items[].swatch': ('1', '2', '3', '4')},
}

# 写名字、程序换成第几个：版式 → [(字段, 从哪串里找)]。“字段”写在 pages.json 里是名字，程序里是第几个（从 0 数）
def _names(page, src):
    a, *b = src.split('[].')
    L = page.get(a) or []
    return [x.get(b[0]) if b else x for x in L] if not b else [x.get(b[0]) if isinstance(x, dict) else None for x in L]
REF = {
    'arch-steps': [('key', 'items[].name')],
    'share-shift': [('key', 'series[].name')], 'products': [('key', 'items[].name')], 'hub': [('key', 'items[].name')],
    'options': [('key', 'items[].name')], 'gantt': [('key', 'items[].name')], 'logo-wall': [('new[]', 'names')],
    'versus': [('items[].best', 'players')], 'sankey': [('key.source', 'sources[].name'), ('key.outcome', 'outcomes[].name')],
    'risk-matrix': [('items[].likelihood', 'rows'), ('items[].impact', 'columns')],
}
FLAG = {'todo': 'items[].done', 'dashboard': 'cards[].up', 'board': 'columns[].done', 'stat-quilt': 'cards[].up'}          # 0/1 ⇄ false/true
SWATCH = {'1': 1, '2': 2, '4': 3, '5': 4}                              # 布样：程序里的图号 ⇄ 第几块布（1–4）

def _refs(path, page):
    """字段所在的位置：[(容器, 键, 显示位置)]"""
    if path.endswith('[]') and '[].' not in path:
        L = page.get(path[:-2]) or []
        return [(L, i, f'"{path[:-2]}" entry {i + 1}') for i in range(len(L))]
    if '[].' in path:
        a, b = path.split('[].', 1)
        return [(x, b, f'"{a}" entry {i + 1}, "{b}"') for i, x in enumerate(page.get(a) or []) if isinstance(x, dict)]
    if '.' in path:
        a, b = path.split('.', 1); x = page.get(a)
        return [(x, b, f'"{a}.{b}"')] if isinstance(x, dict) else []
    return [(page, path, f'"{path}"')]

def to_friendly(layout, page):
    """样稿：程序里的写法 → pages.json 里的写法（第几个 → 名字、0/1 → true/false、0 起的月份 → 1 起）"""
    for path, src in REF.get(layout, []):
        names = _names(page, src)
        for box, k, _ in _refs(path, page): box[k] = names[box[k]]
    if layout in FLAG:
        for box, k, _ in _refs(FLAG[layout], page): box[k] = bool(box[k])
    if layout == 'gantt':
        for box, k, _ in _refs('items[].start', page): box[k] += 1
    if layout in ('swatches', 'checker-swatches'):
        for box, k, _ in _refs('items[].swatch', page): box[k] = SWATCH[box[k]]
    if layout == 'bento':
        for box, k, _ in _refs('items[].style', page): box[k] = 'photo' if box[k] == 'c1swatch' else box[k]
    if layout == 'layers':      # 红线走过每层的哪一块：写块的名字
        page['path'] = [it['parts'][k] for k, it in zip(page['path'], page['items'])]
    return page

def from_friendly(layout, page, where):
    """pages.json 里的写法 → 程序里的写法；名字找不到就停下"""
    import copy; page = copy.deepcopy(page)
    for path, src in REF.get(layout, []):
        names = _names(page, src)
        for box, k, at in _refs(path, page):
            v = box[k] if isinstance(box, list) else box.get(k)
            if v not in names:
                raise PageError(f'{where}: {at} is "{v}", which is not one of the names in "{src.split("[]")[0]}": ' + ', '.join(f'"{n}"' for n in names if n is not None))
            box[k] = names.index(v)
    if layout in FLAG:
        for box, k, at in _refs(FLAG[layout], page):
            if not isinstance(box.get(k), bool): raise PageError(f'{where}: {at} should be true or false')
            box[k] = int(box[k])
    if layout == 'gantt':
        for box, k, at in _refs('items[].start', page):
            if isinstance(box.get(k), (int, float)): box[k] -= 1
        u = page.get('unit')      # 12-24：单位直接写“个月”就行。原来只收 0" 个月" 这种格式代码，说明里又没讲，写成别的就报看不懂的 IndexError
        if isinstance(u, str) and '"' not in u: page['unit'] = '0"' + (' ' + u.strip() if u.strip() else '') + '"'
        elif not (isinstance(u, str) and u.startswith('0"') and u.endswith('"') and u.count('"') == 2):
            raise PageError(f'{where}: "unit" is the word printed after the number of months on each bar, e.g. "个月"')
    if layout in ('swatches', 'checker-swatches'):
        back = {v: k for k, v in SWATCH.items()}
        for box, k, at in _refs('items[].swatch', page):
            if layout == 'checker-swatches' and isinstance(box.get(k), str) and '.' in box[k]: continue      # 自己的照片
            if layout == 'checker-swatches' and box.get(k) not in back: raise PageError(f'{where}: {at} should be 1, 2, 3 or 4 (which fabric photo), or the file name of a picture in source/media/')
            if box.get(k) not in back: raise PageError(f'{where}: {at} should be 1, 2, 3 or 4 (which fabric photo)')
            box[k] = back[box[k]]
    if layout == 'bento':
        for box, k, at in _refs('items[].style', page): box[k] = 'c1swatch' if box.get(k) == 'photo' else box.get(k)
    if layout == 'rate-rings':      # 底图是真丝线绕的四圈、最外圈是红的：从里到外按数从大到小排，最低的那项正好落在红圈
        page['items'] = sorted(page.get('items') or [], key=lambda it: -(it.get('value') if isinstance(it, dict) and isinstance(it.get('value'), (int, float)) else 0))
    if layout == 'layers':
        P = []
        for i, (v, it) in enumerate(zip(page.get('path') or [], page.get('items') or [])):
            parts = it.get('parts') if isinstance(it, dict) else None
            if not isinstance(parts, list) or v not in parts:
                raise PageError(f'{where}: "path" entry {i + 1} is "{v}", which is not one of the parts of layer {i + 1}: ' + ', '.join(f'"{x}"' for x in (parts or [])))
            P.append(parts.index(v))
        page['path'] = P
    return page

def check(layout, page, where):
    """数量、长度、范围、可选值、数字。字段缺了、多了由 indigo_schema 在后面报。"""
    check_numbers(layout, page, where)
    for path, (lo, hi) in COUNT.get(layout, {}).items():
        for i, L in _get(page, path):
            if L is None: continue
            if not isinstance(L, list): raise PageError(f'{where}: {_where(path, i)} should be a list')
            if not lo <= len(L) <= hi:
                need = f'exactly {lo}' if lo == hi else f'{lo}–{hi}'
                raise PageError(f'{where}: {_where(path, i)} has {len(L)} entries; this layout takes {need}. '
                                + ('Keep the most important ones, or split the page into two.' if len(L) > hi else 'Add entries, or pick another layout.'))
    for a, b in SAME.get(layout, []):
        n = page.get(b)
        if not isinstance(n, list): continue
        if a.endswith('[]'):
            L = page.get(a[:-2]) or []
            for i, x in enumerate(L):
                if isinstance(x, list) and len(x) != len(n): raise PageError(f'{where}: "{a[:-2]}" entry {i + 1} has {len(x)} numbers; it needs one for each of the {len(n)} "{b}"')
            continue
        for i, L in _get(page, a):
            if isinstance(L, list) and len(L) != len(n):
                raise PageError(f'{where}: {_where(a, i)} has {len(L)} entries but "{b}" has {len(n)}; they go in pairs, so give both the same number')
    for path, (lo, hi) in RANGE.get(layout, {}).items():
        for box, k, at in _refs(path.replace('[][]', '[]'), page) if not path.endswith('[].values[]') else [(x, j, f'"items" entry {i + 1}, "values" number {j + 1}') for i, it in enumerate(page.get('items') or []) for x in [it.get('values') or []] for j in range(len(x))]:
            v = box[k] if isinstance(box, list) else box.get(k)
            if isinstance(v, (int, float)) and not isinstance(v, bool) and not lo <= v <= hi:
                raise PageError(f'{where}: {at} is {v}; it should be between {lo} and {hi}')
    for path, ok in ENUM.get(layout, {}).items():
        for box, k, at in _refs(path, page):
            v = box.get(k)
            if layout == 'swatches': continue
            if v not in ok: raise PageError(f'{where}: {at} is "{v}"; use one of ' + ', '.join(f'"{x}"' for x in ok))
    if layout in ('multi-line', 'multi-area') and isinstance(page.get('series'), list):      # 红线那条：写 series 里的名字（不转成序号，程序就按名字画）
        names = [x.get('name') for x in page['series'] if isinstance(x, dict)]
        if page.get('key') not in names: raise PageError(f'{where}: "key" is "{page.get("key")}", which is not one of the names in "series": ' + ', '.join(f'"{x}"' for x in names))
    if layout == 'multi-area':      # 一层布从 0 画到它的数：不能有负数，也不能全是 0
        v = [x for s_ in page.get('series') or [] if isinstance(s_, dict) for x in (s_.get('values') or []) if isinstance(x, (int, float))]
        if v and min(v) < 0: raise PageError(f'{where}: a value in "series" is {min(v)}; cloth layers start from zero, so they cannot show negative numbers. Use the layout "multi-line"')
        if v and max(v) <= 0: raise PageError(f'{where}: every value in "series" is 0; there is nothing to draw')
    if layout == 'rank-bars' and isinstance(page.get('total'), dict):      # 右下角“这几家合计占全年百分之几”：total.value 是全年总数，不能比几根条加起来还小
        tv = page['total'].get('value'); v = page.get('values') or []
        if isinstance(tv, (int, float)) and all(isinstance(x, (int, float)) for x in v) and (tv <= 0 or sum(v) > tv * (1 + 1e-9)):
            raise PageError(f'{where}: "total.value" is {tv}, but the bars add up to {round(sum(v), 4)}; "total.value" is the whole that the bars are part of (for example the full-year figure), so it cannot be smaller')
    if layout == 'stair-numbers':      # 块从 0 往上画：不能有负数，也不能全是 0
        v = [it.get('value') for it in page.get('items') or [] if isinstance(it, dict) and isinstance(it.get('value'), (int, float)) and not isinstance(it.get('value'), bool)]
        if v and min(v) < 0: raise PageError(f'{where}: a "value" in "items" is {min(v)}; the blocks are drawn up from zero, so they cannot show a negative number')
        if v and max(v) <= 0: raise PageError(f'{where}: every "value" in "items" is 0; there is nothing to draw')
    if layout == 'cover' and page.get('year') is not None:      # 封面左上角的大字年份：红线画在第二个数字（0）上，换成别的字红线就对不上了，所以只收 2000–2099
        y = page['year']
        if isinstance(y, bool) or not re.fullmatch(r'20\d\d', str(y)):
            raise PageError(f'{where}: "year" is {json.dumps(y, ensure_ascii=False)}; write a four-digit year from 2000 to 2099, such as 2027. It is the large number at the top left, and the red thread is drawn through its 0. Leave "year" out to get 2026; for a cover without a year use the layout "cover-dark" or "cover-split"')
    if layout == 'profile' and page.get('photo') not in (None, False):      # 工牌上的头像：自己的照片文件、自带的第几张，或者不放
        q = page['photo']
        if not (isinstance(q, str) and re.fullmatch(r'[\w.-]+\.(png|jpe?g)', q, re.I)) and not (isinstance(q, int) and not isinstance(q, bool) and 1 <= q <= 8):
            raise PageError(f'{where}: "photo" should be the file name of a portrait in source/media/ (PNG or JPG; letters, digits, "-" and "_" only), 1-8 for one of the sample portraits, or false for no photo')
    if layout == 'multi-area':      # 一层布从 0 画到它的数：不能有负数，也不能全是 0
        v = [x for s_ in page.get('series') or [] if isinstance(s_, dict) for x in (s_.get('values') or []) if isinstance(x, (int, float))]
        if v and min(v) < 0: raise PageError(f'{where}: a value in "series" is {min(v)}; cloth layers start from zero, so they cannot show negative numbers. Use the layout "multi-line"')
        if v and max(v) <= 0: raise PageError(f'{where}: every value in "series" is 0; there is nothing to draw')
    if layout == 'rank-bars' and isinstance(page.get('total'), dict):      # 右下角“这几家合计占全年百分之几”：total.value 是全年总数，不能比几根条加起来还小
        tv = page['total'].get('value'); v = page.get('values') or []
        if isinstance(tv, (int, float)) and all(isinstance(x, (int, float)) for x in v) and (tv <= 0 or sum(v) > tv * (1 + 1e-9)):
            raise PageError(f'{where}: "total.value" is {tv}, but the bars add up to {round(sum(v), 4)}; "total.value" is the whole that the bars are part of (for example the full-year figure), so it cannot be smaller')
    if layout == 'profile' and page.get('photo') not in (None, False):      # 工牌上的头像：自己的照片文件、自带的第几张，或者不放
        q = page['photo']
        if not (isinstance(q, str) and re.fullmatch(r'[\w.-]+\.(png|jpe?g)', q, re.I)) and not (isinstance(q, int) and not isinstance(q, bool) and 1 <= q <= 8):
            raise PageError(f'{where}: "photo" should be the file name of a portrait in source/media/ (PNG or JPG; letters, digits, "-" and "_" only), 1-8 for one of the sample portraits, or false for no photo')
    if layout == 'strengths-gaps' and len(page.get('strengths') or []) + len(page.get('gaps') or []) > 5:
        raise PageError(f'{where}: "strengths" and "gaps" together have {len(page["strengths"]) + len(page["gaps"])} entries; this layout takes at most 5 in all')
    if layout == 'bento':
        st = [it.get('style') for it in page.get('items') or [] if isinstance(it, dict)]
        if 'big' in st[1:]: raise PageError(f'{where}: only entry 1 can have "style": "big" (it is the large 2×2 cell)')
        for k in ('red', 'photo'):
            if st.count(k) > 1: raise PageError(f'{where}: "style": "{k}" is used {st.count(k)} times; use it on one entry at most')
    if layout == 'bridge':
        v = page.get('values') or []
        if len(v) >= 3 and all(isinstance(x, (int, float)) for x in v):
            left = v[0] - sum(v[1:-1])
            if left < 0: raise PageError(f'{where}: the costs in "values" add up to more than the first bar ({v[0]}); the bar at the end would be below zero')
            if abs(left - v[-1]) > 1e-6 * max(1, abs(v[0])):
                raise PageError(f'{where}: the last of "values" is what is left: {v[0]} minus the ones in between = {round(left, 4)}, but it says {v[-1]}')
    if layout == 'sankey':
        S, O, F = page.get('sources') or [], page.get('outcomes') or [], page.get('flows') or []
        if all(isinstance(x, dict) for x in S + O) and all(isinstance(r, list) for r in F) and len(F) == len(S):
            for i, (s, r) in enumerate(zip(S, F)):
                if all(isinstance(x, (int, float)) for x in r) and s.get('value') != sum(r):
                    raise PageError(f'{where}: "sources" entry {i + 1} ("{s.get("name")}") is {s.get("value")}, but its row in "flows" adds up to {sum(r)}')
            for j, o in enumerate(O):
                col = [r[j] for r in F if j < len(r) and isinstance(r[j], (int, float))]
                if len(col) == len(F) and o.get('value') != sum(col):
                    raise PageError(f'{where}: "outcomes" entry {j + 1} ("{o.get("name")}") is {o.get("value")}, but column {j + 1} of "flows" adds up to {sum(col)}')
    if layout == 'funnel':      # 一层比一层少
        v = [it.get('value') for it in page.get('items') or [] if isinstance(it, dict)]
        for i in range(1, len(v)):
            if isinstance(v[i], (int, float)) and isinstance(v[i - 1], (int, float)) and v[i] > v[i - 1]:
                raise PageError(f'{where}: "items" entry {i + 1} ({v[i]}) is larger than the step before it ({v[i - 1]}); in a funnel each step keeps some of the one before')
    if layout in ('multi-line', 'multi-area', 'bar-line'):      # 下面一排年份：每年管同样多的格
        c_, g_ = page.get('categories') or [], page.get('groups') or []
        if isinstance(c_, list) and isinstance(g_, list) and g_ and len(c_) % len(g_):
            raise PageError(f'{where}: "categories" has {len(c_)} entries but "groups" has {len(g_)}; each group covers the same number of categories, so the count must divide evenly')
    if layout == 'share-shift':      # 每一年的几块份额加起来是 100
        S = [s.get('values') for s in page.get('series') or [] if isinstance(s, dict)]
        for j, c in enumerate(page.get('categories') or []):
            col = [v[j] for v in S if isinstance(v, list) and j < len(v) and isinstance(v[j], (int, float))]
            if len(col) == len(S) and abs(sum(col) - 100) > 1.5:
                raise PageError(f'{where}: the shares for "{c}" add up to {round(sum(col), 1)}; each column should add up to 100')
    if layout == 'likert':
        for i, it in enumerate(page.get('items') or []):
            v = it.get('values') if isinstance(it, dict) else None
            if isinstance(v, list) and all(isinstance(x, (int, float)) for x in v) and abs(sum(v) - 100) > 1.5:
                raise PageError(f'{where}: "items" entry {i + 1} ("{it.get("name")}") adds up to {round(sum(v), 1)}; the answers should add up to 100')
    if layout == 'donut':      # 不到 3% 的一段，名字写不下（字会压到两边的布上）
        v, c = page.get('values') or [], page.get('categories') or []
        if isinstance(v, list) and v and all(isinstance(x, (int, float)) for x in v) and sum(v) > 0:
            for i, x in enumerate(v):
                if x / sum(v) < .03:
                    nm = f'"{c[i]}", ' if isinstance(c, list) and i < len(c) else ''
                    raise PageError(f'{where}: "values" entry {i + 1} ({nm}{x}) is under 3% of the total; a slice that thin cannot carry its name. Merge the smallest slices into one, or use "rank-bars"')
            if isinstance(c, list) and len(c) == len(v) and all(isinstance(x, str) for x in c) and all(x > 0 for x in v):      # 12-24：名字比扇面宽、字缩到 30 还写不下就停（不再缩到 24：太小，看着像出了错）
                import indigo_b
                for i, f in enumerate(indigo_b.mixfs(c, v)):
                    if f is None:
                        n = next((k for k in range(len(c[i]) - 1, 0, -1) if indigo_b.mixfs(c[:i] + [c[i][:k]] + c[i + 1:], v)[i]), 0)
                        if not n: raise PageError(f'{where}: "values" entry {i + 1} ("{c[i]}", {v[i] / sum(v) * 100:.0f}% of the ring) is too thin a slice to carry its name. Merge the smallest slices into one, or use "rank-bars"')
                        raise PageError(f'{where}: "categories" entry {i + 1} ("{c[i]}") is too long for its slice ({v[i] / sum(v) * 100:.0f}% of the ring); about {n} characters fit there. '
                                        'Shorten the name, merge the smallest slices into one, or use "rank-bars"')
    if layout == 'branches':
        L = [t for t in page.get('teams') or [] if isinstance(t, dict)]; k = sum(len(t.get('members') or []) for t in L)
        if k > 10: raise PageError(f'{where}: "teams" have {k} "members" in all; this layout has room for 10. Merge the small ones, or split the page into two')
        for i, t in enumerate(L):
            v = [m.get('count') for m in t.get('members') or [] if isinstance(m, dict)]
            if all(isinstance(x, (int, float)) for x in v + [t.get('count')]) and sum(v) != t['count']:
                raise PageError(f'{where}: "teams" entry {i + 1} ("{t.get("name")}") has {t["count"]} people, but its "members" add up to {sum(v)}')
    if layout == 'board' and not any((c.get('items') if isinstance(c, dict) else None) for c in page.get('columns') or []):
        raise PageError(f'{where}: every column is empty; put at least one card in "columns"')
    if layout == 'gantt':
        for i, it in enumerate(page.get('items') or []):
            s, n = it.get('start'), it.get('length')
            if isinstance(s, int) and isinstance(n, int) and s + n - 1 > 12:
                raise PageError(f'{where}: "items" entry {i + 1} starts in month {s} and lasts {n} months, past month 12')
    if layout == 'bar-line':      # 12-24：折线是百分数（利润率、增长率），图上会印成 12.5%。有人把累计营收（620…8640）放进来，打包不报错，页面上却是 8640.0%
        L = [v for v in page.get('line') or [] if isinstance(v, (int, float)) and not isinstance(v, bool)]
        if L and max(abs(v) for v in L) > 300:
            big = max(L, key=abs)
            raise PageError(f'{where}: "line" is drawn as a percentage, so {big:g} would be printed as {big:g}%. Give "line" a rate such as margin or growth. '
                            'For a second amount use "quarter-columns" (two groups of columns); for a running total use "cumulative-line"; for one set of monthly numbers use "revenue-chart"')

# 要写数字（不加引号）的字段
NUM = {
    'stat-quilt': ['cards[].trend[]'], 'screen-zoom': ['items[].x', 'items[].y'],
    'dashboard': ['cards[].trend[]'],
    'section-spool': ['number'],
    'revenue-chart': ['targets[]', 'values[]'],
    'quarter-columns': ['current[]', 'previous[]'],
    'bar-line': ['bars[]', 'line[]'],
    'spool-columns': ['step', 'values[]'],
    'cumulative-line': ['previous[]', 'values[]'],
    'stacked-band': ['items[].value'],
    'share-shift': ['series[].values[]'],
    'product-table': ['rows[].current', 'rows[].margin', 'rows[].previous'],
    'donut': ['values[]'],
    'woven-table': ['rows[].current', 'rows[].previous'],
    'multi-line': ['series[].values[]'], 'multi-area': ['series[].values[]'],
    'rank-bars': ['total.value', 'values[]'],
    'funnel': ['items[].value'],
    'stair-numbers': ['items[].value'],
    'sankey': ['flows[][]', 'outcomes[].value', 'sources[].value'],
    'bridge': ['values[]'],
    'budget': ['items[].actual', 'items[].budget'],
    'kpi-bars': ['items[].value'],
    'rate-rings': ['items[].value'],
    'dot-matrix': ['previous', 'value'],
    'section-sky': ['number'],
    'ring-wins': ['value'],
    'swatches': ['items[].swatch'],
    'likert': ['items[].values[]'],
    'pins': ['values[]'],
    'bubbles': ['items[].size', 'items[].x', 'items[].y'],
    'radar': ['current[]', 'previous[]'],
    'org': ['groups[].count'],
    'section-dark': ['number'],
    'dumbbell': ['items[].after', 'items[].before'],
    'section-cones': ['number'],
    'quarter-stack': ['values[][]'],
    'plan': ['items[].month'],
    'gantt': ['items[].length', 'items[].start'],
    'status-table': ['items[].progress'],
    'knots': ['items[].month'],
    'heatmap': ['rows[].values[]'], 'gauges': ['items[].value'], 'rank-lines': ['items[].ranks[]', 'items[].swatch'],
    'branches': ['teams[].count', 'teams[].members[].count'], 'route': ['items[].month'],
}

def _vals(page, path):
    """字段路径 → [(显示位置, 值)]，路径里的 [] 表示“每一条”"""
    out = [('', page)]
    for part in path.replace('[]', '.[]').split('.'):
        if not part: continue
        nxt = []
        for at, v in out:
            if part == '[]':
                if isinstance(v, list): nxt += [(f'{at} entry {i + 1}', x) for i, x in enumerate(v)]
            elif isinstance(v, dict) and part in v: nxt.append((f'{at}, "{part}"' if at else f'"{part}"', v[part]))
        out = nxt
    return out
# 金额类的数（营收、销量这种，单位由用户定）：网页和导出的图表都照写的小数位数显示，最多两位。
# 12-24 以前中文一律取整、英文一律一位小数：写 4.6 万人，页面上是 5，数被悄悄改了。
AMOUNT = {
    'revenue-chart': ['values[]', 'targets[]'], 'quarter-columns': ['previous[]', 'current[]'], 'bar-line': ['bars[]'], 'spool-columns': ['values[]'],
    'stacked-band': ['items[].value'], 'multi-area': ['series[].values[]'], 'multi-line': ['series[].values[]'], 'rank-bars': ['values[]'],
    'bridge': ['values[]'], 'quarter-stack': ['values[][]'], 'woven-table': ['rows[].previous', 'rows[].current'],
    'product-table': ['rows[].previous', 'rows[].current'], 'heatmap': ['rows[].values[]'],
}
# 别的会印在页面上的数（百分数、个数）：各版式自己照写的位数显示，这里只管“超过两位就停”
PRINTED = {
    'share-shift': ['series[].values[]'], 'kpi-bars': ['items[].value'], 'likert': ['items[].values[]'], 'gauges': ['items[].value'],
    'cumulative-line': ['values[]', 'previous[]'], 'pins': ['values[]'], 'status-table': ['items[].progress'], 'stair-numbers': ['items[].value'],
    'dumbbell': ['items[].before', 'items[].after'], 'bar-line': ['line[]'], 'budget': ['items[].budget', 'items[].actual'],
}
# 只能写整数的：点阵一格就是 1%，半格画不出来
WHOLE = {'dot-matrix': ['value', 'previous']}
def amounts(layout, page):
    """这一页金额类的数（图上要印出来的那些）"""
    return [v for path in AMOUNT.get(layout, []) for _, v in _vals(page, path.replace('[][]', '[].[]')) if isinstance(v, (int, float)) and not isinstance(v, bool)]
def places(v):
    """一个数写了几位小数：4 → 0，4.6 → 1，0.078 → 3"""
    if isinstance(v, bool) or not isinstance(v, float) or v.is_integer(): return 0
    from decimal import Decimal
    return max(0, -Decimal(repr(v)).normalize().as_tuple().exponent)
def decimals(layout, page, where='page'):
    """这一页金额类的数最多带几位小数（0–2）；超过两位就停下，不替用户四舍五入"""
    d = 0
    for path in WHOLE.get(layout, []):
        for at, v in _vals(page, path):
            if places(v): raise PageError(f'{where}: {at.lstrip(", ")} is {v!r}; write a whole number here. The cloth has 100 squares, one for each percent, and half a square cannot be dyed')
    for path in AMOUNT.get(layout, []) + PRINTED.get(layout, []):
        amount = path in AMOUNT.get(layout, [])
        for at, v in _vals(page, path.replace('[][]', '[].[]')):
            n = places(v)
            if n > 2:
                raise PageError(f'{where}: {at.lstrip(", ")} is {v!r}, which has more than two decimal places, and the page will not round it for you. '
                                'Round it to two places yourself, or switch to a smaller unit (780 instead of 0.078) and name the unit in "note"')
            if amount: d = max(d, n)
    return d
def check_numbers(layout, page, where):
    for path in NUM.get(layout, []):
        for at, v in _vals(page, path):
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                raise PageError(f'{where}: {at.lstrip(", ")} is {json.dumps(v, ensure_ascii=False)}; write a plain number without quotes or units (put the unit in the title or note)')
