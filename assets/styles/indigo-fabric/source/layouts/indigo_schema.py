"""版式清单：pages.json 里一页的内容（有名字的字段）⇄ 版式程序要的内容（按位置排的元组）。
字段写法：
  name                 一个值
  name[]               一串值
  name[a, b]           一串条目，每条有 a、b 两项
  name[[]]             一串“一串值”
  name(a, b)           一组固定的几项
  name{}               原样的对象
  =name                整项就是一个值（不是元组）
  {a, b, x=y[c, d]}    整项是对象：键名照抄，x=y 表示 pages.json 里叫 x、程序里叫 y
"""
import re
class F(tuple):
    """一个字段：(名字, 程序里的名字, 类型)；optional = 可以不写（名字后面带 ?）"""
    def __new__(cls, name, inner, kind, optional=False):
        t = super().__new__(cls, (name, inner, kind)); t.optional = optional; return t

def parse(spec):
    """'title, items[name, value]' → [('title', None), ('items', ('list', [...]))]"""
    out, i, s = [], 0, spec.strip()
    def field():
        nonlocal i
        m = re.compile(r'\s*([A-Za-z_][A-Za-z0-9_]*)(\?)?(?:=([A-Za-z_][A-Za-z0-9_]*))?').match(s, i); name, inner = m.group(1), m.group(3) or m.group(1); i = m.end()
        opt = bool(m.group(2))
        if s.startswith('[[]]', i): i += 4; return F(name, inner, ('lists',), opt)
        if s.startswith('[]', i): i += 2; return F(name, inner, ('values',), opt)
        if s.startswith('{}', i): i += 2; return F(name, inner, ('object',), opt)
        if s.startswith('[', i): i += 1; sub = fields(']'); return F(name, inner, ('records', sub), opt)
        if s.startswith('(', i): i += 1; sub = fields(')'); return F(name, inner, ('record', sub), opt)
        return F(name, inner, None, opt)
    def fields(end):
        nonlocal i
        L = []
        while True:
            L.append(field())
            while i < len(s) and s[i] == ' ': i += 1
            if i < len(s) and s[i] == ',': i += 1; continue
            if end: assert s[i] == end, (spec, i); i += 1
            return L
    if s.startswith('='): return ('scalar', s[1:].strip())
    if s.startswith('{'): i = 1; return ('dict', fields('}'))
    return ('tuple', fields(None))

def _to_json(kind, v):
    if kind is None: return v
    if kind[0] in ('values', 'lists', 'object'): return [list(x) for x in v] if kind[0] == 'lists' else (list(v) if kind[0] == 'values' else dict(v))
    if kind[0] == 'record': return rec_json(kind[1], v)
    return [rec_json(kind[1], x) for x in v]
def rec_json(fs, v):
    assert len(fs) == len(v), ([f[0] for f in fs], v)
    return {name: _to_json(k, x) for (name, _, k), x in zip(fs, v)}
def _to_inner(kind, v, where):
    if kind is None:
        if isinstance(v, (list, dict)): raise PageError(f'{where} should be one value, not a list')
        return v
    if kind[0] == 'values':
        if not isinstance(v, list): raise PageError(f'{where} should be a list')
        return list(v)
    if kind[0] == 'lists':
        if not isinstance(v, list) or not all(isinstance(x, list) for x in v): raise PageError(f'{where} should be a list of lists')
        return [list(x) for x in v]
    if kind[0] == 'object': return dict(v)
    if kind[0] == 'record': return rec_inner(kind[1], v, where)
    if not isinstance(v, list): raise PageError(f'{where} should be a list')
    return [rec_inner(kind[1], x, f'{where}[{i + 1}]') for i, x in enumerate(v)]
def rec_inner(fs, v, where):
    if not isinstance(v, dict): raise PageError(f'{where} should be an object with ' + ', '.join(f'"{f[0]}"' for f in fs))
    extra = set(v) - {f[0] for f in fs}
    if extra: raise PageError(f'{where} has unknown field(s) ' + ', '.join(f'"{x}"' for x in sorted(extra)) + '; allowed: ' + ', '.join(f'"{f[0]}"' for f in fs))
    miss = [f[0] for f in fs if f[0] not in v and not f.optional]
    if miss: raise PageError(f'{where} is missing ' + ', '.join(f'"{x}"' for x in miss))
    return tuple(_to_inner(k, v[name], f'{where}.{name}') if name in v else None for name, _, k in fs)

class PageError(ValueError):
    pass

def to_json(spec, value):
    kind, fs = parse(spec)
    if kind == 'scalar': return {fs: value}
    if kind == 'dict': return {name: _to_json(k, value[inner]) for name, inner, k in fs}
    return rec_json(fs, value)
