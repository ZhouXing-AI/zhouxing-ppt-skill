# -*- coding: utf-8 -*-
"""Joinery layouts 21–29: before/after by item, decisions, layered totals, rankings, weighted choice, breakdown, causes, statement, workflow."""
import math
from joinery_core import *
from joinery_core import _even
from joinery_pages_a import T, S

@layout('racetrack', '3–7 项的前后对比，越小越好：方格是上次，小车是这次，开得最远的是红车', 'as-racing', title=T, sub=F('text', '说明，要讲清方格和小车各是什么，如 方格是上一版，小车是本轮，越靠左越快', opt=True), unit=F('text', '单位'), items=F('list', '每一项', 3, 7, dict(name=F('text', '名称'), before=F('num', '上次', 0), after=F('num', '这次', 0))), big=F('one', '右上角放哪个数：most 是减得最多的那项（不写就是它），total 是几项加起来一共少了多少；几步是接着走的才用 total', of=['most', 'total'], opt=True), callout=F('text', '右上角大数字下面的话，可用 {name}（减得最多的那项）', opt=True))
def racetrack(c, p):
    I = p['items']; n = len(I); D = [r1(q['after']-q['before']) for q in I]; k = min(range(n), key=lambda i: (D[i], i)); mx = max(max(q['before'], q['after']) for q in I)
    if D[k] >= 0: c.stop('nothing got smaller; this page shows what improved. Use "signpost" for mixed changes')
    [c.room(f'items[{i+1}].name', q['name'], 'sans6', clamp(30, 560/n*.33, 42), 330, 30) for i, q in enumerate(I)]; c.room('unit', p['unit'], 'sans5', 30, c.z(120, 150)); tie = [q['name'] for q, d in zip(I, D) if d == D[k]]; c.facts.update(name=c.z('、', ', ').join(tie), before=num(I[k]['before']), after=num(I[k]['after']), diff=sign(D[k])+c.z('', ' ')+p['unit'])
    tot = r1(sum(D)); whole = p.get('big') == 'total'; c.facts.update(sum=sign(tot)+c.z('', ' ')+p['unit'], all_before=num(r1(sum(q['before'] for q in I))), all_after=num(r1(sum(q['after'] for q in I))))
    if whole and tot >= 0: c.stop('"big" is "total", but the items together did not get smaller')
    fig, a, b = c.corner('as-saved', sign(tot if whole else D[k]), p['unit'], p.get('callout') or c.z(f'{n} 项加起来', f'All {n} together') if whole else p.get('callout') or (c.z('每一项都少了这么多', 'On every one of them') if len(tie) == n else c.z('{name}减得最多', 'Biggest drop: {name}')), half=False)
    o = c.head(p, 'h2', right=a, right2=b)+f'\n <div class="as-stage79 as-track"{" data-sum=1" if whole else ""} data-x="{E(p["unit"])}">'+c.pic(joint([f'{q["name"]} {num(q["before"])} → {num(q["after"])} {p["unit"]}' for q in I], c.zh))
    return o+''.join(f'<div class="as-car" style="--a:{num(q["before"])};--b:{num(q["after"])}"><h3{ED}>{E(q["name"])}</h3><small{ED}>{num(q["before"])}</small><b{ED}>{num(q["after"])}</b></div>' for q in I)+fig+'</div>'

