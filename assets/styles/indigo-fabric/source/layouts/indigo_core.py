"""深蓝丝线 + 一根红线（目标）。封面、数据页。数字沿用 indigo_base 的同一组。"""
import base64, json, pathlib
import indigo_type, indigo_a, indigo_text, indigo_b, indigo_c, indigo_d, indigo_e, indigo_f, indigo_g, indigo_h, indigo_i, indigo_j, indigo_k, indigo_l
from indigo_text import T
from indigo_a import em
from indigo_base import REAL, GOAL, FONTS, P
INK,MUT,RED,BG='#0A2148','#48607F','#F0391D','#F7F9FC'
uri=lambda n:'data:image/png;base64,@@zx:b64:source/media/'+n+'@@'      # 打包时 build_deck.py 换成图片内容
def hank(m): return 122*m,122*m+176,210      # 月份 → 红线的位置、整张图的宽、高（页面 px）
def wide(t,px): return em(t)*px
def plan(top=236,bottom=1046,items=None):
    """每件事一束横丝，从页面左边染过来，红线系在完成的月份（贴图 hank-月份.png）。每束导出成一个带图片填充的形状，字就在形状里，拉长缩短、改字都行。
    行距按件数自动分；月份早、丝束短，字放不下时，目标（或连名称）自动挪到月份右边，用深色字。"""
    L=items or T['plan']; n=len(L); pitch=min(230,(bottom-top)/n); y0=top+((bottom-top)-pitch*n)/2; z=min(1,pitch/202); F,G=round(54*max(.78,z)),round(38*max(.84,z)); tab=max(wide(a,F) for a,_,_ in L)+56; s=[]
    for i,(a,g,m) in enumerate(L):
        tie,w,h=hank(m); cy=y0+pitch*(i+.5); h*=z; room=tie-70; nm=120+wide(a,F)<room; gl=nm and 120+tab+wide(g,G)<room+30
        t=(f'<span class="nm" style="width:{tab:.0f}px;font-size:{F}px">{a}</span>' if nm else '')+(f'<span class="gl" style="font-size:{G}px">{g}</span>' if gl else '')
        s.append(f'<div class="abs hank reveal" data-picfill style="left:0;top:{cy-h/2:.0f}px;width:{w}px;height:{h:.0f}px"><img src="{uri(f"hank-{m}.png")}" alt="一束深蓝丝线，红线系在 {m} 月">{f"<p>{t}</p>" if t else ""}</div>')
        q=round(92*max(.8,z)); s.append(P(w+14,round(cy-q*.54),'mo reveal',T['mo'](m),None,'p',f'font-size:{q}px;line-height:{round(q*1.08)}px'))
        if not gl:
            x=w+14+(wide(str(m),q)+q*.75 if T['lang']!='en' else wide(T['mo'](m),q))+40
            import indigo_fit as FT; room=FT.EDGE-x; need=lambda k: (FT.tw(a,F*k,False)+FT.tw('　',G*k,False) if not nm else 0)+FT.tw(g,G*k,False)      # 写在月份右边的字：放不下先缩，再折两行
            k=next((k for k in (1,.95,.9,.86,.82) if need(k)<=room),None)
            if k: s.append(P(round(x),round(cy-G*k*.75),'out reveal',(f'<span style="font-size:{round(F*k)}px">{a}</span>　' if not nm else '')+g,None,'p',f'font-size:{round(G*k)}px;line-height:1.5'))
            else:
                g2=round(G*.82); lh=round(g2*1.35)
                if need(.82)>room*1.85 or 2*lh>pitch-24: raise FT.too_long('the goal next to month '+str(m),room,g2,2)
                s.append(P(round(x),round(cy-lh),'out reveal',(f'<span style="font-size:{round(F*.82)}px">{a}</span>　' if not nm else '')+g,round(room),'p',f'font-size:{g2}px;line-height:{lh}px'))
    return ''.join(s)
def _goal_label(R,G,mx,h):
    """目标线上“每月目标”几个字写在哪个月：要落在柱子里（白字）。倒数第二个月不行就找线压得最深的那个月；都不在柱子里就写在线上方、用红字。"""
    n=len(R); d=lambda i:h*(R[i]-G[i])/mx; hi=lambda i:h*G[i]/mx>=150      # 12-24：线离柱脚不到 150 的月份不写，不然会压到柱脚的月份和数字
    if n>1 and d(n-2)>=56 and hi(n-2): return n-2,'#FFFFFF'
    i=max([k for k in range(n) if hi(k)] or range(n),key=d)
    return (i,'#FFFFFF') if d(i)>=56 else (max(0,n-2),RED)
