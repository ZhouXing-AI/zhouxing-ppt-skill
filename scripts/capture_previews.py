#!/usr/bin/env python3
"""Screenshot slides with headless Google Chrome: check a finished deck, or refresh a theme's previews.

  python3 scripts/capture_previews.py --deck /path/to/new-deck/index.html --out /path/to/shots
                                  every page of a built deck as PNG (1920×1080), to look at before delivery
  python3 scripts/capture_previews.py --style steel            # maintainers: theme previews + artwork sheet
  python3 scripts/capture_previews.py --style steel --pages 3,12-14
  python3 scripts/capture_previews.py --style steel --artwork-only

Builds the theme's English sample deck in a temporary folder, opens it in headless Google Chrome
(driven through the DevTools protocol, no extra Python packages), waits until fonts are loaded,
the player has scaled the slide and no animation is running, then screenshots just the slide.

With --style it writes
        assets/styles/<id>/previews/slide-NN.webp   one per page, 1280×720
        assets/styles/<id>/previews/artwork.webp    every artwork in the library on one sheet
WebP needs Pillow (pip install pillow); without it PNG files are written instead.
Preview images for pages that no longer exist are removed.
Chrome is looked up in the usual places; pass --chrome or set CHROME to override.
"""
import argparse
import base64
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

from build_deck import build
from create_deck import overlay

SKILL = Path(__file__).resolve().parents[1]
CHROME_PATHS = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser',
                r'C:\Program Files\Google\Chrome\Application\chrome.exe']
STATE = r"""
(async () => {
  await document.fonts.ready;
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const stage = document.querySelector('#stage');
  if (!stage) return JSON.stringify({error: 'no stage'});
  const r = stage.getBoundingClientRect();
  const slides = [...document.querySelectorAll('section.slide')];
  return JSON.stringify({x: r.x, y: r.y, w: r.width, h: r.height, slides: slides.length,
    active: slides.findIndex(e => e.classList.contains('active')) + 1,
    running: document.getAnimations().filter(a => a.playState === 'running').length + (document.querySelector('.slide.active img[data-key=""]') ? 1 : 0),  // Joinery draws its pictures after opening
    ready: document.readyState});
})()
"""


