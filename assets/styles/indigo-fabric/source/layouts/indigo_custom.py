"""要几项内容拼起来的版式：pages.json 一页 ⇄ 内容表里的几项。
每个版式两个方向：sample(T, lang) 从原来的内容表做出样稿的一页；inner(page) 把一页变回程序要的几项。"""
from indigo_schema import rec_inner, rec_json, parse, PageError

def tpl_fn(t, d=0, big=False):
    """'{} 家' → 把数填进去的函数；d 是这组数带几位小数（12-24：带小数时统一写这么多位，和图表里的格式一样）；big 时加千分位"""
    import indigo_chart
    return (lambda v: t.format(v)) if not d and not big else (lambda v: t.format(indigo_chart.num(v, d, big)))
def xl(t, d=0, big=False):
    """'去年 {} 家' → Excel 数字格式 '"去年 "0" 家"'；d 位小数时是 '"去年 "0.0" 家"'，big 时是 '"去年 "#,##0" 家"'"""
    if not isinstance(t, str) or t.count('{}') != 1: raise PageError(f'the label {t!r} needs one {{}} where the number goes, e.g. "{{}} 家"')      # 12-24：原来是看不懂的 ValueError
    a, b = t.split('{}')
    return (f'"{a}"' if a else '') + ('#,##0' if big else '0') + ('.' + '0' * d if d else '') + (f'"{b}"' if b else '')
def unfn(f):
    return f('{}')

def F(spec):
    return parse(spec)[1]

C = {}
def layout(page, name, spec):
    def deco(cls):
        cls.page, cls.name, cls.spec, cls.fields = page, name, spec, F(spec)
        C[page] = cls
        return cls
    return deco

@layout('目录', 'contents', 'title, items[name, text]')
class _:
    def sample(T, lang): return rec_json(F(_.spec), (T['contents'], T['menu']))
    def inner(p): a, b = rec_inner(F(_.spec), p, 'page'); return dict(contents=a, menu=b)

def section(page, name, k):
    @layout(page, name, 'number, title, text')
    class S:
        def sample(T, lang): return rec_json(S.fields, (k,) + tuple(T['menu'][k - 1]))
        def inner(p): return dict(section=rec_inner(S.fields, p, 'page'))
    return S
section('过渡1', 'section-spool', 1); section('过渡2', 'section-sky', 2); section('过渡3', 'section-dark', 3); section('过渡4', 'section-cones', 4)

@layout('营收', 'revenue-chart', 'title, value, text, note, series, target?, values[], targets?[], max?, months[]')
class _r:
    def sample(T, lang):
        from indigo_base import REAL, GOAL
        dv = 100 if lang == 'en' else 1
        d = (lambda v: v / dv) if dv != 1 else (lambda v: v)
        return rec_json(_r.fields, tuple(T['chart'][:3]) + (T['chart'][3], T['chart'][4], T['chart'][5], [d(v) for v in REAL], [d(v) for v in GOAL], d(1600), T['months']))
    def inner(p):
        a, v, t, n, s, g, R, G, mx, mo = rec_inner(_r.fields, p, 'page')
        # 12-24：没有每月目标（只有一个全年目标的年终总结很常见）就不写 targets，图上只有柱子、没有红线；写了 targets 就要给红线起个名字
        if G is not None and not g: raise PageError('"targets" is given without "target": add the name of the red line, e.g. "target": "每月目标"')
        if G is None: g = None
        if mx is None:      # 不写就按数据自动取一个整齐的最大值；左上角大数字、一句话底下的柱子再压低一点，别顶到字
            import re
            from indigo_a import automax
            from indigo_b import tw
            n_ = len(R); cw = 1936 / n_; bw = cw / 1.02; need = []
            big_w = tw(re.sub(r'<small[^>]*>.*?</small>', '', v), 290) * .97 + tw(''.join(re.findall(r'<small[^>]*>(.*?)</small>', v)), 130)
            from indigo_core import comma_drop      # 大数字带千分位逗号时小字往下让了 14，底下的柱子跟着再压低一点
            for x0, w_, ylim in ((104, big_w, 450), (124, tw(re.sub('<[^>]+>', '', t), 36), 540 + comma_drop(v))):
                k = 1 - (ylim - 222) / 866
                need += [r / k for i, r in enumerate(R) if -8 + cw * (i + .5) - bw / 2 < x0 + w_ and -8 + cw * (i + .5) + bw / 2 > x0]
            mx = automax(max(R + (G or [])))
            if need and max(need) > mx: mx = automax(max(need) / 1.05)
        return dict(chart=(a, v, t, n, s, g), _values=R, _targets=G, _max=mx, months=mo)

