"""三个方向、各三页。数据只写一份：三个方向用同一组数字，网页图表和 PPTX 原生图表用同一份描述。"""
import json, pathlib
R=pathlib.Path(__file__).resolve().parents[1]
MON=[f'{i}月' for i in range(1,13)]
REAL=[780,690,910,960,1010,1080,1040,1100,1190,1260,1360,1420]; GOAL=[800,750,900,950,1000,1000,1000,1050,1100,1100,1150,1200]
assert sum(REAL)==12800 and sum(GOAL)==12000 and all((r>g)==(i>1) for i,(r,g) in enumerate(zip(REAL,GOAL)))
assert round(12800/12000*100,1)==106.7 and round(386/360*100,1)==107.2 and round((15000/12800-1)*100,1)==17.2
assert 4+2==6

def chart(x,y,w,h,*,bar,miss,goal,ink,muted,grid,axis,only=(11,),gap=55,size=30,lab=34,mx=1600,unit=400,bold=True):
    """网页里画 SVG；同一份数据挂在 data-chart 上，导出时变成原生图表。"""
    L,T,B=92,30,62; plot=dict(x=round(L/w,5),y=round(T/h,5),w=round((w-L)/w,5),h=round((h-T-B)/h,5)); pw,ph=w-L,h-T-B
    spec=dict(categories=MON,plot=plot,max=mx,unit=unit,gap=gap,axis=dict(size=size,color=muted,grid=grid,line=axis),series=[
        dict(name='实际营收（万元）',type='bar',color=bar,values=REAL,points={str(i):miss for i in (0,1)},labels=dict(only=list(only),size=lab,color=ink,bold=bold)),
        dict(name='目标（万元）',type='line',color=goal,width=4,dash=True,values=GOAL)])
    Y=lambda v:T+ph*(1-v/mx); cw=pw/12; bw=cw/(1+gap/100); s=[]
    for v in range(0,mx+1,unit):
        s.append(f'<line x1="{L}" x2="{w}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{axis if v==0 else grid}" stroke-width="{2 if v==0 else 1.5}"/><text x="{L-22}" y="{Y(v)+size*.36:.1f}" text-anchor="end" fill="{muted}" style="font-size:{size}px">{v:,}</text>')
    for i,(r,g) in enumerate(zip(REAL,GOAL)):
        cx=L+cw*(i+.5); s.append(f'<rect class="cbar" x="{cx-bw/2:.1f}" y="{Y(r):.1f}" width="{bw:.1f}" height="{Y(0)-Y(r):.1f}" fill="{miss if i<2 else bar}"/>')
        if i in only: s.append(f'<text x="{cx:.1f}" y="{min(Y(r),Y(g))-16:.1f}" text-anchor="middle" fill="{ink}" style="font-size:{lab}px;font-weight:600">{r:,}</text>')
        s.append(f'<text x="{cx:.1f}" y="{h-16}" text-anchor="middle" fill="{muted}" style="font-size:{size}px">{MON[i]}</text>')
    pts=' '.join(f'{L+cw*(i+.5):.1f},{Y(g):.1f}' for i,g in enumerate(GOAL)); s.append(f'<polyline points="{pts}" fill="none" stroke="{goal}" stroke-width="4" stroke-dasharray="12 10" stroke-linecap="round" stroke-linejoin="round"/>')
    return f"<figure class='abs' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px' role='img' aria-label='2026 年每月营收与目标，单位万元' data-chart='{json.dumps(spec,ensure_ascii=False)}'><svg width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{''.join(s)}</svg></figure>"

def sec(i,cls,title,body): return f'<section class="slide {cls}" data-title="{title}" data-tone="light" data-nav-tone="light">{body}</section>'
def P(x,y,cls,t,w=None,tag='p',extra=''): return f'<{tag} class="abs {cls}" style="left:{x}px;top:{y}px;{f"width:{w}px;" if w else "white-space:nowrap;"}{extra}"{" data-title=1" if tag in("h1","h2") else ""}>{t}</{tag}>'
PLAN=[('老客户续约','续约率 91% → 93%',['完成客户分级','重点客户专人跟进','回访全部重点客户','锁定次年续约']),
      ('开拓新区域','新增营收 1,600 万元',['华中选址','华中办事处开业','西南办事处开业','两地营收复盘']),
      ('项目按期交付','按期率 86% → 92%',['梳理交付流程','排期系统上线','全部项目用新系统','按期率达到 92%']),
      ('补齐团队','招聘 6 人',['到岗 4 人','到岗 2 人','新人轮岗培训','评估次年编制'])]