class Socket:
    """Minimal WebSocket client for the DevTools protocol (text frames only)."""

    def __init__(self, url):
        u = urllib.parse.urlparse(url)
        self.s = socket.create_connection((u.hostname, u.port), timeout=180)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f'GET {u.path} HTTP/1.1\r\nHost: {u.hostname}:{u.port}\r\nUpgrade: websocket\r\n'
                        f'Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
        head = b''
        while b'\r\n\r\n' not in head:
            head += self.s.recv(1)
        if b' 101 ' not in head.split(b'\r\n', 1)[0]:
            raise SystemExit('DevTools refused the connection')

    def send(self, text):
        data, mask = text.encode(), os.urandom(4)
        n = len(data)
        head = bytes([0x81]) + (bytes([0x80 | n]) if n < 126 else bytes([0x80 | 126]) + n.to_bytes(2, 'big') if n < 65536
                                else bytes([0x80 | 127]) + n.to_bytes(8, 'big'))
        self.s.sendall(head + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def _read(self, n):
        buf = b''
        while len(buf) < n:
            chunk = self.s.recv(n - len(buf))
            if not chunk:
                raise SystemExit('DevTools connection closed')
            buf += chunk
        return buf

    def recv(self):
        parts = []
        while True:
            b1, b2 = self._read(2)
            n = b2 & 0x7F
            if n == 126:
                n = int.from_bytes(self._read(2), 'big')
            elif n == 127:
                n = int.from_bytes(self._read(8), 'big')
            payload = self._read(n)
            if b1 & 0x0F == 0x8:
                raise SystemExit('DevTools connection closed')
            if b1 & 0x0F in (0x9, 0xA):
                continue
            parts.append(payload)
            if b1 & 0x80:
                return b''.join(parts).decode()


class Browser:
    def __init__(self, chrome):
        self.profile = tempfile.mkdtemp(prefix='zx-capture-')
        self.proc = subprocess.Popen([chrome, '--headless=new', '--remote-debugging-port=0', f'--user-data-dir={self.profile}',
                                      '--hide-scrollbars', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
                                      '--force-prefers-reduced-motion', 'about:blank'],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        port_file = Path(self.profile) / 'DevToolsActivePort'
        for _ in range(300):
            if port_file.exists() and port_file.read_text().strip():
                break
            time.sleep(0.1)
        else:
            self.close()
            raise SystemExit('Chrome did not start')
        port = port_file.read_text().split()[0]
        for _ in range(100):
            pages = [t for t in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list')) if t['type'] == 'page']
            if pages:
                break
            time.sleep(0.1)
        else:
            self.close()
            raise SystemExit('Chrome has no page')
        self.ws, self.n = Socket(pages[0]['webSocketDebuggerUrl']), 0

    def call(self, method, **params):
        self.n += 1
        self.ws.send(json.dumps({'id': self.n, 'method': method, 'params': params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get('id') == self.n:
                if 'error' in msg:
                    raise SystemExit(f"{method}: {msg['error']}")
                return msg['result']

    def js(self, expression):
        r = self.call('Runtime.evaluate', expression=expression, awaitPromise=True, returnByValue=True)
        if 'exceptionDetails' in r:
            raise SystemExit('page error: ' + str(r['exceptionDetails'].get('text')))
        return r['result'].get('value')

    def shot(self, clip):
        return base64.b64decode(self.call('Page.captureScreenshot', format='png', clip=dict(clip, scale=1))['data'])

    def close(self):
        try:
            self.proc.terminate()
            self.proc.wait(timeout=10)
        except Exception:
            self.proc.kill()
        shutil.rmtree(self.profile, ignore_errors=True)


def capture_slide(browser, deck, page, width):
    height = width * 9 // 16
    browser.call('Emulation.setDeviceMetricsOverride', width=width + 24, height=height + 102, deviceScaleFactor=1, mobile=False)
    browser.call('Emulation.setEmulatedMedia', features=[{'name': 'prefers-reduced-motion', 'value': 'reduce'}])
    browser.call('Page.enable')
    browser.call('Page.navigate', url='about:blank')
    browser.call('Page.navigate', url=deck.as_uri() + f'#{page}')
    state, deadline = None, time.time() + 150
    while time.time() < deadline:
        time.sleep(0.4)
        try:
            state = json.loads(browser.js(STATE))
        except (TypeError, ValueError):
            continue
        if (state.get('ready') == 'complete' and state.get('active') == page and not state.get('running')
                and abs(state['w'] - width) < 0.6 and abs(state['h'] - height) < 0.6):
            break
    else:
        raise SystemExit(f'page {page} never became ready: {state}')
    time.sleep(0.6)
    again = json.loads(browser.js(STATE))
    if any(abs(again[k] - state[k]) > 0.01 for k in 'xywh') or again['active'] != page or again['running']:
        raise SystemExit(f'page {page} moved while waiting')
    return browser.shot({'x': again['x'], 'y': again['y'], 'width': again['w'], 'height': again['h']}), again['slides']


ARTWORK_PAGE = """<!doctype html><meta charset="utf-8"><style>
body{margin:0;background:%(bg)s;font:500 15px/1.3 -apple-system,"Segoe UI",Arial,sans-serif;color:%(ink)s}
main{display:grid;grid-template-columns:repeat(%(cols)d,220px);gap:22px 18px;padding:34px 36px 38px;width:max-content}
figure{margin:0;text-align:center}img{width:220px;height:220px;object-fit:contain;display:block}
figcaption{margin-top:6px;opacity:.72;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
</style><main>%(cells)s</main>"""


def capture_artwork(browser, theme, out_dir, background, ink):
    catalog = json.loads((theme / 'graphics/catalog.json').read_text(encoding='utf-8'))
    cells = []
    for asset in catalog['assets']:
        kind, path = asset['data_url'].split('@@zx:b64:', 1)
        data = base64.b64encode((theme / path.rstrip('@')).read_bytes()).decode()
        cells.append(f'<figure><img src="{kind}{data}"><figcaption>{asset.get("name_en", asset["id"])}</figcaption></figure>')
    cols = 6
    page = Path(tempfile.mkdtemp(prefix='zx-artwork-')) / 'artwork.html'
    page.write_text(ARTWORK_PAGE % {'bg': background, 'ink': ink, 'cols': cols, 'cells': ''.join(cells)}, encoding='utf-8')
    rows = -(-len(cells) // cols)
    width, height = 36 * 2 + cols * 220 + (cols - 1) * 18, 34 + 38 + rows * 246 + (rows - 1) * 22
    browser.call('Emulation.setDeviceMetricsOverride', width=width, height=height, deviceScaleFactor=1, mobile=False)
    browser.call('Page.navigate', url=page.as_uri())
    time.sleep(1.5)
    browser.js('Promise.all([...document.images].map(i => i.decode()))')
    raw = browser.shot({'x': 0, 'y': 0, 'width': width, 'height': height})
    shutil.rmtree(page.parent, ignore_errors=True)
    return raw


def save(raw, path, size=None):
    try:
        from io import BytesIO
        from PIL import Image
    except ImportError:
        path = path.with_suffix('.png')
        path.write_bytes(raw)
        return path
    image = Image.open(BytesIO(raw)).convert('RGB')
    if size and image.size != size:
        image = image.resize(size, Image.LANCZOS)
    image.save(path, 'WEBP', quality=86, method=6)
    return path


def page_list(text, total):
    if not text:
        return list(range(1, total + 1))
    pages = set()
    for part in text.split(','):
        a, _, b = part.partition('-')
        pages.update(range(int(a), int(b or a) + 1))
    return sorted(p for p in pages if 1 <= p <= total)


def capture_deck(chrome, deck, out, pages):
    if not deck.is_file():
        raise SystemExit('no such deck: ' + str(deck))
    out.mkdir(parents=True, exist_ok=True)
    browser = Browser(chrome)
    written = []
    try:
        first, total = capture_slide(browser, deck, 1, 1920)
        long = json.loads(browser.js('JSON.stringify(window.deckFitReport ? deckFitReport() : [])'))
        for page in page_list(pages, total):
            raw = first if page == 1 else capture_slide(browser, deck, page, 1920)[0]
            path = out / f'slide-{page:02d}.png'
            path.write_bytes(raw)
            written.append(str(path))
            print('captured page', page, 'of', total, flush=True)
    finally:
        browser.close()
    print(json.dumps({'deck': str(deck), 'pages': total, 'written': len(written), 'folder': str(out)}, indent=1))
    for x in long:
        print(f'TOO LONG page {x["page"]} ({x["title"]}): “{x["text"]}” {x["why"]}')
    if long:
        print(f'{len(long)} place(s) need shorter text, fewer items or a second page.')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--deck', type=Path, help='a built deck (index.html) to screenshot page by page')
    p.add_argument('--out', type=Path, help='folder for the --deck screenshots')
    p.add_argument('--style', help='theme id: refresh assets/styles/<id>/previews/')
    p.add_argument('--pages', help='e.g. 1,4,10-12 (default: every page)')
    p.add_argument('--width', type=int, default=1280, help='saved width in pixels (default 1280)')
    p.add_argument('--artwork-only', action='store_true')
    p.add_argument('--chrome', default=os.environ.get('CHROME'))
    a = p.parse_args()
    chrome = a.chrome or next((c for c in CHROME_PATHS if Path(c).exists()), None) or shutil.which('google-chrome')
    if not chrome:
        p.error('Google Chrome not found; pass --chrome /path/to/chrome')
    if a.deck:
        if not a.out or a.style:
            p.error('--deck needs --out and no --style')
        return capture_deck(chrome, a.deck.expanduser().resolve(), a.out.expanduser().resolve(), a.pages)
    styles = {s['id']: s for s in json.loads((SKILL / 'styles.json').read_text(encoding='utf-8'))['styles']}
    if a.style not in styles:
        p.error('--deck or --style is required; styles: ' + ', '.join(styles))
    theme = SKILL / 'assets/styles' / a.style
    out_dir = theme / 'previews'
    out_dir.mkdir(exist_ok=True)
    browser = Browser(chrome)
    work = Path(tempfile.mkdtemp(prefix='zx-preview-'))
    written = []
    try:
        if not a.artwork_only:
            project = work / 'deck'
            for name in ('source', 'fonts', 'graphics', 'licenses'):
                if (theme / name).is_dir():
                    shutil.copytree(theme / name, project / name)
            if (theme / 'locales/en').is_dir():
                overlay(theme / 'locales/en', project)
            meta = json.loads((theme / 'deck.json').read_text(encoding='utf-8'))
            meta['lang'] = 'en'
            (project / 'deck.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding='utf-8')
            deck = Path(build(project)['output'])
            first, total = capture_slide(browser, deck, 1, 1600)
            for page in page_list(a.pages, total):
                raw = first if page == 1 else capture_slide(browser, deck, page, 1600)[0]
                written.append(save(raw, out_dir / f'slide-{page:02d}.webp', (a.width, a.width * 9 // 16)).name)
                print('captured page', page, 'of', total, flush=True)
            for old in out_dir.glob('slide-*.*'):
                if int(old.stem.split('-')[1]) > total:
                    old.unlink()
        palette = styles[a.style].get('palette') or ['#FFFFFF', '#222222']
        if (theme / 'graphics/catalog.json').is_file():      # themes without an artwork library have no artwork sheet
            written.append(save(capture_artwork(browser, theme, out_dir, palette[0], palette[1]), out_dir / 'artwork.webp').name)
    finally:
        browser.close()
        shutil.rmtree(work, ignore_errors=True)
    print(json.dumps({'style': a.style, 'written': written}, indent=1))


if __name__ == '__main__':
    sys.exit(main())
