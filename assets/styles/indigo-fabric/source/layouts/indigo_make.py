"""打包入口：deck 项目 → {'slides': 全部页面, 'styles': 版式样式, 'pages': 页数}。由 source/layouts.py 调用。"""
import collections, json, pathlib, re
import indigo_env, indigo_text, indigo_core, indigo_drive, indigo_motion
from indigo_schema import PageError
ID = re.compile(r'(\sid=)(["\'])([^"\'{}$]+)\2')
def unique_ids(made):
    """同一种版式用了两次，图形里的 id（剪切、花纹）会重名，第二次起在后面加上页码。第一次出现的不动。"""
    seen, out = set(), []
    for n, h in enumerate(made, 1):
        ids = {m[3] for m in ID.finditer(h)}
        clash = ids & seen
        for x in sorted(clash, key=len, reverse=True):
            y = f'{x}-p{n}'; e = re.escape(x)
            h = re.sub(rf'(\sid=["\']){e}(["\'])', rf'\g<1>{y}\2', h)
            h = re.sub(rf'url\(#{e}\)', f'url(#{y})', h)
            h = re.sub(rf'(href=["\'])#{e}(["\'])', rf'\g<1>#{y}\2', h)
        seen |= {f'{x}-p{n}' if x in clash else x for x in ids}; out.append(h)
    return out
def make(project):
    project = pathlib.Path(project); indigo_env.ROOT = project
    meta = json.loads((project / 'deck.json').read_text(encoding='utf-8'))
    lang = 'en' if meta.get('lang') == 'en' else 'zh'
    try:
        pages = json.loads((project / 'source/pages.json').read_text(encoding='utf-8'))
    except json.JSONDecodeError as e:
        raise PageError(f'source/pages.json is not valid JSON: {e}')
    if not isinstance(pages, list) or not pages or not all(isinstance(p, dict) for p in pages):
        raise PageError('source/pages.json must be a list of pages, each one an object with "layout"')
    made = indigo_drive.build(pages, lang)
    made = [indigo_motion.dress(h, p) for h, p in zip(unique_ids(made), pages)]; art = [f for _, fs in made for f in fs]; html = ''.join(h for h, _ in made)
    if lang == 'en': html = indigo_text.alts(html)
    M = indigo_core.media()
    def pic(m):      # 主题自带的图按名字找；不是自带的名字，就当作 source/media/ 里用户放进去的文件（screenshot 的 image、contact 的 codes[].image）
        f = M.get(m[1])
        if not f:
            f = m[1]
            if not re.fullmatch(r'[\w.-]+\.(png|jpe?g|webp)', f, re.I) or not (project / 'source/media' / f).is_file():
                raise PageError(f'picture "{m[1]}" not found: copy the picture (PNG or JPG) into source/media/ and write its file name, e.g. "my-qr.png"')
        return f'data:image/{dict(png="png", webp="webp").get(f.lower().rsplit(".", 1)[-1], "jpeg")};base64,@@zx:b64:source/media/{f}@@'
    html = re.sub(r'\{\{([\w.-]+)\}\}', pic, html)
    dup = [k for k, n in collections.Counter(re.findall(r'\sid=["\']([^"\'{}$]+)["\']', html)).items() if n > 1]
    if dup: raise PageError('two pages made the same element id: ' + ', '.join(dup[:8]))
    first, rest = html.split('class="slide', 1)
    return {'slides': first + 'class="slide active' + rest + indigo_motion.pictures(art), 'styles': indigo_core.styles(), 'pages': len(made)}
