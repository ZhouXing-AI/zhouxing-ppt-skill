#!/usr/bin/env python3
"""Copy one theme into a new deck project and build it once. Python 3 standard library only.

  python3 scripts/create_deck.py --style steel --lang en --out /path/to/new-deck

The new project starts as the theme's full sample deck (every layout of the theme). Rewrite
source/slides.html (Indigo, Steel, Warm, Joinery: source/pages.json) with the real content, keep the layouts you need,
then run build_deck.py.
--prompt / --prompt-file only pick the language (Chinese characters → zh-CN, otherwise en);
they do not write slides.
"""
import argparse
import json
import re
import shutil
from pathlib import Path

from build_deck import build, is_han

SKILL = Path(__file__).resolve().parents[1]
COPIED = ('source', 'fonts', 'graphics', 'licenses')


def infer_language(text):
    return 'zh-CN' if any(is_han(c) for c in text) else 'en'


def file_name(title):
    """A download file name from the title: drop characters file systems refuse, keep the rest."""
    name = re.sub(r'[\\/:*?"<>|\x00-\x1f]+', ' ', title)
    name = re.sub(r'\s+', ' ', name).strip(' .')[:80].strip(' .')
    return (name or 'presentation') + '.html'


def overlay(src, dst):
    """Copy a locale folder over the project: same relative paths replace the English files."""
    for path in sorted(src.rglob('*')):
        if path.is_file() and path.name != 'deck.json':
            target = dst / path.relative_to(src)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--style', required=True, help='theme id from styles.json')
    p.add_argument('--out', required=True, help='new or empty folder for the deck project')
    p.add_argument('--lang', choices=['auto', 'zh-CN', 'en'], default='auto',
                   help='deck language; auto reads --prompt / --prompt-file (default: auto)')
    p.add_argument('--title', help='deck title (you can also edit deck.json later)')
    group = p.add_mutually_exclusive_group()
    group.add_argument('--prompt', help="the user's brief, only used to pick the language")
    group.add_argument('--prompt-file', type=Path)
    a = p.parse_args()

    styles = json.loads((SKILL / 'styles.json').read_text(encoding='utf-8'))['styles']
    ids = [s['id'] for s in styles]
    if a.style not in ids:
        p.error('unknown style; available: ' + ', '.join(ids))
    text = a.prompt or ''
    if a.prompt_file:
        try:
            text = a.prompt_file.expanduser().read_text(encoding='utf-8')
        except OSError as e:
            p.error(str(e))
    lang = a.lang if a.lang != 'auto' else infer_language(text or a.title or '')

    theme = SKILL / 'assets/styles' / a.style
    locale = theme / 'locales' / lang
    if lang != 'en' and not locale.is_dir():
        p.error('this theme has no ' + lang + ' template')
    out = Path(a.out).expanduser().resolve()
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        p.error('--out must be a new or empty folder; existing work is never overwritten')
    out.mkdir(parents=True, exist_ok=True)

    for name in COPIED:
        if (theme / name).is_dir():
            shutil.copytree(theme / name, out / name)
    meta = json.loads((theme / 'deck.json').read_text(encoding='utf-8'))
    if locale.is_dir():
        overlay(locale, out)
        if (locale / 'deck.json').exists():
            meta.update(json.loads((locale / 'deck.json').read_text(encoding='utf-8')))
    meta['lang'] = lang
    if a.title:
        meta.update({'title': a.title, 'subtitle': '', 'download_name': file_name(a.title)})
    (out / 'deck.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'style': a.style, 'language': lang, **build(out)}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
