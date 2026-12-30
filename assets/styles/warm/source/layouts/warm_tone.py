# -*- coding: utf-8 -*-
"""Warm colour grade. The layouts are written in a quiet palette; warm_make.py sends every finished slide through section() below, which gives each colour code its final, brighter value by role: paper, background wash, text, shape. Standard library only.
Layout, wording, theme artwork (already graded in art/ and library.json) and the user's own pictures are never touched.
Writing a new layout: use the quiet constants in warm_core.py. To fix a colour exactly as it should appear, write it as #!rrggbb and it is left alone."""
import base64,  math,  re
# ---------------------------------------------------------------- OKLCH: lightness, vividness, hue as the eye sees them
def lin(v): v /= 255; return v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4
def gam(v): v = max(0, min(1, v)); return round(255*(12.92*v if v <= .0031308 else 1.055*v**(1/2.4)-.055))
def lch(r, g, b):
    r, g, b = lin(r), lin(g), lin(b); l, m, s = (x**(1/3) for x in (.4122214708*r+.5363325363*g+.0514459929*b, .2119034982*r+.6806995451*g+.1073969566*b, .0883024619*r+.2817188376*g+.6299787005*b))
    L, a, b = .2104542553*l+.793617785*m-.0040720468*s, 1.9779984951*l-2.428592205*m+.4505937099*s, .0259040371*l+.7827717662*m-.808675766*s; return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360
def raw(L, C, h):
    a, b = C*math.cos(math.radians(h)), C*math.sin(math.radians(h)); l, m, s = (x**3 for x in (L+.3963377774*a+.2158037573*b, L-.1055613458*a-.0638541728*b, L-.0894841775*a-1.291485548*b))
    return 4.0767416621*l-3.3077115913*m+.2309699292*s, -1.2684380046*l+2.6097574011*m-.3413193965*s, -.0041960863*l-.7034186147*m+1.707614701*s
def rgb(L, C, h):
    while C > 0 and not all(-.001 <= v <= 1.001 for v in raw(L, C, h)): C -= .002
    return tuple(gam(v) for v in raw(L, max(C, 0), h))
def hexof(t): return '#%02x%02x%02x' % t
def three(x): x = x if len(x) == 6 else ''.join(c*2 for c in x); return tuple(int(x[i:i+2], 16) for i in (0, 2, 4))
HEX = re.compile(r'(?<!["&(])#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![\w-])|(?<=")#([0-9a-fA-F]{6})(?=")')      # never url(#id), href="#id" or &#123;
# ---------------------------------------------------------------- the grade
CREAM, SAGE, PINK, BEIGE, MINT, BROWN, GREEN, NIGHT = 'fcf7ec', 'eaf2db', 'fde3d5', 'fbf0d8', 'f3f7e6', '84402a', '41663c', '35552f'
PAPER = {**dict.fromkeys('f3eddf f2ecde f5efe3 f4edde f3ecde f5efe2 f5efdf f1eddf f1eadb f2ebde f4eee0 eee9da eee7d6'.split(), CREAM), **dict.fromkeys('e5e7d9 e7e8dc e8e9dd e7e9dd'.split(), SAGE), **dict.fromkeys('eff0e4 eeeddf'.split(), MINT),
         **dict.fromkeys('eee2d9 efdfd6 efe4dc'.split(), PINK), 'ede7d9': BEIGE, '805442': BROWN, '596752': GREEN, '56654f': GREEN, '4e5b47': NIGHT}
def shape(t):
    """Shapes, lines, gradients."""
    L, C, h = lch(*t)
    if L > .94: return t                                   # whites and highlights
    if 98 < h < 150: h += (130-h)*.55*(h < 130)            # olive to fresh green
    k = 1.95 if C < .07 else 1.65 if C < .1 else 1.35; f = min(1, (.94-L)/.08)
    if C > .035 and .52 < L < .84:                         # mid tones turn muddy first: lift them, clay towards coral, dusty pink towards rose
        if h < 30 or h > 340: h, L = (h+(26-h if h < 30 else 386-h)*.5) % 360, L+.03
        elif h < 70: h, L = h-7*(h > 42), L+.02
        elif h < 98: h, L = h-3, L+.045
        else: L += .015
    return rgb(L-.012 if L < .6 else L, min(C*(1+(k-1)*f), max(C, .16)), h)
