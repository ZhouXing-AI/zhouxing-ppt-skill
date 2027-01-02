"""The entrance each layout plays. source/parts/motion.js holds the moves; most of them read the positions straight off the page,
so they follow any number of entries. The few that cannot (a thread painted into the background, say) get their measurements from
indigo_motion.json, one set per number of entries. indigo_make.py calls dress() on every build."""
import json, pathlib
import indigo_art

HERE = pathlib.Path(__file__).parent
S = json.loads((HERE / 'indigo_motion.json').read_text(encoding='utf-8'))
KIND = dict(jpg='jpeg', png='png', webp='webp')
COUNTED = {'contents': 'items', 'summary': 'items', 'route': 'items', 'fishbone': 'items', 'duties': 'items', 'pyramid': 'items', 'flow': 'items'}


def measures(name, page):
    """What the move needs to know about this page, beyond what it can read off the slide."""
    if name == 'badge-columns': n = len(page['items']); return dict(cuts=[round(99 + 1840 / n * i, 1) for i in range(n + 1)])      # same spacing as indigo_k.slant
    if name == 'stat-quilt':      # same grid as indigo_k.quilt
        c = len(page['cards']) // 2; w = (1920 - 108 - 434) / c
        return dict(cells=[[56, 54, 432, 976]] + [[round(488 + w * (i % c)), 54 + 486 * (i // c), round(w), 486] for i in range(2 * c)])
    how = S['how'].get(name)
    if name in S['by_count']: how = S['by_count'][name].get(str(len(page[COUNTED[name]])), how)
    return how


def dress(html, page):
    """One page of HTML -> (the same page with its motion written on it, the pictures that motion needs)."""
    name = page.get('layout'); move = S['move'].get(name)
    if not move: return html, []
    if page.get('art') and name in indigo_art.OWN: move = 'books'      # the other three moves are made for the theme's own picture (a fan, knitting, a rope); this one lays any picture down
    how = measures(name, page); mark = f' data-motion="{move}"' + (" data-mo='" + json.dumps(how, separators=(',', ':')) + "'" if how else '')
    more = S['files_by_count'].get(name, {}).get(str(len(page[COUNTED[name]])), []) if name in COUNTED else []
    return html.replace('<section ', '<section' + mark + ' ', 1), S['files'].get(name, []) + more


def pictures(files):
    """Each picture once, however many pages use it."""
    return ''.join(f'<script type="text/plain" id="mo-{f.rsplit(".", 1)[0]}" data-mime="image/{KIND[f.rsplit(".", 1)[1]]}">@@zx:b64:source/motion/{f}@@</script>' for f in dict.fromkeys(files))