def chart(x,y,w,h,mx,gap=2):
    """满幅：丝线从页底往上染，染到多高就是多少。导出时同一批图填进 PPT 原生图表，月份和数字是数据标签，改数字全都跟着变。
    纵轴顶：和 WPS 自动刻度一样时不写（在 PPTX 里改大数字，WPS 自己抬顶）；为了让开左上角大数字把顶抬高了，就写格距（indigo_a.step），顶一样高，改大数字照样自己抬。"""
    REAL,GOAL=T['_values'],T['_targets']; n=len(REAL); has=GOAL is not None      # 12-24：没写 targets 就没有红线，只画柱子
    if not has: GOAL=[]
    gi,gc=_goal_label(REAL,GOAL,mx,h) if has else (0,RED); gs='#fff' if gc=='#FFFFFF' else gc; MON=T['months']; dv=T['div']; R2=[r/dv if dv>1 else r for r in REAL]; G2=[g/dv if dv>1 else g for g in GOAL]; ph=h; cw=w/n; bw=cw/(1+gap/100); Y=lambda v:ph*(1-v/mx); s=[]
    # 12-24：数字比柱子还宽（比如 1,420,000）就整排一起缩小；柱子比两行字还矮（很小的数、0），字会露在柱子外面，改成深色，不然白字落在浅底上看不见
    F=max(20,min(33,int(33*(bw-14)/max(indigo_b.tw(T['show'](r),33) for r in R2)))); hb=[h-Y(r) for r in REAL]; line=[Y(r)-95<Y(g)<Y(r)-8 for r,g in zip(REAL,GOAL)] if has else [False]*n      # line：目标线正好从柱顶上面那两行字的位置穿过
    # 柱里的字是白的，落在柱子上半截的浅色上看不清（越靠前的月份柱子越浅）：不够高的柱子，两行字整个挪到柱子上面、改深色；目标线正好挡在那儿、柱子又还放得下字的，留在柱里；贴地的（不到 20）留在原位、改深色
    up=[20<=hb[i]<96 or (96<=hb[i]<230-9*i and not line[i]) for i in range(n)]; low=[hb[i]<20 or up[i] for i in range(n)]; lc=lambda i:INK if low[i] else '#FFFFFF'; lw_=lambda i:INK if low[i] else '#fff'
    lab=T['chart'][4]; auto=abs(mx-indigo_a.automax(max(R2+G2)))<1e-9; st=indigo_a.step(max(R2+G2),mx); spec=dict(fmt=T['fmt'],categories=MON,plot=dict(x=0,y=0,w=1,h=1),max=None if auto or st else mx,unit=None if auto else st,gap=gap,axis=dict(size=30,color=MUT,grid=None,line='#9DB0C8',hideValues=True,hideCats=True),series=[
        dict(name=T['chart'][4],type='bar',color='#1F5FA8',pics=True,values=R2,labels=dict(size=F,bold=False,pos='inBase',cat=True,each=[dict(i=i,color=lc(i),**(dict(pos='outEnd') if up[i] else {})) for i in range(n)])),
        dict(name=T['chart'][5],type='line',color=RED,width=5.5,smooth=True,shadow=True,values=G2,labels=dict(size=33,bold=False,pos='t',name=True,each=[dict(i=gi,color=gc)]))][:2 if has else 1])
    for i,r in enumerate(REAL):
        cx=cw*(i+.5); s.append(f'<image class="cbar" href="{uri(f"bar-{i+1}.png")}" x="{cx-bw/2:.1f}" y="{Y(r):.1f}" width="{bw:.1f}" height="{h-Y(r):.1f}" preserveAspectRatio="none"/>')
        y2=f'{Y(r)-18:.1f}' if up[i] else h-38; y1=f'{Y(r)-60:.1f}' if up[i] else h-80
        s.append(f'<text x="{cx:.1f}" y="{y1}" text-anchor="middle" fill="{lw_(i)}" style="font-size:{F}px;font-weight:500">{MON[i]}</text><text x="{cx:.1f}" y="{y2}" text-anchor="middle" fill="{lw_(i)}" style="font-size:{F}px;font-weight:500">{T["show"](R2[i])}</text>')
    if not has: return f"<figure class='abs' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px' role='img' aria-label='{lab}' data-chart='{indigo_a.js(spec)}'><svg width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{''.join(s)}</svg></figure>"
    q=[(cw*(i+.5),Y(g)) for i,g in enumerate(GOAL)]; e=[q[0]]+q+[q[-1]]; pts=f'M{q[0][0]:.1f} {q[0][1]:.1f}'+''.join(f'C{e[i][0]+(e[i+1][0]-e[i-1][0])/6:.1f} {e[i][1]+(e[i+1][1]-e[i-1][1])/6:.1f} {e[i+1][0]-(e[i+2][0]-e[i][0])/6:.1f} {e[i+1][1]-(e[i+2][1]-e[i][1])/6:.1f} {e[i+1][0]:.1f} {e[i+1][1]:.1f}' for i in range(1,n))
    s.append(f'<path d="{pts}" fill="none" stroke="{RED}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" style="filter:drop-shadow(0 4px 4px #0A2D6488)"/><text x="{q[gi][0]:.1f}" y="{q[gi][1]-22:.1f}" text-anchor="middle" fill="{gs}" style="font-size:33px;font-weight:500">{T["chart"][5]}</text>')
    return f"<figure class='abs' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px' role='img' aria-label='{lab}' data-chart='{indigo_a.js(spec)}'><svg width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{''.join(s)}</svg></figure>"
