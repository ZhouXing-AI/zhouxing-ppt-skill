#!/usr/bin/env python3
"""Build one offline HTML presentation from a deck project. Python 3 standard library only.

A project is what scripts/create_deck.py makes:

  deck.json            title, subtitle, download name, language and other deck metadata
  source/shell.html    the page around the slides: styles, player, toolbar, editors
  source/slides.html   the slides; this is the file you write
  source/pages.json    instead of slides.html in themes that lay pages out by themselves (Indigo, Steel, Warm, Joinery): you write
                       only the content, source/layouts.py turns it into slides.html on every build
  source/ui.json       interface strings (optional)
  source/parts/        styles and scripts that the shell pulls in
  source/media/        pictures that slides or styles embed
  fonts/               font files and their character coverage records
  graphics/            the artwork library: catalog.json and the pictures (SVG or WebP)
  licenses/            licence texts that travel inside the finished HTML

The shell and the slides use markers that are replaced here:

  @@zx:slides@@                 the content of source/slides.html
  @@zx:layout-styles@@          style sheets of the layouts in use (projects with source/pages.json)
  @@zx:include:<path>@@         the text of a project file (styles and scripts in source/parts/)
  @@zx:b64:<path>@@             a project file as base64, inside a data: URL (fonts, artwork, pictures)
  @@zx:lang@@                   deck language: en or zh-CN
  @@zx:lang-short@@             en or zh
  @@zx:title@@                  browser title: "title · subtitle"
  @@zx:deck-title@@             the deck title
  @@zx:json:deck-meta@@         deck.json
  @@zx:json:deck-ui@@           source/ui.json
  @@zx:json:artwork-library@@   graphics/catalog.json, with every artwork embedded
  @@zx:json:font-licenses@@     every file in licenses/

The result is one self-contained HTML file: fonts, artwork, scripts and licences are embedded,
so it opens offline from disk.
"""
import argparse
import base64
import hashlib
import importlib.util
import json
import re
import sys
import xml.etree.ElementTree as ET
from html import escape
from html.parser import HTMLParser
from pathlib import Path

MARK = re.compile(r'@@zx:([a-z0-9-]+)(?::([^@\s"\'<>]+))?@@')


def is_han(c):
    n = ord(c)
    return 0x3400 <= n <= 0x9fff or 0xf900 <= n <= 0xfaff or 0x20000 <= n <= 0x323af


class SlideText(HTMLParser):
    """Collect slide titles and visible text for the font check."""

    SKIP = {'style', 'script'}

    def __init__(self):
        super().__init__()
        self.titles, self.text, self.sections, self.skip, self.depth = [], [], 0, 0, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'section':
            self.depth += 1
            if self.depth == 1:          # one top-level <section> per slide; nested sections are page content
                self.sections += 1
                classes = (a.get('class') or '').split()
                if 'slide' in classes and not a.get('data-title'):
                    raise ValueError('Each slide needs a non-empty data-title; the player uses it for navigation.')
                if a.get('data-title'):
                    self.titles.append(a['data-title'])
        for key in ('data-title', 'aria-label', 'alt', 'title'):
            if a.get(key):
                self.text.append(a[key])
        if tag in self.SKIP:
            self.skip += 1

    def handle_endtag(self, tag):
        if tag == 'section' and self.depth:
            self.depth -= 1
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.text.append(data)


def inside(project, rel):
    path = (project / rel).resolve()
    if project not in path.parents:
        raise ValueError('Path leaves the project: ' + rel)
    if not path.is_file():
        raise ValueError('Missing file: ' + rel)
    return path


def json_script(data):
    return json.dumps(data, ensure_ascii=False).replace('</', '<\\/')


def check_svg(raw, name):
    root = ET.fromstring(raw)
    if root.tag.rsplit('}', 1)[-1] != 'svg':
        raise ValueError('Artwork is not an SVG: ' + name)
    if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():
        raise ValueError('SVG declarations are not supported: ' + name)
    for elem in root.iter():
        if elem.tag.rsplit('}', 1)[-1].lower() in {'script', 'foreignobject', 'iframe'}:
            raise ValueError('Artwork must be self-contained vector art: ' + name)
        for attr, value in elem.attrib.items():
            if attr.lower().startswith('on'):
                raise ValueError('SVG event handlers are not supported: ' + name)
            if attr.rsplit('}', 1)[-1] == 'href' and not value.startswith(('#', 'data:')):
                raise ValueError('SVG must not load outside files: ' + name)
            if re.search(r'(?:https?:|file:|javascript:|@import)', value, re.I):
                raise ValueError('SVG must not load outside resources: ' + name)


def resolve(text, project, data_cache, depth=0):
    """Replace include and base64 markers (includes may contain further markers)."""
    if depth > 8:
        raise ValueError('Includes nest too deeply.')

    def one(m):
        kind, arg = m.group(1), m.group(2)
        if kind == 'include':
            return resolve(inside(project, arg).read_text(encoding='utf-8'), project, data_cache, depth + 1)
        if kind == 'b64':
            if arg not in data_cache:
                path = inside(project, arg)
                raw = path.read_bytes()
                if path.suffix == '.svg':
                    check_svg(raw, arg)
                data_cache[arg] = base64.b64encode(raw).decode('ascii')
            return data_cache[arg]
        return m.group(0)
    return MARK.sub(one, text)