def to_inner(spec, page, where='page'):
    kind, fs = parse(spec)
    if kind == 'scalar': return page[fs]
    if kind == 'dict': return {inner: _to_inner(k, page[name], f'{where}.{name}') for name, inner, k in fs}
    return rec_inner(fs, page, where)
def names(spec):
    kind, fs = parse(spec)
    return [fs] if kind == 'scalar' else [f[0] for f in fs]

# 一页一个版式：页键（程序里的名字）、版式名（pages.json 里写的）、内容项、字段
SIMPLE = [
    ('封面', 'cover', 'cover', 'title, subtitle, byline, year?'),
    ('个人', 'profile', 'intro', 'title, person(name, role, since), paragraphs[], facts[value, text], photo?'),
    ('职责', 'duties', 'duties', 'title, items[name, text]'),
    ('摘要', 'summary', 'summary', 'title, items[value, name, text]'),
    ('正文', 'prose', 'prose', 'title, lead, paragraphs[]'),
    ('历程', 'history', 'hist', 'title, items[year, text]'),
    ('季度对比', 'quarter-columns', 'qtr', 'title, note, categories[], series[], previous[], current[], chart_name'),
    ('双轴', 'bar-line', 'combo', 'title, note, categories[], groups[], bars[], line[], series[], chart_name'),
    ('五年', 'spool-columns', 'five', 'title, note, categories[], values[], step, chart_name'),
    ('构成', 'stacked-band', 'band', 'title, note, items[name, value], chart_name, text'),
    ('份额', 'share-shift', 'share', 'title, note, categories[], series[name, values[]], key'),
    ('明细', 'product-table', 'bigtable', 'title, note, header[], rows[name, previous, current, margin], total'),
    ('产品', 'products', 'prod', 'title, text, items[name, value], key'),
    ('客户结构', 'donut', 'mix', 'title, note, categories[], values[], chart_name, center(value, text), notes[value, text]'),
    ('走势', 'multi-line', 'mline', 'title, note, categories[], groups[], series[name, values[]], key, chart_name'),
    ('布层', 'multi-area', 'mline', 'title, note, categories[], groups[], series[name, values[]], key, chart_name'),
    ('客户排行', 'rank-bars', 'rank', 'title, note, categories[], values[], chart_name, total?(value, text)'),
    ('漏斗', 'funnel', 'funnel', 'title, items[name, value], rate'),
    ('阶梯', 'stair-numbers', 'blocks', 'title, note, total(value, unit, text), items[name, value]'),
    ('流向', 'sankey', 'sankey', 'title, note, sources[name, value], outcomes[name, value], flows[[]], key(source, outcome), text'),
    ('利润桥', 'bridge', 'bridge', 'title, note, categories[], values[], chart_name, formats(minus, base), side(value, text)'),
    ('预算', 'budget', 'budget', 'title, note, header[], items[name, budget, actual], legend[]'),
    ('指标', 'kpi-bars', 'kpi', 'title, note, items[name, value], chart_name, labels[]'),
    ('点阵', 'dot-matrix', 'dotm', 'title, note, value, previous, hero(value, unit, text), items[name, value], text'),
    ('大数字', 'big-number', 'bignum', 'kicker, value, unit, text'),
    ('便当格', 'bento', 'bento', 'title, items[value, text, style]'),
    ('要点', 'points', 'points', 'title, items[name, text]'),
    ('大事记', 'events', 'events', 'title, items[day, unit, tag, name, text]'),
    ('清单', 'long-list', 'longlist', 'title, note, items[name, when]'),
    ('布样', 'swatches', 'swatch', 'title, items[name, kind, value, swatch]'),
    ('案例', 'case', 'case', '{title, text=body, facts=nums[value, text]}'),
    ('杂志', 'feature', 'mag', '{kicker, title, lead, paragraphs=paras[], quote, who}'),
    ('评价', 'quote', 'quote', 'title, quote, who, role'),
    ('标志墙', 'logo-wall', 'logos', 'title, tag(tag, note), names[], new[]'),
    ('满意度', 'likert', 'likert', 'title, note, scale[], items[name, values[]], chart_name'),
    ('荣誉', 'honors', 'honor', 'title, value, unit, items[name, text]'),
    ('图片', 'photos', 'photos', 'title, items[name, text]'),
    ('满版照片', 'full-photo', 'photo', 'title, caption'),
    ('前后', 'before-after', 'half', 'title, labels[], items[before, after]'),
    ('染缸', 'image-story', 'story', 'title, paragraphs[], facts[value, text]'),
    ('流程', 'flow', 'flow', 'title, items[name, time]'),
    ('循环', 'cycle', 'cyc', 'title, note, items[name, text], center'),
    ('辐射', 'hub', 'hub', 'title, center, items[name, text], key'),
    ('画像', 'personas', 'persona', 'title, labels[], items[name, meta, quote, wants[], pains[]]'),
    ('雷达', 'radar', 'radar', 'title, note, axes[], current[], previous[], series[], chart_name, notes[value, text]'),
    ('架构', 'org', 'org', 'title, head(name, text), groups[name, count, unit, members[]]'),
    ('分层', 'layers', 'layers', 'title, text, items[name, parts[]], path[], side(value, text)'),
    ('照片墙', 'photo-wall', 'wall', 'title, note, people[name, role]'),
    ('一句话', 'statement', 'words', 'title, text'),
    ('自评', 'self-review', 'selfrev', 'title, text, items[name, text]'),
    ('成长', 'strengths-gaps', 'grow', 'title, labels[], strengths[name, text], gaps[name, text]'),
    ('原因', 'fishbone', 'fish', 'title, head(value, text), items[name, text]'),
    ('改进', 'dumbbell', 'dumb', 'title, labels[], items[name, before, after], chart_name, legend[]'),
    ('截图', 'screenshot', 'screen', 'title, items[name, text], image'),
    ('风险', 'risks', 'risk', 'title, items[name, cause, action]'),
    ('风险矩阵', 'risk-matrix', 'riskm', 'title, note, axes[], rows[], columns[], items[name, likelihood, impact, action], action_label'),
    ('同行', 'versus', 'versus', 'title, note, players[], items[name, values[], best]'),
    ('四格', 'swot', 'swot', 'title, items[name, points[]]'),
    ('韦恩', 'venn', 'venn', 'title, center, items[name, text], text'),
    ('竖排', 'vertical-quote', 'vquote', 'first, second, who'),
    ('两栏', 'two-columns', 'cols2', 'title, columns[name, heading, paragraphs[]]'),
    ('目标', 'goal', 'goal', 'title, value, items[value, text]'),
    ('四字', 'motto', 'motto', 'title, items[word, name, text]'),
    ('金字塔', 'pyramid', 'pyr', 'title, items[value, text]'),
    ('季度目标', 'quarter-stack', 'qtarget', 'title, categories[], series[], values[[]], total, chart_name'),
    ('三步', 'three-steps', 'steps', 'title, items[when, name, text]'),
    ('方案', 'options', 'plans', 'title, note, items[name, label, value, unit, points[]], key, key_label'),
    ('重点项目', 'projects', 'tags', 'title, labels[], unit, items[name, owner, when]'),
    ('甘特', 'gantt', 'gantt', 'title, note, months[], items[name, start, length], key, unit, quarters[]'),
    ('进度表', 'status-table', 'status', 'title, note, header[], items[name, owner, due, progress, state], states{}'),
    ('行动', 'todo', 'todo', 'title, note, header[], items[name, cause, owner, when, done]'),
    ('八件事', 'grid', 'grid', 'title, items[name, text]'),
    ('支持', 'needs', 'need', 'title, items[value, name, text]'),
    ('长布', 'ribbon', 'ribbon', '=title'),
    ('问答', 'qa', 'qa', 'title, items[question, answer]'),
    ('提问', 'questions', 'ask', 'title, text'),
    ('附录', 'glossary', 'gloss', 'title, items[name, text]'),
    ('封面B', 'cover-dark', 'cover2', 'kicker, title, subtitle, byline'),
    ('封面C', 'cover-split', 'cover3', 'kicker, title, subtitle, byline'),
    ('议程', 'agenda', 'agenda', 'title, place, header[], items[time, topic, who, kind], date(month, day, weekday, hours)'),
    ('联系', 'contact', 'contact', 'title, text, codes[image, label], line'),
    ('热力图', 'heatmap', 'heat', 'title, note, columns[], rows[name, values[]], total?'),
    ('量筒', 'gauges', 'gauge', 'title, note, items[name, value, text], target(name, text)'),
    ('分支', 'branches', 'branch', 'title, lead(name, text), teams[name, lead, count, members[name, count]]'),
    ('路线', 'route', 'route', 'title, note?, items[month, name, text]'),
    ('任务板', 'board', 'board', 'title, note, columns[name, items[name, text], done]'),
    ('布片', 'pinned-notes', 'snips', 'title, items[name, text]'),
    ('棋盘', 'checker-swatches', 'chess', 'title, items[name, kind, value, swatch]'),
    ('拱形', 'arch-steps', 'arch', 'value, title, items[name, time], key'),
    ('圆层', 'ring-layers', 'rings', 'title, core(value, text), items[name, text]'),
    ('三窗', 'photo-panes', 'panes', 'title, items[name, text], pictures[]'),
    ('折角', 'folded-corner', 'corner', 'title, labels[], strengths[name, text], gaps[name, text]'),
    ('绣绷', 'hoop-number', 'hoops', 'title, main(name, value, text), items[name, value, text]'),
]