Q=['一季度','二季度','三季度','四季度']
FONTS=dict(head='微软雅黑',headLatin='Arial',body='微软雅黑',bodyLatin='Arial')

def dirA():
    ink,mut,ac,mid,lt,warn,ln='#0A1E4A','#51618A','#1D55F0','#6C9DFF','#BCD6FF','#C8410B','#D6E2F5'
    css=f'''.a{{background:#F7FAFF;color:{ink}}}.a h2{{font-size:62px;line-height:1.25;font-weight:600;letter-spacing:-.005em}}.a .lab{{font-size:32px;line-height:1.4;color:{mut}}}.a .num{{font-size:88px;line-height:1.15;font-weight:600;letter-spacing:-.02em}}.a .num small{{font-size:40px;font-weight:500;letter-spacing:0}}
.a .note{{font-size:30px;line-height:1.4;color:{mut}}}.a .bad{{color:{warn}}}.a .gb{{display:flex;align-items:center;height:76px;padding:0 24px;border-radius:8px;font-size:31px;white-space:nowrap;font-weight:600}}body{{--ui:{ac}}}html{{--stage-bg:#E6ECF6}}'''
    c=sec(1,'a','封面',f'<img class="bg" src="{{{{hero}}}}" alt="十二片高低不同的蓝色亚克力板">'+P(120,216,'reveal','2026 年度<br>工作总结',760,'h1','font-size:140px;line-height:1.2;font-weight:600;letter-spacing:-.015em')+P(124,586,'reveal','2027 年工作计划',None,'p','font-size:46px;line-height:1.4;color:'+mut)
      +P(124,912,'reveal','市场运营部　林一舟',None,'p','font-size:36px;line-height:1.4')+P(124,966,'reveal','2027 年 1 月',None,'p','font-size:36px;line-height:1.4;color:'+mut))
    k=[('全年营收','1.28<small> 亿元</small>','目标 1.20 亿元',0),('新增客户','386<small> 家</small>','目标 360 家',0),('客户续约率','91%','目标 90%',0),('项目按期交付率','86%','目标 92%，未达标',1)]
    d=P(120,84,'reveal','全年营收 1.28 亿元，3 月起每月都超过目标',1680,'h2')
    for i,(a,b,n,bad) in enumerate(k):
        x=120+i*432; d+=P(x,226,'lab reveal',a)+P(x-3,270,'num reveal'+(' bad' if bad else ''),b)+P(x,378,'note reveal'+(' bad' if bad else ''),n)
    d+=P(120,486,'lab','每月营收，万元')+f'<svg class="abs" style="left:1408px;top:486px" width="400" height="46" viewBox="0 0 400 46"><rect x="0" y="11" width="24" height="24" fill="{ac}"/><text x="38" y="34" fill="{ink}" style="font-size:31px">实际</text><line x1="150" x2="206" y1="23" y2="23" stroke="{ink}" stroke-width="4" stroke-dasharray="12 10" stroke-linecap="round"/><text x="222" y="34" fill="{ink}" style="font-size:31px">目标</text></svg>'
    d+=chart(112,536,1696,480,bar=ac,miss=lt,goal=ink,ink=ink,muted=mut,grid=ln,axis='#9DB2D6')
    g=P(120,84,'reveal','2027 年营收目标 1.5 亿元，靠四件事完成',1680,'h2'); X,CW,Y0,RH=560,310,322,168
    for i,q in enumerate(Q): g+=P(X+i*CW+ (0 if i==0 else 22),232,'lab',q)
    g+=f'<svg class="abs" style="left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">'+''.join(f'<line x1="{X+i*CW}" x2="{X+i*CW}" y1="238" y2="{Y0+4*RH-20}" stroke="{ln}" stroke-width="2"/>' for i in range(1,4))+'</svg>'
    bars=[[(0,3,'完成客户分级',1),(3,12,'重点客户专人跟进，逐个回访',0)],[(0,5.2,'华中办事处筹备开业',1),(5.2,9.4,'西南办事处开业',0),(9.4,12,'两地复盘',2)],[(0,3,'梳理交付流程',1),(3,6,'排期系统上线',0),(6,12,'全部项目用新系统',2)],[(0,6,'招聘 6 人到岗',0),(6,9.4,'轮岗培训',2),(9.4,12,'评估编制',2)]]
    sty={0:(ac,'#FFFFFF'),1:(lt,ink),2:(ln,ink)}
    for r,(n,t,_) in enumerate(PLAN):
        y=Y0+r*RH; g+=P(120,y+4,'reveal',n,None,'h3','font-size:40px;line-height:1.3;font-weight:600')+P(120,y+62,'note reveal',t)
        for a,b,tx,s in bars[r]: g+=f'<p class="abs gb" data-grow="horizontal" style="left:{X+a*CW/3+3:.0f}px;top:{y+14}px;width:{(b-a)*CW/3-6:.0f}px;background:{sty[s][0]};color:{sty[s][1]}">{tx}</p>'
    return dict(id='A',css=css,fonts=['RSans','RHan'],media=dict(hero='hero-a.jpg'),html=c+sec(2,'a','全年营收与目标',d)+sec(3,'a','2027 年计划',g),
      pptx=dict(name='汇报 A',fonts=FONTS,colors=dict(dk1=ink,lt1='#FFFFFF',dk2=mut,lt2='#F7FAFF',accent1=ac,accent2=lt,accent3=mid,accent4=warn,accent5=ln,accent6='#9DB2D6',hlink=ac,folHlink=mut)))

