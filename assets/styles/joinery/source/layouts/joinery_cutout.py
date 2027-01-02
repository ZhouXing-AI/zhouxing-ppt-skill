# -*- coding: utf-8 -*-
"""A picture the user or the agent has drawn (one object on a plain or transparent background) becomes a cut-out that stands on the page like the theme's own pictures.
Plain backgrounds are removed from the edges inward, empty margins are trimmed. Standard library only; Pillow or macOS sips is used for jpg and webp when it is there."""
import collections,  hashlib,  os,  shutil,  struct,  subprocess,  tempfile,  zlib
class Bad(Exception): pass
SIG = b'\x89PNG\r\n\x1a\n'
def _png(b):
    """PNG bytes → width, height, RGBA rows."""
    if b[:8] != SIG: raise Bad('is not really a PNG')
    i, data, plte, trns = 8, b'', b'', b''
    while i < len(b):
        n, = struct.unpack('>I', b[i:i+4]); k = b[i+4:i+8]; d = b[i+8:i+8+n]; i += 12+n
        if k == b'IHDR': w, h, bit, col, _, _, lace = struct.unpack('>IIBBBBB', d)
        elif k == b'PLTE': plte = d
        elif k == b'tRNS': trns = d
        elif k == b'IDAT': data += d
    if bit != 8 or lace: raise Bad('is a PNG with 16-bit colour or interlacing')
    ch = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[col]; raw = zlib.decompress(data); st = w*ch; prev = bytearray(st); rows = []
    for y in range(h):
        f = raw[y*(st+1)]; r = bytearray(raw[y*(st+1)+1:(y+1)*(st+1)])
        if f == 1:
            for x in range(ch, st): r[x] = (r[x]+r[x-ch]) & 255
        elif f == 2: r = bytearray([(a+u) & 255 for a, u in zip(r, prev)])
        elif f == 3:
            for x in range(st): r[x] = (r[x]+(((r[x-ch] if x >= ch else 0)+prev[x]) >> 1)) & 255
        elif f == 4:
            for x in range(st):
                a = r[x-ch] if x >= ch else 0; u = prev[x]; c = prev[x-ch] if x >= ch else 0; p = a+u-c; pa, pb, pc = abs(p-a), abs(p-u), abs(p-c)
                r[x] = (r[x]+(a if pa <= pb and pa <= pc else u if pb <= pc else c)) & 255
        prev = r
        if col == 6: rows.append(r); continue
        o = bytearray(b'\xff'*(w*4))
        if col == 2: o[0::4], o[1::4], o[2::4] = r[0::3], r[1::3], r[2::3]
        elif col == 0: o[0::4] = o[1::4] = o[2::4] = r
        elif col == 4: o[0::4] = o[1::4] = o[2::4] = r[0::2]; o[3::4] = r[1::2]
        else:
            t = bytes(trns)+b'\xff'*(256-len(trns)); p = plte+b'\0'*(768-len(plte)); o[0::4], o[1::4], o[2::4], o[3::4] = r.translate(p[0::3]), r.translate(p[1::3]), r.translate(p[2::3]), r.translate(t)
        rows.append(o)
    return w, h, rows
def _save(w, h, rows, path):
    raw = bytearray(); prev = bytes(w*4)
    for r in rows: raw += b'\x02'+bytes([(a-u) & 255 for a, u in zip(r, prev)]); prev = r
    ck = lambda k, d: struct.pack('>I', len(d))+k+d+struct.pack('>I', zlib.crc32(k+d) & 0xffffffff)
    with open(path+'.tmp', 'wb') as f: f.write(SIG+ck(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))+ck(b'IDAT', zlib.compress(bytes(raw), 9))+ck(b'IEND', b''))
    os.replace(path+'.tmp', path)
