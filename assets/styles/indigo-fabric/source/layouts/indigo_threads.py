"""流向图的丝线：按数直接画成一张透明底 PNG（只用 Python 自带的库）。一束的粗细就是它的数，换了数打包时重画。"""
import base64, math, random, struct, zlib
TOP, BOTTOM, GAP = 236, 936, 44
def geo(src, dst, flows, top=TOP, bottom=BOTTOM, gap=GAP):
    """每个来源、去向在页面上的位置，每条带子两头的位置（页面 px）"""
    tot = sum(v for _, v in src); H = bottom - top; k = (H - gap * (max(len(src), len(dst)) - 1)) / tot
    def place(nodes):
        hs = [v * k for _, v in nodes]; t = top + (H - sum(hs) - gap * (len(nodes) - 1)) / 2; out = []
        for h in hs: out.append((t, h)); t += h + gap
        return out
    A, B = place(src), place(dst); ca = [0.] * len(src); cb = [0.] * len(dst); a0 = {}; b0 = {}
    for i in range(len(src)):
        for j in range(len(dst)): a0[i, j] = A[i][0] + ca[i]; ca[i] += flows[i][j] * k
    for j in range(len(dst)):
        for i in range(len(src)): b0[i, j] = B[j][0] + cb[j]; cb[j] += flows[i][j] * k
    return dict(k=k, src=A, dst=B, bands=[dict(i=i, j=j, h=flows[i][j] * k, a=a0[i, j], b=b0[i, j]) for i in range(len(src)) for j in range(len(dst)) if flows[i][j]])

TONE = dict(dark=((6, 38, 96), (70, 134, 210)), mid=((14, 68, 146), (134, 186, 238)), light=((66, 128, 200), (236, 247, 255)), red=((222, 40, 14), (255, 92, 62)))
S = 1.5                                    # 每个页面 px 画几个点
def _strip(h, tone, rnd, pitch=2.0):
    """一束丝线的横截面：一根根有亮有暗的线。返回每个点的颜色和这一点属于第几根线"""
    lo, hi = TONE[tone]; n = max(1, round(h / pitch)); w = [rnd.uniform(.6, 1.5) for _ in range(n)]; k = h * S / sum(w); lum = [rnd.random() ** 1.1 for _ in range(n)]; out = []; e = [0.]
    for v in w: e.append(e[-1] + v * k)
    N = max(1, math.ceil(h * S)); i = 0
    for y in range(N):
        acc = 0.
        for q in (.17, .5, .83):
            p = min(y + q, e[-1] - 1e-6)
            while i < n - 1 and p >= e[i + 1]: i += 1
            f = (p - e[i]) / (e[i + 1] - e[i]); acc += (.20 + .72 * lum[i]) + .50 * (math.sin(math.pi * min(1, f * 1.15)) - .60)
        edge = min(1, .80 + .20 * math.sin(math.pi * (y + .5) / N) ** .5); a = max(0, min(1, acc / 3)) * edge
        out.append((tuple(round(l + (g - l) * a) for l, g in zip(lo, hi)), i))
    return out

