"""末行别孤零零：一段字折行后，最后一行只剩一个英文词、或只剩一两个汉字，就在同样行数下把这段字的框收窄一点，让前面的词（字）跟下来。
行数不变，版面上下不动；网页和 PPTX 用同一个宽度。每页排好、indigo_fit 量过以后最后做（见 indigo_drive）。"""
from indigo_metrics import width
import re

NUM = r'-?\d+(?:\.\d+)?'
EL = re.compile(rf'<(h1|h2|h3|p|div) class="abs ([^"]*)" style="left:({NUM})px;top:({NUM})px;width:({NUM})px;([^"]*)"( data-title=1)?>(.*?)</\1>', re.S)
TITLE = {'yr', 'big', 'nm', 'mo', 'no', 'ti', 'rt', 'wn', 'fx', 'sn', 'sc', 'nu'}      # 用标题字体的类
PLAIN = {'abs', 'reveal', 'sub', 'ti', 'sc', 'fx', 'pb', 'tu', 'gx'}      # 只动普通文字：大数字、带底色的签、竖排不动（gx：“明年目标”挪到数字下面的说明，12-24 加）
SIZE = {'h1': 112, 'h2': 56, 'sub': 36}      # 没写字号时的默认（见页面样式）
W_ = r"A-Za-z0-9%¥$€£.,:;'‘’“”()/&+×·\u00a0–"
TOK = re.compile(rf"[{W_}]+?-(?=[A-Za-z])|[{W_}\-]+ ?|\s|[⺀-￿][，。、；：！？）」』》〉”]*|.")
# 英文按词断（连字符后面也能断，网页就是这样；不断行空格连着的算一个词），中文按字断（句号逗号跟着前一个字走，网页不会让它们打头）
HAN = '[\u3400-\u9fff\uf900-\ufaff]'      # 汉字（末行有汉字就按字数算，夹着数字也一样）
PUNCT = r'[\s，。、；：！？）（」「』『》《〉〈”“…—·]'
SLACK = (.99, 1.025)      # 这里量的英文比网页宽一点（网页有字距微调），WPS 和网页也略有出入：框宽在这个范围里怎么变都得没问题
STEP = .005      # 范围里每隔 0.5% 量一次：框一点点变宽时，末行的词是一个一个被吸上去的，最后那个词会单独待一小段，只量几个点会漏掉
SURE = 1.015, 1.003      # 框宽多这么一点就少一行的，网页里可能本来就是一行：不收窄。英文留 1.5%（网页排英文有字距微调，会比逐字加起来窄一点），中文留 0.3%


def plain(t):
    return re.sub(r'<[^>]+>', '', t).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&#39;', "'").replace('&nbsp;', '\u00a0')


def tw(t, size, title):
    a, b = ('SongTitle', 'Bodoni') if title else ('SongText', 'BodoniText')
    return sum(width(a if ord(c) > 0x2E80 else b, ' ' if c == '\u00a0' else c) for c in t) * size / 100


def lines(t, size, w, title):
    """按网页的折法估每行的字"""
    out, x = [''], 0
    for tok in TOK.findall(plain(t)):
        d = tw(tok, size, title); sp = tw(' ', size, title) if tok.endswith(' ') else 0
        if x + d - sp > w and x > 0: out.append(tok if tok.strip() else ''); x = d if tok.strip() else 0
        else: out[-1] += tok; x += d
    return [s.strip() for s in out]


def widow(L):
    """末行孤零零：末行有汉字的，去掉标点只剩一两个字（“户。”“客户。”）；英文的，末行只剩一个词、而前面有一行不止一个词（一行一个词往下排的短名字不算）"""
    if len(L) < 2: return False
    L = [x.replace('\u00a0', ' ') for x in L]; s = L[-1]
    if re.search(HAN, s) or not re.search('[A-Za-z0-9]', s): return len(re.sub(PUNCT, '', s)) <= 2
    return ' ' not in s and any(' ' in x for x in L[:-1])