def rails(c, I, spur):
    """Where the stops stand and how wide their signs are (same rules as the drawing)."""
    n = len(I); hs, gap = c.z(38, 33), c.z(20, 27); W1 = lambda q: max(width(q['name'], 'sans6', hs), width(q.get('text') or '', 'sans4', 28)); wide = max(W1(q) for q in I if q.get('name'))+30; need = [190 if q.get('ask') else wide for q in I]; J = [(i, q['t']) for i, q in enumerate(I) if q.get('ask')]
    wt = [0 if i == n-1 else (4 if any(t == i+1 for _, t in J) else 2.6) if q.get('ask') else .9 if I[i+1].get('ask') else .8 for i, q in enumerate(I)]; sw = sum(wt) or 1; free = 1676-sum(need); H = [i for i, q in enumerate(I) if not q.get('ask')]; grow = min(max(0, free-sw*46)/len(H), c.z(70, 18)); free -= grow*len(H); k = 1
    for i in H: need[i] += grow
    if free < sw*gap: k = (1676-sw*gap)/(1676-free); free = sw*gap
    x = 122; cx = []
    for i in range(n): cx.append(x+need[i]*k/2); w = need[i]*k; need[i] = (x, w); x += w+wt[i]*free/sw
    out = []; last = 144
    for q, (i, t) in enumerate(J):
        nx = need[i+1][0]; xr = min((cx[i]+22+(nx-cx[i]-22)*.8 if not any(z == i+1 for _, z in J) else cx[i]+22)+104, 1776); xl = min(cx[t]-(142 if t == i else 84), xr-228); s = spur[q]
        if s: xl = min(xl, xr-64-(max(width(s[0], 'sans6', hs), width(s[1], 'sans4', 28))+30)-86)
        xl = max(last, xl); last = xr+86; out.append(xr-xl-64)
    return k, wide, hs, out
@layout('railway', '有判断、会返工的流程：3–6 站，1–2 块圆牌提问，答“否”就从下面绕回去；两处判断、或判断在中间时画面最满', 'as-railway', title=T, sub=S, items=F('list', '从左到右每一站：步骤写 name；判断写 ask', 3, 6, dict(name=F('text', '步骤名', opt=True), text=F('text', '步骤的一行小字', opt=True), ask=F('text', '圆牌上的问题，两行，用 \\n 断开，如 达到\\n目标吗', opt=True), fix=F('text', '答“否”时做什么，写在绕回去的那圈里，如 调整后再测', opt=True), fix_text=F('text', '写了就在圈里放一间小站房：fix 是名字，这里是一行小字', opt=True), back=F('text', '绕回到哪一步之前（写那一步的 name）；不写就是补一下再问一次', opt=True))), yes=F('text', '“是”怎么写', opt=True), no=F('text', '“否”怎么写', opt=True))
def railway(c, p):
    I = p['items']; n = len(I); Y, N = p.get('yes') or c.z('是', 'Yes'), p.get('no') or c.z('否', 'No'); c.room('yes', Y, 'sans6', 36, 118); c.room('no', N, 'sans6', 36, 118); names = [q.get('name') for q in I]; Q = []; spur = []
    for i, q in enumerate(I):
        f = f'items[{i+1}]'
        if bool(q.get('name')) == bool(q.get('ask')): c.stop(f'"{f}" needs either "name" (a step) or "ask" (a question), not both')
        if q.get('name'):
            for k in ('fix', 'fix_text', 'back'):
                if q.get(k): c.stop(f'"{f}.{k}" belongs to a question ("ask"), not to a step')
            continue
        if i in (0, n-1): c.stop(f'"{f}": the line must start and end with a step; put a step {"before" if i == 0 else "after"} this question')
        if I[i-1].get('ask'): c.stop(f'"{f}": two questions side by side; put a step between them')
        if not q.get('fix'): c.stop(f'"{f}.fix" is missing: what happens when the answer is no?')
        b = q.get('back')
        if b and (b not in names or names.index(b) >= i): c.stop(f'"{f}.back" is "{b}"'+c.near(b, [x for x in names[:i] if x])+f'; it must be a step before this question: {", ".join(x for x in names[:i] if x)}')
        q['t'] = names.index(b) if b else i; Q.append(i); spur.append((q['fix'], q['fix_text']) if q.get('fix_text') else None); ls = q['ask'].split('\n')
        if len(ls) > 2: c.stop(f'"{f}.ask" has {len(ls)} lines; the round sign takes 2')
        if len(ls) == 1 and width(ls[0], 'sans6', 38 if c.zh else 33) > 150: ls = c.para(f'{f}.ask', q['ask'], 'sans6', c.z(38, 33), c.z(158, 150), 2, c.z(38, 28))[1]
        [c.room(f'{f}.ask', x, 'sans6', c.z(38, 33), c.z(160, 152), c.z(38, 28), why=' on one line of the round sign') for x in ls]; q['L'] = ls
    if not 1 <= len(Q) <= 2: c.stop(f'this page takes 1 or 2 questions ("ask"), not {len(Q)}. A plain sequence of steps is "workbench" or "steps-up"')
    if len(Q) == 2 and I[Q[1]]['t'] <= Q[0]: c.stop('the second loop would cross the first one; let the second question go back to a step after the first question')
    k, wide, hs, room = rails(c, I, spur); W = wide*k-24
    for i, q in enumerate(I):
        for f, ft, sz, mn in (('name', 'sans6', hs, 28), ('text', 'sans4', 28, 25)):
            if q.get(f) and sz*min(1, W/max(1, width(q[f], ft, sz))) < mn: c.room(f'items[{i+1}].{f}', q[f], ft, mn, W, why=f' with {n} stops')
    for j, (i, s) in enumerate(zip(Q, spur)):
        q = I[i]; f = f'items[{i+1}].fix'
        if s: c.room(f, s[0], 'sans6', hs, room[j]-76, 28); c.room(f+'_text', s[1], 'sans4', 28, room[j]-76, 25)
        else: c.room(f, q['fix'], 'serif6', 76, room[j]-60, 34, why=' inside the loop'+('' if q.get('back') else ' (write "back" for a longer loop, or "fix_text" for a small station)'))
    o = c.head(p)+'\n <div class="as-stage79 as-rails">'+c.pic(' → '.join((q.get('name') or ''.join(q['L'])+f' ({N}: {q["fix"]})') for q in I)); H3 = lambda h, t: f'<h3{ED}>{E(h)}</h3>'+(f'<p{ED}>{E(t)}</p>' if t else '')
    for i, q in enumerate(I):
        if q.get('ask'): o += f'<div class="as-stop sign" data-back="{q["t"]}"{" data-m=%sred%s" % (chr(34), chr(34)) if i == Q[-1] else ""}><h3{ED}>{"<br>".join(map(E, q["L"]))}</h3></div>'
        else: o += f'<div class="as-stop {"goal" if i == n-1 else "house"}">{H3(q["name"], q.get("text"))}</div>'
    for j, (i, s) in enumerate(zip(Q, spur)): o += f'<div class="as-spur" data-s="{j}">{H3(*s)}</div>' if s else f'<div class="as-redo" data-s="{j}"{ED}>{E(I[i]["fix"])}</div>'
    return o+f'<div class="as-yes"{ED}>{E(Y)}</div><div class="as-no"{ED}>{E(N)}</div>'*len(Q)+'</div>'