NAME={}      # 页名：中文 → 当前语言
def sec(title,body,dark=False): k='dark' if dark else 'light'; return f'<section class="slide indigo{" dk" if dark else ""}" data-title="{NAME.get(title,title)}" data-tone="{k}" data-nav-tone="{k}">{body}</section>'
def menu(items=None):
    """每章一个丝筒，从没染的白丝到靛蓝，一根红线把它们串起来。2–6 章各有一张对应的图。每章 = (标题, 一句话)，一句话可以不写。"""
    L=[(x,'') if isinstance(x,str) else x for x in (items or T['menu'])]; n=len(L); x0,st=SPOOL[n]; w=round(st-24); F=min(52,int((w-8)/max(em(t) for t,_ in L))); q=min(32,F-14)
    s=['<img class="bg" src="{{menu%s}}" alt="%d 个丝筒，颜色从白到靛蓝，一根红线把它们串在一起">'%(n if n!=4 else '',n),P(120,84,'reveal',T['contents'],None,'h2')]
    long=lambda u: sum(1 if ord(c)>0x2E80 else .56 for c in u)*q>w-4
    for i,(t,u) in enumerate(L):
        if long(u): u=u.replace('，','<br>',1).replace(', ',',<br>',1)      # 放不下就从逗号处断行，不甩下一个字
        x=round(x0+st*i-w/2); s+=[P(x,206,'no reveal',str(i+1),w,'p','text-align:center'),P(x,350,'ti reveal',t,w,'p',f'font-size:{F}px;text-align:center')]+([P(x,350+round(F*1.4)+2,'tu reveal',u,w,'p',f'font-size:{q}px;text-align:center')] if u else [])
    return ''.join(s)
