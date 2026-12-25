"""pages.json → 每页 HTML（还没换图片）。版式程序是 hand/ 里拆好的那些模块。"""
import html, re
import indigo_text, indigo_core, indigo_a, indigo_b, indigo_c, indigo_d, indigo_e, indigo_f, indigo_g, indigo_h, indigo_i, indigo_j, indigo_k, indigo_l, indigo_fit, indigo_widow, indigo_art, indigo_chart
from indigo_schema import SIMPLE, to_inner, PageError
from indigo_rules import check, from_friendly
import indigo_rules
from indigo_custom import C
PAGES = {}
for m in (indigo_core, indigo_a, indigo_b, indigo_c, indigo_d, indigo_e, indigo_f, indigo_g, indigo_h, indigo_i, indigo_j, indigo_k, indigo_l): PAGES.update(m.PAGES)
LAYOUT = {name: (page, key, spec) for page, name, key, spec in SIMPLE}
LAYOUT.update({c.name: (c.page, None, c) for c in C.values()})
SECTIONS = ('section-spool', 'section-sky', 'section-dark', 'section-cones')
LOCALE = ('lang', 'title', 'months', 'mo', 'fmt', 'show', 'names')
def base(lang):
    src = indigo_text.EN if lang == 'en' else indigo_text.ZH
    return {k: src[k] for k in LOCALE} | dict(div=1)
def plain(t, lang):
    """一段字去掉 <br>、<small> 这些记号，变成能写进 data-title="…" 的一行字"""
    t = re.sub(r'\s*<br\s*/?>\s*', ' ' if lang == 'en' else '', str(t)); t = re.sub(r'<[^>]+>', '', t)
    return html.escape(re.sub(r'\s+', ' ', html.unescape(t)).strip(), quote=True)