def mono(X, Y):
    """The same smooth curve the picture draws through the totals."""
    n = len(X); d = [(Y[i+1]-Y[i])/(X[i+1]-X[i]) for i in range(n-1)]; m = [d[0] if i == 0 else d[-1] if i == n-1 else 0 if d[i-1]*d[i] <= 0 else 2*d[i-1]*d[i]/(d[i-1]+d[i]) for i in range(n)]
    def f(x):
        if x <= X[0]: return max(0, Y[0]+(x-X[0])*m[0])
        if x >= X[-1]: return Y[-1]+(x-X[-1])*m[-1]
        i = next(j for j in range(n-1) if x <= X[j+1]); h = X[i+1]-X[i]; t = (x-X[i])/h; a, b = t**3, t*t; return (2*a-3*b+1)*Y[i]+(a-2*b+t)*h*m[i]+(3*b-2*a)*Y[i+1]+(a-b)*h*m[i+1]
    return f
@layout('layers', '总量怎么一层层加起来：4–8 个时期，2–4 类叠成木层，最右边是最新', 'as-buildup', title=T, sub=S, unit=F('text', '单位'), periods=F('texts', '时期名', 4, 8), items=F('list', '每一类，从下往上', 2, 4, dict(name=F('text', '名称'), values=F('nums', '每个时期一个数，和 periods 一样多', 0))), hot=F('text', '哪一层刷成红色（写它的 name），不写就是最后最多的那层', opt=True), callout=F('text', '右上角大数字下面的话；数字自动算（最后一期的合计）', opt=True))
def layers(c, p):
    I, W = p['items'], p['periods']; n, m = len(W), len(I)
    for i, q in enumerate(I):
        if len(q['values']) != n: c.stop(f'"items[{i+1}].values" has {len(q["values"])} numbers, but there are {n} periods')
    tot = [r1(sum(q['values'][j] for q in I)) for j in range(n)]; k = c.hot('hot', p, I, max(range(m), key=lambda i: (I[i]['values'][-1], -i)))
    if tot[-1] <= 0: c.stop('the last period adds up to 0')
    rest = iter(('blue', 'mid', 'ivory')); M = ['red' if i == k else next(rest) for i in range(m)]; u = min((508-16*m)/max(tot), (554-16*m)/max(tot[-1]+max(0, tot[-1]-tot[-2])/2, max(tot)))
    for i, q in enumerate(I):
        h = q['values'][-1]*u; f = clamp(34, h*.56, 116); g = clamp(28, f*.44, 38)
        if h < 34: c.stop(f'"{q["name"]}" is only {num(q["values"][-1])} of {num(tot[-1])} in the last period, too thin a layer to label. Merge it with another one')
        c.room(f'items[{i+1}].name', q['name'], 'sans6', g, 420-width(num(q['values'][-1]), 'serif6', f), 28)
        X = [112+1696/n*(j+.5) for j in range(n)]; under = [mono(X, [t['values'][j] for j in range(n)]) for t in I[:i+1]]; left = 1770-width(q['name'], 'sans6', g)-20-width(num(q['values'][-1]), 'serif6', f); xs = [left+(1770-left)*j/8 for j in range(9)]
        low, high = max(sum(t(x) for t in under[:-1]) for x in xs), min(sum(t(x) for t in under) for x in xs)
        if (high-low)*u < g+6: c.stop(f'"{q["name"]}" is still too thin a layer where its name would stand; about {max(2, int(len(q["name"])*.6))} characters fit there. Shorten the name, or merge this layer with another one')
    [c.room(f'periods[{i+1}]', q, 'sans5', 32, 1696/n-14, 28, why=f' with {n} periods') for i, q in enumerate(W)]; mxw = max(width(num(t), 'serif6', 56) for t in tot[:-1])
    if mxw > 1696/n-14: c.stop('the totals are too long; use a larger unit')
    c.facts.update(total=num(tot[-1]), first=num(tot[0]), last_period=W[-1], change=sign(tot[-1]-tot[0])); fig, a, b = c.corner('as-grand', num(tot[-1]), p['unit'], p.get('callout') or c.z('{last_period}合计', 'Total, {last_period}'), half=False)
    o = c.head(p, right=a, right2=b)+'\n <div class="as-stage79 as-strata">'+c.pic(joint([q['name']+' '+', '.join(num(v) for v in q['values']) for q in I], c.zh))
    z = min(32, *(c.room('periods', q, 'sans5', 32, 1696/n-14, 28) for q in W)); st = f' style="font-size:{z:g}px"' if z < 32 else ''
    o += ''.join(f'<div class="as-layer" data-m="{M[i]}" data-v="{",".join(raw(v) for v in q["values"])}"><h3{ED}>{E(q["name"])}</h3><b{ED}>{num(q["values"][-1])}</b></div>' for i, q in enumerate(I))
    return o+''.join(f'<div class="as-tot"{ED}>{num(t)}</div>' for t in tot[:-1])+''.join(f'<div class="as-wk"{ED}{st}>{E(q)}</div>' for q in W)+fig+'</div>'