@layout('分区域', 'woven-table', 'title, header[], rows[name, previous, current, reason]')
class _t:
    def sample(T, lang):
        rows = [(a, float(x), float(y), w) if lang == 'en' else (a, x, y, w) for a, x, y, w in T['region']]
        return rec_json(_t.fields, (T['table_t'], T['table_h'], rows))
    def inner(p): a, h, rows = rec_inner(_t.fields, p, 'page'); return dict(table_t=a, table_h=tuple(h), region=rows)

@layout('团队', 'rope-team', 'title, items[name, text]')
class _h:
    def sample(T, lang): return rec_json(_h.fields, (T['team_t'], T['team']))
    def inner(p): a, L = rec_inner(_h.fields, p, 'page'); return dict(team_t=a, team=L)

@layout('时间线', 'knots', 'title, items[month, name, text]')
class _l:
    def sample(T, lang): return rec_json(_l.fields, (T['time_t'], T['nodes']))
    def inner(p): a, L = rec_inner(_l.fields, p, 'page'); return dict(time_t=a, nodes=L)

@layout('成果', 'ring-wins', 'title, value, text, items[value, text]')
class _w:
    def sample(T, lang): return rec_json(_w.fields, (T['wins_t'][0], 91, T['wins_t'][1], T['wins']))
    def inner(p): a, r, b, L = rec_inner(_w.fields, p, 'page'); return dict(wins_t=(a, b), rate=r, wins=L)

@layout('问题', 'tangle-fix', 'title, items[problem, fix]')
class _g:
    def sample(T, lang): return rec_json(_g.fields, (T['fix_t'], T['fix']))
    def inner(p): a, L = rec_inner(_g.fields, p, 'page'); return dict(fix_t=a, fix=L)

@layout('计划', 'plan', 'title, note, items[name, goal, month]')
class _e:
    def sample(T, lang): return rec_json(_e.fields, tuple(T['plan_t']) + (T['plan'],))
    def inner(p): a, b, L = rec_inner(_e.fields, p, 'page'); return dict(plan_t=(a, b), plan=L)

@layout('排名', 'rank-lines', 'title, note, periods[], items[name, ranks[], text, swatch], key?')
class _rk:
    def sample(T, lang): return {k: v for k, v in rec_json(_rk.fields, tuple(T['ranks']) + (None,)).items() if k != 'key'}
    def inner(p):
        a, b, c, L, k = rec_inner(_rk.fields, p, 'page'); nm = [x[0] for x in L]
        if k is not None and k not in nm: raise PageError(f'"key" is "{k}", which is not one of the names in "items": ' + ', '.join(f'"{x}"' for x in nm))
        for j, q in enumerate(c):
            v = [x[1][j] for x in L]
            if sorted(v) != list(range(1, len(L) + 1)): raise PageError(f'the ranks for "{q}" are {v}; with {len(L)} items each period uses every place from 1 to {len(L)} exactly once')
        return dict(ranks=(a, b, c, L, None if k is None else nm.index(k)))

@layout('分工', 'duty-matrix', 'title, labels(lead, support), people[name, photo?], items[name, text, lead, support[]]')
class _dm:
    def sample(T, lang):
        a, l, P, R = T['duty']; nm = [x for x, _ in P]
        return rec_json(_dm.fields, (a, l, P, [(x, y, next(nm[i] for i, v in w.items() if v), [nm[i] for i, v in w.items() if not v]) for x, y, w in R]))
    def inner(p):
        a, l, P, R = rec_inner(_dm.fields, p, 'page'); nm = [x for x, _ in P]; at = lambda i, k, v: f'"items" entry {i + 1}, "{k}" is "{v}", which is not one of the names in "people": ' + ', '.join(f'"{x}"' for x in nm)
        if len(set(nm)) != len(nm): raise PageError('two entries in "people" have the same name; tell them apart so each job can point to one person')
        Q = []
        for i, (x, q) in enumerate(P):
            q = i + 1 if q is None else q
            if not isinstance(q, str) and (isinstance(q, bool) or not isinstance(q, int) or not 1 <= q <= 8): raise PageError(f'"people" entry {i + 1}, "photo" should be 1-8 (a sample portrait) or the file name of a picture in source/media/')
            Q.append((x, q))
        for i, (_, _, o, w) in enumerate(R):
            for k, v in [('lead', o)] + [('support', v) for v in w]:
                if v not in nm: raise PageError(at(i, k, v))
            if o in w: raise PageError(f'"items" entry {i + 1}: "{o}" is both "lead" and in "support"; keep one')
        return dict(duty=(a, l, Q, [(x, y, {**{nm.index(v): 0 for v in w}, nm.index(o): 1}) for x, y, o, w in R]))