SPOOL={2:(600,720),3:(390,570),4:(270,460),5:(236,362),6:(210,300)}      # 第一个丝筒的中心、间距（页面像素），和丝筒图片里的位置一致
RATE=91
def ring(pct,x,y,d,hole=.68,red=.6):
    """丝环：底下一张染透的丝环图，上面盖一个 PPT 原生圆环图——染了的部分透明、红线一小格、没染的部分用近白色罩住。改数字，染色长短和红线一起动。"""
    import math; R_=d/2; r0=R_*hole; pt=lambda a,r:(R_+r*math.sin(a*2*math.pi),R_-r*math.cos(a*2*math.pi))
    def wedge(a,b): (x1,y1),(x2,y2),(x3,y3),(x4,y4)=pt(a,R_),pt(b,R_),pt(b,r0),pt(a,r0); g=int(b-a>.5); return f'M{x1:.1f} {y1:.1f}A{R_:.1f} {R_:.1f} 0 {g} 1 {x2:.1f} {y2:.1f}L{x3:.1f} {y3:.1f}A{r0:.1f} {r0:.1f} 0 {g} 0 {x4:.1f} {y4:.1f}Z'
    tot=100; a=pct/tot; b=min(1,(pct+red)/tot)
    spec=dict(donut=True,hole=round(hole*100),categories=['Done','Red thread (leave as is)','Remaining (automatic)'] if T['lang']=='en' else ['已完成','红线（不用改）','未完成（自动算）'],formulas={'2':'100-B2-B3'},points=[None,dict(color=RED,a=1),dict(color=BG,a=.87)],series=[dict(name='%' if T['lang']=='en' else '百分比',values=[pct,red,round(100-pct-red,2)])])
    return f'<img class="abs reveal" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px" src="{{{{ring}}}}" alt="丝线绕成的圆环，染了 {pct}%">'+f"<figure class='abs reveal' style='left:{x}px;top:{y}px;width:{d}px;height:{d}px' role='img' aria-label='{pct}%' data-chart='{json.dumps(spec,ensure_ascii=False)}'><svg width='{d}' height='{d}' viewBox='0 0 {d} {d}'><path d='{wedge(b,1)}' fill='{BG}' fill-opacity='.87'/><path d='{wedge(a,b)}' fill='{RED}'/></svg></figure>"
def wins(items=None,top=300,bottom=1000):
    L=items or T['wins']; n=len(L); pt_=min(236,(bottom-top)/n); y0=top+((bottom-top)-pt_*n)/2
    k=min(1,pt_/218); q=round(104*k); d=max(30,round(36*k))      # 条数多就一起缩小，条与条之间始终比数字和说明之间宽
    import indigo_fit as FT; WB=920-48-120; d2=FT.one_line([b for _,b in L],d,WB,30); two=d2 is None      # 说明不能伸到右边的丝环下面：先缩，再折两行
    if two and 122*k+2*45>pt_-6: raise FT.too_long('the line under a number',WB,30,1)
    sub=lambda b: P(120,0,'sub reveal',b,WB,'p','font-size:30px;line-height:45px') if two else P(120,0,'sub reveal',b,None,'p',f'font-size:{d2}px')
    return ''.join(P(116,round(y0+pt_*i+8*k),'wn reveal',a.replace(' ',f'<small style="font-size:{round(q*.46)}px"> ')+('</small>' if ' ' in a else ''),None,'p',f'font-size:{q}px;line-height:{round(q*1.08)}px')+sub(b).replace('top:0px;',f'top:{round(y0+pt_*i+122*k)}px;',1) for i,(a,b) in enumerate(L))
def fix(items=None,top=744,bottom=1032):
    """左边问题，右边办法；行距按条数自动分（2–4 条）。"""
    L=items or T['fix']; n=len(L);  pt_=min(124,(bottom-top)/n); F=44 if pt_>84 else 38
    import indigo_fit as FT; WA,WB=960-48-120,FT.EDGE-960      # 左栏到中线前 48px，右栏到右边界
    ok=lambda k: all(FT.tw(a,(F-4)*k,False)<=WA and FT.tw(b,F*k,True)<=WB for a,b in L)
    if not ok(1):
        k=next((k for k in (.95,.9,.86,.82) if ok(k)),None)
        if k: return ''.join(P(120,round(top+pt_*i+(pt_-F*k*1.5)/2),'pb reveal',a,None,'p',f'font-size:{round((F-4)*k)}px')+P(960,round(top+pt_*i+(pt_-F*k*1.5)/2)-2,'fx reveal',b,None,'p',f'font-size:{round(F*k)}px') for i,(a,b) in enumerate(L))
        G=round(F*.82); lh=round(G*1.3)
        if any(len(FT.wrap(x,G,w_,t_))>2 for a,b in L for x,w_,t_ in ((a,WA,False),(b,WB,True))) or 2*lh>pt_-8: raise FT.too_long('a problem or its fix',WB,G,1)
        return ''.join(P(120,round(top+pt_*i+(pt_-lh*len(FT.wrap(a,G-4,WA,False)))/2),'pb reveal',a,WA,'p',f'font-size:{G-4}px;line-height:{lh}px')+P(960,round(top+pt_*i+(pt_-lh*len(FT.wrap(b,G,WB,True)))/2)-2,'fx reveal',b,WB,'p',f'font-size:{G}px;line-height:{lh}px') for i,(a,b) in enumerate(L))
    return ''.join(P(120,round(top+pt_*i+(pt_-F*1.5)/2),'pb reveal',a,None,'p',f'font-size:{F-4}px')+P(960,round(top+pt_*i+(pt_-F*1.5)/2)-2,'fx reveal',b,None,'p',f'font-size:{F}px') for i,(a,b) in enumerate(L))