@layout('bead-maze', '3–6 样东西的名次变化：2–4 轮，升得最多的是红色铁丝', 'as-beadmaze', title=T, sub=S, rounds=F('texts', '每一轮叫什么', 2, 4), items=F('list', '每一样', 3, 6, dict(name=F('text', '名称'), ranks=F('nums', '每一轮排第几，和 rounds 一样多', 1))), callout=F('text', '右上角大数字下面的话，可用 {name} {first} {last}', opt=True))
def bead_maze(c, p):
    I, T2 = p['items'], p['rounds']; n, m = len(I), len(T2)
    for i, q in enumerate(I):
        if len(q['ranks']) != m: c.stop(f'"items[{i+1}].ranks" has {len(q["ranks"])} numbers, but there are {m} rounds')
    for j in range(m):
        if sorted(q['ranks'][j] for q in I) != list(range(1, n+1)): c.stop(f'round {j+1} ("{T2[j]}"): the ranks must be 1 to {n}, each used once; now they are {", ".join(num(q["ranks"][j]) for q in I)}')
    d = [q['ranks'][0]-q['ranks'][-1] for q in I]; k = max(range(n), key=lambda i: (d[i], -i)); rest = iter(('blue', 'ivory', 'mid', 'pale', 'wal')); M = ['red' if i == k else next(rest) for i in range(n)]
    if d[k] <= 0: c.stop('nobody moved up from the first round to the last; this page is about changes in rank')
    cw = 1536/m; h = clamp(46, 458/n*.74, 88); f = clamp(28, h*.44, 38); [c.room(f'items[{i+1}].name', q['name'], 'sans6', f, cw-110-h*1.05, why=f' with {n} entries and {m} rounds') for i, q in enumerate(I)]; [c.room(f'rounds[{i+1}]', q, 'sans5', 34, cw-24) for i, q in enumerate(T2)]
    th = lambda v: str(int(v))+({1: 'st', 2: 'nd', 3: 'rd'}.get(int(v) % 10, 'th') if not 10 < v % 100 < 14 else 'th'); q = I[k]; c.facts.update(name=q['name'], first=c.z(num(q['ranks'][0]), th(q['ranks'][0])), last=c.z(num(q['ranks'][-1]), th(q['ranks'][-1])))
    fig, a, b = c.corner('as-rise', f'+{num(d[k])}', c.z('位', 'place' if d[k] == 1 else 'places'), p.get('callout') or c.z('{name}从第 {first} 升到第 {last}', '{name} rose from {first} to {last}'), half=False)
    o = c.head(p, right=a, right2=b)+'\n <div class="as-stage79 as-maze">'+c.pic(joint([q['name']+' '+' → '.join(num(v) for v in q['ranks']) for q in I], c.zh))
    return o+''.join(f'<div class="as-wire" data-n="{E(q["name"])}" data-m="{M[i]}" data-r="{",".join(num(v) for v in q["ranks"])}">'+f'<b{ED}>{E(q["name"])}</b>'*m+'</div>' for i, q in enumerate(I))+''.join(f'<div class="as-rd"{ED}>{E(q)}</div>' for q in T2)+fig+'</div>'