def _load(path):
    b = open(path, 'rb').read()
    try:
        from PIL import Image; import io
        im = Image.open(io.BytesIO(b)).convert('RGBA'); im.thumbnail((1500, 1500)); w, h = im.size; t = im.tobytes(); return w, h, [bytearray(t[y*w*4:(y+1)*w*4]) for y in range(h)]
    except ImportError: pass
    except Exception: raise Bad('cannot be opened as a picture')
    try:
        if b[:8] == SIG: w, h, rows = _png(b)
        else: raise Bad('is not a PNG')
    except Bad as e:
        if not shutil.which('sips'): raise Bad(f'{e}, and this computer has no tool to convert it. Save it as an ordinary PNG')
        with tempfile.TemporaryDirectory() as t:
            r = subprocess.run(['sips', '-s', 'format', 'png', path, '--out', t+'/a.png'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if r.returncode or not os.path.isfile(t+'/a.png'): raise Bad('cannot be opened as a picture')
            w, h, rows = _png(open(t+'/a.png', 'rb').read())
    k = -(-max(w, h)//1500)
    if k > 1:                                                       # very large files: every k-th pixel is plenty for one object on a slide
        W, H = w//k, h//k; out = []
        for y in range(H):
            s = rows[y*k]; o = bytearray(W*4)
            for c in range(4): o[c::4] = s[c::4*k][:W]
            out.append(o)
        w, h, rows = W, H, out
    return w, h, rows
def _clear(w, h, R):
    """Make the plain background transparent, starting from the edges; colours inside the object stay."""
    edge = [bytes(R[y][x*4:x*4+3]) for y in (0, 1, h-2, h-1) for x in range(0, w, 3)]+[bytes(R[y][x*4:x*4+3]) for x in (0, 1, w-2, w-1) for y in range(0, h, 3)]
    bg = tuple(sorted(e[i] for e in edge)[len(edge)//2] for i in range(3)); far = lambda p: max(abs(p[0]-bg[0]), abs(p[1]-bg[1]), abs(p[2]-bg[2]))
    if sum(far(e) < 26 for e in edge) < .86*len(edge): raise Bad('has no plain background to remove (its edges are not one flat colour). Draw a single object on a pure white or transparent background; a photograph with its surroundings does not fit this theme')
    lo, hi = 22, 96; tb = [bytes(min(255, abs(v-bg[i])) for v in range(256)) for i in range(3)]; D = [bytes(map(max, r[0::4].translate(tb[0]), r[1::4].translate(tb[1]), r[2::4].translate(tb[2]))) for r in R]
    def flood(gap):
        """Background reached from the edges. gap > 0: openings narrower than about 2*gap pixels count as closed, so it cannot leak into a white object through a thin spot in its outline."""
        seen = [bytearray(w) for _ in range(h)]; q = []; free = [r.translate(bytes(1 if v < lo else 0 for v in range(256))) for r in D]
        if gap:
            bits = [int(r.translate(bytes([49, 48])+bytes(254)), 2) for r in free]; wide = []; full = (1 << w)-1
            for b in bits:
                for g in range(gap): b |= b << 1 | b >> 1
                wide.append(b & full)
            shut = [0]*h
            for y in range(h):
                for t in range(max(0, y-gap), min(h, y+gap+1)): shut[y] |= wide[t]
            open_ = [format(v, f'0{w}b').encode().translate(bytes(48)+b'\1\0'+bytes(206)) for v in shut]
        else: open_ = free
        for x in range(w):
            for y in (0, h-1):
                if open_[y][x] and not seen[y][x]: seen[y][x] = 1; q.append((x, y))
        for y in range(h):
            for x in (0, w-1):
                if open_[y][x] and not seen[y][x]: seen[y][x] = 1; q.append((x, y))
        last = []
        while q:
            x, y = q.pop()
            for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                if 0 <= a < w and 0 <= b < h and not seen[b][a]:
                    if open_[b][a]: seen[b][a] = 1; q.append((a, b))
                    elif gap: last.append((a, b))
        for g in range(gap+1 if gap else 0):                         # back to the outline itself
            new = []
            for x, y in last:
                if seen[y][x] or not free[y][x]: continue
                seen[y][x] = 1; new += [(a, b) for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)) if 0 <= a < w and 0 <= b < h and not seen[b][a]]
            last = new
        return seen
    seen = flood(0); tight = flood(4)
    white = False                                                    # is the object itself white, with an outline the background leaks through?
    if sum(r.count(1) for r in seen)-sum(r.count(1) for r in tight) > .0006*w*h:
        for y0 in range(h):
            for x0 in range(w):
                if seen[y0][x0] != 1 or tight[y0][x0]: continue
                q = [(x0, y0)]; tight[y0][x0] = 3; part = []; tone = 0
                while q:
                    x, y = q.pop(); part.append((x, y)); tone += D[y][x]
                    for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                        if 0 <= a < w and 0 <= b < h and seen[b][a] == 1 and not tight[b][a]: tight[b][a] = 3; q.append((a, b))
                if len(part) > .002*w*h and tone > 4.5*len(part):    # not the flat background colour: part of the object
                    white = True
                    for x, y in part: seen[y][x] = 0
    rim = []
    for y in range(h):
        r = seen[y]
        for x in range(w):
            if r[x] == 1:
                for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                    if 0 <= a < w and 0 <= b < h and not seen[b][a]: seen[b][a] = 2; rim.append((a, b))
    for y0 in range(1, h-1, 3):                                      # background enclosed by the object, such as the hole of a handle: flat, exactly the background colour, not tiny
        for x0 in range(1, w-1, 3):
            if seen[y0][x0] or D[y0][x0] > 5: continue
            q = [(x0, y0)]; seen[y0][x0] = 3; hole = []; side = []
            while q:
                x, y = q.pop(); hole.append((x, y))
                for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                    if 0 <= a < w and 0 <= b < h and not seen[b][a]:
                        if D[b][a] < 14: seen[b][a] = 3; q.append((a, b))
                        else: side.append((a, b))
            if len(hole) > .0006*w*h and sum(D[y][x] for x, y in hole) < 6*len(hole):
                for x, y in hole: seen[y][x] = 1
                for a, b in side:
                    if not seen[b][a]: seen[b][a] = 2; rim.append((a, b))
    ys = [y for y in range(0, h, 2) if any(v != 1 for v in seen[y][::4])]; cast = {}         # the grey shadow painted on the ground: colourless, smooth, low down, touching the background
    if ys and not white:
        low = int(ys[0]+(ys[-1]-ys[0])*.45)
        best = {}
        for tint in (.4, .3, .2, .1, 0):                             # close to the object the shadow picks up its colour; how much may be taken for shadow before it runs into the object itself?
            grey = lambda x, y: (lambda r, g, b: max(r, g, b) > 92 and b < r+9 and (max(r, g, b)-min(r, g, b) < min(38, 15+max(0, bg[1]-g)*tint) or r > 178 and -4 < g-b < 13 and 0 <= r-g < 66))(*R[y][x*4:x*4+3]); got = {}; cast = {}; leak = 0
            for s0 in rim:
                if s0 in got or s0[1] <= low or not grey(*s0): continue
                got[s0] = 1; q = [s0]; part = {s0: R[s0[1]][s0[0]*4+1]}; up = 0
                while q and up <= .03*w:
                    x, y = q.pop(); v = part[x, y]
                    for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                        if 0 <= a < w and 0 <= b < h and seen[b][a] != 1 and (a, b) not in got and grey(a, b) and abs(R[b][a*4+1]-v) < 11:
                            if b <= low: up += 1; continue
                            got[a, b] = 1; part[a, b] = R[b][a*4+1]; q.append((a, b))
                if up <= .03*w: cast.update(part)
                else: leak += len(part)                              # this patch goes on further up: a grey object, not a shadow
            if len(cast) > len(best): best = cast
            if not leak: break
        if leak:                                                     # a metal or grey object: its own surfaces look just like a shadow, so leave them alone
            up = [max(R[y][x*4:x*4+3])-min(R[y][x*4:x*4+3]) < 22 for y in range(ys[0], low, 4) for x in range(0, w, 4) if seen[y][x] != 1]
            if sum(up) > .25*max(1, len(up)): best = {}
        cast = best
        foot = ys[-1]-.3*(ys[-1]-ys[0]); more = {}; q = list(cast.items()); up = 0; warm = lambda r, g, b: 0 <= r-g < 64 and -6 < g-b < 21 and r > 70
        while q and up <= .03*w:                                     # right under the object the shadow turns reddish or brownish: it belongs to the shadow as well
            (x, y), v = q.pop()
            for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                if 0 <= a < w and 0 <= b < h and seen[b][a] != 1 and (a, b) not in cast and (a, b) not in more and warm(*R[b][a*4:a*4+3]) and abs(R[b][a*4+1]-v) < 12:
                    if b <= foot: up += 1; continue
                    more[a, b] = R[b][a*4+1]; q.append(((a, b), more[a, b]))
        if up <= .03*w and len(more) < 1.5*len(cast): cast.update(more)
        todo = set(cast)                                             # the ground has nothing below it: a grey patch standing on more of the object is a table top or a reflection
        while todo:
            q = [todo.pop()]; part = []
            while q:
                x, y = q.pop(); part.append((x, y))
                for t in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                    if t in todo: todo.remove(t); q.append(t)
            some = part[::max(1, len(part)//400)]; on = sum(sum(1 for b in range(y, h, 4) if seen[b][x] not in (1, 3) and (x, b) not in cast)*4 > .1*(ys[-1]-ys[0]) for x, y in some)
            if on > .5*len(some):
                for t in part: del cast[t]
        if len(cast) < .001*w*h: cast = {}
        firm = set()                                                 # crumbs with a tinge of the object's colour, enclosed by the shadow
        for p in list(cast):
            for t in ((p[0]-1, p[1]), (p[0]+1, p[1]), (p[0], p[1]-1), (p[0], p[1]+1)):
                if not (0 <= t[0] < w and 0 <= t[1] < h) or seen[t[1]][t[0]] == 1 or t in cast or t in firm: continue
                part = {t}; q = [t]
                while q and len(part) < .0008*w*h:
                    x, y = q.pop()
                    for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                        if 0 <= a < w and 0 <= b < h and seen[b][a] != 1 and (a, b) not in cast and (a, b) not in part: part.add((a, b)); q.append((a, b))
                if q: firm |= part
                else:
                    for x, y in part: cast[x, y] = cast[p]
        for (x, y), v in cast.items():                               # neutral grey becomes a see-through warm shadow, only the dark part next to the object; where the object's colour is reflected the tint stays, so there is no seam
            c = R[y][x*4:x*4+3]; a = min(1, max(0, (bg[1]-v)/max(1, bg[1]-52))); t = min(1, max(0, (a-.18)/.4)); e = min(1, min(x, y, w-1-x, h-1-y)/(.06*w)); e = e*e*(3-2*e); a = a*t*t*(3-2*t)*e
            k = min(1, max(0, ((max(c)-min(c))/max(1, max(c))-.06)/.13)); k = k*k*(3-2*k); d = max(0, max(1-c[i]/max(1, bg[i]) for i in range(3))); t = min(1, max(0, (d-.07)/.16)); n = d*t*t*(3-2*t)*e; m = (1-k)*a+k*n
            R[y][x*4:x*4+4] = bytes([min(255, max(0, int(((1-k)*a*(74, 46, 28)[i]+k*n*((c[i]-(1-d)*bg[i])/d if d else 0))/m))) if m > .002 else 0 for i in range(3)]+[int(255*m)]); seen[y][x] = 4
        if cast:
            rim = [t for t in rim if t not in cast]; side = {t for (x, y), v in cast.items() if R[y][x*4+3] < 110 for t in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)) if 0 <= t[0] < w and 0 <= t[1] < h and seen[t[1]][t[0]] in (0, 2) and abs(R[t[1]][t[0]*4+1]-v) > 24}
            for x, y in side: R[y][x*4+3] = 150; seen[y][x] = 5
            rim = [t for t in rim if t not in side]
    # a pale cool-grey shadow painted under the object: gone too, if it is small, low down and touches the background
    if ys and not white and not cast:
        low = ys[0]+(ys[-1]-ys[0])*.5; got = {}; done = set(); cool = lambda r, j: r[j+2] >= r[j]-3 and r[j+2] >= r[j+1]-5 and min(r[j], r[j+1]) > 138 and D[y][x] >= 12
        for t in rim:
            if t[1] <= low or t in done: continue
            q = [t]
            while q:
                x, y = q.pop()
                if (x, y) in done or not cool(R[y], x*4): continue
                done.add((x, y)); got[x, y] = 1
                for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                    if 0 <= a < w and low < b < h and seen[b][a] != 1 and (a, b) not in done: q.append((a, b))
        body = sum(w-r.count(1) for r in seen); tall = (ys[-1]-ys[0])*.1
        for x in range(w if len(got) > .002*body else 0):            # what is left of it: nothing but background below, so climb from the bottom of each column and stop at the object
            up = []
            for y in range(h-1, int(low), -1):
                if seen[y][x] == 1 or (x, y) in got: continue
                a, b, c = R[y][x*4:x*4+3]; m = min(a, b, c)
                if not (D[y][x] < 90 and max(a, b, c)-m < 42 or c > a+22 and c > b+7 and m > 84): break
                up.append((x, y))
                if len(up) > tall: up = []; break
            got.update(dict.fromkeys(up, 1))
        if .002*body < len(got) < .09*body:
            for x, y in got: seen[y][x] = 1
            big = set()                                              # crumbs of it that hang free of the object
            for p in list(got):
                for t in ((p[0]-1, p[1]), (p[0]+1, p[1]), (p[0], p[1]-1), (p[0], p[1]+1)):
                    if not (0 <= t[0] < w and 0 <= t[1] < h) or seen[t[1]][t[0]] == 1 or t in big: continue
                    part = {t}; q = [t]
                    while q and len(part) < .0006*w*h:
                        x, y = q.pop()
                        for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                            if 0 <= a < w and 0 <= b < h and seen[b][a] != 1 and (a, b) not in part: part.add((a, b)); q.append((a, b))
                    if q: big |= part
                    else:
                        for x, y in part: seen[y][x] = 1; got[x, y] = 1
            rim = [(x, y) for x, y in rim if seen[y][x] != 1]
            for x, y in got:
                for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                    if 0 <= a < w and 0 <= b < h and not seen[b][a]: seen[b][a] = 2; rim.append((a, b))
    for step in range(3):                                            # soft edge, three pixels deep: take the background colour back out of it
        new = []
        for x, y in rim:
            d = D[y][x]
            if d >= hi: continue
            al = (d-lo)/(hi-lo) if d > lo else 0; al = max(al, step*.34+.12); r = R[y]; j = x*4
            if al < 1: r[j+3] = int(255*al); [r.__setitem__(j+i, max(0, min(255, int((r[j+i]-(1-al)*bg[i])/al)))) for i in range(3)]
            for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                if 0 <= a < w and 0 <= b < h and not seen[b][a]: seen[b][a] = 2; new.append((a, b))
        rim = new
    z = 0
    for y in range(h):
        s, r = seen[y], R[y]
        for x in range(w):
            if s[x] == 1: r[x*4+3] = 0; z += 1
            elif s[x] == 4: z += 1
    run = max(sum(1 for x in range(w) if seen[0][x] not in (1, 4))/w, sum(1 for x in range(w) if seen[h-1][x] not in (1, 4))/w, sum(1 for y in range(h) if seen[y][0] not in (1, 4))/h, sum(1 for y in range(h) if seen[y][w-1] not in (1, 4))/h)
    if run > .05: raise Bad('is cut off: the object touches the edge of the picture. Draw it again, complete, with an empty margin all around')
    if z < .06*w*h: raise Bad('fills almost the whole picture; leave an empty margin around the object')
    if z > .985*w*h: raise Bad('looks empty once its background is removed; is the object as pale as the background?')
    return sum(R[y][x*4+3] > 70 for x, y in cast) > .004*w*h
def cut(path):
    """path → (file of the cut-out, width, height, whether it brings its own shadow). The result is kept next to the original and reused until the original changes."""
    b = open(path, 'rb').read(); d, n = os.path.split(path); out = os.path.join(d, os.path.splitext(n)[0]+'.cut-'+hashlib.sha256(b+b'h').hexdigest()[:8]+'.png'); own = out[:-4]+'-shadow.png'
    if os.path.isfile(own): out = own
    if not os.path.isfile(out):
        w, h, R = _load(path)
        if sum(sum(1 for v in r[3::28] if v < 9) for r in R)*7 < .04*w*h:      # no transparent background of its own
            for r in R: r[3::4] = b'\xff'*w
            if _clear(w, h, R): out = own
        rows = [y for y in range(h) if sum(v > 24 for v in R[y][3::4]) > 1]; cols = [x for x in range(w) if sum(1 for y in range(0, h, 2) if R[y][x*4+3] > 24) > 1]
        if not rows or not cols: raise Bad('is empty')
        x0, x1, y0, y1 = max(0, cols[0]-1), min(w, cols[-1]+2), max(0, rows[0]-1), min(h, rows[-1]+2); _save(x1-x0, y1-y0, [r[x0*4:x1*4] for r in R[y0:y1]], out)
        for f in os.listdir(d or '.'):
            if f.startswith(os.path.splitext(n)[0]+'.cut-') and os.path.join(d, f) != out: os.remove(os.path.join(d, f))      # older cut-outs of the same picture
    return (out, *struct.unpack('>II', open(out, 'rb').read(24)[16:24]), out == own)

def size(b):
    """Width and height of a PNG, JPEG or WebP file, or (0, 0)."""
    try:
        if b[:8] == SIG: return struct.unpack('>II', b[16:24])
        if b[:2] == b'\xff\xd8':
            i = 2
            while i < len(b)-9:
                if b[i] != 0xff: i += 1; continue
                m = b[i+1]
                if 0xc0 <= m <= 0xcf and m not in (0xc4, 0xc8, 0xcc): h, w = struct.unpack('>HH', b[i+5:i+9]); return w, h
                i += 2 if m in (0xff, 1) or 0xd0 <= m <= 0xd9 else 2+struct.unpack('>H', b[i+2:i+4])[0]
        if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
            k = b[12:16]
            if k == b'VP8X': return 1+int.from_bytes(b[24:27], 'little'), 1+int.from_bytes(b[27:30], 'little')
            if k == b'VP8 ': w, h = struct.unpack('<HH', b[26:30]); return w & 0x3fff, h & 0x3fff
            if k == b'VP8L': v = int.from_bytes(b[21:25], 'little'); return 1+(v & 0x3fff), 1+((v >> 14) & 0x3fff)
    except (struct.error, IndexError): pass
    return 0, 0