def grade(L, C, h, cool=.022, gain=1, lo=min, hi=max):
    """Artwork, no steps anywhere so gradients stay smooth: china shadows to a clear pale blue, clay towards coral, wood stays wood, mustard towards honey, olive to fresh green.
    lo / hi: pass numpy's minimum / maximum to run it on a whole picture at once. h may be given as -60…300."""
    r = lambda x, a, b: lo(hi((x-a)/(b-a), 0), 1)
    warm = r(C, .02, .05)*r(L, .46, .54)*(1-r(L, .84, .92))*(1-r(h, 96, 104)); red = 1-r(h, 59, 70); honey = r(h, 72, 80); wood = 1-red-honey; f = r(.975-L, 0, .08)
    k = 1.95-.35*r(C, .08, .12); k = k+(1.45-k)*(1-r(L, .48, .6)); k = k+(1.5-k)*r(L, .76, .84)*r(h, 34, 42)*(1-r(h, 80, 88))*(k > 1.5); k = k+warm*(wood*(1.6-k)+honey*(1.6-k)+red*(2.25-.65*r(C, .06, .11)-k))
    up = -.015+.027*r(L, .45, .55)+.01*r(L, .76, .84); up = up+warm*(red*.014+wood*.022+honey*.05-up); top = .17-warm*(wood*.04+honey*.022)
    turn = warm*(red*(36-h)*.68-wood*4-honey*5)-(1-warm)*6*f*r(C, .04, .06)*r(h, 52, 60)*(1-r(h, 92, 98))+(132-h)*.5*r(h, 98, 106)*(1-r(h, 130, 133))*r(C, .016, .028)
    L1, C1, h1 = lo(L+up*gain, .995), lo(C*(1+(k-1)*f*gain), hi(C, top)), h+turn*gain
    q = (1-r(C, cool*.75, cool*1.25))*r(h, 92, 102)*(1-r(h, 245, 255))*r(L, .46, .54)*(1-r(L, .96, .98))
    return L1+q*(lo(L+.035, .99)-L1), C1+q*(hi(C, .012)*1.12-C1), h1+q*(h+(232-h)*.75-h1)
def picture(t, cool=.022, gain=1): L, C, h = lch(*t); return rgb(*grade(L, C, h if h <= 300 else h-360, cool, gain))
TEXT = {'4d382c': '3a2116', **dict.fromkeys('7b624e 79614c 7c624d 7c624f'.split(), '5a3724')}      # titles, small text
def ink(t, dark=False):
    """Text: brown gets darker, accent colours get vivid. On dark pages light text stays light."""
    if hexof(t)[1:] in TEXT: return three(TEXT[hexof(t)[1:]])
    L, C, h = lch(*t)
    if L > .8: return t if not dark else rgb(min(.985, L+.012), min(C*1.15, .12), h)
    green = 100 < h < 165 and C > .028; accent = green or C > .07 and h < 100
    if dark and L >= .55: return rgb(L+.05, min(C*1.4, .13), h)
    if accent and L > .4: return rgb(min(L, .51 if green else .53), min(C*(2.1 if green else 1.6), .165), h if not green else h+4)
    return rgb(L-.1*min(1, max(0, (L-.25)/.2)), min(C*1.3, .1), h)
def one(x, f): p = PAPER.get(x.lower()); return '#'+p if p else hexof(f(three(x)))
def paint(s, f): return HEX.sub(lambda m: one(m[1] or m[2], f), s)
WASH = ((58, 'f59c86', 'd4714d'), (97, 'f9c86f', 'e6a05f'), (999, 'a9cf74', '9ccb74'))      # background washes by hue: coral, honey, green (light page, dark page)
def wash(x, dark): L, C, h = lch(*three(x)); return next('#'+(d if dark else l) for top, l, d in WASH if h < top)
def art(uri, cool=.022, gain=1): return 'data:image/svg+xml;base64,'+base64.b64encode(paint(base64.b64decode(uri.split(',', 1)[1]).decode(), lambda t: picture(t, cool, gain)).encode()).decode()
GAIN = {'warm-lamplight': .6}      # artworks whose colours are already strong
COOL = {'warm-tea': .045, 'warm-letter': .045, 'warm-bouquet': .045}
num = lambda v: ('%.3f' % v).rstrip('0').rstrip('.')
def codes(t, dark=False, f=shape):
    def tag(m):
        if m[1] in ('text', 'tspan'): return paint(m[0], lambda c: ink(c, dark))
        q = re.sub(r'(?<![-\w])(color:\s*)(#[0-9a-fA-F]{3,6})', lambda c: c[1]+'#!'+paint(c[2], lambda v: ink(v, dark))[1:], m[0]); return paint(q, f)
    return re.sub(r'<(\w+)\b[^>]*>', tag, t)
