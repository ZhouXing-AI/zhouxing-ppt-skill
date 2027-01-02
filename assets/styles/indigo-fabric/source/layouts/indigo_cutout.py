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
    with open(path+'.tmp', 'wb') as f: f.write(SIG+ck(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))+ck(b'IDAT', zlib.compress(bytes(raw), 6))+ck(b'IEND', b''))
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
def _clear(w, h, R, tone):
    """Make the plain background transparent, starting from the edges; colours inside the object stay. tone: of the page. On a light page a shadow painted on a white floor becomes a soft transparent one; on a black page a black background melts into the page.
    Returns 'soft' when it did one of these, 'white' or 'black' when a rim of that background will show on this page, else ''."""
    light = tone == 'light'
    edge = [bytes(R[y][x*4:x*4+3]) for y in (0, 1, h-2, h-1) for x in range(0, w, 3)]+[bytes(R[y][x*4:x*4+3]) for x in (0, 1, w-2, w-1) for y in range(0, h, 3)]
    bg = tuple(sorted(e[i] for e in edge)[len(edge)//2] for i in range(3)); far = lambda p: max(abs(p[0]-bg[0]), abs(p[1]-bg[1]), abs(p[2]-bg[2]))
    if sum(far(e) < 26 for e in edge) < .86*len(edge): raise Bad('has no plain background to remove (its edges are not one flat colour). Draw a single object on a pure white or transparent background, or use the picture that comes with the page')
    if max(bg) < 42 and tone == 'dark':
        fade = [min(255, int(max(0, v-max(bg)-34)*2.6)) for v in range(256)]; z = 0
        for r in R:
            for j in range(0, w*4, 4):
                a = fade[max(r[j], r[j+1], r[j+2])]
                if a < 255:
                    r[j+3] = a; z += a < 9
                    if a: r[j], r[j+1], r[j+2] = [min(255, v*255//a) for v in (r[j], r[j+1], r[j+2])]
        if z < .06*w*h: raise Bad('fills almost the whole picture; leave an empty margin around the object')
        if z > .985*w*h: raise Bad('looks empty; is the object as dark as the background?')
        return 'soft'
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
                        if D[b][a] < 9: seen[b][a] = 3; q.append((a, b))
                        else: side.append((a, b))
            if len(hole) > .0006*w*h and sum(D[y][x] for x, y in hole) < 2*len(hole):
                for x, y in hole: seen[y][x] = 1
                for a, b in side:
                    if not seen[b][a]: seen[b][a] = 2; rim.append((a, b))
    shade = {}; rim_ = False
    if min(bg) > 224 and max(bg)-min(bg) < 9 and not white:          # a shadow painted on the white floor: grey that darkens smoothly from the background until it meets the hard edge of the object
        L = [bytes(map(min, r[0::4], r[1::4], r[2::4])) for r in R]; H = [bytes(map(max, r[0::4], r[1::4], r[2::4])) for r in R]; top = min(bg)
        rows = [y for y in range(0, h, 2) if any(v != 1 for v in seen[y][::4])]; mid = rows[0]+(rows[-1]-rows[0])*.35 if rows else h
        def soft(x, y):
            if not (2 <= x < w-2 and mid < y < h-2) or H[y][x]-L[y][x] > (26 if L[y][x] > 160 else 13) or L[y][x] < 34: return False
            a = L[y]; m = 7 if a[x] > 214 else 14 if a[x] > 150 else 21                  # the paler, the slower a real shadow changes
            return abs(a[x+2]-a[x-2]) < m and abs(L[y+2][x]-L[y-2][x]) < m
        q = [t for t in rim if soft(*t)]; got = set(q)
        while q:
            x, y = q.pop()
            for t in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                if t not in got and seen[t[1]][t[0]] != 1 and soft(*t): got.add(t); q.append(t)
        body = sum(w-r.count(1) for r in seen)
        rim_ = len(got) > .03*body
        if light and .004*body < len(got) < .55*body:
            for x, y in got: seen[y][x] = 1; shade[x, y] = 1
            top_ = [H[y][x]-L[y][x] > max(18, .4*H[y][x]) for y in range(rows[0], int(mid), 3) for x in range(0, w, 3) if seen[y][x] != 1]; vivid = sum(top_) > .7*len(top_)       # an object in strong colours: whatever is grey under it is shadow
            def grey(x, y):                                          # the dark line where object and floor meet changes too fast to count as shadow above: grey, brownish or a pale red reflection, touching the shadow
                l, d, blue = L[y][x], H[y][x]-L[y][x], R[y][x*4+2]-R[y][x*4]
                return 12 < l < 236 and d < .5*H[y][x] and blue < (40 if d < .46*H[y][x] else 10) if vivid else d < 40 and blue < 10 and 60 < l < 222
            done = set()
            for p in got:
                for t in ((p[0]-1, p[1]), (p[0]+1, p[1]), (p[0], p[1]-1), (p[0], p[1]+1)):
                    if t in done or seen[t[1]][t[0]] == 1 or not grey(*t): continue
                    part = [t]; done.add(t)
                    for x, y in part:
                        for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                            if 0 <= a < w and mid < b < h and (a, b) not in done and seen[b][a] != 1 and grey(a, b): done.add((a, b)); part.append((a, b))
                    if vivid or len(part) < .006*w*h:
                        for x, y in part: seen[y][x] = 1
            done = set()                                             # backdrop that only the shadow separates from the rest, such as the inside of an arch
            for x0, y0 in [t for p in got for t in ((p[0]-1, p[1]), (p[0]+1, p[1]), (p[0], p[1]-1), (p[0], p[1]+1))]:
                if (x0, y0) in done or seen[y0][x0] == 1 or D[y0][x0] >= lo: continue
                part = [(x0, y0)]; done.add((x0, y0))
                for x, y in part:
                    for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                        if 0 <= a < w and 0 <= b < h and (a, b) not in done and seen[b][a] != 1 and D[b][a] < lo: done.add((a, b)); part.append((a, b))
                if len(part) > .01*w*h:
                    for x, y in part: seen[y][x] = 1
            back = [bytearray(r) for r in seen]                      # crumbs that hang free inside the shadow
            for y in range(int(mid), h):
                for x in range(w):
                    if back[y][x] == 1: continue
                    q = [(x, y)]; back[y][x] = 1; part = []
                    while q:
                        a, b = q.pop(); part.append((a, b))
                        for i, j in ((a-1, b), (a+1, b), (a, b-1), (a, b+1)):
                            if 0 <= i < w and 0 <= j < h and back[j][i] != 1: back[j][i] = 1; q.append((i, j))
                    if len(part) < .003*w*h:
                        for a, b in part: seen[b][a] = 1
            for x in range(w):                                       # pale strands with nothing but shadow below them: climb each column and stop at the object
                run = []
                for y in range(h-1, int(mid), -1):
                    if seen[y][x] == 1:
                        for t in run: seen[t][x] = 1
                        run = []; continue
                    if L[y][x] < 172 or H[y][x]-L[y][x] > 44 or len(run) > .045*h: break
                    run.append(y)
                else: run = []
                if run and len(run) <= .045*h:
                    for t in run: seen[t][x] = 1
            rim = []
            for y in range(1, h-1):
                r = seen[y]
                for x in range(1, w-1):
                    if r[x] != 1 and (r[x-1] == 1 or r[x+1] == 1 or seen[y-1][x] == 1 or seen[y+1][x] == 1): r[x] = 2; rim.append((x, y))
    ys = [y for y in range(0, h, 2) if any(v != 1 for v in seen[y][::4])]                    # a pale cool-grey shadow painted under the object: gone too, if it is small, low down and touches the background
    if ys and not white and not shade:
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
    z = 0; SH = [bytes((10, 33, 72, max(0, min(255, int((255-v*255/(min(bg)-1)-20)*.9))))) for v in range(256)]
    ease = lambda n, m: (lambda u: u*u*(3-2*u))(min(1, n/m)); FX, FY = [ease(min(x, w-1-x), w*.2) for x in range(w)], [ease(h-1-y, h*.09) for y in range(h)]      # a long shadow that runs out of the picture fades away before the edge
    for y in range(h):
        s, r = seen[y], R[y]
        for x in range(w):
            if s[x] == 1:
                z += 1; j = x*4
                if shade: r[j:j+4] = SH[min(r[j], r[j+1], r[j+2])]; r[j+3] = int(r[j+3]*FX[x]*FY[y])    # in the deep blue of this theme, a little lighter than painted; the uneven white of the backdrop goes
                else: r[j+3] = 0
    run = max(sum(1 for x in range(w) if seen[0][x] != 1)/w, sum(1 for x in range(w) if seen[h-1][x] != 1)/w, sum(1 for y in range(h) if seen[y][0] != 1)/h, sum(1 for y in range(h) if seen[y][w-1] != 1)/h)
    if run > .05: raise Bad('is cut off: the object touches the edge of the picture. Draw it again, complete, with an empty margin all around')
    if z < .06*w*h: raise Bad('fills almost the whole picture; leave an empty margin around the object')
    if z > .985*w*h: raise Bad('looks empty once its background is removed; is the object as pale as the background?')
    return 'soft' if shade else 'white' if rim_ and not light else 'black' if max(bg) < 42 else ''
def cut(path, tone='light'):
    """path, tone of the page → (file of the cut-out, width, height, 'white' or 'black' when a rim of its background will show, else ''). The result is kept next to the original and reused until the original changes."""
    b = open(path, 'rb').read(); d, n = os.path.split(path); stem = os.path.splitext(n)[0]+'.cut-'; key = {t: hashlib.sha256(b+b'i'+t.encode()).hexdigest()[:8] for t in ('light', 'dark', 'red')}; old = [f for f in os.listdir(d or '.') if f.startswith(stem)]
    out = next((os.path.join(d, f) for f in old if f[len(stem):len(stem)+8] == key[tone]), None)
    if not out:
        w, h, R = _load(path); kind = ''
        if sum(sum(1 for v in r[3::28] if v < 9) for r in R)*7 < .04*w*h:      # no transparent background of its own
            for r in R: r[3::4] = b'\xff'*w
            kind = _clear(w, h, R, tone)
        t = 1 if kind == 'soft' and tone == 'light' else 24
        rows = [y for y in range(h) if sum(v > t for v in R[y][3::4]) > 1]; cols = [x for x in range(w) if sum(1 for y in range(0, h, 2) if R[y][x*4+3] > t) > 1]
        if not rows or not cols: raise Bad('is empty')
        x0, x1, y0, y1 = max(0, cols[0]-1), min(w, cols[-1]+2), max(0, rows[0]-1), min(h, rows[-1]+2); out = os.path.join(d, stem+key[tone]+('-'+kind if kind in ('white', 'black') else '')+'.png'); _save(x1-x0, y1-y0, [r[x0*4:x1*4] for r in R[y0:y1]], out)
        for f in old:
            if f[len(stem):len(stem)+8] not in key.values(): os.remove(os.path.join(d, f))      # older cut-outs of the same picture
    return (out, *struct.unpack('>II', open(out, 'rb').read(24)[16:24]), next((k for k in ('white', 'black') if out.endswith(f'-{k}.png')), ''))