try: from indigo_navs import SAMPLE as _SAMPLE      # 样稿每个版式那一页：[目录里的名字, 那一页自己的标题]（gen.py 生成）
except ImportError: _SAMPLE = {}
try: from indigo_navs import TEXT as _TEXT      # 每个版式里写文字的地方（gen.py 生成）
except ImportError: _TEXT = {}
def textify(name, body):
    """文字的地方写成了数字（"total": {"value": 10}、"center": {"value": 8640}）：当成文字 "10"、"8640"，照写的样子显示。
    说明里要求“数字写成数字”，AI 很容易把大数字、卡片上的数也写成数字；原来会报 TypeError，看不出该改哪。"""
    def walk(v, parts):
        if not parts: return str(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else v
        if parts[0] == '[]':
            if isinstance(v, list): v[:] = [walk(x, parts[1:]) for x in v]
        elif isinstance(v, dict) and parts[0] in v: v[parts[0]] = walk(v[parts[0]], parts[1:])
        return v
    for path in _TEXT.get(name, []): walk(body, [x for x in path.replace('[]', '.[]').split('.') if x])
    return body
def own_name(p, lang):
    """这一页自己的标题；没有标题的版式用最像标题的那一项；都没有就是空的"""
    for keys in (('title',), ('kicker',), ('first', 'second'), ('name',), ('quote',), ('value', 'unit'), ('text',)):
        got = [plain(p[k], lang) for k in keys if isinstance(p.get(k), (str, int, float)) and not isinstance(p.get(k), bool)]
        got = [x for x in got if x]
        if got: return (' ' if lang == 'en' or keys == ('value', 'unit') else '').join(got)
    return ''
def page_name(p, i, lang):
    """播放器目录里这一页叫什么。写了 nav 就用 nav；没写就用这一页自己的标题，没有标题的版式用最像标题的那一项，
    都没有才叫“第 N 页”。（12-24 以前没写 nav 会用样稿那一页的名字：放的是产品排名，目录却显示“前五大客户”。）
    照着样稿的一页改内容、却忘了改 nav 的也算没写：nav 还是样稿那一页的名字，标题已经不是样稿的了。"""
    nav = p.get('nav'); own = own_name(p, lang)
    if isinstance(nav, (int, float)) and not isinstance(nav, bool): nav = str(nav)
    if isinstance(nav, str) and nav.strip():
        left = [_SAMPLE.get(g, {}).get(p.get('layout')) for g in ('zh', 'en')]
        stale = bool(own) and any(s and nav.strip() == s[0] and own != s[1] for s in left)
        if not stale: return nav if not re.search(r'["<>]', nav) else plain(nav, lang)
    return own or (f'Page {i}' if lang == 'en' else f'第 {i} 页')
def build(pages, lang):
    T = indigo_text.T; out = []; indigo_chart.LANG[0] = 'en-US' if lang == 'en' else 'zh-CN'      # 先定语言：第一页就是正文页、问答页时也要对
    indigo_core.NAME.clear()      # 目录里的页名都由 page_name 定；这张“中文默认页名 → 英文”的表不再用（留着变量，版式程序里的 sec 还会查它）
    secs = [i + 1 for i, p in enumerate(pages) if p.get('layout') in SECTIONS]
    for i, p in enumerate(pages, 1):
        name = p.get('layout'); where = f'page {i} ({name})'
        if name not in LAYOUT: raise PageError(f'page {i}: unknown layout "{name}". The layouts are listed in references/indigo-fabric.md')
        pk, key, spec = LAYOUT[name]; body = {k: v for k, v in p.items() if k not in ('layout', 'nav') and not (k == 'artwork' and name in indigo_art.DEFAULT)}
        try:
            indigo_art.PICK[0] = None
            if name in indigo_art.DEFAULT: indigo_art.pick(name, p.get('artwork'))
            body = textify(name, body); check(name, body, where); body = from_friendly(name, body, where)
            inner = spec.inner(body) if key is None else {key: to_inner(spec, body, where)}
        except PageError as e:
            m = str(e); raise PageError(m if m.startswith(where) else where + m[4:] if m.startswith('page') else f'{where}: {m}') from None
        except Exception as e:      # 12-24：字段的写法程序读不了（比如该写成一组的写成了一个字），原来直接甩出 Python 的报错
            raise PageError(f'{where}: this content could not be read ({type(e).__name__}: {e}). Compare each field with the sample page of this layout in source/pages.json or references/indigo-fabric.md') from None
        T.clear(); T.update(base(lang)); T.update(inner); T['_sections'] = secs
        d = indigo_rules.decimals(name, p, where)      # 金额类的数照写的小数位数显示：中文原来一律取整、英文一律一位（样稿的数正好是这样，所以样稿不变）
        A_ = indigo_rules.amounts(name, p)
        if lang == 'en' and A_ and max(abs(v) for v in A_) >= 1000:      # 英文稿里上千的数：加千分位，没有小数就不带 “.0”（14200 → 14,200，原来是 14200.0）；样稿的数都不到 1000，不受影响
            T['fmt'] = '#,##0' + ('.' + '0' * d if d else ''); T['show'] = (lambda d_: lambda v: f'{v:,.{d_}f}')(d)
        elif d > (1 if lang == 'en' else 0):
            T['fmt'] = ('0.' if lang == 'en' else '#,##0.') + '0' * d
            T['show'] = (lambda d_: (lambda v: f'{v:.{d_}f}') if lang == 'en' else (lambda v: f'{v:,.{d_}f}'))(d)
        def sec(title, html, dark=False, nav=page_name(p, i, lang)): return indigo_core.sec(nav, html, dark)      # 版式程序传来的 title 是样稿那一页的名字，不用
        try:
            out.append(indigo_widow.fix(indigo_fit.fit(indigo_i.veil(pk, PAGES[pk](sec)), name, lang, where)))      # 字长了：缩一点，还放不下就停；末行别只剩一个词 / 一两个字
        except PageError as e:      # 版式自己发现放不下（字太多等）
            raise PageError(f'{where}: {e}') from None
        except Exception as e:      # 版式程序自己出错：多半是数字或数量超出了这个版式能画的范围
            raise PageError(f'{where}: this content could not be laid out ({type(e).__name__}: {e}). Check the counts and numbers against references/indigo-fabric.md') from None
    return out