@layout('绣章', 'badge-columns', 'title, items[name, text, badge]')
class _bc:
    def sample(T, lang):
        from indigo_k import BADGE
        back = {v: k for k, v in BADGE.items()}; a, L = T['slant']; return rec_json(_bc.fields, (a, [(x, y, back[g]) for x, y, g in L]))
    def inner(p):
        from indigo_k import BADGE
        a, L = rec_inner(_bc.fields, p, 'page')
        for i, (_, _, g) in enumerate(L):
            if g not in BADGE: raise PageError(f'"items" entry {i + 1}, "badge" is "{g}", which is not one of the embroidered badges: ' + ', '.join(BADGE))
        return dict(slant=(a, [(x, y, BADGE[g]) for x, y, g in L]))

@layout('大格', 'stat-quilt', 'title, note, cards[name, value, change, trend[], up], months[]')
class _sq:
    def sample(T, lang):
        a, b, said = T['quilt']; return rec_json(_sq.fields, (a, b, [(n, *q, sp, up) for (n, _, _, sp, up), q in zip(T['dash'][2], said)], T['months']))
    def inner(p):
        a, b, L, mo = rec_inner(_sq.fields, p, 'page')
        if len(L) == 5: raise PageError('"cards" has 5 entries; this layout takes 4 or 6. Add one, drop one, or use "dashboard"')
        return dict(quilt=(a, b, None, L, mo))

@layout('手风琴', 'accordion', 'title, main(name, value, text, picture), items[name, value, text?, picture]')
class _ac:
    def sample(T, lang):
        t, m, L, im = T['fold']; p = rec_json(_ac.fields, (t, (*m, im[0]), [(*x, k) for x, k in zip(L, im[1:])]))
        for it in p['items']:
            if not it['text']: del it['text']
        return p
    def inner(p):
        t, m, L = rec_inner(_ac.fields, p, 'page'); return dict(fold=(t, m[:3], [(a, v, c or '') for a, v, c, _ in L], [m[3]] + [k for *_, k in L]))

@layout('垂布', 'hanging-list', 'title, columns[name, items[when?, name]], unit?')
class _hl:
    def sample(T, lang):
        p = rec_json(_hl.fields, T['hang'])
        for c in p['columns']:
            for it in c['items']:
                if not it['when']: del it['when']
        if not p['unit']: del p['unit']
        return p
    def inner(p):
        a, L, u = rec_inner(_hl.fields, p, 'page'); return dict(hang=(a, [(n, [(w or '', x) for w, x in q]) for n, q in L], u or ''))

@layout('截图放大', 'screen-zoom', 'title, image, items[name, text, x?, y?]')
class _sz:
    """x、y：要点在截图上的位置，左边、上边量起的百分比"""
    def sample(T, lang):
        a, L, im = T['window']
        def pc(v, o, s): return next(q for d in (0, 1, 2) for q in [round((v - o) / s, d)] if round(o + q * s) == v)
        return rec_json(_sz.fields, (a, im, [(x, y, pc(px, 740, 12.1), pc(py, 300, 8.1)) for x, y, (px, py) in L]))
    def inner(p):
        a, im, L = rec_inner(_sz.fields, p, 'page'); w, h = 1210, 810; Q = []
        if '.' in str(im):
            import indigo_env; from indigo_metrics import image_size
            f = indigo_env.ROOT / 'source/media' / im
            if not f.is_file(): raise PageError(f'picture "{im}" not found: copy the picture (PNG or JPG) into source/media/ and write its file name, e.g. "my-screen.png"')
            w, h = image_size(f); k = max(1210 / w, 810 / h); w, h = w * k, h * k
        for i, (n, t, x, y) in enumerate(L):
            if (x is None) != (y is None): raise PageError(f'"items" entry {i + 1} has only one of "x" and "y"; give both (percent from the left and from the top of the picture), or neither')
            if x is None: Q.append((n, t, (None, None))); continue
            px, py = round(740 + w * x / 100), round(300 + h * y / 100)
            if not (760 <= px <= 1890 and 320 <= py <= 1050): raise PageError(f'"items" entry {i + 1}: the spot at x {x}, y {y} is not on the slide. The picture runs off the right and the bottom, so x can be {round(2000 / w) + 1}-{int(115000 / w)} and y {round(2000 / h) + 1}-{int(75000 / h)}. Crop the picture so that this part is nearer the top left')
            Q.append((n, t, (px, py)))
        return dict(window=(a, Q, im))