@layout('score-slats', '2–5 个方案按 3–6 条标准打分，加权算出总分，最高的一列自动变红', 'as-chooser', title=T, sub=S, options=F('texts', '方案名', 2, 5), items=F('list', '每条标准', 3, 6, dict(name=F('text', '标准'), weight=F('num', '权重，加起来 100', 0, 100), scores=F('nums', '每个方案的得分，几分制都行，各条标准用同一种，和 options 一样多', 0, 100))), weight_word=F('text', '“权重”怎么叫', opt=True), total=F('text', '最下面总分怎么叫，不写是 综合得分', opt=True))
def score_slats(c, p):
    O, I = p['options'], p['items']; m, n = len(O), len(I); cw = 1107/m; w = sum(q['weight'] for q in I); ww, tt = p.get('weight_word') or c.z('权重', 'Weight'), p.get('total') or c.z('综合得分', 'Weighted score')
    if abs(w-100) > .01: c.stop(f'the weights add up to {num(w)}; they must add up to 100')
    for i, q in enumerate(I):
        if len(q['scores']) != m: c.stop(f'"items[{i+1}].scores" has {len(q["scores"])} numbers, but there are {m} options')
        c.room(f'items[{i+1}].name', q['name'], 'sans6', 40, 336)
    oz = min(c.room(f'options[{i+1}]', q, 'sans6', 40, cw-74, 30, why=f' with {m} options') for i, q in enumerate(O)); os = f' style="font-size:{oz:g}px"' if oz < 40 else ''; c.room('weight_word', ww, 'sans4', 30, 200); c.room('total', tt, 'sans6', 40, 480); R = [sum(q['weight']*q['scores'][j] for q in I)/w for j in range(m)]; k = max(range(m), key=lambda j: (r1(R[j]), -j)); c.facts.update(best=O[k], best_score=f'{r1(R[k]):.1f}', **{f'score{j+1}': f'{r1(R[j]):.1f}' for j in range(m)})
    if sorted((r1(x) for x in R), reverse=True)[0:2].count(r1(R[k])) > 1: c.notes.append('two options share the highest total; only the first one is red')
    o = c.head(p)+'\n <div class="as-stage79 as-slats">'+c.pic(joint([f'{q} {r1(R[j]):.1f}' for j, q in enumerate(O)], c.zh))+f'<div class="as-wtag"{ED}>{E(ww)}</div>'+''.join(f'<div class="as-opt"{ED}{os}>{E(q)}</div>' for q in O)
    o += ''.join(f'<div class="as-crit" style="--w:{num(q["weight"])}"><h3{ED}>{E(q["name"])}</h3><small{ED}>{num(q["weight"])}%</small>'+''.join(f'<b style="--v:{num(v)}"{ED}>{num(v)}</b>' for v in q['scores'])+'</div>' for q in I)
    return o+f'<div class="as-ovl"{ED}>{E(tt)}</div>'+''.join(f'<div class="as-ovr">{r1(x):.1f}</div>' for x in R)+'</div>'

