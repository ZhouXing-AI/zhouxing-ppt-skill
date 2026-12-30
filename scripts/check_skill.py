#!/usr/bin/env python3
"""Check the whole Skill before a release. Python 3 standard library only.

  python3 scripts/check_skill.py            # every theme
  python3 scripts/check_skill.py steel      # one theme

For each theme in styles.json: required files, artwork catalog, font coverage records,
preview images, documentation, and a real build of the English and Chinese templates
(same steps as create_deck.py, in a temporary folder) with the page count styles.json promises.
Also checks that versions agree and that no text file contains a local user path.
Exits with status 1 when anything is wrong.
"""
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

from build_deck import build
from create_deck import COPIED, overlay

SKILL = Path(__file__).resolve().parents[1]
TEXT = {'.md', '.json', '.html', '.css', '.js', '.py', '.txt', '.yaml', '.yml', '.svg'}
LOCAL_PATH = re.compile(r'/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|[A-Za-z]:\\\\Users\\\\')


def project(theme, lang, dst):
    for name in COPIED:
        if (theme / name).is_dir():
            shutil.copytree(theme / name, dst / name)
    meta = json.loads((theme / 'deck.json').read_text(encoding='utf-8'))
    locale = theme / 'locales' / lang
    if locale.is_dir():
        overlay(locale, dst)
        if (locale / 'deck.json').exists():
            meta.update(json.loads((locale / 'deck.json').read_text(encoding='utf-8')))
    meta['lang'] = lang
    (dst / 'deck.json').write_text(json.dumps(meta, ensure_ascii=False), encoding='utf-8')


def check_theme(style, problems, work):
    sid = style['id']
    theme = SKILL / 'assets/styles' / sid
    say = lambda msg: problems.append(f'{sid}: {msg}')
    content = ('source/pages.json', 'source/layouts.py') if (theme / 'source/pages.json').is_file() else ('source/slides.html',)
    art = style.get('artwork', 0) > 0      # a theme without an artwork library has no graphics/ and no artwork sheet
    for rel in ('deck.json', 'source/shell.html', *content, *(('graphics/catalog.json',) if art else ())):
        if not (theme / rel).is_file():
            say('missing ' + rel)
    if not (SKILL / style.get('guide', '')).is_file():
        say('missing guide ' + style.get('guide', '(none)'))
    elif (theme / 'source/layouts.py').is_file():
        guide = (SKILL / style['guide']).read_text(encoding='utf-8')
        for name in re.findall(r"^@layout\('([\w-]+)'", (theme / 'source/layouts.py').read_text(encoding='utf-8'), re.M):
            if f'| `{name}` |' not in guide:
                say(f'{style["guide"]} does not describe the layout {name}')
            if not (theme / f'source/layouts/{name}.css').is_file():
                say(f'source/layouts/{name}.css is missing')
    catalog = json.loads((theme / 'graphics/catalog.json').read_text(encoding='utf-8')) if art else {'assets': []}
    ids = [a['id'] for a in catalog['assets']]
    if len(ids) != len(set(ids)):
        say('duplicate artwork ids')
    if len(ids) != style.get('artwork', 0):
        say(f'artwork: styles.json says {style.get("artwork")}, catalog has {len(ids)}')
    for asset in catalog['assets']:
        m = re.search(r'@@zx:b64:([^@]+)@@', asset.get('data_url', ''))
        if not m or not (theme / m.group(1)).is_file():
            say('artwork file missing for ' + asset['id'])
    for record in list(theme.glob('fonts/*-coverage.json')) + list(theme.glob('locales/*/fonts/*-coverage.json')):
        data = json.loads(record.read_text(encoding='utf-8'))
        font = record.parent / data['file']
        if not font.is_file() or hashlib.sha256(font.read_bytes()).hexdigest() != data['font_sha256']:
            say('coverage record does not match its font: ' + record.name)
    shots = sorted(theme.glob('previews/slide-*.*'))
    if len(shots) != style['pages']:
        say(f'previews: {len(shots)} slide images for {style["pages"]} pages')
    if art and not list(theme.glob('previews/artwork.*')):
        say('previews: artwork sheet missing')
    if not list(theme.glob('licenses/*.txt')):
        say('licenses/ is empty')
    for lang in style.get('languages', ['en']):
        dst = work / f'{sid}-{lang}'
        project(theme, lang, dst)
        try:
            result = build(dst)
        except (ValueError, OSError, KeyError) as e:
            say(f'{lang} build failed: {e}')
            continue
        if result['slides'] != style['pages']:
            say(f'{lang}: {result["slides"]} slides, styles.json says {style["pages"]}')
        print(f'  {sid} {lang}: {result["slides"]} slides, {result["bytes"] / 1e6:.1f} MB')


def main(only=None):
    problems = []
    registry = json.loads((SKILL / 'styles.json').read_text(encoding='utf-8'))
    styles = registry['styles']
    ids = [s['id'] for s in styles]
    if len(ids) != len(set(ids)):
        problems.append('styles.json: duplicate ids')
    if sorted(s['order'] for s in styles) != list(range(1, len(styles) + 1)):
        problems.append('styles.json: order must run 1..N')
    folders = sorted(p.name for p in (SKILL / 'assets/styles').iterdir() if p.is_dir())
    if folders != sorted(ids):
        problems.append(f'assets/styles folders {folders} do not match styles.json {sorted(ids)}')
    skill_md = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
    version = re.search(r'^\s*version:\s*(\S+)', skill_md, re.M)
    if not version or version.group(1) != registry['version']:
        problems.append('SKILL.md metadata.version and styles.json version differ')
    readmes = [(SKILL / name).read_text(encoding='utf-8') for name in ('README.md', 'README.en.md') if (SKILL / name).exists()]
    for s in styles:
        if f'`{s["id"]}`' not in skill_md:
            problems.append(f'SKILL.md does not list {s["id"]}')
        for text in readmes:
            if f'](references/{s["id"]}.md)' not in text:
                problems.append(f'a README does not show {s["id"]}')
    for path in SKILL.rglob('*'):
        if path.is_file() and path.suffix in TEXT and '.git' not in path.parts and path.name not in ('pdf-lib.js', 'html-to-image.js'):
            if LOCAL_PATH.search(path.read_text(encoding='utf-8', errors='ignore')):
                problems.append('local user path in ' + str(path.relative_to(SKILL)))
    work = Path(tempfile.mkdtemp(prefix='zx-check-'))
    try:
        for s in styles:
            if only is None or s['id'] == only:
                check_theme(s, problems, work)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    for p in problems:
        print('PROBLEM', p)
    print('ok' if not problems else f'{len(problems)} problem(s)')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