@layout('结束', 'closing', 'title, text, size?, byline')
class _z:
    def sample(T, lang): return rec_json(_z.fields, tuple(T['thanks']) + (T['cover'][2],))
    def inner(p):
        a, b, s, by = rec_inner(_z.fields, p, 'page')
        if s is None:
            from indigo_a import em; s = min(264, int(776 / em(a)))      # 不写就按字数自动定字号：两个汉字 264，Thank you 166
        return dict(thanks=(a, b, s), cover=('', '', by))

@layout('按期率', 'pins', 'title, note, categories[], chart_name, series, values[]')
class _p:
    def sample(T, lang): return rec_json(_p.fields, tuple(T['pins']) + ([75, 78, 80, 83, 82, 84, 87, 91],))
    def inner(p): return dict(pins=rec_inner(_p.fields, p, 'page'))

@layout('客户分层', 'bubbles', 'title, note, items[name, x, y, size], chart_name, labels[], x_label')
class _b:
    def sample(T, lang):
        a, b, pts, l, wd, xf = T['tiers']; dv = 100 if lang == 'en' else 1
        x = xf.replace('0', '{}', 1).replace('"', '')
        assert xl(x) == xf, (x, xf)
        return rec_json(_b.fields, (a, T['tiers_tr'], [(n, u, v, w / dv if dv != 1 else w) for n, u, v, w in pts], l, wd, x))
    def inner(p): a, n, pts, l, wd, x = rec_inner(_b.fields, p, 'page'); return dict(tiers=(a, '', pts, l, tuple(wd), xl(x)), tiers_tr=n)

@layout('比率', 'rate-rings', 'title, note, items[name, value], chart_name, text, key_note')
class _c:
    def sample(T, lang): return rec_json(_c.fields, tuple(T['crings']) + (T['cringsk'],))
    def inner(p): *c, k = rec_inner(_c.fields, p, 'page'); return dict(crings=tuple(c), cringsk=k)

@layout('看板', 'dashboard', 'title, note, cards[name, value, change, trend[], up], months[]')
class _d:
    def sample(T, lang): return rec_json(_d.fields, tuple(T['dash']) + (T['months'],))
    def inner(p): a, b, L, mo = rec_inner(_d.fields, p, 'page'); return dict(dash=(a, b, L), months=mo)

@layout('目录B', 'contents-cards', 'title, items[name, text]')
class _mb:
    def sample(T, lang): return rec_json(_mb.fields, (T['contents'], T['menu']))
    def inner(p): a, L = rec_inner(_mb.fields, p, 'page'); return dict(contents=a, menu=L)

@layout('目录C', 'contents-list', 'title, page_label, items[name, text]')
class _mc:
    def sample(T, lang): return rec_json(_mc.fields, (T['menuw'][0], unfn(T['menuw'][1]), T['menu']))
    def inner(p): a, f, L = rec_inner(_mc.fields, p, 'page'); return dict(menuw=(a, tpl_fn(f)), menu=L)

@layout('累计', 'cumulative-line', 'title, note, categories[], values[], previous[], chart_name, label, previous_label, previous_name')
class _cu:
    def sample(T, lang):
        a, b, c, v, pv, l, fm = T['cum']; x, y = unfn(fm[3]), unfn(fm[4])
        assert (xl(x), xl(y)) == fm[:2], (x, y, fm)
        return rec_json(_cu.fields, (a, b, c, v, pv, l, x, y, fm[2]))
    def inner(p):
        a, b, c, v, pv, l, x, y, nm = rec_inner(_cu.fields, p, 'page')
        import indigo_chart; d = indigo_chart.places(v, pv); big = max(list(v) + list(pv)) >= 1000
        return dict(cum=(a, b, c, v, pv, l, (xl(x, d, big), xl(y, d, big), nm, tpl_fn(x, d, big), tpl_fn(y, d, big))))