def section(k,title,line=''):
    """章节过渡页：第 k 章的丝筒推到眼前，红线从左边进来。sect1–4 是由浅到深四种颜色。"""
    F=min(128,int(900/em(title))); return '<img class="bg" src="{{sect%d}}" alt="一个丝筒的特写，红线绕在上面">'%k+P(108,150,'sn reveal',str(k))+P(120,596,'sc reveal',title,None,'p',f'font-size:{F}px')+(P(124,884,'tu reveal',line,None,'p','font-size:40px') if line else '')
def table(rows=None,total=None,top=214,bottom=1020):
    """织布表：竖着两幅丝是去年和今年（经线），横线是纬线，一上一下穿过去。真表格，行数 3–7。涨得最快的那行标红，合计自动算。"""
    H=T['table_h']; en=T['lang']=='en'; total=total or H[4]; L=[(a,float(x),float(y),w) if en else (a,x,y,w) for a,x,y,w in (rows or T['region'])]; L.append((total,sum(r[1] for r in L),sum(r[2] for r in L),'')); n=len(L); best=max(range(n-1),key=lambda i:L[i][2]/L[i][1]); hh=96; rh=min(150,(bottom-top-hh)/n); k=min(1,rh/142); W=[760,310,360,250]; num=T['show']
    def bd(r,c):      # 纬线：在两幅丝上交替“压过去 / 穿下面”，别处都看得见；合计上面那根是红线
        if c==1 and r%2==0 or c==2 and r%2==1: return 'border-top:0 none transparent'
        return f'border-top:{4 if r==n-1 else 2}px solid '+(RED if r==n-1 else '#DCE9F8' if c==2 else '#8FB0D6')
    td=lambda r,c,t,s: f'<td style="width:{W[c]}px;{bd(r,c)};{s}">{t}</td>'; f=lambda v: f'font-size:{round(v*k)}px'
    b=''.join(f'<tr style="height:{rh:.1f}px">'+td(i,0,a+(f'<span class="why">　{w}</span>' if w else ''),f(48))+td(i,1,f'<span class="nu">{num(x)}</span>',f'text-align:center;color:{INK};'+f(58))+td(i,2,f'<span class="nu">{num(y)}</span>','text-align:center;color:#fff;'+f(76))+td(i,3,f'<span class="nu">+{(y/x-1)*100:.1f}%</span>',f'text-align:right;padding-right:0;color:{RED if i==best else INK};'+f(58))+'</tr>' for i,(a,x,y,w) in enumerate(L))
    th=lambda c,t,s: f'<th style="width:{W[c]}px;{s}">{t}</th>'
    return '<img class="abs reveal" style="left:880px;top:0;width:310px;height:1080px" src="{{stripa}}" alt="">'+'<img class="abs reveal" style="left:1190px;top:0;width:360px;height:1080px" src="{{stripb}}" alt="">'+f'<table class="abs tb reveal" style="left:120px;top:{top}px;width:1680px"><tr style="height:{hh}px">'+th(0,H[0],'text-align:left')+th(1,H[1],f'text-align:center;color:{INK}')+th(2,H[2],'text-align:center;color:#fff')+th(3,H[3],'text-align:right;padding-right:0')+f'</tr>{b}</table>'
ROPE={3:(390,630,870),4:(350,530,710,890),5:(330,470,610,750,890),6:(318,434,550,666,782,898)}      # 各股线的高度，和绳子图片里的位置一致
def team(items=None):
    """几股线拧成一股绳，每股线上面写一个人（或一个组）。3–6 股各有一张图。"""
    L=items or T['team']; n=len(L); F=48 if n<5 else 42 if n<6 else 38; w=max(em(a) for a,_ in L)
    return '<img class="bg" src="{{rope%d}}" alt="%d 股深浅不同的蓝线拧成一股绳，一根红线拧在里面">'%(n,n)+''.join(P(120,round(y-34-F*1.4),'ti reveal',a,None,'p',f'font-size:{F}px')+P(round(120+F*w+34),round(y-34-F*1.4+(F*1.4-34*1.5)/2)+2,'sub reveal',b,None,'p','font-size:34px') for y,(a,b) in zip(ROPE[n],L))