@layout('hangtags', '把一件事拆开：一个总名，2–4 个部分，每部分挂 1–3 块牌子（一共 3–8 块）', 'as-hanging', title=T, sub=S, root=F('text', '总名'), items=F('list', '每个部分', 2, 4, dict(name=F('text', '部分名'), items=F('list', '挂着的牌子', 1, 3, dict(name=F('text', '牌子名'), text=F('text', '一两行小字，自动折行；几块牌子的字数差不多最好看', opt=True))))))
def hangtags(c, p):
    G = p['items']; k = len(G); N = sum(len(g['items']) for g in G)
    if not 3 <= N <= 8: c.stop(f'there are {N} tags in all; 3–8 fit. '+('Merge some or make two pages' if N > 8 else 'Use another layout'))
    lw = min(400, (1681-(k-1)*40-(N-k)*22)/N); c.room('root', p['root'], 'serif6', 54, 1400); used = N*lw+(N-k)*22+(k-1)*40; add = (1681-used)/k; c.facts.update(parts=str(k), tags=str(N)); o = c.head(p)+'\n <div class="as-stage79 as-hang">'+c.pic(p['root']+': '+joint([g['name']+' ('+', '.join(q['name'] for q in g['items'])+')' for g in G], c.zh))+f'<div class="as-root"{ED}>{E(p["root"])}</div>'
    for i, g in enumerate(G):
        c.room(f'items[{i+1}].name', g['name'], 'serif6', 44, len(g['items'])*lw+(len(g['items'])-1)*22+min(add, 60)-50, 44); o += f'<div class="as-mod"><h3{ED}>{E(g["name"])}</h3>'
        for j, q in enumerate(g['items']):
            f = f'items[{i+1}].items[{j+1}]'; c.room(f+'.name', q['name'], 'sans6', 32, lw-44, 27, why=f' on one of {N} tags'); t = ''
            if q.get('text'): c.para(f+'.text', q['text'].replace('\n', '' if c.zh else ' '), 'sans4', 28, lw-34, 2, why=f' on one of {N} tags'); t = f'<p{ED}>{E(q["text"].replace(chr(10), "" if c.zh else " "))}</p>'
            o += f'<div class="as-leaf"><h3{ED}>{E(q["name"])}</h3>{t}</div>'
        o += '</div>'
    return o+'</div>'