def dirB():
    ink,mut,ac,lt,warn,ln='#15201B','#59665F','#0A5C43','#CFE0D6','#B23C12','#C6CDC6'
    css=f'''.b{{background:#F4F5F1;color:{ink}}}.b h1,.b h2,.b h3{{font-family:RSerif,serif}}.b h2{{font-size:62px;line-height:1.28;font-weight:700}}.b .lab{{font-size:30px;line-height:1.4;color:{mut}}}
.b table{{position:absolute;border-collapse:collapse;table-layout:fixed}}.b th,.b td{{padding:0;text-align:left;font-weight:400;vertical-align:middle;border-bottom:2px solid {ln}}}.b th{{font-size:30px;color:{mut};border-bottom-color:{ink}}}
.b .kpi td{{font-size:36px;height:124px}}.b .kpi th{{height:72px}}.b .kpi .r{{text-align:right}}.b .kpi b{{font-weight:600}}.b .bad{{color:{warn}}}.b .ok{{color:{ac}}}
.b .mat td{{height:158px;font-size:33px;line-height:1.35;padding:0 24px}}.b .mat th{{height:72px;padding:0 24px}}.b .mat td:first-child,.b .mat th:first-child{{padding-left:0}}.b .mat b{{font:700 40px/1.3 RSerif,serif}}.b .mat small{{font-size:30px;color:{mut}}}.b .mat .on{{background:{ac};color:#fff;font-weight:600;border-left:8px solid #F4F5F1;border-right:8px solid #F4F5F1}}body{{--ui:{ac}}}html{{--stage-bg:#E3E6E0}}'''
    c=sec(1,'b','封面','<img class="bg" src="{{hero}}" alt="一摞纸，中间夹着四张绿色分隔页">'+P(116,104,'reveal','2026 年度工作总结',1690,'h1','font-size:156px;line-height:1.25;font-weight:700;letter-spacing:-.01em')+P(122,310,'reveal','2027 年工作计划',None,'p','font-size:46px;line-height:1.4;color:'+mut)
      +P(1000,316,'reveal','市场运营部　林一舟　2027 年 1 月',800,'p','font-size:38px;line-height:1.5;text-align:right'))
    rows=[('营收','1.20 亿元','1.28 亿元','106.7%','ok'),('新增客户','360 家','386 家','107.2%','ok'),('客户续约率','90%','91%','达成','ok'),('费用率','不高于 19.0%','18.4%','达成','ok'),('按期交付率','92%','86%','未达成','bad')]
    t='<table class="kpi reveal" style="left:120px;top:250px;width:880px"><colgroup><col style="width:270px"><col style="width:250px"><col style="width:200px"><col style="width:160px"></colgroup><tr><th>指标</th><th>年初目标</th><th>实际</th><th class="r">结果</th></tr>'+''.join(f'<tr><td>{a}</td><td style="color:{mut}">{b}</td><td><b>{x}</b></td><td class="r {k}"><b>{y}</b></td></tr>' for a,b,x,y,k in rows)+'</table>'
    d=P(120,84,'reveal','五项指标完成四项，按期交付没有达标',1680,'h2')+t+P(1100,262,'lab','每月营收，万元')+f'<svg class="abs" style="left:1542px;top:262px" width="260" height="44" viewBox="0 0 260 44"><rect x="0" y="10" width="22" height="22" fill="{ac}"/><text x="34" y="32" fill="{ink}" style="font-size:30px">实际</text><line x1="132" x2="176" y1="21" y2="21" stroke="{warn}" stroke-width="4" stroke-dasharray="12 10" stroke-linecap="round"/><text x="190" y="32" fill="{ink}" style="font-size:30px">目标</text></svg>'
    d+=chart(1092,330,714,612,bar=ac,miss='#9FB8AC',goal=warn,ink=ink,muted=mut,grid='#DCE0DA',axis='#8E9A93',gap=45,size=25,lab=32)
    on={0:0,1:1,2:1,3:0}; on2={1:2}
    m='<table class="mat reveal" style="left:120px;top:248px;width:1680px"><colgroup><col style="width:372px">'+'<col style="width:327px">'*4+'</colgroup><tr><th>要做的事</th>'+''.join(f'<th>{q}</th>' for q in Q)+'</tr>'+''.join(f'<tr><td><b>{n}</b><br><small>{g}</small></td>'+''.join(f'<td{" class=on" if on[r]==i or on2.get(r)==i else ""}>{x}</td>' for i,x in enumerate(w))+'</tr>' for r,(n,g,w) in enumerate(PLAN))+'</table>'
    return dict(id='B',css=css,fonts=['RSans','RHan','RSerif'],media=dict(hero='hero-b.jpg'),html=c+sec(2,'b','年度目标完成情况',d)+sec(3,'b','2027 年计划',P(120,84,'reveal','2027 年营收目标 1.5 亿元，靠四件事完成',1300,'h2')+m+f'<svg class="abs" style="left:1560px;top:108px" width="240" height="44" viewBox="0 0 240 44"><rect x="58" y="10" width="24" height="24" fill="{ac}"/><text x="240" y="33" text-anchor="end" fill="{ink}" style="font-size:32px">关键节点</text></svg>'),
      pptx=dict(name='汇报 B',fonts={**FONTS,'head':'Source Han Serif CN','headLatin':'Source Han Serif CN'},colors=dict(dk1=ink,lt1='#FFFFFF',dk2=mut,lt2='#F4F5F1',accent1=ac,accent2=lt,accent3='#9FB8AC',accent4=warn,accent5=ln,accent6='#8E9A93',hlink=ac,folHlink=mut)))

