"""四种版式右边的那幅图：不写 art 用主题自带的；写 art 就放用户或 Agent 自己画的图（单独一个物件，纯色底或透明底，底色自动去掉）。"""
import sys
from html import escape
import indigo_env, indigo_cutout as cutout
OWN = {'prose': ('books', '线装书', 'Thread-bound books'), 'big-number': ('colour-fan', '色卡扇', 'Colour fan'), 'qa': ('knit', '织片', 'Knitting'), 'questions': ('question', '红绳问号', 'Question mark made of red rope')}
NOW = [None]      # 这一页自己的图：(文件, 说明)
def pick(layout, art, alt='', where=''):
    """这一页放哪幅：没写 art 就用自带的；写错文件名、图不能用，就停下来说清楚"""
    from indigo_schema import PageError
    NOW[0] = None
    if art is None: return
    name = str(art).removeprefix('source/').removeprefix('media/'); p = indigo_env.ROOT / 'source/media' / name
    if not name.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')) or '/' in name or not p.is_file(): raise PageError(f'"art" picture "{art}" not found: copy the picture (PNG, JPG or WebP) into source/media/ and write its file name, e.g. "art": "van.png"')
    dark = layout == 'questions'
    try: q, w, h, rim = cutout.cut(str(p), 'red' if dark else 'light')
    except cutout.Bad as e: raise PageError(f'"art" picture {name} {e}') from None
    if rim: print(f'note: {where}: "art" picture {name} '+('has a shadow painted on its white floor' if rim == 'white' else 'has a black background')+f', which leaves a {rim} rim on this {"deep blue" if dark else "light"} page. '+('Save it with a transparent background, or leave "art" out here' if dark else 'Draw it again on pure white (#FFFFFF), or save it with a transparent background')+'.', file=sys.stderr)
    NOW[0] = (q.replace('\\', '/').rsplit('/', 1)[-1], str(alt or ''))
def ART(slot, file, x, y, w, h, en=False):
    """图按比例放进 x、y、w、h 这个框，居中"""
    own = next(v for v in OWN.values() if v[0] == file); src, al = NOW[0] or ('art_' + file, own[2 if en else 1]); al = escape(al)
    return f'<div class="abs reveal artwork-slot" role="img" aria-label="{al}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="{{{{{src}}}}}" alt="{al}" draggable="false"></div>'