def knots(items=None,y=664):
    """结绳记事：一个绳结一个节点，最后一个是红的。绳结是单独的图，在 PPTX 里可以左右拖。3–7 个节点，按顺序等距排。"""
    L=items or T['nodes']; n=len(L); st=1680/n; w=round(st-20); z=min(1.25,st/262); F=min(44 if n<6 else 36,int(w/max(em(a) for _,a,_ in L))); D=max(22,min(F-10,int((w-4)/max(em(b) for *_,b in L))))      # 说明放不下就一起缩小，不甩字
    s='<img class="abs reveal" style="left:0;top:%dpx;width:1920px;height:%dpx" src="{{cord}}" alt="一根靛蓝的绳子">'%(y-round(30*z),round(60*z))
    for i,(m,a,b) in enumerate(L):
        x=120+st*(i+.5); last=i==n-1
        s+='<img class="abs reveal" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx" src="{{%s}}" alt="绳结">'%(round(x-130*z),round(y-240*z),round(260*z),round(290*z),'knotr' if last else 'knot')+P(round(x-w/2),round(y-226*z-128),'mo reveal',T['mo'](m),w,'p',f'font-size:104px;line-height:112px;text-align:center;color:{RED if last else INK}')+P(round(x-w/2),y+74,'ti reveal',a,w,'p',f'font-size:{F}px;text-align:center')+P(round(x-w/2),y+78+round(F*1.5),'sub reveal',b,w,'p',f'font-size:{D}px;text-align:center')
    return s
def case(c=None):
    """图文案例：左边整幅照片（在 PPTX 里右键“更改图片”就能换），红线把照片缝在页面上。"""
    c=c or T['case']; n=len(c['nums']); st=690/n
    from indigo_b import tw
    q=min(88,int((st-28)/max(tw(a.split(' ')[0],1)*1.1+(tw(a.split(' ')[1],.55)+.1 if ' ' in a else 0) for a,_ in c['nums'])))      # 数多了（4 个）一起缩，别挤在一起
    return '<img class="abs" style="left:0;top:0;width:1000px;height:1080px;object-fit:cover" src="{{rolls}}" alt="一摞靛蓝布卷，其中一卷系着红线"><img class="abs reveal" style="left:970px;top:0;width:60px;height:1080px" src="{{stitch}}" alt="红色针脚">'+P(1120,176,'reveal',c['title'],700,'h2','font-size:64px;line-height:1.4')+case_body(c['body'])+''.join(P(round(1118+st*i),706,'wn reveal',a.replace(' ','<small> ')+('</small>' if ' ' in a else ''),None,'p',f'font-size:{q}px;line-height:{round(q*100/88)}px')+P(round(1122+st*i),830,'sub reveal',b,round(st-10),'p','font-size:30px') for i,(a,b) in enumerate(c['nums']))
def case_body(t):
    import indigo_fit as FT
    f=next((f for f in (36,34,32,30) if len(FT.wrap(t,f,670,False))*f*1.7<=290),None)      # 正文到三个数字之间有 290px
    if f is None: raise FT.too_long('the story',670,30,len(FT.wrap(t,30,670,False)) and int(290/51))
    return P(1122,396,'sub reveal',t,670,'p','line-height:1.7'+(f';font-size:{f}px' if f!=36 else ''))
def byline(t):
    """封面、结束页左下角的署名：最多到页面底边前 40px，放不下先缩到 30px（三行），再不行就停"""
    import indigo_fit as FT
    if len(FT.wrap(t,36,460,False))*54<=1080-884-40: return P(124,884,'sub reveal',t,460)
    if len(FT.wrap(t,30,460,False))*45<=1080-884-30: return P(124,884,'sub reveal',t,460,'p','font-size:30px;line-height:45px')
    raise FT.too_long('the name and date at the bottom left',460,30,3)