def paint(g, hi, xa, xb):
    """g：geo() 的结果；hi：(来源, 去向) 标红的那一条；xa、xb：毛边最左、最右（页面 px）。返回 data URI 和图在页面上的位置"""
    X, Y = xa - 6, TOP - 26; W, H = round((xb - xa + 12) * S), round((BOTTOM - TOP + 64) * S); rnd = random.Random(7)
    R, G, B, A = (bytearray(W * H) for _ in range(4)); nd = len(g['dst'])      # 竖着存：一列一列连着，整段赋值快
    tone = lambda b: 'red' if (b['i'], b['j']) == tuple(hi) else 'light' if b['j'] == nd - 1 else 'dark' if b['j'] == 0 else 'mid'
    order = sorted(g['bands'], key=lambda b: ('light', 'mid', 'dark', 'red').index(tone(b)))
    def put(o, c, a):
        b = A[o] / 255; t = a + b * (1 - a)
        if t <= 0: return
        for pl, v in zip((R, G, B), c): pl[o] = min(255, round((v * a + pl[o] * b * (1 - a)) / t))
        A[o] = min(255, round(t * 255))
    def shade(x, y0, n, s):
        """压在下面的线、底布上的一点影子"""
        for q in range(n):
            y = y0 + q
            if 0 <= y < H: put(x * H + y, (10, 40, 92), s * (1 - q / n) ** 2)
    TIE = 34; L0, L1 = xa + 45, xa + 45 + TIE; R1, R0 = xb - 45, xb - 45 - TIE      # 两头的扎绳
    x0, x1 = round((L1 - 10 - X) * S), round((R0 + 10 - X) * S); K = 28
    strips = {}
    for b in order:
        t = tone(b); st = [_strip(b['h'], t, rnd) for _ in range(3)]; mix = []
        for k in range(K + 1):                          # 从左到右，线慢慢换着亮，像真的在束里翻
            u = k / K * 2; a, c = st[int(min(1, u))], st[int(min(1, u)) + 1]; f = u - int(min(1, u)); f = f * f * (3 - 2 * f)
            mix.append([bytes(round(p[0][q] + (r[0][q] - p[0][q]) * f) for p, r in zip(a, c)) for q in range(3)])
        strips[b['i'], b['j']] = st; full = bytes([255]) * len(st[0]); n = len(full)
        for x in range(x0, x1):
            u = (x - x0) / (x1 - x0); e = u * u * u * (u * (6 * u - 15) + 10) if n < 60 * S else u * u * (3 - 2 * u)
            yt = (b['a'] + (b['b'] - b['a']) * e - Y) * S; y = int(yt); f = yt - y; o = x * H + y; m = mix[min(K, int(u * K + (x % 7) / 7))]
            shade(x, y + n, 12, .20 if n > 6 else .12)
            c = tuple(m[q][0] for q in range(3)); put(o, c, 1 - f)      # 上下两条边按小数盖，斜线不起锯齿
            R[o + 1:o + n] = m[0][1:]; G[o + 1:o + n] = m[1][1:]; B[o + 1:o + n] = m[2][1:]; A[o + 1:o + n] = full[1:]
            put(o + n, tuple(m[q][-1] for q in range(3)), f)
    for nodes, side, tie in ((g['src'], 0, (L0, L1)), (g['dst'], 1, (R0, R1))):
        for ni, (t, h) in enumerate(nodes):
            if h <= 0: continue
            D = 45 * S; bs = [b for b in g['bands'] if b['ij'[side]] == ni]
            for q in range(round(D) + 4):               # 扎绳外面散开的毛边，长短不齐
                x = round((L0 - X) * S) + 3 - q if side == 0 else round((R1 - X) * S) - 3 + q; u = max(0, q - 3) / D
                if not 0 <= x < W: continue
                for b in bs:
                    st = strips[b['i'], b['j']][0 if side == 0 else 2]; n = len(st); at = (b['a'], b['b'])[side]; mid = t + h / 2; sp = 1 + u * u * min(.5, 20 / h)
                    y0 = (mid + (at - mid) * sp - Y) * S; n2 = max(1, math.ceil(n * sp))
                    for r in range(n2):
                        c, i = st[min(n - 1, int(r / sp))]; z_ = (i * 7919 + b['i'] * 31 + b['j'] * 17) % 97 / 96; end = .45 + .15 * z_ * 6 if z_ < .1 else .72 + .28 * z_; o = round(y0) + r
                        if u < end and 0 <= o < H: put(x * H + o, c, 1)
            a, z = round((tie[0] - X) * S), round((tie[1] - X) * S); y0, y1 = round((t - 3 - Y) * S), round((t + h + 3 - Y) * S); turns = 6
            for x in range(a, z):                       # 扎绳：六圈，每圈中间亮两边暗
                f = (x - a) / (z - a) * turns; k = int(f); f -= k; v = math.sin(math.pi * (f * .92 + .04)) ** .8; dy = (k * 37 % 3) - 1
                for y in range(max(0, y0 + dy), min(H, y1 + dy)):
                    e = min(1, (y - y0 - dy + 1) / 5, (y1 + dy - y) / 5); w = .22 + .78 * v * (.72 + .28 * math.sin(math.pi * (y - y0) / max(1, y1 - y0)))
                    put(x * H + y, tuple(round(l + (q - l) * w * (.6 + .4 * e)) for l, q in zip((4, 30, 78), (54, 116, 196))), 1)
                shade(x, y1 + dy, 10, .22)
    P_ = (R, G, B, A); raw = bytearray()
    for y in range(H):
        row = bytearray(W * 4)
        for q in range(4): row[q::4] = P_[q][y::H]
        raw += b'\x01'; line = bytearray(row)
        for q in range(4):                              # 每个点只记和左边那个点的差，压得更小
            c = row[q::4]; line[q + 4::4] = bytes((p - l) & 255 for p, l in zip(c[1:], c))
        raw += line
    ch = lambda k, d: struct.pack('>I', len(d)) + k + d + struct.pack('>I', zlib.crc32(k + d))
    png = b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 6, 0, 0, 0)) + ch(b'IDAT', zlib.compress(bytes(raw), 7)) + ch(b'IEND', b'')
    return 'data:image/png;base64,' + base64.b64encode(png).decode(), (X, Y, W / S, H / S)
