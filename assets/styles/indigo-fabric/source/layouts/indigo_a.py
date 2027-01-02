"""第 13–30 页的版面。每个函数的条数都能变，图按条数选。文案都放在 TXT 里，英文版换一份就行。"""
import json, math
from indigo_base import P
from indigo_text import T
js=lambda o: json.dumps(o,ensure_ascii=False).replace("'",'&#39;')
INK,MUT,RED,BG='#0A2148','#48607F','#F0391D','#F7F9FC'
NAR,WID=set("iljtfrI.,:;'|!()1"),set('mwMWOQGDHN%@&—')
em=lambda t: sum(1 if ord(c)>0x2E80 else .27 if c==' ' else .33 if c in NAR else .82 if c in WID else .69 if c.isupper() or c=='¥' else .53 for c in t)      # 大约几个字宽
IMG=lambda k,x,y,w,h,alt='',cls='abs reveal': f'<img class="{cls}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px" src="{{{{{k}}}}}" alt="{alt}">'
BGI=lambda k,alt='': f'<img class="bg" src="{{{{{k}}}}}" alt="{alt}">'
def big(a,q): return a.replace(' ',f'<small style="font-size:{round(q*.46)}px"> ',1)+('</small>' if ' ' in a else '')      # “1.28 亿” → 数字大、单位小
def fit(t,w,f,lo=22): return max(lo,min(f,int(w/max(.1,max(em(x) for x in t)))))                                       # 一组字一起缩到放得下
def lines(t,w,hi=56,lo=28,h=400):
    """按标点断行：一句一行，放不下就把字缩小，再不行才在句子中间断。返回 (行, 字号)"""
    import re
    if not re.search('[一-龥]',t):
        for f in range(hi,lo-1,-2):
            L=['']
            for x in t.split():
                if em(L[-1]+' '+x)*f<=w: L[-1]=(L[-1]+' '+x).strip()
                else: L.append(x)
            if len(L)*f*1.65<=h: break
        return L,f
    ph=re.findall(r'[^，。；！？、,.;!?]+[，。；！？、,.;!?]*\s*',t) or [t]
    for f in range(hi,lo-1,-2):
        c=w/f; L=['']
        for p_ in ph:
            if em(L[-1]+p_)<=c: L[-1]+=p_
            else: L.append(p_)
        L=[x.strip() for x in L if x.strip()]
        if max(em(x) for x in L)<=c and len(L)*f*1.65<=h: return L,f
    c=int(w/lo); return [t[i:i+c] for i in range(0,len(t),c)],lo
def summary(items,ly=262):
    """全年摘要：几块染好的布晾在红线上，一块布一个数。2–5 块（两块时布收窄、放中间）。"""
    n=len(items); gap,W,X0=(120,580,320) if n==2 else (42,(1680-42*(n-1))/n,120); q=min(112,int((W-76)/max(em(a.split(' ')[0])+em(a.split(' ')[1])*.46+.1 if ' ' in a else em(a) for a,*_ in items))); F=fit([b for _,b,_ in items],W-56,42); D=fit([c for *_,c in items],W-56,34)
    s=BGI(f'line{n}',f'{n} 块靛蓝的布晾在一根红线上')
    for i,(a,b,c) in enumerate(items):
        x=X0+i*(W+gap)+30; s+=P(round(x),ly+92,'wn reveal',big(a,q),None,'p',f'font-size:{q}px;line-height:{round(q*1.1)}px;color:#fff')+P(round(x),ly+92+round(q*1.1)+24,'ti reveal',b,None,'p',f'font-size:{F}px;color:#fff')+P(round(x),ly+92+round(q*1.1)+24+round(F*1.5),'tu reveal',c,None,'p',f'font-size:{D}px')
    return s
def automax(v):
    """和 WPS / Excel 的自动刻度一样算顶：最大值再加 5%，按 1、2、5 × 10ⁿ 取一个整格，格数不超过 10。"""
    t=v*1.05; e=10**math.floor(math.log10(t))/10
    for k in (1,2,5,10,20,50,100):
        if math.ceil(t/(k*e))<=10: return math.ceil(t/(k*e))*k*e