def paper(t, dark):
    def tag(m):
        g = m[0]; o = re.search(r'(?<![-\w])((?:stop-)?opacity=")([\d.]+)"', g)
        if 'grain' in g and o: return g.replace(o[0], f'{o[1]}{num(float(o[2])*.2)}"')
        x = re.search(r'((?:fill|stop-color)=")#([0-9a-fA-F]{6})"', g)
        if m[1] in ('path', 'ellipse', 'circle', 'stop') and x and o and 0 < float(o[2]) < .4: return g.replace(x[0], f'{x[1]}#!{wash(x[2], dark)[1:]}"').replace(o[0], f'{o[1]}{num(min(.85, float(o[2])*1.9))}"')
        return g
    return codes(re.sub(r'<(\w+)\b[^>]*>', tag, t), dark)
WORDS = re.compile(r'(?<=\s)(?:data-title|alt|title|aria-label)="[^"]*"')
def section(s, bitmap=lambda u: u, svg=lambda u, name: u):
    """One finished slide. bitmap / svg: what to do with embedded pictures; by default nothing."""
    dark = 'data-tone="dark"' in s[:s.index('>')]; keep = []
    def hold(m):
        u = m[0]; q = re.findall(r'data-artwork-id="([^"]+)"', s[max(0, m.start()-600):m.start()]) if 'svg+xml' in u else 0
        keep.append(svg(u, q[-1] if q else '') if 'svg+xml' in u else bitmap(u) if 'image/webp' in u else u); return f'\0{len(keep)-1}\0'
    t = WORDS.sub(lambda m: (keep.append(m[0]), f'\0{len(keep)-1}\0')[1], re.sub(r'data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+', hold, s)); a = t.index('<svg'); b = t.index('</svg>', a)+6
    t = codes(t[:a], dark)+paper(t[a:b], dark)+codes(t[b:], dark); t = re.sub(r'#!(?=[0-9a-fA-F]{6})', '#', t)
    while '\0' in t: t = re.sub('\0(\\d+)\0', lambda m: keep[int(m[1])], t)
    return t
def css(s, dark=lambda sel: False):
    """A style sheet, rewritten in place; pictures inside it are left alone."""
    keep = []; s = re.sub(r'data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+', lambda m: (keep.append(m[0]), f'\0{len(keep)-1}\0')[1], s)
    def rule(m):
        sel, body = m[1], m[2]; typed = 'font' in body or 'text' in sel
        def dec(d): p = d[1]; return d[1]+d[2]+(paint(d[3], lambda c: ink(c, dark(sel))) if p == 'color' or p == 'fill' and typed else paint(d[3], shape))
        return sel+'{'+re.sub(r'(?<![-\w])([a-z-]+)(\s*:\s*)([^;{}]+)', dec, body)+'}'
    s = re.sub(r'#!(?=[0-9a-fA-F]{6})', '#', re.sub(r'([^{}]+)\{([^{}]*)\}', rule, s)); return re.sub('\0(\\d+)\0', lambda m: keep[int(m[1])], s)
def sheet(s, sections):
    """The style sheet that goes with these finished slides: rules for dark slides keep their light text."""
    names = {c for q in sections if 'data-tone="dark"' in q[:q.index('>')] for c in re.search(r'class="([^"]*)"', q)[1].split() if re.fullmatch(r'warm-[a-z0-9-]+-page', c)}
    return css(s, lambda sel: any(re.search(r'\.'+re.escape(c)+r'(?![\w-])', sel) for c in names))
