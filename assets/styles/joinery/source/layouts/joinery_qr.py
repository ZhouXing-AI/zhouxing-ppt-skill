# -*- coding: utf-8 -*-
"""A small QR code maker (byte mode, error correction M, up to about 210 characters). Standard library only. matrix(text) -> rows of 0/1."""
ECC, BLK = (10, 16, 26, 18, 24, 16, 18, 22, 22, 26), (1, 1, 1, 2, 2, 4, 4, 4, 5, 5)
def raw(v):
    r = (16*v+128)*v+64
    if v >= 2: a = v//7+2; r -= (25*a-10)*a-55
    return r-36 if v >= 7 else r
def cap(v): return raw(v)//8-ECC[v-1]*BLK[v-1]
def mul(x, y):
    z = 0
    for i in range(7, -1, -1): z = (z << 1) ^ ((z >> 7)*0x11d); z ^= ((y >> i) & 1)*x
    return z
def rs(data, n):
    g = [0]*(n-1)+[1]; root = 1
    for _ in range(n):
        for j in range(n): g[j] = mul(g[j], root) ^ (g[j+1] if j+1 < n else 0)
        root = mul(root, 2)
    r = [0]*n
    for b in data: f = b ^ r.pop(0); r.append(0); r = [q ^ mul(k, f) for q, k in zip(r, g)]
    return r
def matrix(text):
    d = text.encode('utf-8'); v = next((v for v in range(1, 11) if 4+(8 if v < 10 else 16)+8*len(d) <= cap(v)*8), None)
    if not v: raise ValueError('too long')
    bits = [(4, 4), (len(d), 8 if v < 10 else 16)]+[(b, 8) for b in d]; s = ''.join(format(a, f'0{n}b') for a, n in bits); s += '0'*min(4, cap(v)*8-len(s)); s += '0'*(-len(s) % 8); w = [int(s[i:i+8], 2) for i in range(0, len(s), 8)]; k = 0
    while len(w) < cap(v): w.append((0xec, 0x11)[k % 2]); k += 1
    nb, ne, tot = BLK[v-1], ECC[v-1], raw(v)//8; short = nb-tot % nb; ln = tot//nb; bl = []; p = 0
    for i in range(nb): m = ln-ne+(0 if i < short else 1); q = w[p:p+m]; p += m; e = rs(q, ne); bl.append((q+([None] if i < short else []), e))
    seq = [b[0][i] for i in range(len(bl[0][0])) for b in bl if b[0][i] is not None]+[b[1][i] for i in range(ne) for b in bl]
    n = 17+4*v; M = [[0]*n for _ in range(n)]; F = [[0]*n for _ in range(n)]
    def put(x, y, b): M[y][x] = int(b); F[y][x] = 1
    for i in range(n): put(6, i, i % 2 == 0); put(i, 6, i % 2 == 0)
    for cx, cy in ((3, 3), (n-4, 3), (3, n-4)):
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                if 0 <= cx+dx < n and 0 <= cy+dy < n: put(cx+dx, cy+dy, max(abs(dx), abs(dy)) not in (2, 4))
    if v > 1:
        a = v//7+2; st = (v*4+a*2+1)//(a*2-2)*2; ps = [6]+[n-7-i*st for i in range(a-1)][::-1]
        for i, x in enumerate(ps):
            for j, y in enumerate(ps):
                if (i, j) in ((0, 0), (0, a-1), (a-1, 0)): continue
                for dy in range(-2, 3):
                    for dx in range(-2, 3): put(x+dx, y+dy, max(abs(dx), abs(dy)) != 1)
    def form(mask):
        q = 0 << 3 | mask; r = q                                                          # level M is 00
        for _ in range(10): r = (r << 1) ^ ((r >> 9)*0x537)
        b = (q << 10 | r) ^ 0x5412; g = lambda i: b >> i & 1
        for i in range(6): put(8, i, g(i))
        put(8, 7, g(6)); put(8, 8, g(7)); put(7, 8, g(8))
        for i in range(9, 15): put(14-i, 8, g(i))
        for i in range(8): put(n-1-i, 8, g(i))
        for i in range(8, 15): put(8, n-15+i, g(i))
        put(8, n-8, 1)
    form(0)
    if v >= 7:
        r = v
        for _ in range(12): r = (r << 1) ^ ((r >> 11)*0x1f25)
        b = v << 12 | r
        for i in range(18): put(n-11+i % 3, i//3, b >> i & 1); put(i//3, n-11+i % 3, b >> i & 1)
    i = 0; right = n-1
    while right >= 1:
        if right == 6: right = 5
        for t in range(n):
            for j in range(2):
                x = right-j; y = n-1-t if (right+1) & 2 == 0 else t
                if not F[y][x] and i < len(seq)*8: M[y][x] = seq[i >> 3] >> (7-(i & 7)) & 1; i += 1
        right -= 2
    fn = (lambda x, y: (x+y) % 2, lambda x, y: y % 2, lambda x, y: x % 3, lambda x, y: (x+y) % 3, lambda x, y: (x//3+y//2) % 2, lambda x, y: x*y % 2+x*y % 3, lambda x, y: (x*y % 2+x*y % 3) % 2, lambda x, y: ((x+y) % 2+x*y % 3) % 2); base = [r[:] for r in M]; best = None
    for m in range(8):
        for y in range(n):
            for x in range(n): M[y][x] = base[y][x] ^ (not F[y][x] and fn[m](x, y) == 0)
        form(m); G = [''.join(map(str, r)) for r in M]; G += [''.join(str(M[y][x]) for y in range(n)) for x in range(n)]; sc = 0
        for r in G:
            k = 1
            for a, b in zip(r, r[1:]+'x'):
                if a == b: k += 1
                else: sc += k-2 if k >= 5 else 0; k = 1
            sc += 40*(r.count('00001011101')+r.count('10111010000'))
        sc += 3*sum(M[y][x] == M[y][x+1] == M[y+1][x] == M[y+1][x+1] for y in range(n-1) for x in range(n-1)); dk = sum(map(sum, M))/n/n; sc += 10*int(abs(dk-.5)*20)
        if best is None or sc < best[0]: best = (sc, [r[:] for r in M])
    return best[1]