NEEDLE=(346,284,150,150)      # 红线盖在“0”上面的那一小段：左、上、宽、高（页面像素）
# 左上角的大字年份：pages.json 的 cover 里写 "year"，不写就是 2026。红线画在第二个数字（0）上，所以只收 20xx（indigo_rules 里查）
def _page_封面(sec):
    return sec('封面','<img class="bg" src="{{hero}}" alt="一束白丝翻卷着染成靛蓝，一根红线穿过年份里的 0，再并进丝束">'+P(104,118,'yr reveal',str((T['cover'][3:] or [None])[0] or '2026'))+'<img class="abs reveal" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx" src="{{needle}}" alt="">'%NEEDLE+P(120,424,'reveal',T['cover'][0],None,'h1','' if T['lang']!='en' else 'font-size:104px;letter-spacing:0')+P(124,586,'reveal',T['cover'][1],None,'p',f'font-size:44px;line-height:1.4;color:{INK}')
            +byline(T['cover'][2]))

def comma_drop(v):
    """左上角大数字里有千分位逗号（8,640）时，逗号的尾巴垂到下面那行小字头上：小字往下让 14。样稿的大数字（1.28、¥128M）没有逗号，位置不变。"""
    import re; return 14 if ',' in re.sub(r'<small[^>]*>.*?</small>','',str(v)) else 0
def _page_营收(sec):
    return sec('全年营收与目标','<img class="bg" src="{{veil}}" alt="">'+chart(-8,222,1936,866,T['_max'])+P(120,84,'reveal',T['chart'][0],1260,'h2')+P(104,206,'big reveal',T['chart'][1])+P(124,492+comma_drop(T['chart'][1]),'sub reveal',T['chart'][2])+P(1400,98,'sub reveal',T['chart'][3],400,'p','text-align:right'))

def _page_计划(sec):
    return sec('明年计划','<img class="bg" src="{{veilh}}" alt="">'+P(120,84,'reveal',T['plan_t'][0],1100,'h2')+P(1100,98,'sub reveal',T['plan_t'][1],700,'p','text-align:right')+plan())

def _page_目录(sec):
    return sec('目录',menu(),True)

def _page_过渡1(sec):
    return sec('章节过渡 1',section(*T['section']),True)

def _page_分区域(sec):
    return sec('分区域对比','<img class="bg" src="{{veil}}" alt="">'+table()+P(120,84,'reveal',T['table_t'],740,'h2'))

def _page_案例(sec):
    return sec('客户案例',case())

def _page_团队(sec):
    return sec('团队介绍',team()+P(120,84,'reveal',T['team_t'],1300,'h2'))

def _page_时间线(sec):
    return sec('项目时间线','<img class="bg" src="{{veilh}}" alt="">'+P(120,84,'reveal',T['time_t'],1300,'h2')+knots())

def _page_成果(sec):
    return sec('重点成果','<img class="bg" src="{{veil}}" alt="">'+P(120,84,'reveal',T['wins_t'][0],1300,'h2')+ring(T['rate'],920,150,880)+P(1060,440,'rt reveal',f'{T["rate"]}<small>%</small>',600,'p','text-align:center')+P(1060,652,'sub reveal',T['wins_t'][1],600,'p','text-align:center')+wins())

def _page_问题(sec):
    return sec('问题与改进','<img class="bg" src="{{veilh}}" alt="">'+P(120,84,'reveal',T['fix_t'],1300,'h2')+'<img class="abs reveal" style="left:0;top:136px;width:1920px;height:620px" src="{{tangle}}" alt="左边乱成一团的丝线，往右被理顺，红线从中穿过">'+fix())

def _page_结束(sec):
    return sec('结束','<img class="bg" src="{{cloth}}" alt="丝线已经织成一块靛蓝的布，红线是刚织进去的那一根">'+P(112,176,'th reveal',T['thanks'][0],None,'p',f'font-size:{T["thanks"][2]}px'+(';letter-spacing:0' if T['lang']=='en' else ''))+P(124,536,'reveal',T['thanks'][1],None,'p',f'font-size:44px;line-height:1.4;color:{INK}')+byline(T['cover'][2]))