def step(v,mx):
    """不把刻度顶写死，改写格距：自动刻度的顶 = 格距的整数倍，挑一个让它正好等于 mx 的格距（v = 最大的数）。
    样子和写死 mx 一样，在 PPTX 里把数改得再大，WPS 也会自己把顶抬上去。v 离 mx 不到 5% 时做不到，返回 None（照旧写死）。"""
    t=v*1.0502
    for k in (2,3,1):
        if mx*(k-1)/k*1.02<t<=mx: return mx/k
def spools(cats,vals,unit=2000,mx=None,x=120,y=236,w=1680,h=790,lab='',top=72):
    """几年走势：线轴一个一个往上摞，一个线轴 = unit。原生柱状图，贴图按“层叠并缩放”填充，改数字，线轴个数跟着变。
    纵轴顶用自动刻度：在 PPTX 里把数字改大，WPS 自己把顶抬高，线轴变矮但不会被截掉；网页按同样的算法算，两边一致。上面留 top 放数字。"""
    fmt=T['show']; n=len(vals); auto=not mx; mx=mx or automax(max(vals)); ph=h-76; P_=ph-top; cw=w/n; th=P_/(mx/unit); bw=min(cw*.82,th*2.1); gap=round((cw/bw-1)*100); ks=[max(1,5-(n-1-i)) for i in range(n)]
    spec=dict(fmt=T['fmt'],categories=cats,plot=dict(x=0,y=round(top/h,5),w=1,h=round(P_/h,5)),max=None if auto else mx,unit=None,gap=gap,axis=dict(size=38,color=MUT,grid=None,line=RED,lineWidth=5,hideValues=True),series=[dict(name=lab,type='bar',color='#1F5FA8',pics=True,stack=unit,values=vals,labels=dict(size=50,bold=False,pos='outEnd',each=[dict(i=i,color=RED if i==n-1 else INK) for i in range(n)]))])
    s='<defs>'+''.join(f'<image class="cfill" id="sp{i}" href="{{{{spool{k}}}}}" width="{bw:.1f}" height="{th:.2f}" preserveAspectRatio="none"/>' for i,k in enumerate(ks))+''.join(f'<clipPath id="sc{i}"><rect x="{cw*(i+.5)-bw/2:.1f}" y="{ph-P_*v/mx:.1f}" width="{bw:.1f}" height="{P_*v/mx:.1f}"/></clipPath>' for i,v in enumerate(vals))+'</defs>'
    for i,v in enumerate(vals):
        cx=cw*(i+.5); s+=f'<g class="cbar"><g clip-path="url(#sc{i})">'+''.join(f'<use href="#sp{i}" x="{cx-bw/2:.1f}" y="{ph-th*(j+1):.2f}"/>' for j in range(math.ceil(v/unit)))+f'</g></g><text x="{cx:.1f}" y="{ph-P_*v/mx-20:.1f}" text-anchor="middle" fill="{RED if i==n-1 else INK}" style="font-size:50px">{fmt(v)}</text><text x="{cx:.1f}" y="{ph+56:.1f}" text-anchor="middle" fill="{MUT}" style="font-size:38px">{cats[i]}</text>'
    s+=f'<line x1="0" x2="{w}" y1="{ph:.1f}" y2="{ph:.1f}" stroke="{RED}" stroke-width="5"/>'
    return f"<figure class='abs reveal' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px' role='img' aria-label='{lab}' data-chart='{js(spec)}'><svg width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{s}</svg></figure>"