def pptx(w):
    """导出 PPTX 时折行的文本框会放宽这么多（pptx-export.js 的 text()，防止 WPS 比网页早折行）；WPS 按放宽后的宽度折行"""
    return w + min(w * .015 + 4, 24)


def span(w):
    lo, hi = w * SLACK[0], w * SLACK[1]; k = max(1, round((hi / lo - 1) / STEP))
    return [lo * (hi / lo) ** (i / k) for i in range(k + 1)]


def clean(t, size, w, title, n=None):
    """网页里（框宽 w）和 WPS 里（框宽 pptx(w)）末行都不会孤零零，量字有点出入也不会；给了 n 的话，网页里还得一直是 n 行"""
    for u in span(w):
        L = lines(t, size, u, title)
        if widow(L) or n and len(L) != n: return False
    return not any(widow(lines(t, size, u, title)) for u in span(pptx(w)))


def steady(t, size, w, title, n):
    return clean(t, size, w, title, n)


def narrow(t, size, w, title, centered):
    """同样行数下收窄到末行不孤零零。居中的字收到几行差不多长；其余的只收到刚好够。做不到（收窄就多一行）返回 None"""
    n = len(lines(t, size, w, title)); v = w
    if centered:
        while v > w * .5 and len(lines(t, size, v - 4, title)) == n: v -= 4
        return next((u for u in (v + size * .8, v + size * .4, v + size * 1.2, v) if u <= w and steady(t, size, u, title, n)), None)
    while v > w * .5:
        v -= 4
        if len(lines(t, size, v, title)) != n: return None
        if steady(t, size, v, title, n): return v
    return None


def fix(html):
    """一页里所有折行的普通文字：末行孤零零的就收窄（行数不变，版面上下不动；居中的仍居中、靠右的仍靠右）；收窄不行就把最后两个词连起来。
    估得不稳（框宽多一点就少一行）的不收窄，只连词"""
    def one(m):
        tag, cls, x, y, w, rest, _, text = m.groups(); c = set(cls.split()); w = float(w)
        if c - PLAIN or '<br' in text or re.search(r'<(?!/?(?:b|i|em|strong|span)\b)', text) or 'font-size' in text \
                or re.search(r'background|border|padding|letter-spacing|white-space|writing-mode', rest): return m[0]
        f = re.search(rf'font-size:({NUM})px', rest); size = float(f[1]) if f else SIZE.get('sub' if 'sub' in c else tag)
        ttl = tag in ('h1', 'h2', 'h3') or bool(c & TITLE)
        if not size: return m[0]
        L = lines(text, size, w, ttl); n = len(L)
        if len(lines(text, size, w * SLACK[0], ttl)) < 2 or clean(text, size, w, ttl): return m[0]      # 怎么都是一行的、网页里和 WPS 里都不会孤零零的，不动
        al = 'center' if 'text-align:center' in rest else 'right' if 'text-align:right' in rest else 'left'
        sure = len(lines(text, size, w * SURE[0 if re.search('[A-Za-z]', plain(text)) else 1], ttl)) == n      # 差一点就少一行的不收窄（网页里可能本来就是一行，收窄反倒多出一行）
        v = narrow(text, size, w, ttl, al == 'center') if sure else None
        if v is None:      # 收窄不行：把最后两个词用不断行的空格连起来，一起换行。框宽不动，网页里行数和原来一样
            g = re.sub(r' ([^ <>]+)$', r'&nbsp;\1', text)
            if g == text or not clean(g, size, w, ttl) or max(tw(s, size, ttl) for s in lines(g, size, w, ttl)) > w \
                    or any(len(lines(g, size, u, ttl)) != len(lines(text, size, u, ttl)) for u in span(w)): return m[0]
            return m[0][:m.start(8) - m.start()] + g + m[0][m.end(8) - m.start():]
        v = round(v); nx = float(x) + {'left': 0, 'center': (w - v) / 2, 'right': w - v}[al]
        nx = round(nx) if al != 'left' else x
        return m[0].replace(f'style="left:{x}px;top:{y}px;width:{m[5]}px;', f'style="left:{nx}px;top:{y}px;width:{v}px;', 1)
    return EL.sub(one, html)