def deep_resolve(value, project, data_cache):
    if isinstance(value, str):
        return resolve(value, project, data_cache)
    if isinstance(value, list):
        return [deep_resolve(v, project, data_cache) for v in value]
    if isinstance(value, dict):
        return {k: deep_resolve(v, project, data_cache) for k, v in value.items()}
    return value


def check_fonts(project, text):
    """Every Chinese character in the deck must be in a bundled font (no silent fallback)."""
    needed = {ord(c) for c in text if is_han(c)}
    if not needed:
        return
    covered = set()
    for record in sorted((project / 'fonts').glob('*-coverage.json')):
        data = json.loads(record.read_text(encoding='utf-8'))
        font = inside(project, 'fonts/' + data['file'])
        if data.get('font_sha256') != hashlib.sha256(font.read_bytes()).hexdigest():
            raise ValueError('Coverage record does not match its font: ' + record.name)
        for lo, hi in data['ranges']:
            covered.update(range(lo, hi + 1))
    missing = needed - covered
    if missing:
        raise ValueError('The bundled Chinese fonts lack these characters. Rephrase, or use the Chinese '
                         'template of this theme (create_deck.py --lang zh-CN): '
                         + ''.join(chr(n) for n in sorted(missing)))


def lay_out(project):
    """source/pages.json holds only content; the theme's own source/layouts.py makes the slides."""
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec = importlib.util.spec_from_file_location('zx_layouts', project / 'source/layouts.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        made = module.make(project)
    finally:
        sys.dont_write_bytecode = keep
    (project / 'source/slides.html').write_text('<!-- Made from source/pages.json by build_deck.py. Edit pages.json; changes here are lost. -->\n'
                                                + made['slides'] + '\n', encoding='utf-8')
    return made


def build(project, output=None, check=True):
    project = Path(project).resolve()
    src = project / 'source'
    meta = json.loads((project / 'deck.json').read_text(encoding='utf-8'))
    for key in ('title', 'lang'):
        if not meta.get(key):
            raise ValueError('deck.json needs "' + key + '".')
    if meta['lang'] not in {'en', 'zh-CN'}:
        raise ValueError('deck.json lang must be en or zh-CN.')
    shell = (src / 'shell.html').read_text(encoding='utf-8')
    if (src / 'pages.json').is_file():
        made = lay_out(project)
        slides, shell = made['slides'], shell.replace('@@zx:layout-styles@@', made['styles'])
    else:
        slides = (src / 'slides.html').read_text(encoding='utf-8')
    if shell.count('@@zx:slides@@') != 1:
        raise ValueError('source/shell.html must contain @@zx:slides@@ exactly once.')
    if '@@zx:slides@@' in slides:
        raise ValueError('source/slides.html must not contain @@zx:slides@@.')

    parser = SlideText()
    parser.feed(slides)
    if not parser.sections:
        raise ValueError('source/slides.html contains no slides.')
    ui = json.loads((src / 'ui.json').read_text(encoding='utf-8')) if (src / 'ui.json').exists() else {}
    title = meta['title'] + (' · ' + meta['subtitle'] if meta.get('subtitle') else '')
    short = 'zh' if meta['lang'].startswith('zh') else 'en'
    shown_ui = ui.get(short, ui) if isinstance(ui, dict) and set(ui) <= {'en', 'zh'} else ui   # only this language's strings are shown
    if check:
        check_fonts(project, ''.join(parser.text) + title + json.dumps(shown_ui, ensure_ascii=False))

    cache = {}
    html = resolve(shell.replace('@@zx:slides@@', slides), project, cache)
    blocks = {'json:deck-meta': json_script(meta), 'json:deck-ui': json_script(ui)}
    if '@@zx:json:artwork-library@@' in html:
        catalog = json.loads(inside(project, 'graphics/catalog.json').read_text(encoding='utf-8'))
        ids = [a['id'] for a in catalog.get('assets', [])]
        if len(ids) != len(set(ids)):
            raise ValueError('graphics/catalog.json has duplicate artwork ids.')
        blocks['json:artwork-library'] = json_script(deep_resolve(catalog, project, cache))
    if '@@zx:json:font-licenses@@' in html:
        notices = {p.name: p.read_text(encoding='utf-8') for p in sorted((project / 'licenses').glob('*.txt'))}
        blocks['json:font-licenses'] = json_script(notices)
    words = {'lang': meta['lang'], 'lang-short': 'zh' if meta['lang'].startswith('zh') else 'en',
             'title': escape(title, quote=True), 'deck-title': escape(meta['title'], quote=True)}

    def final(m):
        key = m.group(1) + (':' + m.group(2) if m.group(2) else '')
        if key in blocks:
            return blocks[key]
        if key in words:
            return words[key]
        raise ValueError('Unknown marker: ' + m.group(0))
    html = MARK.sub(final, html)
    if '@@zx:' in html:
        at = html.index('@@zx:')
        raise ValueError('A marker was left unresolved: ' + html[at:at + 80])
    out = Path(output).resolve() if output else project / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding='utf-8')
    return {'output': str(out), 'slides': parser.sections, 'titles': parser.titles, 'bytes': out.stat().st_size}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--project', required=True, help='deck project folder (made by create_deck.py)')
    p.add_argument('--output', help='output HTML file (default: <project>/index.html)')
    a = p.parse_args()
    try:
        print(json.dumps(build(a.project, a.output), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, ET.ParseError, json.JSONDecodeError) as e:
        p.exit(1, 'build failed: ' + str(e) + '\n')