def band(items,y=236,h=560,lab=''):
    """构成：一整幅布，几种织法各占多少宽就是多少。原生的百分比条形图，布纹填在里面。2–6 段，从大到小。"""
    n=len(items); tot=sum(v for _,v in items); w=1928; x=0; s=''; ser=[]; D=['#FFFFFF','#FFFFFF','#FFFFFF',INK,INK,INK]
    for i,(a,v) in enumerate(items):
        k=min(i+1,5); ww=w*v/tot; f=min(46,int((ww-24)/max(em(a),em(T['show'](v)))))
        from indigo_metrics import width as _w
        _tw=lambda t,z: sum(_w('SongText' if ord(c)>0x2E80 else 'BodoniText',c) for c in str(t))*z/100
        while f>=22 and max(_tw(a,f),_tw(T['show'](v),f))>ww-16: f-=1
        if f<22:
            from indigo_schema import PageError
            raise PageError(f'"items" entry {i+1} ("{a}", {v}) is too small a share of the whole to carry its name on the band. Merge the smallest items into one, or use "rank-bars"')
        s+=f'<image class="cbar f{i}" href="{{{{fab{k}}}}}" x="{x:.1f}" y="0" width="{ww:.1f}" height="{h}" preserveAspectRatio="none"/><text x="{x+ww/2:.1f}" y="{h/2-8:.0f}" text-anchor="middle" fill="{D[i]}" style="font-size:{f}px">{a}</text><text x="{x+ww/2:.1f}" y="{h/2+f*1.2-6:.0f}" text-anchor="middle" fill="{D[i]}" style="font-size:{f}px">{T["show"](v)}</text>'; x+=ww
        ser.append(dict(name=a,type='bar',color='#1F5FA8',pics=True,pic=f'f{i}',values=[v],labels=dict(size=f,bold=False,pos='ctr',name=True,val=True,each=[dict(i=0,color=D[i])])))
    spec=dict(flat=True,fmt=T['fmt'],categories=[lab],plot=dict(x=0,y=0,w=1,h=1),max=None,unit=None,gap=0,axis=dict(size=30,color=MUT,grid=None,line='#FFFFFF',hideValues=True,hideCats=True),series=ser)
    return f"<figure class='abs reveal' style='left:-4px;top:{y}px;width:{w}px;height:{h}px' role='img' aria-label='{lab}' data-chart='{js(spec)}'><svg width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{s}</svg></figure><svg class='abs' style='left:0;top:{y-8}px' width='1920' height='16' viewBox='0 0 1920 16'><line x1='0' x2='1920' y1='8' y2='8' stroke='{RED}' stroke-width='6'/></svg>"
FX={3:(340,960,1580),4:(270,730,1190,1650),5:(220,590,960,1330,1700)}
def funnel(items,rate='留下 {}'):
    """漏斗：一束丝穿过几个环，越收越细，掉队的散在环外。3–5 步。转化率自动算。"""
    n=len(items); st=FX[n][1]-FX[n][0]; s=BGI(f'funnel{n}',f'一束丝依次穿过 {n} 个环，越收越细'); F=fit([a for a,_ in items],st-60,42)
    for i,(a,v) in enumerate(items):
        x=FX[n][i]; last=i==n-1; s+=P(round(x-st/2),196,'wn reveal',f'{v:,}',st,'p',f'text-align:center;font-size:108px;line-height:118px;color:{RED if last else INK}')+P(round(x-st/2),322,'sub reveal',a,st,'p',f'text-align:center;font-size:{F}px')
        if i: s+=P(round(x-st),960,'sub reveal',rate.format(f'{v/items[i-1][1]*100:.0f}%'),st,'p','text-align:center;font-size:34px')
    return s
def goal(num,items):
    """明年目标：梭子带着红线正穿过经线；增长从哪来写在已经织好的布上。1–4 条。"""
    n=len(items); st=1680/n; wb=max(em(b) for _,b in items)*36+36; q=max(40,min(76,int((st-40-wb)/max(em(a.split(' ')[0])+(em(a.split(' ')[1])*.46+.2 if ' ' in a else 0) for a,_ in items)))); s=BGI('shed','织机上，梭子带着红线穿过经线，下面已经织好一段布')+P(104,208,'big reveal',big(num,290).replace('font-size:133px','font-size:100px'))
    from indigo_b import tw
    wid=lambda a,b:tw(a.split(' ')[0],q)+(tw(a.split(' ')[1],q*.5)+q*.2 if ' ' in a else 0)+tw('　'+b,36)
    if max(wid(a,b) for a,b in items)>st-40:      # 数字和说明一行放不下：说明挪到数字下面，可以折行
        nw=lambda a,f:tw(a.split(' ')[0],f)+(tw(a.split(' ')[1],f*.5)+f*.2 if ' ' in a else 0); rows=max(math.ceil(tw(b,30)*1.04/(st-40)) for _,b in items)
        q=max(q,min(76,int(76*(st-48)/max(nw(a,76) for a,_ in items)),int((1050-868-rows*42)/1.1)))
        return s+''.join(P(round(120+st*i),862,'wn reveal',big(a,q),None,'p',f'font-size:{q}px;line-height:{round(q*1.1)}px;color:#fff')+P(round(120+st*i),862+round(q*1.1)+6,'gx reveal',b,round(st-40),'p','font-size:30px;line-height:1.4') for i,(a,b) in enumerate(items))
    return s+''.join(P(round(120+st*i),906,'wn reveal',big(a,q)+f'<span class="gx">　{b}</span>',None,'p',f'font-size:{q}px;line-height:{round(q*1.2)}px;color:#fff') for i,(a,b) in enumerate(items))