PAGES={'封面': _page_封面, '营收': _page_营收, '计划': _page_计划, '目录': _page_目录, '过渡1': _page_过渡1, '分区域': _page_分区域, '案例': _page_案例, '团队': _page_团队, '时间线': _page_时间线, '成果': _page_成果, '问题': _page_问题, '结束': _page_结束}
def styles(kind='宋'):
    """版式自己的样式（字号、颜色、字体分工）"""
    css=f'''.indigo{{background:{BG};color:{INK}}}.indigo .yr{{font-size:300px;line-height:1;font-weight:500;letter-spacing:-.045em}}.indigo h1{{font-size:112px;line-height:1.25;font-weight:500;letter-spacing:.01em}}.indigo h2{{font-size:56px;line-height:1.3;font-weight:500}}.indigo .big{{font-size:272px;line-height:1;font-weight:500;letter-spacing:-.045em}}.indigo .big small{{font-size:60px;font-weight:500;letter-spacing:0}}.indigo .sub{{font-size:36px;line-height:1.5;color:{MUT}}}.indigo .hank img{{position:absolute;inset:0;width:100%;height:100%}}.indigo .hank p{{position:absolute;left:120px;top:0;bottom:0;display:flex;align-items:center;white-space:nowrap;color:#fff}}.indigo .mo small{{font-size:40px}}.indigo.dk{{background:#071E4E;color:#fff}}.indigo .no{{font-size:128px;line-height:140px}}.indigo .ti{{line-height:1.4}}.indigo .tu{{line-height:1.5;color:#C3D8F2}}.indigo .rt{{font-size:230px;line-height:1;letter-spacing:-.03em}}.indigo .rt small{{font-size:120px;letter-spacing:0}}.indigo .wn{{font-size:104px;line-height:112px;letter-spacing:-.01em}}.indigo .wn small{{font-size:48px;letter-spacing:0}}.indigo .gx{{font-size:36px;letter-spacing:0;color:#DCE9F8}}.indigo .pb{{line-height:1.5;color:{MUT}}}.indigo .fx{{line-height:1.5}}.indigo .sn{{font-size:420px;line-height:1;letter-spacing:-.03em}}.indigo .sc{{line-height:1.3}}.indigo .tb{{border-collapse:collapse;table-layout:fixed}}.indigo .tb th{{font-size:34px;font-weight:400;color:{MUT};padding:0}}.indigo .tb .why{{font-size:34px;color:{MUT}}}.indigo .tb td{{padding:0;line-height:1.2}}.indigo .th{{font-size:264px;line-height:1.1;letter-spacing:.04em}}body{{--ui:#124C93}}html{{--stage-bg:#E3E9F0}}'''
    return css+indigo_type.css(kind)
def media():
    """图片表：版式里写的 {{名字}} → source/media 里的文件"""
    return {k: v.split('/')[-1] for k, v in dict(hero='cover3.jpg',needle='needle.png',cloth='cloth.jpg',menu2='menu2.jpg',menu3='menu3.jpg',menu5='menu5.jpg',menu6='menu6.jpg',veil='veil.jpg',veilh='veilh.jpg',menu='menu.jpg',ring='ring.png',tangle='tangle.png',stripa='strip-a.jpg',stripb='strip-b.jpg',cord='cord.png',knot='knot.png',knotr='knot-r.png',rolls='rolls.jpg',stitch='stitch.png',**{f'art_{k}':f'art-{k}.webp' for k in ('books','colour-fan','knit','question')},**indigo_a.MEDIA,**indigo_b.MEDIA,**indigo_c.MEDIA,**indigo_d.MEDIA,**indigo_e.MEDIA,**indigo_f.MEDIA,**indigo_g.MEDIA,**indigo_h.MEDIA,**indigo_i.MEDIA,**indigo_j.MEDIA,**indigo_k.MEDIA,**indigo_l.MEDIA,**{f'sect{i}':f'sect{i}.jpg' for i in (1,2,3,4)},**{f'rope{i}':f'rope{i}.jpg' for i in (3,4,5,6)}).items()}
def pptx(kind='宋'):
    """导出 PPTX 用的主题名、字体、配色"""
    return dict(name='Indigo',fonts=indigo_type.theme(kind),embed=[indigo_type.fam(n) for n in indigo_type.faces(kind)],colors=dict(dk1=INK,lt1='#FFFFFF',dk2=MUT,lt2=BG,accent1='#1F5FA8',accent2=RED,accent3='#82B5E0',accent4='#0A2D64',accent5='#9DB0C8',accent6='#CFE3F2',hlink='#1F5FA8',folHlink=MUT))

