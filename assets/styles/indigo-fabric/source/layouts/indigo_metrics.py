"""字宽表（字号 100 时每个字多宽，像素）和图片尺寸，只用 Python 自带的东西。表由 tools 里的量字脚本从样稿字体量出来。"""
import json, pathlib, struct
_M = json.loads(pathlib.Path(__file__).with_name('indigo_metrics.json').read_text())
_T = {}
def width(font, c):
    if font not in _T:
        d = {}
        for w, R in _M[font]['widths'].items():
            for a, b in R:
                for cp in range(a, b + 1): d[cp] = float(w)
        _T[font] = (d, _M[font]['missing'])
    d, miss = _T[font]
    return d.get(ord(c), miss)
def image_size(path):
    """PNG / JPEG 的宽高"""
    b = pathlib.Path(path).read_bytes()
    if b[:8] == b'\x89PNG\r\n\x1a\n': return struct.unpack('>II', b[16:24])
    i = 2
    while i < len(b):
        if b[i] != 0xFF: i += 1; continue
        m = b[i + 1]; ln = struct.unpack('>H', b[i + 2:i + 4])[0]
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC): h, w = struct.unpack('>HH', b[i + 5:i + 9]); return w, h
        i += 2 + ln
    raise ValueError('unknown image format: ' + str(path))