def half_title(a):
    """“以前 / 现在”页的标题：一行放得下就一行（最小 45）；放不下折成两行；两行还放不下就停。这一页的标题自己排（indigo_fit.OWN）。"""
    import indigo_fit as FT
    F=min(56,int(760/em(a)))
    if F>=45: return H(a,830,f'font-size:{F}px')
    F=next((f for f in range(50,43,-2) if len(FT.wrap(a,f,770,True))<=2),None)
    if F is None: raise FT.too_long('the title',770,44,2)
    return H(a,770,f'font-size:{F}px')
def half(rows,heads,top=330,bottom=990):
    """前后对比：左边没染、右边染透，红线是分界。2–5 行。"""
    n=len(rows); pt=min(190,(bottom-top)/n); y0=top+((bottom-top)-pt*n)/2; F=fit([r for t in rows for r in t],700,46,30)
    s=BGI('half','左边是白丝，右边染成靛蓝，一根红线从中间穿过')+P(120,round(y0-70),'sub reveal',heads[0],None,'p','font-size:36px;color:#2F4A70')+P(1100,round(y0-70),'tu reveal',heads[1],None,'p','font-size:36px')
    return s+''.join(P(120,round(y0+pt*i+(pt-F*1.5)/2+10),'ti reveal',a,None,'p',f'font-size:{F}px;color:#2F4A70')+P(1100,round(y0+pt*i+(pt-F*1.5)/2+10),'ti reveal',b,None,'p',f'font-size:{F}px;color:#fff') for i,(a,b) in enumerate(rows))
def quote(q,who,what):
    """客户评价：话绣在绣绷上。字多就自动缩小。"""
    L=lines(q,640 if T['lang']!='en' else 600); f=L[1]
    return IMG('hoop',790,10,1040,1040,'绣绷绷着一块白布，布上绣着红色的引号')+P(1046,400,'ti reveal','<br>'.join(L[0]),None,'p',f'font-size:{f}px;line-height:1.65')+P(120,846,'ti reveal',who,None,'p','font-size:48px')+P(122,920,'sub reveal',what,600,'p')