def dirC(ac='#FF6A13',id_='C'):
    mix=lambda k:'#'+''.join(f'{round(int(ac[i:i+2],16)*k+255*(1-k)):02X}' for i in (1,3,5)); t1,t2,t3=mix(.66),mix(.35),mix(.135)
    G=json.loads((R/'assets/digits.json').read_text()); ink,mut='#141414','#5E5E5E'
    css=f'''.c{{background:#fff;color:{ink}}}.c h2{{font-size:62px;line-height:1.25;font-weight:700;letter-spacing:-.005em}}.c .lab{{font-size:32px;line-height:1.4}}.c .st{{font-size:34px;line-height:1.4}}.c .q{{font-size:52px;line-height:1.3;font-weight:700}}.c .it{{font-size:34px;line-height:1.4}}body{{--ui:{ac};--ui-on:#141414}}html{{--stage-bg:#E9E9E9}}'''
    def dg(ch,x,top,h,fill):      # 数字转成图形：PPT 里是可以改颜色的原生形状
        g=G[ch]; k=h/g['h']; return f'<path transform="translate({x-g["x0"]*k:.1f} {top}) scale({k:.4f})" d="{g["d"]}" fill="{fill}"/>',(g['x1']-g['x0'])*k
    H=712; X0=936; T0=184; p2,w2=dg('2',X0,T0,H,ink); x3=X0+w2+36; s=H*.5+20; p6,w6=dg('6',x3,T0-s-40,H,'#FFFFFF'); p7,_=dg('7',x3,T0+s+12,H,ink); assert 1790<x3+w6<1810,x3+w6
    c=sec(1,'c co','封面',f'<svg class="abs" style="left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">{p2}{p6}{p7}</svg>'+P(120,150,'reveal','2026 年度<br>工作总结',800,'h1','font-size:148px;line-height:1.2;font-weight:800;letter-spacing:-.02em')+P(124,540,'reveal','2027 年工作计划',None,'p','font-size:48px;line-height:1.4;font-weight:500')+P(124,846,'reveal','市场运营部　林一舟',None,'p','font-size:36px;line-height:1.4')+P(124,900,'reveal','2027 年 1 月',None,'p','font-size:36px;line-height:1.4'))
    css+=f'.co{{background:{ac}}}'
    d=f'<div class="abs" style="left:0;top:0;width:640px;height:1080px;background:{ac}"></div>'+P(120,92,'st','全年营收完成率')+P(112,146,'reveal','106.7%',None,'p','font-size:152px;line-height:1.15;font-weight:700;letter-spacing:-.04em')+P(120,338,'st','实际 1.28 亿元<br>目标 1.20 亿元',480)
    for i,(a,b,n) in enumerate([('新增客户','386 家','目标 360 家'),('客户续约率','91%','目标 90%'),('按期交付率','86%','目标 92%，未达标')]):
        y=530+i*160; d+=P(120,y,'st',a)+P(118,y+42,'',b,None,'p','font-size:56px;line-height:1.2;font-weight:700')+P(330,y+60,'st',n,None,'p','font-size:30px')
    d+=P(740,84,'reveal','3 月起，每月营收都超过目标',1060,'h2')+P(740,206,'lab','每月营收，万元',None,'p','color:'+mut)+f'<svg class="abs" style="left:1530px;top:206px" width="270" height="46" viewBox="0 0 270 46"><rect x="0" y="11" width="24" height="24" fill="{ink}"/><text x="36" y="34" fill="{ink}" style="font-size:31px">实际</text><line x1="136" x2="182" y1="23" y2="23" stroke="{ac}" stroke-width="4" stroke-dasharray="12 10" stroke-linecap="round"/><text x="198" y="34" fill="{ink}" style="font-size:31px">目标</text></svg>'
    d+=chart(728,290,1080,720,bar=ink,miss='#B5B5B5',goal=ac,ink=ink,muted=mut,grid='#E3E3E3',axis='#8A8A8A',gap=45)
    g=P(120,84,'reveal','2027 年营收目标 1.5 亿元，<br>每个季度落实四项工作',1200,'h2'); tint=[t3,t2,t1,ac]; xs=[0,540,1000,1460,1920]
    for i in range(4):
        top=508-i*92; x=xs[i]; tx=x+(120 if i==0 else 44); g+=f'<div class="abs" data-grow="horizontal" style="left:{x}px;top:{top}px;width:{xs[i+1]-x}px;height:{1080-top}px;background:{tint[i]}"></div>'+P(tx,top+38,'q',Q[i])
        for r in range(4): g+=P(tx,top+134+r*70,'it',PLAN[r][2][i])
    return dict(id=id_,css=css,fonts=['RSans','RHan'],html=c+sec(2,'c','全年营收与目标',d)+sec(3,'c','2027 年计划',g),
      pptx=dict(name='汇报 C',fonts=FONTS,colors=dict(dk1=ink,lt1='#FFFFFF',dk2=mut,lt2='#E3E3E3',accent1=ac,accent2=t1,accent3=t2,accent4=t3,accent5='#B5B5B5',accent6='#8A8A8A',hlink=ac,folHlink=mut)))
def build(): return [dirA(),dirB(),dirC(),dirC('#4F8CFF','C-蓝'),dirC('#21B573','C-绿')]