@layout('fishbone', '一个结果背后的原因：3–6 根刺，每根 1–3 条线索，鱼头是结果；4 根或 6 根最匀称', 'as-fishy', title=T, sub=S, head=F('text', '鱼头上的结果'), head_text=F('text', '鱼头上的一行小字', opt=True), items=F('list', '每根刺', 3, 6, dict(name=F('text', '方面'), causes=F('texts', '这方面的线索', 1, 3))))
def fishbone(c, p):
    I = p['items']; n = len(I); k = -(-n//2); P = 968/k; mc = max(len(q['causes']) for q in I); f = c.z(32 if mc > 2 or k > 2 else 36, 29 if k > 2 else 32 if mc > 2 else 36)
    z = c.room('head', p['head'], 'serif6', 64, 300, 38); c.facts.update(n=str(n)); o = c.head(p)+'\n <div class="as-stage79 as-fish">'+c.pic(p['head']+c.z('：', ': ')+joint([q['name']+' ('+', '.join(q['causes'])+')' for q in I], c.zh))
    if p.get('head_text'): c.room('head_text', p['head_text'], 'sans4', 28, 330)
    for i, q in enumerate(I):
        c.room(f'items[{i+1}].name', q['name'], 'serif6', 44, min(P-120, 330)); [c.room(f'items[{i+1}].causes[{j+1}]', x, 'sans5', f, P-(74 if k > 2 else 150), 28, why=f' with {n} bones') for j, x in enumerate(q['causes'])]
        o += f'<div class="as-rib"><h3{ED}>{E(q["name"])}</h3>'+''.join(f'<span{ED}>{E(x)}</span>' for x in q['causes'])+'</div>'
    return o+f'<div class="as-catch"'+(f' style="--cf:{z:g}px"' if z < 64 else '')+f'><strong{ED}>{E(p["head"])}</strong>'+(f'<p{ED}>{E(p["head_text"])}</p>' if p.get('head_text') else '')+'</div></div>'

@layout('statement', '满屏红底一句最要紧的话，右边木架一格格长高：过渡页、结论、金句', 'as-grow', title=F('text', '一句话，1–3 行，用 \\n 断行'), sub=F('text', '左下角一两行小字', opt=True))
def statement(c, p):
    t = p['title']; ps = [q.strip() for q in t.split('\n')]; hh = lambda k: 330 if c.zh or k < 3 else 440; best = None
    if len(ps) > 3: c.stop(f'"title" has {len(ps)} lines; this place takes 3')
    cand = [ps] if len(ps) > 1 else [[t]]+[q for k in (2, 3) for q in [_even(tokens(t), 'serif6', 100, 1e5, c.ls, k, True, True)] if q for q in [q[1]]]
    for L in cand:
        z = min(985/max(width(q, 'serif6', 1, c.ls) for q in L), hh(len(L))/(len(L)*1.22), 134)
        if best is None or z > best[0]*1.04: best = (z, L)
    if best[0] < 84: c.stop(f'"title" is too long ({len(t)} characters) for a page with one big sentence; about {c.z(33, 62)} fit, in 3 lines of up to {c.z(11, 21)}. Shorten it')
    o = f'<h1 class="as-title"{ED}>'+''.join(f'<span>{E(q)}</span>' for q in best[1])+'</h1>'
    if p.get('sub'): z, l2 = c.para('sub', p['sub'], 'sans4', 34, 740, 2, 30, .02 if c.zh else .002); o += f'\n <p class="as-lead"{ED}'+(f' style="font-size:{z}px"' if z < 34 else '')+'>'+'<br>'.join(map(E, l2))+'</p>'
    return o+'\n <div class="as-stage79 as-sprout">'+c.pic(c.z('一格一格往上接的木架', 'A wooden frame growing step by step'))+'</div>'

@layout('workbench', '3–6 步怎么把一件事做出来：一根木料一路画线、敲合、量直角、上漆', 'as-making', title=T, sub=S, items=F('list', '每一步，先后顺序', 3, 6, dict(name=F('text', '动作，两三个字最好'), text=F('text', '一两行说明', opt=True), tool=F('one', '工具，不写自动配', of=('pencil', 'mallet', 'square', 'brush', 'saw'), opt=True))))
def workbench(c, p):
    I = p['items']; n = len(I); W = 1696/n-24; auto = {3: ('pencil', 'mallet', 'brush'), 4: ('pencil', 'mallet', 'square', 'brush'), 5: ('pencil', 'saw', 'mallet', 'square', 'brush'), 6: ('pencil', 'saw', 'mallet', 'square', 'mallet', 'brush')}[n]; o = c.head(p)+'\n <div class="as-stage79 as-craft">'+c.pic(' → '.join(q['name'] for q in I))
    for i, q in enumerate(I):
        c.room(f'items[{i+1}].name', q['name'], 'serif6', 46, W, 34, why=f' with {n} steps'); t = '<br>'.join(map(E, c.para(f'items[{i+1}].text', q['text'], 'sans4', 30, W-2, 2, 28, why=f' with {n} steps')[1])) if q.get('text') else ''
        o += f'<div class="as-act" data-t="{q.get("tool") or auto[i]}"><h3{ED}>{E(q["name"])}</h3>'+(f'<p{ED}>{t}</p>' if t else '')+'</div>'
    return o+'</div>'