PHO=['ph3','ph2','ph1','rolls','satin']
def photos(items,x0=640):
    """图片页：第一张竖着占满，其余在右边平分。2–5 张，在 PPTX 里右键“更改图片”就能换。"""
    n=len(items); g=16; m=n-1; s=''
    R=[(x0,0,(1920-x0) if n==1 else 620,1080)]; x=x0+620+g; w=1920-x
    if m==1: R.append((x,0,w,1080))
    elif m in (2,3): h=(1080-g*(m-1))/m; R+=[(x,(h+g)*i,w,h) for i in range(m)]
    elif m==4: ww,hh=(w-g)/2,(1080-g)/2; R+=[(x+(ww+g)*(i%2),(hh+g)*(i//2),ww,hh) for i in range(4)]
    for i,(x,y,w,h) in enumerate(R): s+=f'<img class="abs reveal" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;object-fit:cover" src="{{{{{PHO[i]}}}}}" alt="{items[i][0]}">'
    pt=min(180,600/n); y0=1000-pt*n
    return s+''.join(P(120,round(y0+pt*i),'ti reveal',a,None,'p','font-size:44px')+P(120,round(y0+pt*i+64),'sub reveal',b,470,'p',f'font-size:{fit([b for _,b in items],470,32)}px') for i,(a,b) in enumerate(items))
def org(lead,items,y=330):
    """组织架构：一根绳上挂几条流苏，一条流苏一个组。2–5 组，流苏是单独的图，可以拖。"""
    n=len(items); st=1680/n; z=min(1,st/420); w=st-230*z-10
    s=IMG('cord',0,y-30,1920,60,'一根靛蓝的绳子')+P(120,y-118,'ti reveal',lead[0],None,'p','font-size:48px')+P(round(120+48*em(lead[0])+34),y-108,'sub reveal',lead[1],None,'p')
    for i,(a,v,u,L) in enumerate(items):
        x=120+st*i; F=fit([t[0] for t in items],w,48,30); q=round(112*max(.72,z)); s+=IMG('tassel',x-40*z,y-8,300*z,660*z,'流苏')+P(round(x+214*z),y+92,'ti reveal',a,None,'p',f'font-size:{F}px')+P(round(x+212*z),y+92+round(F*1.5),'wn reveal',big(f'{v} {u}',q),None,'p',f'font-size:{q}px;line-height:{round(q*1.15)}px')+P(round(x+214*z),y+92+round(F*1.5)+round(q*1.15)+26,'sub reveal','<br>'.join(L),None,'p',f'font-size:{fit([k for t in items for k in t[3]],w,36,26)}px;line-height:1.75')
    return s
RSP={3:6.0,4:6.6,5:7.2,6:7.4}; BS={3:1.6,4:1.5,5:1.4,6:1.2}      # 扣子：中心到中心的半宽、大小（和扣子图片里的位置一致）
def flow(items):
    """流程：一排扣子缝在白布上，红线一颗一颗串过去，扣子一颗比一颗深。3–6 步，字写在扣子下面。"""
    n=len(items); sp=RSP[n]*100; xs=[960-sp+2*sp*i/(n-1) for i in range(n)]; st=2*sp/(n-1); w=round(min(380,st*1.02)); F=fit([a for a,_ in items],w-40,48,32); y=520+round(BS[n]*100)+46; s=BGI(f'btn{n}',f'{n} 颗扣子缝在白布上，颜色由浅到深，一根红线把它们串起来')
    for i,(x,(a,b)) in enumerate(zip(xs,items)): s+=P(round(x-w/2),y,'ti reveal',a,w,'p',f'font-size:{F}px;text-align:center')+P(round(x-w/2),y+round(F*1.45),'sub reveal',b,w,'p',f'font-size:36px;text-align:center;color:{RED if i==n-1 else MUT}')
    return s
def words(t,line):
    """一句话页：整幅深色绸面，一根红线。"""
    q=min(132,int(1300/max(em(x) for x in t.split('<br>')))); k=len(t.split('<br>'))
    return BGI('satin','深靛蓝的绸面，一根红线躺在上面')+P(116,430-round(q*.7*(k-1)),'sc reveal',t,None,'p',f'font-size:{q}px;line-height:1.4')+P(122,900,'tu reveal',line,None,'p','font-size:38px')
def risk(items):
    """风险：绳子磨断了两股，右边已经用红线绑牢。下面一列一个风险。2–4 个。"""
    n=len(items); st=1680/n; w=st-50; F=fit([a for a,*_ in items],w,52); D=fit([c for *_,c in items],w,40); E_=fit([b for _,b,_ in items],w,34)
    return BGI('fray','一根绳子磨断了两股，右边已经用红线绑牢')+''.join(P(round(120+st*i),716,'ti reveal',a,None,'p',f'font-size:{F}px')+P(round(120+st*i),716+round(F*1.5),'sub reveal',b,None,'p',f'font-size:{E_}px')+P(round(120+st*i),716+round(F*1.5)+round(E_*1.5)+34,'fx reveal',c,None,'p',f'font-size:{D}px') for i,(a,b,c) in enumerate(items))
def swot(items,top=196):
    """四格：四块布用红线缝在一起，中间钉一颗扣子。每格 2–3 条。"""
    h=(1080-top)/2; s=''; K=['sw1','sw4','sw5','sw2']; D=[1,0,0,1]
    for i,(a,L) in enumerate(items):
        x,y=960*(i%2),top+h*(i//2); tx=120 if i%2==0 else 1150; f=fit([k for t in items for k in t[1]],660,38,28); s+=f'<img class="abs reveal" style="left:{x}px;top:{y:.0f}px;width:960px;height:{h:.0f}px;object-fit:cover" src="{{{{{K[i]}}}}}" alt="">'
        hh=76+len(L)*f*1.6; yy=y+(h-hh)/2; s+=P(tx,round(yy),'ti reveal',a,None,'p',f'font-size:56px;line-height:76px;color:{"#fff" if D[i] else INK}')+P(tx,round(yy+90),'sub reveal','<br>'.join(L),None,'p',f'font-size:{f}px;line-height:1.6;color:{"#E3EEFA" if D[i] else "#1B3A66"}')
    cy=top+h; return s+f'<img class="abs reveal" style="left:930px;top:{top}px;width:60px;height:{1080-top}px;object-fit:cover" src="{{{{stitch}}}}" alt="红色针脚"><img class="abs reveal" style="left:0;top:{cy-30:.0f}px;width:1920px;height:60px;object-fit:cover" src="{{{{stitchh}}}}" alt="">'+IMG('button',960-130,cy-130,260,260,'一颗扣子，红线十字缝住')
def need(items):
    """需要的支持：红线一针一针缝过来，针还没落下。2–4 条。"""
    n=len(items); st=1680/n; w=st-50; q=min(120,int(w/max(em(a.split(' ')[0])+(em(a.split(' ')[1])*.46+.2 if ' ' in a else 0) for a,*_ in items))); F=fit([b for _,b,_ in items],w,44); D=fit([c for *_,c in items],w,34)
    return BGI('sewing','靛蓝布带上一排红色针脚，针带着红线')+''.join(P(round(116+st*i),684,'wn reveal',big(a,q),None,'p',f'font-size:{q}px;line-height:{round(q*1.12)}px')+P(round(120+st*i),684+round(q*1.12)+16,'ti reveal',b,None,'p',f'font-size:{F}px')+P(round(120+st*i),684+round(q*1.12)+16+round(F*1.5),'sub reveal',c,None,'p',f'font-size:{D}px') for i,(a,b,c) in enumerate(items))
def pins(cats,vals,lo=60,hi=100,x=0,y=300,w=1920,h=720,lab='',name='按期率',fmt='0"%"',show=lambda v:f'{v}%'):
    """走势：红线绷在一颗颗图钉上。原生折线图，图钉是数据点的贴图，改数字，钉子和线一起动。
    12-24：轴的底原来固定是 60，比 60 小的数会掉到图外面 → 最小的数不到 65 时，底跟着往下放（整十，最低到 0）；带小数时照写的位数显示。"""
    import indigo_chart as C; lo=min(lo,max(0,math.floor((min(vals)-5)/10)*10)); dp=C.places(vals)
    if dp: fmt=C.code(fmt,dp); show=lambda v:f'{C.num(v,dp)}%'
    n=len(vals); ph=h-76; cw=w/n; Y=lambda v: ph*(1-(v-lo)/(hi-lo)); d=58; pt=[(cw*(i+.5),Y(v)) for i,v in enumerate(vals)]
    import indigo_fit; TF=indigo_fit.keep(cats,32,cw-20,30,'a label under the chart')      # 横轴下的字：一格放不下就缩，最小 30px
    spec=dict(categories=cats,plot=dict(x=0,y=0,w=1,h=round(ph/h,5)),max=hi,min=lo,unit=None,gap=60,fmt=fmt,axis=dict(size=TF,color=MUT,grid=None,line='#9DB0C8',hideValues=True),series=[dict(name=name,type='line',color=RED,width=6,shadow=True,marker=dict(size=30,pic=True),values=vals,labels=dict(size=50,bold=False,pos='t',each=[dict(i=i,color=RED if i==n-1 else INK) for i in range(n)]))])
    s=f'<line x1="0" x2="{w}" y1="{ph}" y2="{ph}" stroke="#9DB0C8" stroke-width="2"/><path d="M{"L".join(f"{a:.1f} {b:.1f}" for a,b in pt)}" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round" style="filter:drop-shadow(0 6px 5px #0A2D6444)"/>'+''.join(f'<image class="cbar" data-pin href="{{{{pin}}}}" x="{a-d/2:.1f}" y="{b-d/2:.1f}" width="{d}" height="{d}"/><text x="{a:.1f}" y="{b-52:.1f}" text-anchor="middle" fill="{RED if i==n-1 else INK}" style="font-size:50px">{show(vals[i])}</text><text x="{a:.1f}" y="{ph+54}" text-anchor="middle" fill="{MUT}" style="font-size:{TF}px">{cats[i]}</text>' for i,(a,b) in enumerate(pt))
    return f"<figure class='abs reveal' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px' role='img' aria-label='{lab}' data-chart='{js(spec)}'><svg width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{s}</svg></figure>"
def H(t,w=1300,c=''): return P(120,84,'reveal',t,w,'h2',c)
def HB(t,w=900,F=88,y=92):
    from indigo_b import tw; F=max(56,min(F,int(w*.97/max(.1,tw(t,1))))); return P(120,round(y+(88-F)*.5),'reveal',t,w,'h2',f'font-size:{F}px;line-height:1.22')      # 大一号的标题：文字为主、旁边一件主角的页用
def TR(t,x=1300,c=''): return P(x,98,'sub reveal',t,1800-x,'p','text-align:right;'+c)
def _page_摘要(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,L=t['summary']
    d['摘要']=sec('全年摘要',summary(L)+H(a))
    return d['摘要']

def _page_五年(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,b,c,v,u,l=t['five']
    d['五年']=sec('五年营收',V+spools(c,v,unit=u,lab=l)+H(a)+TR(b))
    return d['五年']

def _page_构成(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,b,L,l,c=t['band']
    d['构成']=sec('收入构成',V+band(L,lab=l)+H(a)+TR(b)+P(120,880,'sub reveal',c,None,'p','font-size:40px'))
    return d['构成']

def _page_漏斗(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,L,r=t['funnel']
    d['漏斗']=sec('新客户漏斗',funnel(L,r)+H(a))
    return d['漏斗']

def _page_评价(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,q,w,c=t['quote']
    d['评价']=sec('客户评价',V+quote(q,w,c)+P(120,84,'reveal',a,660,'h2',big2))
    return d['评价']

def _page_图片(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,L=t['photos']
    d['图片']=sec('图片展示',photos(L)+P(120,84,'reveal',a,490,'h2',big2))
    return d['图片']

def _page_前后(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,hd,L=t['half']
    d['前后']=sec('前后对比',half(L,hd)+half_title(a))
    return d['前后']

def _page_流程(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,L=t['flow']
    d['流程']=sec('工作流程',flow(L)+H(a))
    return d['流程']

def _page_按期率(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,b,c,l,nm,pv=t['pins']
    d['按期率']=sec('按期率走势',V+pins(c,pv,lab=l,name=nm)+H(a,1000)+TR(b,1100))
    return d['按期率']

def _page_架构(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,b,L=t['org']
    d['架构']=sec('组织架构',V+org(b,L)+H(a))
    return d['架构']

def _page_一句话(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    d['一句话']=sec('一句话',words(*t['words']),True)
    return d['一句话']

def _page_风险(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,L=t['risk']
    d['风险']=sec('风险与应对',risk(L)+H(a))
    return d['风险']

def _page_四格(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,L=t['swot']
    d['四格']=sec('优势与不足',swot(L)+H(a))
    return d['四格']

def _page_目标(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,b,L=t['goal']
    d['目标']=sec('明年目标',goal(b,L)+H(a))
    return d['目标']

def _page_支持(sec):
    V=BGI('veilh')
    d={}
    t=T
    big2='font-size:64px;line-height:1.4'
    a,L=t['need']
    d['支持']=sec('需要的支持',need(L)+H(a))
    return d['支持']
PAGES = {'摘要': _page_摘要, '五年': _page_五年, '构成': _page_构成, '漏斗': _page_漏斗, '评价': _page_评价, '图片': _page_图片, '前后': _page_前后, '流程': _page_流程, '按期率': _page_按期率, '架构': _page_架构, '一句话': _page_一句话, '风险': _page_风险, '四格': _page_四格, '目标': _page_目标, '支持': _page_支持}
MEDIA=dict(**{f'line{i}':f'line{i}.jpg' for i in (2,3,4,5)},**{f'funnel{i}':f'funnel{i}.jpg' for i in (3,4,5)},**{f'btn{i}':f'btn{i}.jpg' for i in (3,4,5,6)},**{f'spool{i}':f'spool{i}.png' for i in range(1,6)},**{f'fab{i}':f'fab{i}.jpg' for i in range(1,7)},**{f'sw{i}':f'sw{i}.jpg' for i in (1,2,4,5)},**{k:f'{k}.jpg' for k in ('shed','half','satin','fray','ph1','ph2','ph3')},**{k:f'{k}.png' for k in ('hoop','tassel','button','stitchh','pin')},sewing='needle.jpg')
ORDER='封面 目录 摘要 过渡1 营收 五年 构成 分区域 漏斗 过渡2 成果 案例 评价 图片 前后 流程 按期率 团队 架构 一句话 过渡3 问题 风险 四格 过渡4 目标 计划 时间线 支持 结束'.split()
