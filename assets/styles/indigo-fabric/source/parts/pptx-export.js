/* 下载 PPTX：把页面上的文字、图形、表格、图表写成 PowerPoint / WPS 的原生对象。不依赖任何库，断网可用。
   页面约定（1920×1080 画布，1px = 6350 EMU，1px 字号 = 0.5pt）：
   - 背景色、边框、圆角        → 原生形状
   - 文字（不含块级子元素的元素）→ 文本框；h1/h2[data-title] → 标题占位符
   - <table>                   → 原生表格
   - <figure data-chart='…'>   → 原生图表（带内嵌 Excel，可右键“编辑数据”），里面的 SVG 只给网页看
   - <img>                     → 图片（object-fit:cover 按裁切写入）
   - <svg> 里的 rect/line/circle/ellipse/polygon/path → 原生图形，<text> → 文本框
   - data-pptx="skip"          → 不导出                                                    */
(()=>{
const PX=6350,W=1920,H=1080,enc=new TextEncoder(),E=n=>Math.round(n*PX),
 esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])).replace(/[\x00-\x08\x0b\x0c\x0e-\x1f]/g,'');
const HEAD='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n',
 NS='xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"',
 REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships/',CT='application/vnd.openxmlformats-officedocument.';

/* ---------- ZIP（图片本来就压过，只存不压；字体带第三项 = 压缩前的原文件） ---------- */
const deflate=async b=>new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer());
const crcT=(()=>{const t=new Uint32Array(256);for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;t[n]=c>>>0}return t})();
const crc=b=>{let c=~0;for(let i=0;i<b.length;i++)c=crcT[(c^b[i])&255]^(c>>>8);return ~c>>>0};
function zip(files){
 const parts=[],dir=[];let off=0;
 for(const [name,data,raw] of files){
  const n=enc.encode(name),b=typeof data==='string'?enc.encode(data):data,c=crc(raw||b),L=(raw||b).length,h=new DataView(new ArrayBuffer(30)),d=new DataView(new ArrayBuffer(46));
  h.setUint32(0,0x04034b50,true);h.setUint16(4,20,true);h.setUint16(6,0x0800,true);h.setUint16(8,raw?8:0,true);h.setUint16(12,0x5C21,true);h.setUint32(14,c,true);h.setUint32(18,b.length,true);h.setUint32(22,L,true);h.setUint16(26,n.length,true);
  d.setUint32(0,0x02014b50,true);d.setUint16(4,20,true);d.setUint16(6,20,true);d.setUint16(8,0x0800,true);d.setUint16(10,raw?8:0,true);d.setUint16(14,0x5C21,true);d.setUint32(16,c,true);d.setUint32(20,b.length,true);d.setUint32(24,L,true);d.setUint16(28,n.length,true);d.setUint32(42,off,true);
  parts.push(new Uint8Array(h.buffer),n,b);dir.push(new Uint8Array(d.buffer),n);off+=30+n.length+b.length;
 }
 const size=dir.reduce((s,x)=>s+x.length,0),e=new DataView(new ArrayBuffer(22));e.setUint32(0,0x06054b50,true);e.setUint16(8,files.length,true);e.setUint16(10,files.length,true);e.setUint32(12,size,true);e.setUint32(16,off,true);
 const out=new Uint8Array(off+size+22);let p=0;for(const x of [...parts,...dir,new Uint8Array(e.buffer)]){out.set(x,p);p+=x.length}return out;
}

/* ---------- 颜色：和主题色相同的写成主题色，用户在 PPT 里换一次主题色，全部跟着变 ---------- */
const cv=document.createElement('canvas').getContext('2d',{willReadFrequently:true});cv.canvas.width=cv.canvas.height=1;
function rgba(css){if(!css||css==='none'||css==='transparent')return null;const m=css.match(/^rgba?\(([\d.]+)[, ]+([\d.]+)[, ]+([\d.]+)(?:[,/ ]+([\d.]+%?))?\)$/);
 if(m){const a=m[4]===undefined?1:/%$/.test(m[4])?parseFloat(m[4])/100:+m[4];return a<=.003?null:{hex:[m[1],m[2],m[3]].map(v=>Math.round(+v).toString(16).padStart(2,'0')).join('').toUpperCase(),a}}
 cv.clearRect(0,0,1,1);cv.fillStyle=css;cv.fillRect(0,0,1,1);const d=cv.getImageData(0,0,1,1).data;return d[3]?{hex:[d[0],d[1],d[2]].map(v=>v.toString(16).padStart(2,'0')).join('').toUpperCase(),a:d[3]/255}:null}
let scheme={},headFam='';
const colorXML=(c,op=1)=>{const a=Math.round(c.a*op*100000),al=a<99500?`<a:alpha val="${a}"/>`:'',s=scheme[c.hex];return s?`<a:schemeClr val="${s}">${al}</a:schemeClr>`:`<a:srgbClr val="${c.hex}">${al}</a:srgbClr>`};
const fill=(c,op)=>c?`<a:solidFill>${colorXML(c,op)}</a:solidFill>`:'<a:noFill/>';
const line=(c,w,op,dash,cap)=>c&&w>0?`<a:ln w="${E(w)}"${cap==='round'?' cap="rnd"':''}>${fill(c,op)}${dash?'<a:prstDash val="dash"/>':''}${cap==='round'?'<a:round/>':''}</a:ln>`:'<a:ln><a:noFill/></a:ln>';

/* ---------- 一页 ---------- */
const LG=(document.documentElement.lang||'zh').startsWith('en')?'en-US':'zh-CN';
/* ---------- 放映动画：让网页的动画空跑一遍，只记下每样东西什么时候、从哪边、动多久，再写成 PPT 自带的擦除、淡入、移动 ---------- */
const MO={T:16,lerp:(a,b,u)=>a+(b-a)*u};
/* 弹进来：从偏开、转开、放大的样子弹回原位 */
const SWING=(at,ms,{x=0,y=0,s=1,r=0},k=4.6,w=5)=>({fade:[at,at+160],move:Array.from({length:17},(_,i)=>{const u=i/16,v=i===16?0:Math.exp(-k*u*ms/1000)*Math.cos(w*u*ms/1000);return{t:at+ms*u,x:x*v,y:y*v,r:r*v,s:1+(s-1)*v}})});
const UNION=L=>{const x=Math.min(...L.map(b=>b[0])),y=Math.min(...L.map(b=>b[1]));return [x,y,Math.max(...L.map(b=>b[0]+b[2]))-x,Math.max(...L.map(b=>b[1]+b[3]))-y]};
const one=(dir,t0,t1)=>({async cut(o){const L=await o.parts();return L.length?[{box:UNION(L),wipe:[dir,t0,t1]}]:[]}});
/* 网页上用画布画的动作，PPT 里怎么拆：ground = 空底（'frame' = 让网页画一张第一帧），cut = 从原图上裁哪几块、从哪边、几毫秒到几毫秒（没写的自动找），on = 页面里单独的图怎么出来，chart = 图表怎么出来 */
const FILM={
 cover:{cut:()=>[{box:[780,0,1140,1080],wipe:['down',200,2100]},{box:[360,0,420,1080],wipe:['right',1300,2200]}]},
 badge:{ground:'p3-paper',cut:({A})=>{const m=A.filter(a=>a.move).sort((a,b)=>b.move.length-a.move.length||Math.abs(b.move[0].y)-Math.abs(a.move[0].y))[0];return m?[{box:[1160,0,634,1062],move:m.move,pivot:[1474,-300]}]:[]}},
 sheets:{cut:({c})=>{const S=c.sheets||[[114.7,259.3,512.7,922],[546.7,259.3,945.3,962.7],[978.7,259.3,1376,910.7],[1406,260,1804.7,955.3]];return [{box:[0,230,1920,40],wipe:['left',0,900]},...S.map(([x,y,X,Y],i)=>({box:[x-17,260,X-x+34,Y-222],wipe:['up',500+i*150,1220+i*150]}))]}},
 bobbins:{async cut(o){return o.pic?[{box:UNION(await o.parts()),wipe:['left',700,2600]}]:(await o.parts()).map(b=>({box:b,wipe:['left',250+b[0]*.5,750+b[0]*.5+b[2]*.8]}))},pic:(r,c)=>c.x?r.querySelector('img.abs'):null,ground:c=>c.art},
 fan:{on:r=>[['.artwork-slot img',{wipe:['right',80,2000]}]]},
 hoop:{on:()=>[['img.reveal',{wipe:['up',60,1400]}]]},
 rosette:{cut:()=>[{box:[1100,740,680,340],wipe:['up',800,1600]},{box:[1100,80,680,680],wipe:['circle',60,1000]}]},
 across:{cut:()=>[{box:[0,0,1920,1080],wipe:['left',0,2100]}]},
 vat:{ground:'frame',cut:()=>[{box:[190,170,570,720],wipe:['down',100,2700]},{box:[190,0,570,172],fade:[2600,2900]}]},
 cycle:one('wheel',150,2050),
 silk:{ground:'frame',...one('left',500,2700)},
 loupe:{ground:'frame',cut:()=>[{box:[962,0,120,1080],wipe:['up',0,1500]},{src:'l62',at:[1080,0,840,1080],box:[1080,0,840,1080],wipe:['up',0,1500]},{box:[1190,340,730,740],poly:GLASS,fade:[750,900],move:Array.from({length:17},(_,i)=>{const k=(1-i/16)**3.4;return{t:750+100*i,x:760*k,y:430*k,r:0,s:1}})},{box:[1082,0,838,1080],fade:[2380,2700]}]},
 fold:{ground:'frame',...one('right',350,2250)},
 tangle:{on:()=>[['img.reveal',{wipe:['left',0,2300]}]]},
 soak:{pic:r=>r.querySelector('img.abs'),ground:()=>'l72-u',base:{wipe:['up',0,1200]},async cut({b,parts}){const L=await parts('l72-d');return [{src:'l72-d',covers:true,at:b,box:b,wipe:['circle',700,2400]},...(L.length?[{box:UNION(L),wipe:['left',2300,3300]}]:[])]}},
 inch:{ground:'frame',cut:()=>[{box:[955,496,965,584],wipe:['down',450,3000]},{box:[955,0,965,498],fade:[2900,3300]}]},
 seam:{ground:'frame',cut:({c})=>[{box:[0,c.seam[0]-4,1920,c.seam[1]-c.seam[0]+8],wipe:['left',250,2350]}]},
 contact:{ground:'frame',cut:({c})=>[{box:[0,c.seam[0]-4,1920,c.seam[1]-c.seam[0]+8],wipe:['left',200,2400]}]},
 zip:{cut:()=>[{box:[690,190,540,890],wipe:['down',150,2300]}]},
 fly:{ground:null,cut:()=>[{src:'l76',at:[0,530,1920,310],box:[0,530,1920,310],still:true},{box:[0,530,972,310],wipe:['left',1080,2200]},{src:'l76-s',at:[960,530,780,280],box:[960,530,780,280],move:Array.from({length:17},(_,i)=>{const k=(1-i/16)**2.7;return{t:700+137.5*i,x:-1760*k,y:34*k-26*Math.sin(Math.PI*Math.min(1,k)),r:0,s:1}})},{box:[972,530,948,310],fade:[2950,3250]}]},
 target:{on:r=>{const I=[...r.querySelectorAll('img.abs')].sort((a,b)=>b.getBoundingClientRect().width-a.getBoundingClientRect().width);return [[I[0],{wipe:['circle',800,2500],center:[419.5,690]}],[I[1],{wipe:['circle',300,1550],center:[419.5,690]}]]}},
 hanks:{on:r=>[...r.querySelectorAll('.hank')].map((e,i)=>[e,{wipe:['left',40+i*150,1500+i*150]}])},
 hoops:{on:r=>{const I=[...r.querySelectorAll('img.reveal')];return I.map((e,i)=>[e,i===I.length-1?{wipe:['down',1150,2700]}:SWING(250+i*250,1300,{y:-60,s:1.5,r:-51})])}},
 knit:{on:()=>[['img:not(.bg)',{wipe:['up',60,2700]}]]},
 ask:{on:()=>[['img:not(.bg)',{wipe:['up',80,2300]}]]},
 farewell:{ground:'frame',async cut(o){return [{src:'l94',covers:true,at:[0,0,1920,1080],box:[860,0,1060,1080],wipe:['up',0,1900]},{box:UNION(await o.parts('l94')),wipe:['left',2050,3250]}]}},
 sunup:{ground:'frame',async cut(o){return [{src:'l95',covers:true,at:[0,0,1920,1080],box:[0,0,1920,1080],fade:[0,1500],move:Array.from({length:17},(_,i)=>({t:137.5*i,x:0,y:150*(1-i/16)**3,r:0,s:1}))},{box:UNION(await o.parts('l95')),wipe:['down',1750,2950]}]}},
 drop:{pic:r=>r.querySelector('img:not(.bg)')||r.querySelector('img'),ground:()=>'l96',cut:({b:[x,y,w,h]})=>{const E=[[0,0],[.352,.010],[.634,.022],[1,0]];return [0,1,2].map(i=>{const [a,da]=E[i],[c,dc]=E[i+1],m=Math.max(c,c+dc),k=i<2?4:0;return{box:[x+a*w,y,(m-a)*w+k,h],poly:`polygon(0px 0px,${(c-a)*w+k}px 0px,${(c+dc-a)*w+k}px ${h}px,${da*w}px ${h}px)`,wipe:['up',150+i*270,850+i*270]}})}},
 tubes:{chart:['down',430,2000]},
 basket:{chart:['up',30,2100]},
 radar:{chart:['wheel',350,1900]},
};
/* 放大镜的外形：一个圆加一根斜柄（相对那一块左上角） */
const GLASS=`polygon(${[...Array.from({length:33},(_,i)=>{const a=(30-i*10)*Math.PI/180;return[217.4+230*Math.cos(a),218.4+230*Math.sin(a)]}),[330,440],[650,655],[688,614],[448,330]].map(p=>p.map(v=>v.toFixed(1)+'px').join(' ')).join(',')})`;
class Motion{
 constructor(s){this.s=s;this.of=[];this.q=[]}
 /* 每写一个对象就记住它是网页上的哪个元素 */
 seen(xml){const id=+xml.match(/<p:cNvPr id="(\d+)"/)?.[1],q=xml.match(/<a:off x="(-?\d+)" y="(-?\d+)"\/>\s*<a:ext cx="(\d+)" cy="(\d+)"/);if(id&&q)this.of.push({id,el:this.s.cur,chart:xml.startsWith('<p:graphicFrame'),native:/drawingml\/2006\/chart/.test(xml),pic:xml.startsWith('<p:pic'),text:/<a:t>/.test(xml),b:{x:q[1]/PX,y:q[2]/PX,w:q[3]/PX,h:q[4]/PX}})}
 /* 一段动画 → 一串画面（时间、裁切、透明、位移）：直接把网页动画拨到各个时刻去量 */
 read(a){const el=a.effect?.target,t=a.effect?.getComputedTiming?.();if(!el||!t)return null;const D=+t.duration||1,d=+t.delay||0,cs=getComputedStyle(el),S=[];a.pause();
  for(let i=0;i<=MO.T;i++){a.currentTime=d+D*i/MO.T-(i===MO.T?.01:0);const c=cs.clipPath.match(/inset\(([^)]*?)(?: round.*)?\)/),r=c&&c[1].trim().split(/\s+/).map(parseFloat),p=v=>(v&&v!=='none'?v.split(' ').map(parseFloat):null),tr=p(cs.translate)||[0,0],sc=p(cs.scale)||[1,1],ro=parseFloat(cs.rotate)||0,m=new DOMMatrix(cs.transform==='none'?'':cs.transform);
   S.push({t:d+D*i/MO.T,clip:r?[r[0],r[1]??r[0],r[2]??r[0],r[3]??r[1]??r[0]]:null,circle:/^circle/.test(cs.clipPath)?parseFloat(cs.clipPath.slice(7)):null,o:+cs.opacity,see:cs.visibility!=='hidden',dash:parseFloat(cs.strokeDashoffset)||0,x:tr[0]+m.e,y:(tr[1]||0)+m.f,r:ro+Math.atan2(m.b,m.a)*180/Math.PI,s:sc[0]*Math.hypot(m.a,m.b)})}
  return {el,S,o:cs.transformOrigin.split(' ').map(parseFloat)}}
 /* 某个量从头走到尾：大致从几毫秒走到几毫秒（掐掉两头最慢的一点） */
 span(S,f,lo=.03,hi=.95){const a=f(S[0]),b=f(S.at(-1)),p=S.map(s=>(f(s)-a)/(b-a||1)),at=v=>{for(let i=1;i<S.length;i++)if(p[i]>=v)return MO.lerp(S[i-1].t,S[i].t,(v-p[i-1])/((p[i]-p[i-1])||1));return S.at(-1).t};return [at(lo),at(hi)]}
 /* 一段动画 → 出现、擦除、淡入、移动 */
 act(R){const S=R.S,a=S[0],z=S.at(-1),out={};
  if(a.clip&&z.clip){const d=a.clip.map((v,i)=>v-z.clip[i]),i=d.reduce((b,v,i)=>v>d[b]?i:b,0);if(d[i]>20){const f=s=>-s.clip[i],[t0,t1]=this.span(S,f);out.wipe=[['down','left','up','right'][i],t0,t1]}}      /* 裁掉上边 → 从下往上露 */
  else if(a.circle!==null&&z.circle>a.circle+5){const [t0,t1]=this.span(S,s=>s.circle);out.wipe=['circle',t0,t1]}
  if(Math.abs(a.dash-z.dash)>4){const [t0,t1]=this.span(S,s=>-s.dash*Math.sign(a.dash-z.dash));out.wipe=['pen',t0,t1]}
  if(a.o<.05&&z.o>.05){const [t0,t1]=this.span(S,s=>s.o,.02,.9);out.fade=[t0,t1]}
  if(!a.see&&z.see)out.show=S.find(s=>s.see).t;
  if(S.some(s=>Math.abs(s.x-z.x)>.8||Math.abs(s.y-z.y)>.8||Math.abs(s.r-z.r)>.15||Math.abs(s.s-z.s)>.006))out.move=S.map(s=>({t:s.t,x:s.x-z.x,y:s.y-z.y,r:s.r-z.r,s:s.s/z.s}));
  return out}
 /* 跑完一页：哪个对象做什么 */
 async plan(){const s=this.s,root=s.root,P=window.indigoPlan?.(root);if(!P)return;const A=P.list.map(a=>this.read(a)).filter(Boolean),acts=A.map(r=>({...r,...this.act(r)})),PA=new Map(P.pieces.map(p=>{const r=this.read(p.a);return[p,{...this.act(r),pivot:[p.box[0]+r.o[0],p.box[1]+r.o[1]]}]}));P.done();await this.lift(P,PA,acts);
  const over=(p,q)=>Math.max(0,Math.min(p.x+p.w,q.x+q.w)-Math.max(p.x,q.x))*Math.max(0,Math.min(p.y+p.h,q.y+q.h)-Math.max(p.y,q.y)),DIR=b=>b.d===4?'left':b.d>=3&&b.d<4?'wheel':b.d>4?'left':['down','left','up'][b.d]||'left',F=FILM[P.motion]||{},ON=new Map((F.on?.(root)||[]).flatMap(([e,v])=>(typeof e==='string'?[...root.querySelectorAll(e)]:[e]).filter(Boolean).map(x=>[x,v])));
  const bars=P.grown.filter(g=>!g.ground).flatMap(g=>g.B.map(b=>({b:{x:b.r[0],y:b.r[1],w:b.r[2]-b.r[0],h:b.r[3]-b.r[1]},d:DIR(b),t0:b.at,t1:b.at+b.ms*.66})));
  for(const o of this.of){if(!o.el||o.el===root||o.el.matches?.('img.bg')||o.done)continue;
   if(ON.has(o.el)){const v=ON.get(o.el);if(v.center&&o.pic)await this.centre(o,v.center);this.q.push({...o,...v,pivot:[o.b.x+o.b.w/2,o.b.y+o.b.h/2]});continue}
   if(F.chart&&o.chart){this.q.push({...o,wipe:F.chart});continue}
   if(o.chart){const I=acts.filter(a=>o.el.contains(a.el)||a.el.contains(o.el)),B=bars.filter(b=>over(b.b,o.b)>.5*b.b.w*b.b.h),T=[...I.flatMap(a=>[a.wipe?.slice(1),a.fade].filter(Boolean)),...B.map(b=>[b.t0,b.t1])];if(!T.length)continue;
    const t0=Math.min(...T.map(t=>t[0])),t1=Math.min(Math.max(...T.map(t=>t[1])),B.length?Math.max(...B.map(b=>b.t1))+450:1e9),w=B.length?B:I.filter(a=>a.wipe).map(a=>({d:a.wipe[0]==='pen'?'left':a.wipe[0]})),c={};w.forEach(b=>c[b.d]=(c[b.d]||0)+1);let d=Object.entries(c).sort((a,b)=>b[1]-a[1])[0]?.[0]||'left';if(o.native&&(d==='down'||d==='up')&&c[d]>1)d='left';      /* 几根柱子的图：从左往右一根根出来 */
    this.q.push({...o,wipe:[d,t0,Math.min(t1,t0+2600)]});continue}
   const B=o.pic?bars.filter(b=>over(b.b,o.b)>.5*b.b.w*b.b.h):[];
   if(B.length>1&&B.every(b=>b.d!=='wheel')&&B.reduce((a,b)=>a+b.b.w*b.b.h,0)>.9*o.b.w*o.b.h){await this.carve(o,null,B.map(b=>({box:[b.b.x,b.b.y,b.b.w+1.5,b.b.h+1.5],wipe:[b.d,b.t0,b.t1]})));continue}
   if(B.length){const t0=Math.min(...B.map(b=>b.t0)),t1=Math.max(...B.map(b=>b.t1));this.q.push({...o,wipe:[B[0].d,t0,t1]});continue}
   const a=acts.filter(a=>a.el===o.el||a.el.contains(o.el)).sort((a,b)=>(b.el===o.el)-(a.el===o.el)),m=a.find(x=>x.move||x.wipe||x.fade||x.show!==undefined);if(!m)continue;
   const all=Object.assign({},...[...a].reverse().map(x=>Object.fromEntries(['wipe','fade','move','show'].filter(k=>x[k]!==undefined).map(k=>[k,x[k]]))));
   if(all.wipe?.[0]==='pen')all.wipe=[o.b.w>=o.b.h*.8?'left':'down',...all.wipe.slice(1)];
   if(all.move){const r=a.find(x=>x.move),b=s.box(r.el.getBoundingClientRect?.()||{left:0,top:0,width:0,height:0}),svg=r.el instanceof SVGElement;all.pivot=svg?[b.x+b.w/2,b.y+b.h/2]:[b.x+(r.o[0]||0),b.y+(r.o[1]||0)]}
   this.q.push({...o,...all})}
 }
 /* 画在底图里的东西：底图换成空的纸或布，那几块从原图上裁下来，一块一块露出来（引用的是同一张图，文件不会变大） */
 async lift(P,acts,A){const s=this.s,F=FILM[P.motion]||{},g=P.grown.find(g=>g.ground),el=F.pic?.(s.root,P.cfg)||s.root.querySelector('img.bg'),o=this.of.find(o=>o.el===el);if(!o)return;const bg=el.matches('img.bg');
  let ground,cut=[];const B=[o.b.x,o.b.y,o.b.w,o.b.h];
  if(g){ground=g.ground;cut=g.B.map(b=>({box:[b.r[0],b.r[1],b.r[2]-b.r[0]+1.5,b.r[3]-b.r[1]+1.5],wipe:[b.d>=3&&b.d<4?'wheel':['down','left','up'][b.d]||'left',b.at,b.at+b.ms*.66]}))}
  else if(P.pieces.length){ground=P.pieces[0].ground;cut=P.pieces.map(p=>({box:p.box,poly:p.clip,...acts.get(p)}))}
  else if(P.films.length||F.cut){ground=F.ground===undefined||bg&&typeof F.ground==='function'?P.films[0]?.ids.find(i=>/paper|cloth|^g\d|^[cl]\d+$/.test(i)):typeof F.ground==='function'?F.ground(P.cfg,o):F.ground;if(ground===undefined)return}
  else return;
  const src=ground==='frame'?await P.films[0]?.frame():ground&&await this.asset(ground);if(ground&&!src)return;
  const parts=async(id,tol=ground==='frame'?9:4,skip)=>this.parts(el,id?await this.asset(id):src,B,tol,skip);
  if(!cut.length)cut=F.cut?await F.cut({c:P.cfg,r:s.root,A,parts,b:B,pic:!bg}):(await parts()).map(([x,y,w,h])=>({box:[x,y,w,h],wipe:h>w*1.8?['down',250+x*.5,1500+x*.5]:['left',250+x*.5,250+x*.5+500+w*.8]}));
  if(!cut.length)return;
  /* 有没有漏掉的地方：原图和空底不一样、又没有哪一块盖住，就在最后淡进来 */
  if(src){const end=Math.max(...cut.flatMap(c=>[c.wipe?.[2]||0,c.fade?.[1]||0,c.move?.at(-1).t||0])),rest=await parts(null,undefined,cut.filter(c=>(!c.src||c.covers)&&!c.poly).map(c=>c.box));rest.forEach(b=>cut.push({box:b,fade:[end-250,end+100],rest:true}))}
  await this.carve(o,src,cut,F.base);}
 /* 随页带着的图；PPT 认不全的格式先换成 PNG */
 async asset(id){const e=document.getElementById('mo-'+id);if(!e)return null;const u='data:'+e.dataset.mime+';base64,'+e.textContent.trim();if(!/webp/.test(e.dataset.mime))return u;const i=new Image();i.src=u;await i.decode();const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;c.getContext('2d').drawImage(i,0,0);return c.toDataURL('image/png')}
 /* 一张图换成：空底（可以没有）+ 几块裁出来的 */
 async carve(o,src,cut,base){const s=this.s,k=s.xml.findIndex(x=>x.includes(`<p:cNvPr id="${o.id}"`)),old=s.xml[k],rid=old.match(/r:embed="(\w+)"/)[1],add=[],q0=old.match(/<a:srcRect([^/]*)\/>/)?.[1]||'',at=n=>+(q0.match(new RegExp(`\\b${n}="(-?\\d+)"`))?.[1]||0)/1e5,own=[at('l'),at('t'),at('r'),at('b')];o.done=true;
  for(const c of cut){let [x,y,w,h]=c.box;const A=c.src?{x:c.at[0],y:c.at[1],w:c.at[2],h:c.at[3]}:o.b,O=c.src?[0,0,0,0]:own,x1=Math.min(x+w,A.x+A.w),y1=Math.min(y+h,A.y+A.h);x=Math.max(x,A.x);y=Math.max(y,A.y);w=x1-x;h=y1-y;if(w<2||h<2)continue;const geo=this.cutout(c,x,y,w,h);[x,y,w,h]=geo.box;const X1=x+w,Y1=y+h;
   const id=++s.id,r=(v,a,b)=>Math.round((a+v*(1-a-b))*1e5),pic=c.src?s.rel('image',await s.pack.addMedia(await this.asset(c.src))):rid;
   add.push(`<p:pic><p:nvPicPr><p:cNvPr id="${id}" name="图片 ${id}" descr="${c.src||src?'':esc(o.el.alt||'')}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="${pic}"/><a:srcRect l="${r((x-A.x)/A.w,O[0],O[2])}" t="${r((y-A.y)/A.h,O[1],O[3])}" r="${r(1-(X1-A.x)/A.w,O[2],O[0])}" b="${r(1-(Y1-A.y)/A.h,O[3],O[1])}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="${E(x)}" y="${E(y)}"/><a:ext cx="${E(w)}" cy="${E(h)}"/></a:xfrm>${geo.xml}</p:spPr></p:pic>`);
   if(!c.still)this.q.push({...c,id,pic:true,b:{x,y,w,h},pivot:c.pivot||[x+w/2,y+h/2]})}
  const keep=src?old.replace(`r:embed="${rid}"`,`r:embed="${s.rel('image',await s.pack.addMedia(src))}"`):o.el.matches('img.bg')?old:null;if(keep&&base)this.q.push({...o,...base});Array.prototype.splice.call(s.xml,k,1,...(keep?[keep]:[]),...add)}
 /* 圆形展开以图片的正中为圆心：贴着页边裁过的圆，四周补上透明边，让图片正中落回圆心 */
 async centre(o,[cx,cy]){const s=this.s,k=s.xml.findIndex(x=>x.includes(`<p:cNvPr id="${o.id}"`)),old=s.xml[k],{x,y,w,h}=o.b,n=Math.max(cx-x,x+w-cx,cy-y,y+h-cy);if(k<0||/<a:srcRect [^/]*[1-9]/.test(old))return;const z=Math.min(o.el.naturalWidth/w,2400/(2*n)),c=document.createElement('canvas');c.width=c.height=Math.round(2*n*z);c.getContext('2d').drawImage(o.el,(x-cx+n)*z,(y-cy+n)*z,w*z,h*z);const id=s.rel('image',await s.pack.addMedia(c.toDataURL('image/png')));
  s.xml[k]=old.replace(/r:embed="\w+"/,`r:embed="${id}"`).replace(/<a:off x="-?\d+" y="-?\d+"\/>(\s*)<a:ext cx="\d+" cy="\d+"/,`<a:off x="${E(cx-n)}" y="${E(cy-n)}"/>$1<a:ext cx="${E(2*n)}" cy="${E(2*n)}"`);o.b={x:cx-n,y:cy-n,w:2*n,h:2*n}}
 /* 斜着切的零件：外框写成多边形，旁边那块不会露一条边。图片框要和多边形的边界一样大：WPS 按多边形的边界铺图，不按外框 */
 cutout(c,x,y,w,h){const rect={box:[x,y,w,h],xml:'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'},m=c.poly?.match(/^polygon\((.*)\)$/);if(!m)return rect;const V=(v,n)=>/%/.test(v)?parseFloat(v)/100*n:parseFloat(v);let P=m[1].split(',').map(p=>p.trim().split(/\s+/)).map(([a,b])=>[V(a,c.box[2])+c.box[0]-x,V(b,c.box[3])+c.box[1]-y]);
  for(const [k,lim,s] of [[0,0,1],[0,w,-1],[1,0,1],[1,h,-1]]){const Q=[],ok=p=>(p[k]-lim)*s>=0;P.forEach((p,i)=>{const o=P[(i+P.length-1)%P.length];if(ok(p)!==ok(o)){const u=(lim-o[k])/(p[k]-o[k]),z=[o[0]+(p[0]-o[0])*u,o[1]+(p[1]-o[1])*u];z[k]=lim;Q.push(z)}if(ok(p))Q.push(p)});P=Q}
  if(P.length<3)return rect;const u=Math.min(...P.map(p=>p[0])),v=Math.min(...P.map(p=>p[1]));w=Math.max(...P.map(p=>p[0]))-u;h=Math.max(...P.map(p=>p[1]))-v;
  return {box:[x+u,y+v,w,h],xml:`<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="${E(w)}" h="${E(h)}">${P.map(([a,b],i)=>`<a:${i?'lnTo':'moveTo'}><a:pt x="${E(a-u)}" y="${E(b-v)}"/></a:${i?'lnTo':'moveTo'}>`).join('')}<a:close/></a:path></a:pathLst></a:custGeom>`}}
 /* 原图和空底不一样的地方：一块一块的外框（页面坐标）；skip = 已经有着落的几块 */
 async parts(el,src,B,tol=4,skip=[],sure=tol>6?48:18){if(!src)return [];const im=new Image();im.src=src;await im.decode();const w=Math.round(B[2]/4),h=Math.round(B[3]/4),kx=B[2]/w,ky=B[3]/h,px=i=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.imageSmoothingQuality='high';x.drawImage(i,0,0,w,h);return x.getImageData(0,0,w,h).data},a=px(el),b=px(im),on=new Uint8Array(w*h),far=new Uint8Array(w*h),out=[],held=(X,Y)=>skip.some(k=>B[0]+X*kx>=k[0]-2&&B[0]+(X+1)*kx<=k[0]+k[2]+2&&B[1]+Y*ky>=k[1]-2&&B[1]+(Y+1)*ky<=k[1]+k[3]+2);
  for(let i=0;i<w*h;i++)if(!held(i%w,i/w|0)&&(far[i]=Math.max(Math.abs(a[i*4]-b[i*4]),Math.abs(a[i*4+1]-b[i*4+1]),Math.abs(a[i*4+2]-b[i*4+2])))>tol)for(let y=-2;y<3;y++)for(let x=-2;x<3;x++){const X=i%w+x,Y=(i/w|0)+y;if(X>=0&&X<w&&Y>=0&&Y<h&&!held(X,Y))on[Y*w+X]=1}
  for(let i=0;i<w*h;i++)if(on[i]===1){const S=[i];on[i]=2;let n=0,m=0,x0=w,x1=0,y0=h,y1=0;while(S.length){const j=S.pop(),X=j%w,Y=j/w|0;n++;m=Math.max(m,far[j]);x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y);for(const [u,v] of [[X-1,Y],[X+1,Y],[X,Y-1],[X,Y+1]])if(u>=0&&u<w&&v>=0&&v<h&&on[v*w+u]===1){on[v*w+u]=2;S.push(v*w+u)}}if(n>60&&m>sure)out.push([B[0]+x0*kx,B[1]+y0*ky,(x1-x0+1)*kx,(y1-y0+1)*ky])}
  for(let again=true;again;){again=false;for(let i=0;i<out.length&&!again;i++)for(let j=i+1;j<out.length;j++){const [a,b,c,d]=out[i],[x,y,z,u]=out[j];if(a<x+z&&x<a+c&&b<y+u&&y<b+d){const l=Math.min(a,x),t=Math.min(b,y);out[i]=[l,t,Math.max(a+c,x+z)-l,Math.max(b+d,y+u)-t];out.splice(j,1);again=true;break}}}
  return out.sort((a,b)=>a[0]-b[0])}
 xml(){
  if(!this.q.length)return'';let n=2;const id=()=>++n,tgt=i=>`<p:tgtEl><p:spTgt spid="${i}"/></p:tgtEl>`,ms=v=>Math.max(1,Math.round(v)),f=v=>String(+v.toFixed(5)),out=[],build=[];
  const show=(i,d=0)=>`<p:set><p:cBhvr><p:cTn id="${id()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="${ms(d)-1}"/></p:stCondLst></p:cTn>${tgt(i)}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>`;
  const eff=(i,filter,dur,d=0)=>`<p:animEffect transition="in" filter="${filter}"><p:cBhvr><p:cTn id="${id()}" dur="${ms(dur)}"${d>1?`><p:stCondLst><p:cond delay="${ms(d)}"/></p:stCondLst></p:cTn>`:'/>'}${tgt(i)}</p:cBhvr></p:animEffect>`;
  const run=(i,attr,dur,V,num)=>V.every(v=>v[1]===V.at(-1)[1])?'':`<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="${id()}" dur="${ms(dur)}" fill="hold"/>${tgt(i)}<p:attrNameLst><p:attrName>${attr}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst>${V.map(([t,v])=>`<p:tav tm="${Math.round(t*100000)}"><p:val>${num?`<p:fltVal val="${v}"/>`:`<p:strVal val="${v}"/>`}</p:val></p:tav>`).join('')}</p:tavLst></p:anim>`;
  const SUB={down:4,left:8,up:1,right:2},FL={down:'wipe(down)',left:'wipe(left)',up:'wipe(up)',right:'wipe(right)',circle:'circle(out)',wheel:'wheel(1)'};
  for(const q of this.q){const mv=q.move,T=[q.wipe?.[1],q.fade?.[0],q.show,mv&&!q.wipe&&!q.fade&&q.show===undefined?mv[0].t:undefined].filter(v=>v!==undefined);if(!T.length)continue;const t0=Math.max(0,Math.min(...T)),me=id();let body=show(q.id);
   if(q.wipe)body+=eff(q.id,FL[q.wipe[0]]||FL.left,q.wipe[2]-q.wipe[1],q.wipe[1]-t0);else if(q.fade)body+=eff(q.id,'fade',q.fade[1]-q.fade[0],q.fade[0]-t0);
   if(mv){const V=mv.filter(m=>m.t>=t0-1),W0=V.length>1?V:mv,a=W0[0].t,len=W0.at(-1).t-a,cx=q.b.x+q.b.w/2,cy=q.b.y+q.b.h/2,[px,py]=q.pivot,pos=W0.map(m=>{const r=m.r*Math.PI/180,dx=(cx-px)*m.s,dy=(cy-py)*m.s;return{t:(m.t-a)/len,x:px+dx*Math.cos(r)-dy*Math.sin(r)+m.x-cx,y:py+dx*Math.sin(r)+dy*Math.cos(r)+m.y-cy,r:m.r,s:m.s}}),str=(k,g)=>pos.map(p=>{const v=g(p);return[p.t,Math.abs(v)<.0001?`#${k}`:`#${k}${v>0?'+':'-'}${f(Math.abs(v))}`]}),mul=k=>pos.map(p=>[p.t,Math.abs(p.s-1)<.001?`#${k}`:`#${k}*${f(p.s)}`]);
    if(len>30)body+=run(q.id,'ppt_x',len,str('ppt_x',p=>p.x/W))+run(q.id,'ppt_y',len,str('ppt_y',p=>p.y/H))+run(q.id,'ppt_w',len,mul('ppt_w'))+run(q.id,'ppt_h',len,mul('ppt_h'))+(pos.some(p=>Math.abs(p.r)>.05)?run(q.id,'style.rotation',len,pos.map(p=>[p.t,f(p.r)]),true):'')}
   const g=q.pic?'':' grpId="0"',[pre,sub]=q.wipe?q.wipe[0]==='circle'?[6,32]:q.wipe[0]==='wheel'?[21,1]:[22,SUB[q.wipe[0]]||8]:[10,0];
   out.push({t0,x:`<p:par><p:cTn id="${me}" presetID="${pre}" presetClass="entr" presetSubtype="${sub}" fill="hold"${g} nodeType="withEffect"><p:stCondLst><p:cond delay="${ms(t0)-1}"/></p:stCondLst><p:childTnLst>${body}</p:childTnLst></p:cTn></p:par>`});
   if(q.chart&&q.graphic)build.push(`<p:bldGraphic spid="${q.id}" grpId="0"><p:bldAsOne/></p:bldGraphic>`);else if(!q.pic&&!q.chart)build.push(`<p:bldP spid="${q.id}" grpId="0"${q.text?'':' animBg="1"'}/>`)}
  if(!out.length)return'';out.sort((a,b)=>a.t0-b.t0);const a=++n,b=++n;
  return `<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst><p:par><p:cTn id="${a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst><p:par><p:cTn id="${b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>${out.map(o=>o.x).join('')}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>${build.length?`<p:bldLst>${build.join('')}</p:bldLst>`:''}</p:timing>`}
}
class Slide{
 constructor(pack,root){this.cur=null;this.mo=new Motion(this);this.pack=pack;this.root=root;this.o=root.getBoundingClientRect();this.k=W/this.o.width;this.xml=[];this.xml.push=(...x)=>{for(const i of x){Array.prototype.push.call(this.xml,i);this.mo.seen(i)}return this.xml.length};this.rels=[];this.id=1;this.titled=false;this.name=''}
 nid(n){return `<p:cNvPr id="${++this.id}" name="${esc(n||this.name||'对象')} ${this.id}"/>`}
 rel(type,target){const id='rId'+(this.rels.length+2);this.rels.push([id,type,target]);return id}
 box(r){return{x:(r.left-this.o.left)*this.k,y:(r.top-this.o.top)*this.k,w:r.width*this.k,h:r.height*this.k}}
 /* 歪着放的（CSS rotate）：按没转时的位置量，再绕同一个点转过去，写成形状自己的旋转角度 */
 xfrm(b,tag='a',attr=''){if(this.rot){const{a,x,y}=this.rot,c=Math.cos(a),s=Math.sin(a),p=b.x+b.w/2-x,q=b.y+b.h/2-y;b={x:x+p*c-q*s-b.w/2,y:y+p*s+q*c-b.h/2,w:b.w,h:b.h};attr+=` rot="${Math.round((a*180/Math.PI+360)%360*60000)}"`}return `<${tag}:xfrm${attr}><a:off x="${E(b.x)}" y="${E(b.y)}"/><a:ext cx="${Math.max(0,E(b.w))}" cy="${Math.max(0,E(b.h))}"/></${tag}:xfrm>`}
 shape(b,geom,f,l,name='形状'){this.xml.push(`<p:sp><p:nvSpPr>${this.nid(name)}<p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr>${this.xfrm(b)}${geom}${f}${l}</p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="${LG}"/></a:p></p:txBody></p:sp>`)}
 rect(b,f,l,r=0,name){const m=Math.min(b.w,b.h)/2;this.shape(b,r>.5?`<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val ${Math.round(Math.min(r,m)/(m*2)*100000)}"/></a:avLst></a:prstGeom>`:'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>',f,l,name)}
 /* 中文稿里的弯引号：网页用西文字体排、只占半格，WPS 会按中文字体排成一整格，行尾就多折一个字。单独成一段，中西文都指到西文字体 */
 runXML(text,cs,op=1,size,q){if(LG==='zh-CN'&&!q&&/[“”‘’]/.test(text))return text.split(/([“”‘’]+)/).filter(Boolean).map(t=>this.runXML(t,cs,op,size,/[“”‘’]/.test(t)?1:2)).join('');
  const px=size||parseFloat(cs.fontSize),c=rgba(cs.fill&&cs.__svg?cs.fill:cs.color)||{hex:'000000',a:1},ls=parseFloat(cs.letterSpacing)||0,serif=headFam?cs.fontFamily.replace(/"/g,'').split(',')[0].trim()===headFam:/serif/i.test(cs.fontFamily)&&!/sans-serif/i.test(cs.fontFamily);
  const font=serif?'mj':'mn';
  return `<a:r><a:rPr lang="${q===1?'en-US':LG}" altLang="${q===1?'zh-CN':'en-US'}" sz="${Math.round(px*50)}" b="${+cs.fontWeight>=600?1:0}"${ls?` spc="${Math.round(ls*50)}"`:''} dirty="0">${fill(c,op)}<a:latin typeface="+${font}-lt"/><a:ea typeface="+${font}-${q===1?'lt':'ea'}"/></a:rPr><a:t>${esc(text)}</a:t></a:r>`}
 /* 一个文字元素 → 段落 XML（<br> 变换行，行内 span 各自带颜色、字重） */
 paras(el,op,lnPts){
  const out=[[]],walk=n=>{for(const c of n.childNodes){if(c.nodeType===3){const t=c.nodeValue.replace(/[ \t\r\n]+/g,' ');if(t&&!(t===' '&&!out.at(-1).length))out.at(-1).push({t,cs:getComputedStyle(n)})}else if(c.nodeType===1){if(c.tagName==='BR')out.push([]);else if(getComputedStyle(c).display!=='none')walk(c)}}};walk(el);
  const cs=getComputedStyle(el),al={center:'ctr',right:'r',end:'r'}[cs.textAlign]||'l';
  return out.map(runs=>{if(runs.length){runs[0].t=runs[0].t.replace(/^ /,'');runs.at(-1).t=runs.at(-1).t.replace(/ $/,'')}
   return `<a:p><a:pPr algn="${al}">${lnPts?`<a:lnSpc><a:spcPts val="${Math.round(lnPts*50)}"/></a:lnSpc>`:'<a:lnSpc><a:spcPct val="100000"/></a:lnSpc>'}<a:spcBef><a:spcPts val="0"/></a:spcBef><a:buNone/></a:pPr>${runs.filter(r=>r.t).map(r=>this.runXML(r.t,r.cs,op)).join('')}</a:p>`}).join('')}
 text(el,op){
  const cs=getComputedStyle(el),range=document.createRange();range.selectNodeContents(el);
  /* 竖排字：英文横躺，用 PPT 的竖排文本框；中文见下 */
  if(cs.writingMode.startsWith('vertical')){const b=this.box(el.getBoundingClientRect()),title=!this.titled&&el.matches('[data-title]');if(title)this.titled=true;
   /* 中文：内嵌字体没有竖排信息，WPS 里 eaVert 会让字横躺（12-23 实测），所以一列一个窄文本框、一行一个字；标题的第一列是标题占位符 */
   if(/[\u3400-\u9fff]/.test(el.textContent)){const fs=parseFloat(cs.fontSize),lh=parseFloat(cs.lineHeight)||fs*1.4,pitch=fs+(parseFloat(cs.letterSpacing)||0);
    this.paras(el,op,pitch).split('</a:p>').filter(Boolean).forEach((p,i)=>{const t=title&&!i,n=(p.match(/<a:t>([^<]*)/g)||[]).join('').replace(/<a:t>/g,'').length;
     this.xml.push(`<p:sp><p:nvSpPr>${this.nid(t?'标题':'竖排文字')}<p:cNvSpPr${t?'':' txBox="1"'}/><p:nvPr>${t?'<p:ph type="title"/>':''}</p:nvPr></p:nvSpPr><p:spPr>${this.xfrm({x:b.x+b.w-lh*(i+.5)-fs/2-4,y:b.y,w:fs+8,h:pitch*n+fs*.3})}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"><a:noAutofit/></a:bodyPr><a:lstStyle/>${p.replace(/ spc="-?\d+"/g,'').replace(/algn="\w+"/,'algn="ctr"')}</a:p></p:txBody></p:sp>`)});return}
   this.xml.push(`<p:sp><p:nvSpPr>${this.nid(title?'标题':'文字')}<p:cNvSpPr${title?'':' txBox="1"'}/><p:nvPr>${title?'<p:ph type="title"/>':''}</p:nvPr></p:nvSpPr><p:spPr>${this.xfrm({...b,h:b.h+parseFloat(cs.fontSize)})}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr vert="eaVert" wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"><a:noAutofit/></a:bodyPr><a:lstStyle/>${this.paras(el,op,parseFloat(cs.lineHeight)||0)}</p:txBody></p:sp>`);return}
  const tops=[...new Set([...range.getClientRects()].filter(r=>r.width>.5).map(r=>Math.round(r.bottom/6)))],lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.3;
  const b=this.box(el.getBoundingClientRect()),p=k=>parseFloat(cs[k])||0,t=this.box(range.getBoundingClientRect());
  const box={x:b.x+p('paddingLeft')+p('borderLeftWidth'),y:b.y+p('paddingTop')+p('borderTopWidth'),w:b.w-p('paddingLeft')-p('paddingRight')-p('borderLeftWidth')-p('borderRightWidth'),h:b.h-p('paddingTop')-p('paddingBottom')-p('borderTopWidth')-p('borderBottomWidth')};
  const multi=box.h>lh*1.6||el.querySelector('br'),tight=box.w<t.w*1.04,wrap=multi||!tight;
  /* 字体换成微软雅黑后会有一两个像素的出入，窄框放宽一点，免得最后一个字掉到下一行 */
  if(wrap){let add=Math.min(box.w*.015+4,24);
   /* 放宽以后行数会变少的（网页里两行、WPS 里挤成一行，会碰到旁边的图，或和旁边的高低不齐）：改成收窄到“最长那行”和原宽的中间，断行和网页一样 */
   if(multi&&!el.querySelector('br')){const n=()=>new Set([...range.getClientRects()].filter(r=>r.width>.5).map(r=>Math.round(r.bottom/6))).size,rows={},w0=el.style.width,n0=n();
    for(const r of range.getClientRects())if(r.width>.5){const k=Math.round(r.bottom/6),q=rows[k]||(rows[k]=[r.left,r.right]);q[0]=Math.min(q[0],r.left);q[1]=Math.max(q[1],r.right)}
    const long=Math.max(...Object.values(rows).map(q=>q[1]-q[0]))*this.k;const tr=el.style.transition;el.style.transition='none';el.style.width=parseFloat(cs.width)+add*1.2+'px';const fewer=n()<n0;el.style.width=w0;el.offsetWidth;el.style.transition=tr;
    if(fewer)add=Math.min(0,Math.max(long*1.01+3,(long+box.w)/2)-box.w)}
   if(cs.textAlign==='center')box.x-=add/2;else if(/right|end/.test(cs.textAlign))box.x-=add;box.w+=add}
  const fix=el.matches('.wn')&&lh<parseFloat(cs.fontSize)*1.6;      /* 大数字：行高写死，带单位、不带单位的排在一起基线才齐；圆钉里的号码行高是字号两倍，写死会往下沉，改成上下居中 */
  const bg=rgba(cs.backgroundColor);
  if(bg){const r=parseFloat(cs.borderTopLeftRadius)||0,m=Math.min(b.w,b.h)/2,ins=k=>E(p('padding'+k));
   this.xml.push(`<p:sp><p:nvSpPr>${this.nid('色块')}<p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr>${this.xfrm(b)}${r>.5?`<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val ${Math.round(Math.min(r,m)/(m*2)*100000)}"/></a:avLst></a:prstGeom>`:'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'}${fill(bg,op)}<a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr wrap="${multi?'square':'none'}" lIns="${ins('Left')}" tIns="${ins('Top')}" rIns="${multi?0:ins('Right')}" bIns="${ins('Bottom')}" anchor="${cs.alignItems==='center'||!multi?'ctr':'t'}"><a:noAutofit/></a:bodyPr><a:lstStyle/>${this.paras(el,op,multi?lh:0)}</p:txBody></p:sp>`);return}
  const title=!this.titled&&el.matches('[data-title]');if(title)this.titled=true;
  this.xml.push(`<p:sp><p:nvSpPr>${this.nid(title?'标题':'文字')}<p:cNvSpPr${title?'':' txBox="1"'}/><p:nvPr>${title?'<p:ph type="title"/>':''}</p:nvPr></p:nvSpPr><p:spPr>${this.xfrm(box)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="${wrap?'square':'none'}" lIns="0" tIns="0" rIns="0" bIns="0" anchor="${multi||fix?'t':'ctr'}"><a:noAutofit/></a:bodyPr><a:lstStyle/>${this.paras(el,op,multi||fix?lh:0)}</p:txBody></p:sp>`)}
 table(el){
  const rows=[...el.rows],first=rows[0].cells,cols=[...first].map(c=>c.getBoundingClientRect().width*this.k),b=this.box(el.getBoundingClientRect());
  const bd=(cs,side,tag)=>{const w=parseFloat(cs[`border${side}Width`]),c=rgba(cs[`border${side}Color`]);return w&&c&&cs[`border${side}Style`]!=='none'?`<a:${tag} w="${E(w)}">${fill(c)}</a:${tag}>`:`<a:${tag} w="0"><a:noFill/></a:${tag}>`};
  /* 相邻两格共用一根线：自己没写就用邻格的，两边写成一样，否则 WPS 里“无线”会盖住有线 */
  const at=(i,j)=>rows[i]?.cells[j],has=(c,s)=>c&&parseFloat(getComputedStyle(c)[`border${s}Width`])>0&&getComputedStyle(c)[`border${s}Style`]!=='none',edge=(c,s,n,t,tag)=>bd(...(has(c,s)||!has(n,t)?[getComputedStyle(c),s]:[getComputedStyle(n),t]),tag);
  const x=rows.map((r,i)=>`<a:tr h="${E(r.getBoundingClientRect().height*this.k)}">${[...r.cells].map((c,j)=>{const cs=getComputedStyle(c),p=k=>E(parseFloat(cs[k])||0),bg=rgba(cs.backgroundColor)||rgba(getComputedStyle(r).backgroundColor);
    return `<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>${this.paras(c,1,0)}</a:txBody><a:tcPr marL="${p('paddingLeft')}" marR="${p('paddingRight')}" marT="0" marB="0" anchor="ctr">${edge(c,'Left',at(i,j-1),'Right','lnL')}${edge(c,'Right',at(i,j+1),'Left','lnR')}${edge(c,'Top',at(i-1,j),'Bottom','lnT')}${edge(c,'Bottom',at(i+1,j),'Top','lnB')}${bg?fill(bg):'<a:noFill/>'}</a:tcPr></a:tc>`}).join('')}</a:tr>`).join('');
  this.xml.push(`<p:graphicFrame><p:nvGraphicFramePr>${this.nid('表格')}<p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr>${this.xfrm(b,'p')}<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table"><a:tbl><a:tblPr firstRow="1"/><a:tblGrid>${cols.map(w=>`<a:gridCol w="${E(w)}"/>`).join('')}</a:tblGrid>${x}</a:tbl></a:graphicData></a:graphic></p:graphicFrame>`)}
 async chart(el){
  if(el.dataset.chart2){  /* 新图表：XML 在 Python 里写好了，这里只把 {{PIC:键}} 换成图片编号；表格按 sheet 原样写（{f,v} 是公式） */
   const d=JSON.parse(el.dataset.chart2),media=[];let x=d.xml;
   for(const k of d.pics||[]){const im=el.querySelector(`[data-pic="${k}"]`),t=await this.pack.addMedia(im.getAttribute('href')||im.getAttribute('src'));let j=media.indexOf(t);if(j<0)j=media.push(t)-1;x=x.split(`{{PIC:${k}}}`).join('rId'+(j+2))}
   const n=this.pack.addChart2(x,media,d.sheet),id=this.rel('chart',`../charts/chart${n}.xml`),b=this.box(el.getBoundingClientRect());if(d.up){b.y-=d.up;b.h+=d.up}
   this.xml.push(`<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="${++this.id}" name="图表 ${this.id}" descr="${esc(el.getAttribute('aria-label')||'')}"/><p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr>${this.xfrm(b,'p')}<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:chart xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" r:id="${id}"/></a:graphicData></a:graphic></p:graphicFrame>`);return}
  const d=JSON.parse(el.dataset.chart),media=[];
  /* pics:true 的柱子：把网页里那批 <image class="cbar"> 原样填进原生图表，改数据后贴图跟着柱子伸缩 */
  for(const s of d.series)if(s.pics){s.pics=[];for(const im of el.querySelectorAll(s.pic?`image.cbar.${s.pic}`:'image.cbar:not([data-pin]),image.cfill')){const t=await this.pack.addMedia(im.getAttribute('href'));let k=media.indexOf(t);if(k<0)k=media.push(t)-1;s.pics.push('rId'+(k+2))}}
  for(const s of d.series)if(s.marker?.pic){const t=await this.pack.addMedia(el.querySelector('image[data-pin]').getAttribute('href'));s.marker.pic='rId'+(media.push(t)+1)}
  const n=this.pack.addChart(d,media),id=this.rel('chart',`../charts/chart${n}.xml`),b=this.box(el.getBoundingClientRect());
  this.xml.push(`<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="${++this.id}" name="图表 ${this.id}" descr="${esc(el.getAttribute('aria-label')||'')}"/><p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr>${this.xfrm(b,'p')}<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:chart xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" r:id="${id}"/></a:graphicData></a:graphic></p:graphicFrame>`)}
 async picfill(el,op){
  const id=this.rel('image',await this.pack.addMedia(el.querySelector('img').src)),b=this.box(el.getBoundingClientRect()),pe=el.querySelector('p'),sp=pe?(pe.querySelector('span')?[...pe.querySelectorAll(':scope>span')]:[pe]).filter(x=>x.textContent.trim()):[],t=sp.map(s=>{const r=document.createRange();r.selectNodeContents(s);return this.box(r.getBoundingClientRect())});
  const runs=sp.map((s,i)=>this.runXML((i?'\t':'')+s.textContent.trim(),getComputedStyle(s),op)).join(''),tabs=t.slice(1).map(x=>`<a:tab pos="${E(x.x-t[0].x)}" algn="l"/>`).join('');
  this.xml.push(`<p:sp><p:nvSpPr><p:cNvPr id="${++this.id}" name="${esc(sp[0]?.textContent.trim()||'丝束')} ${this.id}" descr="${esc(el.querySelector('img').alt||'')}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr>${this.xfrm(b)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:blipFill><a:blip r:embed="${id}"/><a:stretch><a:fillRect/></a:stretch></a:blipFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr wrap="none" lIns="${E(t.length?t[0].x-b.x:0)}" tIns="0" rIns="0" bIns="0" anchor="ctr"><a:noAutofit/></a:bodyPr><a:lstStyle/><a:p><a:pPr algn="l"><a:buNone/>${tabs?`<a:tabLst>${tabs}</a:tabLst>`:''}</a:pPr>${runs||`<a:endParaRPr lang="${LG}"/>`}</a:p></p:txBody></p:sp>`)}
 async image(el){
  const src=el.currentSrc||el.src,id=this.rel('image',await this.pack.addMedia(src)),b=this.box(el.getBoundingClientRect()),cs=getComputedStyle(el),iw=el.naturalWidth,ih=el.naturalHeight;let crop='';
  if(cs.objectFit==='contain'&&iw&&ih){const s=Math.min(b.w/iw,b.h/ih),w=iw*s,h=ih*s;b.x+=(b.w-w)/2;b.y+=(b.h-h)/2;b.w=w;b.h=h}      /* 素材库的图：框缩到图真正占的那块 */
  if(cs.objectFit==='cover'&&iw&&ih){const s=Math.max(b.w/iw,b.h/ih),cx=1-b.w/(iw*s),cy=1-b.h/(ih*s),[px,py]=cs.objectPosition.split(' ').map(v=>/%/.test(v)?parseFloat(v)/100:.5),q=v=>Math.round(Math.max(0,v)*100000);if(cx>.0005||cy>.0005)crop=`<a:srcRect l="${q(cx*px)}" t="${q(cy*py)}" r="${q(cx*(1-px))}" b="${q(cy*(1-py))}"/>`}
  /* 图片的圆角：border-radius 到一半就是圆（头像），小一点是圆角矩形；在 WPS 里换图，形状不变 */
  const rr=parseFloat(cs.borderTopLeftRadius)||0,mm=Math.min(el.offsetWidth,el.offsetHeight)/2,geo=/%/.test(cs.borderTopLeftRadius)&&parseFloat(cs.borderTopLeftRadius)>=50||rr>=mm*.98&&rr>0?'<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom>':rr>.5?`<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val ${Math.round(Math.min(rr,mm)/(mm*2)*100000)}"/></a:avLst></a:prstGeom>`:'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>',four=this.corners(el,cs,b);
  this.xml.push(`<p:pic><p:nvPicPr><p:cNvPr id="${++this.id}" name="图片 ${this.id}" descr="${esc(el.alt||'')}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="${id}"/>${crop}<a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>${this.xfrm(b)}${four||geo}</p:spPr></p:pic>`)}
 /* 图片四个角的圆度不一样：写成自由形状（贝塞尔近似圆弧），在 PowerPoint / WPS 里换图，形状不变 */
 corners(el,cs,b){
  const v=['TopLeft','TopRight','BottomRight','BottomLeft'].map(k=>cs[`border${k}Radius`]);if(v.every(x=>x===v[0])||v.some(x=>/%/.test(x)))return'';
  const k=b.w/el.offsetWidth,[p,q,r,s]=v.map(x=>(parseFloat(x)||0)*k),w=b.w,h=b.h,c=.4477,pt=(x,y)=>`<a:pt x="${E(x)}" y="${E(y)}"/>`,L=(x,y)=>`<a:lnTo>${pt(x,y)}</a:lnTo>`,C=(...a)=>`<a:cubicBezTo>${pt(a[0],a[1])}${pt(a[2],a[3])}${pt(a[4],a[5])}</a:cubicBezTo>`;
  return `<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="${E(w)}" h="${E(h)}"><a:moveTo>${pt(p,0)}</a:moveTo>${L(w-q,0)}${C(w-q*c,0,w,q*c,w,q)}${L(w,h-r)}${C(w,h-r*c,w-r*c,h,w-r,h)}${L(s,h)}${C(s*c,h,0,h-s*c,0,h-s)}${L(0,p)}${C(0,p*c,p*c,0,p,0)}<a:close/></a:path></a:pathLst></a:custGeom>`}
 /* SVG：按屏幕矩阵换算到画布坐标，路径写成可编辑的自由形状 */
 svg(svg){
  const pt=(m,x,y)=>({x:(m.a*x+m.c*y+m.e-this.o.left)*this.k,y:(m.b*x+m.d*y+m.f-this.o.top)*this.k});
  for(const n of svg.querySelectorAll('rect,line,circle,ellipse,polygon,polyline,path,text')){
   this.cur=n;if(n.closest('defs,clipPath,mask,[data-pptx="skip"]'))continue;const cs=getComputedStyle(n);if(cs.display==='none'||cs.visibility==='hidden')continue;
   let op=1;for(let e=n;e&&e!==svg.parentElement;e=e.parentElement)op*=+getComputedStyle(e).opacity;
   const m=n.getScreenCTM(),sc=Math.hypot(m.a,m.b)*this.k,f=fill(rgba(cs.fill),op*+cs.fillOpacity),l=line(rgba(cs.stroke),parseFloat(cs.strokeWidth)*sc,op*+cs.strokeOpacity,cs.strokeDasharray!=='none',cs.strokeLinecap),v=k=>n[k].baseVal.value;
   if(n.tagName==='text'){const b=this.box(n.getBoundingClientRect()),size=parseFloat(cs.fontSize)*sc,al={middle:'ctr',end:'r'}[cs.textAnchor]||'l';
    this.xml.push(`<p:sp><p:nvSpPr>${this.nid('文字')}<p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr>${this.xfrm(b)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="none" lIns="0" tIns="0" rIns="0" bIns="0" anchor="ctr"><a:noAutofit/></a:bodyPr><a:lstStyle/>${(()=>{const rs={fontSize:cs.fontSize,color:cs.fill,letterSpacing:cs.letterSpacing,fontFamily:cs.fontFamily,fontWeight:cs.fontWeight},ts=[...n.querySelectorAll('tspan')];if(!ts.length)return `<a:p><a:pPr algn="${al}"><a:buNone/></a:pPr>${this.runXML(n.textContent.trim(),rs,op,size)}</a:p>`;/* 折成几行的字（<tspan> 一行一个）：一行一段，行距和网页一样 1.2 倍 */const dy=parseFloat(ts[1]?.getAttribute('dy'))||size/sc*1.2;return ts.map(t=>`<a:p><a:pPr algn="${al}"><a:lnSpc><a:spcPts val="${Math.round(dy*sc*50)}"/></a:lnSpc><a:buNone/></a:pPr>${this.runXML(t.textContent.trim(),rs,op,size)}</a:p>`).join('')})()}</p:txBody></p:sp>`);continue}
   if(n.tagName==='line'){const a=pt(m,v('x1'),v('y1')),b=pt(m,v('x2'),v('y2')),q={x:Math.min(a.x,b.x),y:Math.min(a.y,b.y),w:Math.abs(a.x-b.x),h:Math.abs(a.y-b.y)},flip=(a.x-b.x)*(a.y-b.y)<0?' flipV="1"':'';
    this.xml.push(`<p:cxnSp><p:nvCxnSpPr>${this.nid('线')}<p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr><p:spPr>${this.xfrm(q,'a',flip)}<a:prstGeom prst="line"><a:avLst/></a:prstGeom>${l}</p:spPr></p:cxnSp>`);continue}
   if(n.tagName==='rect'&&!m.b&&!m.c){const a=pt(m,v('x'),v('y'));this.rect({...a,w:v('width')*sc,h:v('height')*sc},f,l,(v('rx')||v('ry'))*sc);continue}
   if(n.tagName==='circle'||n.tagName==='ellipse'){const rx=(n.tagName==='circle'?v('r'):v('rx')),ry=(n.tagName==='circle'?v('r'):v('ry')),a=pt(m,v('cx')-rx,v('cy')-ry);this.shape({...a,w:rx*2*sc,h:ry*2*sc},'<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom>',f,l,'圆');continue}
   const seg=n.tagName==='path'?pathAbs(n.getAttribute('d')):[...n.points].map((p,i)=>[i?'L':'M',p.x,p.y]).concat(n.tagName==='polygon'?[['Z']]:[]);
   const P=seg.map(s=>{const o=[s[0]];for(let i=1;i<s.length;i+=2)o.push(pt(m,s[i],s[i+1]));return o}),all=P.flatMap(s=>s.slice(1));if(!all.length)continue;
   const x0=Math.min(...all.map(p=>p.x)),y0=Math.min(...all.map(p=>p.y)),w=Math.max(...all.map(p=>p.x))-x0,h=Math.max(...all.map(p=>p.y))-y0,P1=p=>`<a:pt x="${E(p.x-x0)}" y="${E(p.y-y0)}"/>`;
   const tag={M:'moveTo',L:'lnTo',C:'cubicBezTo'},body=P.map(s=>s[0]==='Z'?'<a:close/>':`<a:${tag[s[0]]}>${s.slice(1).map(P1).join('')}</a:${tag[s[0]]}>`).join('');
   this.shape({x:x0,y:y0,w,h},`<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="${E(w)}" h="${E(h)}">${body}</a:path></a:pathLst></a:custGeom>`,f,l,'图形');
  }}
 async walk(el,op=1){const was=this.cur;this.cur=el;try{return await this.step(el,op)}finally{this.cur=was}}
 async step(el,op=1){
  if(el.dataset?.pptx==='skip')return;const cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0)return;
  if(!this.rot&&el!==this.root&&cs.transform!=='none'){const m=new DOMMatrix(cs.transform),a=Math.atan2(m.b,m.a);if(Math.abs(a)>.0005){const o=cs.transformOrigin.split(' ').map(parseFloat),old=el.style.transform,tr0=el.style.transition;/* 先关掉过渡再摆正：页面元素带 transition:.2s，不关的话 transform 是慢慢变回去的，这时量到的还是歪着的外框（456 的布片量成 494），大小偏大、位置多转一次，而且每次导出差一两个像素 */el.style.transition='none';el.style.transform='none';const b=this.box(el.getBoundingClientRect());this.rot={a,x:b.x+o[0],y:b.y+o[1]};try{await this.walk(el,op)}finally{this.rot=null;el.style.transform=old;void el.offsetWidth;el.style.transition=tr0}return}}
  op*=+cs.opacity;
  if(el.dataset?.picfill!==undefined)return this.picfill(el,op);if(el.tagName==='IMG')return this.image(el);if(el.tagName==='TABLE')return this.table(el);if(el.dataset?.chart||el.dataset?.chart2)return this.chart(el);if(el instanceof SVGSVGElement)return this.svg(el);
  const kids=[...el.children],leaf=[...el.childNodes].some(n=>n.nodeType===3&&n.nodeValue.trim())||(kids.length&&el.textContent.trim()&&kids.every(k=>/^(SPAN|B|STRONG|EM|I|SMALL|BR)$/.test(k.tagName)&&getComputedStyle(k).display==='inline'));
  if(el!==this.root&&!(leaf&&rgba(cs.backgroundColor))){
   const bg=rgba(cs.backgroundColor),b=this.box(el.getBoundingClientRect()),side=s=>{const w=parseFloat(cs[`border${s}Width`]);return w&&cs[`border${s}Style`]!=='none'&&rgba(cs[`border${s}Color`])?{w,c:rgba(cs[`border${s}Color`])}:null},S=['Top','Right','Bottom','Left'].map(side),same=S.every(s=>s&&s.w===S[0].w&&s.c.hex===S[0].c.hex);
   if(bg||same){const i=same?S[0].w/2:0;this.rect({x:b.x+i,y:b.y+i,w:b.w-2*i,h:b.h-2*i},fill(bg,op),same?line(S[0].c,S[0].w,op):'<a:ln><a:noFill/></a:ln>',parseFloat(cs.borderTopLeftRadius)||0)}
   if(!same)S.forEach((s,i)=>{if(!s)return;const q=[{x:b.x,y:b.y,w:b.w,h:s.w},{x:b.x+b.w-s.w,y:b.y,w:s.w,h:b.h},{x:b.x,y:b.y+b.h-s.w,w:b.w,h:s.w},{x:b.x,y:b.y,w:s.w,h:b.h}][i];this.rect(q,fill(s.c,op),'<a:ln><a:noFill/></a:ln>',0,'线')});
  }
  if(leaf)return this.text(el,op);
  for(const k of kids)await this.walk(k,op)}
}
/* 路径统一成绝对坐标的 M / L / C / Z */
function pathAbs(d){const t=d.match(/[a-zA-Z]|-?(?:\d*\.\d+|\d+\.?)(?:e-?\d+)?/g)||[],o=[];let i=0,c='',x=0,y=0,sx=0,sy=0,px=0,py=0;const N=()=>+t[i++];
 while(i<t.length){if(/[a-zA-Z]/.test(t[i]))c=t[i++];const r=c===c.toLowerCase(),C=c.toUpperCase(),ox=r?x:0,oy=r?y:0;
  if(C==='Z'){o.push(['Z']);x=sx;y=sy}else if(C==='M'){x=ox+N();y=oy+N();sx=x;sy=y;o.push(['M',x,y]);c=r?'l':'L'}else if(C==='L'){x=ox+N();y=oy+N();o.push(['L',x,y])}else if(C==='H'){x=ox+N();o.push(['L',x,y])}else if(C==='V'){y=oy+N();o.push(['L',x,y])}
  else if(C==='C'||C==='S'){let a,b;if(C==='C'){a=ox+N();b=oy+N()}else{const p=o.at(-1);a=p?.[0]==='C'?2*x-px:x;b=p?.[0]==='C'?2*y-py:y}px=ox+N();py=oy+N();x=ox+N();y=oy+N();o.push(['C',a,b,px,py,x,y])}
  else if(C==='Q'){const a=ox+N(),b=oy+N(),X=ox+N(),Y=oy+N();o.push(['C',x+2/3*(a-x),y+2/3*(b-y),X+2/3*(a-X),Y+2/3*(b-Y),X,Y]);x=X;y=Y}else throw new Error('路径里有不支持的命令 '+c)}
 return o}

/* ---------- 图表：柱 + 线，数据放进内嵌 Excel ---------- */
const col=i=>String.fromCharCode(65+i);
function workbook(d,given){const rows=given||[['',...d.series.map(s=>s.name)],...d.categories.map((c,i)=>[c,...d.series.map(s=>s.values[i])])],ss=[],si=s=>{let i=ss.indexOf(s);if(i<0)i=ss.push(s)-1;return i};
 const cell=(v,j,i)=>v&&typeof v==='object'?`<c r="${col(j)}${i+1}"${v.t?` t="${v.t}"`:''}><f>${esc(v.f)}</f><v>${v.v}</v></c>`:!given&&j&&d.formulas?.[i-1]?`<c r="${col(j)}${i+1}"><f>${d.formulas[i-1]}</f><v>${v}</v></c>`:typeof v==='number'?`<c r="${col(j)}${i+1}"><v>${v}</v></c>`:`<c r="${col(j)}${i+1}" t="s"><v>${si(v??'')}</v></c>`;
 const body=rows.map((r,i)=>`<row r="${i+1}">${r.map((v,j)=>cell(v,j,i)).join('')}</row>`).join(''),M='http://schemas.openxmlformats.org/spreadsheetml/2006/main',wide=Math.max(...rows.map(r=>r.length))-1;d=d||{series:Array(wide)};
 return zip([['[Content_Types].xml',HEAD+`<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${CT}spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="${CT}spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="${CT}spreadsheetml.styles+xml"/><Override PartName="/xl/sharedStrings.xml" ContentType="${CT}spreadsheetml.sharedStrings+xml"/></Types>`],
 ['_rels/.rels',HEAD+`<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="${REL}officeDocument" Target="xl/workbook.xml"/></Relationships>`],
 ['xl/workbook.xml',HEAD+`<workbook xmlns="${M}" xmlns:r="${REL.slice(0,-1)}"><sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>`],
 ['xl/_rels/workbook.xml.rels',HEAD+`<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="${REL}worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="${REL}styles" Target="styles.xml"/><Relationship Id="rId3" Type="${REL}sharedStrings" Target="sharedStrings.xml"/></Relationships>`],
 ['xl/worksheets/sheet1.xml',HEAD+`<worksheet xmlns="${M}"><dimension ref="A1:${col(wide)}${rows.length}"/><sheetData>${body}</sheetData></worksheet>`],
 ['xl/styles.xml',HEAD+`<styleSheet xmlns="${M}"><fonts count="1"><font><sz val="11"/><name val="微软雅黑"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/></cellXfs><cellStyles count="1"><cellStyle name="常规" xfId="0" builtinId="0"/></cellStyles></styleSheet>`],
 ['xl/sharedStrings.xml',HEAD+`<sst xmlns="${M}" count="${ss.length}" uniqueCount="${ss.length}">${ss.map(s=>`<si><t>${esc(s)}</t></si>`).join('')}</sst>`]])}
const blip=r=>`<a:blipFill><a:blip r:embed="${r}"/><a:stretch><a:fillRect/></a:stretch></a:blipFill><a:ln><a:noFill/></a:ln>`,STR='<c:pictureOptions><c:pictureFormat val="stretch"/></c:pictureOptions>',PO=s=>s.stack?`<c:pictureOptions><c:pictureFormat val="stackScale"/><c:pictureStackUnit val="${s.stack}"/></c:pictureOptions>`:STR;
/* 圆环图：只有一组数；points[i] 为 null 的那格透明，露出下面的丝环 */
function donutXML(d){const n=d.categories.length,s=d.series[0];
 return HEAD+`<c:chartSpace xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="${REL.slice(0,-1)}"><c:date1904 val="0"/><c:roundedCorners val="0"/><c:chart><c:autoTitleDeleted val="1"/><c:plotArea><c:layout><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="0"/><c:y val="0"/><c:w val="1"/><c:h val="1"/></c:manualLayout></c:layout><c:doughnutChart><c:varyColors val="1"/><c:ser><c:idx val="0"/><c:order val="0"/><c:tx><c:strRef><c:f>Sheet1!$B$1</c:f><c:strCache><c:ptCount val="1"/><c:pt idx="0"><c:v>${esc(s.name)}</c:v></c:pt></c:strCache></c:strRef></c:tx>${d.points.map((p,i)=>`<c:dPt><c:idx val="${i}"/><c:bubble3D val="0"/><c:spPr>${p?fill({...rgba(p.color),a:p.a}):'<a:noFill/>'}<a:ln><a:noFill/></a:ln></c:spPr></c:dPt>`).join('')}<c:cat><c:strRef><c:f>Sheet1!$A$2:$A$${n+1}</c:f><c:strCache><c:ptCount val="${n}"/>${d.categories.map((c,i)=>`<c:pt idx="${i}"><c:v>${esc(c)}</c:v></c:pt>`).join('')}</c:strCache></c:strRef></c:cat><c:val><c:numRef><c:f>Sheet1!$B$2:$B$${n+1}</c:f><c:numCache><c:formatCode>General</c:formatCode><c:ptCount val="${n}"/>${s.values.map((v,i)=>`<c:pt idx="${i}"><c:v>${v}</c:v></c:pt>`).join('')}</c:numCache></c:numRef></c:val></c:ser><c:firstSliceAng val="0"/><c:holeSize val="${d.hole}"/></c:doughnutChart><c:spPr><a:noFill/></c:spPr></c:plotArea><c:plotVisOnly val="1"/><c:dispBlanksAs val="gap"/></c:chart><c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr><c:externalData r:id="rId1"><c:autoUpdate val="0"/></c:externalData></c:chartSpace>`}
function chartXML(d){
 if(d.donut)return donutXML(d);
 const n=d.categories.length,txt=(px,c,b=0)=>`<c:txPr><a:bodyPr/><a:lstStyle/><a:p><a:pPr><a:defRPr sz="${Math.round(px*50)}" b="${b}">${fill(rgba(c))}<a:latin typeface="+mn-lt"/><a:ea typeface="+mn-ea"/></a:defRPr></a:pPr><a:endParaRPr lang="${LG}"/></a:p></c:txPr>`;
 const cat=`<c:cat><c:strRef><c:f>Sheet1!$A$2:$A$${n+1}</c:f><c:strCache><c:ptCount val="${n}"/>${d.categories.map((c,i)=>`<c:pt idx="${i}"><c:v>${esc(c)}</c:v></c:pt>`).join('')}</c:strCache></c:strRef></c:cat>`;
 const val=(s,i)=>`<c:val><c:numRef><c:f>Sheet1!$${col(i+1)}$2:$${col(i+1)}$${n+1}</c:f><c:numCache><c:formatCode>General</c:formatCode><c:ptCount val="${n}"/>${s.values.map((v,j)=>`<c:pt idx="${j}"><c:v>${v}</c:v></c:pt>`).join('')}</c:numCache></c:numRef></c:val>`;
 const flags=v=>`<c:showLegendKey val="0"/><c:showVal val="${v}"/><c:showCatName val="0"/><c:showSerName val="0"/><c:showPercent val="0"/><c:showBubbleSize val="0"/>`;
 const labels=s=>{if(!s.labels)return'';if(s.labels.each){const L=s.labels;return `<c:dLbls>${L.each.map(e=>`<c:dLbl><c:idx val="${e.i}"/><c:numFmt formatCode="${esc(d.fmt||"#,##0")}" sourceLinked="0"/><c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>${txt(L.size,e.color,L.bold?1:0)}<c:dLblPos val="${e.pos||L.pos}"/>${L.name?flags(L.val?1:0).replace('showSerName val="0"','showSerName val="1"')+(L.val?'<c:separator>\n</c:separator>':''):L.cat?flags(1).replace('showCatName val="0"','showCatName val="1"')+'<c:separator>\n</c:separator>':flags(1)}</c:dLbl>`).join('')}${flags(0)}</c:dLbls>`}
  const only=s.labels.only,pos=s.type==='line'?'t':'outEnd',body=`<c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>${txt(s.labels.size,s.labels.color,s.labels.bold?1:0)}<c:dLblPos val="${pos}"/>${flags(1)}`;
  return only?`<c:dLbls>${only.map(i=>`<c:dLbl><c:idx val="${i}"/>${body}</c:dLbl>`).join('')}${flags(0)}</c:dLbls>`:`<c:dLbls>${body}</c:dLbls>`};
 const ser=(s,i)=>{const c=rgba(s.color),head=`<c:ser><c:idx val="${i}"/><c:order val="${i}"/><c:tx><c:strRef><c:f>Sheet1!$${col(i+1)}$1</c:f><c:strCache><c:ptCount val="1"/><c:pt idx="0"><c:v>${esc(s.name)}</c:v></c:pt></c:strCache></c:strRef></c:tx>`;
  return s.type==='line'?`${head}<c:spPr>${line(c,s.width||4,1,s.dash,'round')}${s.shadow?'<a:effectLst><a:outerShdw blurRad="38100" dist="25400" dir="5400000" algn="t" rotWithShape="0"><a:srgbClr val="0A2D64"><a:alpha val="50000"/></a:srgbClr></a:outerShdw></a:effectLst>':''}</c:spPr>${s.marker?`<c:marker><c:symbol val="circle"/><c:size val="${s.marker.size}"/><c:spPr>${s.marker.pic?blip(s.marker.pic):fill(rgba(s.marker.color))+'<a:ln><a:noFill/></a:ln>'}</c:spPr></c:marker>`:'<c:marker><c:symbol val="none"/></c:marker>'}${labels(s)}${cat}${val(s,i)}<c:smooth val="${s.smooth?1:0}"/></c:ser>`
   :s.pics?.length?`${head}<c:spPr>${blip(s.pics.at(-1))}</c:spPr><c:invertIfNegative val="0"/>${PO(s)}${s.pics.map((r,j)=>`<c:dPt><c:idx val="${j}"/><c:invertIfNegative val="0"/><c:bubble3D val="0"/><c:spPr>${blip(r)}</c:spPr>${PO(s)}</c:dPt>`).join('')}${labels(s)}${cat}${val(s,i)}</c:ser>`
   :`${head}<c:spPr>${fill(c)}</c:spPr><c:invertIfNegative val="0"/>${Object.entries(s.points||{}).map(([j,v])=>`<c:dPt><c:idx val="${j}"/><c:invertIfNegative val="0"/><c:bubble3D val="0"/><c:spPr>${fill(rgba(v))}</c:spPr></c:dPt>`).join('')}${labels(s)}${cat}${val(s,i)}</c:ser>`};
 const S=d.series.map((s,i)=>[s,i]),bars=S.filter(([s])=>s.type!=='line'),lines=S.filter(([s])=>s.type==='line'),ax='<c:axId val="111"/><c:axId val="222"/>',p=d.plot;
 return HEAD+`<c:chartSpace xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="${REL.slice(0,-1)}"><c:date1904 val="0"/><c:roundedCorners val="0"/><c:chart><c:autoTitleDeleted val="1"/><c:plotArea><c:layout><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="${p.x}"/><c:y val="${p.y}"/><c:w val="${p.w}"/><c:h val="${p.h}"/></c:manualLayout></c:layout>`
 +(bars.length?`<c:barChart><c:barDir val="${d.flat?'bar':'col'}"/><c:grouping val="${d.flat?'percentStacked':'clustered'}"/><c:varyColors val="0"/>${bars.map(x=>ser(...x)).join('')}<c:gapWidth val="${d.gap??60}"/>${bars.length>1||d.flat?`<c:overlap val="${d.flat?100:d.overlap??0}"/>`:''}${ax}</c:barChart>`:'')
 +(lines.length?`<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>${lines.map(x=>ser(...x)).join('')}<c:marker val="1"/>${ax}</c:lineChart>`:'')
 +`<c:catAx><c:axId val="111"/><c:scaling><c:orientation val="minMax"/></c:scaling><c:delete val="${d.axis.hideCats?1:0}"/><c:axPos val="${d.flat?'l':'b'}"/><c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="low"/><c:spPr>${line(rgba(d.axis.line),d.axis.lineWidth||2)}</c:spPr>${txt(d.axis.size,d.axis.color)}<c:crossAx val="222"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="100"/><c:noMultiLvlLbl val="0"/></c:catAx>`
 +`<c:valAx><c:axId val="222"/><c:scaling><c:orientation val="minMax"/>${d.max?`<c:max val="${d.max}"/>`:''}<c:min val="${d.min||0}"/></c:scaling><c:delete val="${d.axis.hideValues?1:0}"/><c:axPos val="${d.flat?'b':'l'}"/>${d.axis.grid?`<c:majorGridlines><c:spPr>${line(rgba(d.axis.grid),1.5)}</c:spPr></c:majorGridlines>`:''}<c:numFmt formatCode="#,##0" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/><c:spPr><a:ln><a:noFill/></a:ln></c:spPr>${txt(d.axis.size,d.axis.color)}<c:crossAx val="111"/><c:crosses val="autoZero"/><c:crossBetween val="between"/>${d.unit?`<c:majorUnit val="${d.unit}"/>`:''}</c:valAx><c:spPr><a:noFill/></c:spPr></c:plotArea><c:plotVisOnly val="1"/><c:dispBlanksAs val="gap"/></c:chart><c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr><c:externalData r:id="rId1"><c:autoUpdate val="0"/></c:externalData></c:chartSpace>`}

/* ---------- 内嵌字体 ----------
   PPTX 里的 .fntdata 就是不压缩的 EOT：一个头 + 原样的 TTF。字体直接取网页 @font-face 里那一份，网页、PPTX 用的是同一个文件。 */
function eot(t){const v=new DataView(t.buffer,t.byteOffset,t.byteLength),T={};for(let i=0,n=v.getUint16(4);i<n;i++){const p=12+i*16;T[String.fromCharCode(...t.subarray(p,p+4))]=v.getUint32(p+8)}
 const o=T['OS/2'],nm=T.name,names={};for(let i=0,c=v.getUint16(nm+2),so=nm+v.getUint16(nm+4);i<c;i++){const p=nm+6+i*12;if(v.getUint16(p)!==3)continue;const l=v.getUint16(p+8),s=so+v.getUint16(p+10),b=new Uint8Array(l);for(let k=0;k<l;k+=2){b[k]=t[s+k+1];b[k+1]=t[s+k]}names[v.getUint16(p+6)]??=b}
 const out=[],u8=x=>out.push(x&255),u16=x=>{u8(x);u8(x>>8)},u32=x=>{u16(x&65535);u16(x>>>16)},str=b=>{u16(b.length);b.forEach(u8)},N=i=>names[i]||new Uint8Array(0),ver=v.getUint16(o);
 u32(0);u32(t.length);u32(0x00020001);u32(0);for(let i=0;i<10;i++)u8(t[o+32+i]);u8(1);u8(0);u32(v.getUint16(o+4));u16(0);u16(0x504C);
 for(let i=0;i<4;i++)u32(v.getUint32(o+42+i*4));u32(ver>0?v.getUint32(o+78):0);u32(ver>0?v.getUint32(o+82):0);u32(v.getUint32(T.head+8));for(let i=0;i<4;i++)u32(0);u16(0);
 str(N(1));u16(0);str(N(2));u16(0);str(N(5));u16(0);str(N(4));u16(0);u16(0);
 const r=new Uint8Array(out.length+t.length);r.set(out);r.set(t,out.length);new DataView(r.buffer).setUint32(0,r.length,true);return r}
async function embedded(names){const css=[...document.querySelectorAll('style')].map(s=>s.textContent).join('\n'),r=[];for(const n of names){const i=css.indexOf(`@font-face{font-family:"${n}"`);if(i<0)throw Error('缺字体 '+n);const a=css.indexOf('url(',i)+4,b=css.indexOf(')',a);const e=eot(new Uint8Array(await (await fetch(css.slice(a,b))).arrayBuffer()));r.push([await deflate(e),e])}return r}

/* ---------- 整个文件 ---------- */
class Pack{
 constructor(meta){this.meta=meta;this.media=new Map();this.files=[];this.charts=0;this.ext=new Set()}
 async addMedia(src){if(this.media.has(src))return this.media.get(src);let blob=await (await fetch(src)).blob();
  if(!/^image\/(png|jpeg)$/.test(blob.type)){const im=new Image();im.src=src;await im.decode();const c=document.createElement('canvas'),k=/svg/.test(blob.type)&&im.naturalWidth<1200?1200/im.naturalWidth:1;c.width=im.naturalWidth*k;c.height=im.naturalHeight*k;c.getContext('2d').drawImage(im,0,0,c.width,c.height);blob=await new Promise(r=>c.toBlob(r,'image/png'))}
  const ext=blob.type==='image/png'?'png':'jpeg',name=`image${this.media.size+1}.${ext}`;this.ext.add(ext);this.files.push(['ppt/media/'+name,new Uint8Array(await blob.arrayBuffer())]);this.media.set(src,'../media/'+name);return '../media/'+name}
 addChart2(x,media,rows){const n=++this.charts;this.files.push([`ppt/charts/chart${n}.xml`,x],[`ppt/charts/_rels/chart${n}.xml.rels`,rels([['rId1','package',`../embeddings/chart${n}.xlsx`],...media.map((m,i)=>['rId'+(i+2),'image',m])])],[`ppt/embeddings/chart${n}.xlsx`,workbook(null,rows)]);return n}
 addChart(d,media=[]){const n=++this.charts;this.files.push([`ppt/charts/chart${n}.xml`,chartXML(d)],[`ppt/charts/_rels/chart${n}.xml.rels`,rels([['rId1','package',`../embeddings/chart${n}.xlsx`],...media.map((m,i)=>['rId'+(i+2),'image',m])])],[`ppt/embeddings/chart${n}.xlsx`,workbook(d)]);return n}
}
const rels=l=>HEAD+`<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">${l.map(([id,t,to])=>`<Relationship Id="${id}" Type="${/^http/.test(t)?t:REL+t}" Target="${to}"/>`).join('')}</Relationships>`;
const TREE='<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>';
function theme(t){const c=(k,v)=>`<a:${k}><a:srgbClr val="${v.replace('#','').toUpperCase()}"/></a:${k}>`,f=(l,e)=>`<a:latin typeface="${l}"/><a:ea typeface="${e}"/><a:cs typeface=""/>`,g='<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>',ln=w=>`<a:ln w="${w}">${g}</a:ln>`,ef='<a:effectStyle><a:effectLst/></a:effectStyle>';
 return HEAD+`<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="${esc(t.name)}"><a:themeElements><a:clrScheme name="${esc(t.name)}">${['dk1','lt1','dk2','lt2','accent1','accent2','accent3','accent4','accent5','accent6','hlink','folHlink'].map(k=>c(k,t.colors[k])).join('')}</a:clrScheme><a:fontScheme name="${esc(t.name)}"><a:majorFont>${f(t.fonts.headLatin,t.fonts.head)}</a:majorFont><a:minorFont>${f(t.fonts.bodyLatin,t.fonts.body)}</a:minorFont></a:fontScheme><a:fmtScheme name="Office"><a:fillStyleLst>${g.repeat(3)}</a:fillStyleLst><a:lnStyleLst>${ln(6350)}${ln(12700)}${ln(19050)}</a:lnStyleLst><a:effectStyleLst>${ef.repeat(3)}</a:effectStyleLst><a:bgFillStyleLst>${g.repeat(3)}</a:bgFillStyleLst></a:fmtScheme></a:themeElements></a:theme>`}
/* 翻页：旧页很快淡掉，和网页一样 */
const TURN='<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"><mc:Choice xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" Requires="p14"><p:transition spd="fast" p14:dur="300"><p:fade/></p:transition></mc:Choice><mc:Fallback><p:transition spd="fast"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>';
window.buildPPTX=async function({slides,meta,progress=()=>{}}){
 await document.fonts.ready;const t=meta.pptx,em=t.embed||[],ef=await embedded(em);scheme={};headFam=em.length?t.fonts.headLatin:'';
 const M={accent1:'accent1',accent2:'accent2',accent3:'accent3',accent4:'accent4',accent5:'accent5',accent6:'accent6',lt2:'bg2',dk2:'tx2',lt1:'bg1',dk1:'tx1'};for(const k in M)scheme[t.colors[k].replace('#','').toUpperCase()]=M[k];
 const pack=new Pack(meta),out=[],host=document.createElement('div');host.id='pptx-export-host';host.setAttribute('aria-hidden','true');host.style.cssText='position:fixed;left:-24000px;top:0;width:1920px;height:1080px;pointer-events:none';document.body.append(host);
 try{for(let i=0;i<slides.length;i++){progress(i+1,slides.length);
  const copy=slides[i].cloneNode(true);copy.classList.add('active');copy.style.cssText+=';position:relative;inset:auto;width:1920px;height:1080px;visibility:visible;opacity:1;transform:none;translate:none;scale:none';host.replaceChildren(copy);await Promise.all([...copy.querySelectorAll('img')].map(im=>im.decode().catch(()=>{})));
  const s=new Slide(pack,copy);await s.walk(copy);await s.mo.plan();const bg=rgba(getComputedStyle(copy).backgroundColor)||{hex:'FFFFFF',a:1};
  out.push([`ppt/slides/slide${i+1}.xml`,HEAD+`<p:sld ${NS}><p:cSld><p:bg><p:bgPr>${fill(bg)}<a:effectLst/></p:bgPr></p:bg><p:spTree>${TREE}${s.xml.join('')}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>${TURN}${s.mo.xml()}</p:sld>`],[`ppt/slides/_rels/slide${i+1}.xml.rels`,rels([['rId1','slideLayout','../slideLayouts/slideLayout1.xml'],...s.rels])]);
 }}finally{host.remove()}
 const n=slides.length,list=k=>Array.from({length:n},(_,i)=>k(i+1)).join(''),title=esc(meta.title||'演示文稿'),lv=(sz,f)=>Array.from({length:9},(_,i)=>`<a:lvl${i+1}pPr marL="0" algn="l"><a:buNone/><a:defRPr sz="${sz}"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill><a:latin typeface="+${f}-lt"/><a:ea typeface="+${f}-ea"/></a:defRPr></a:lvl${i+1}pPr>`).join('');
 const ph=(id,type,name,x,y,w,h,txt)=>`<p:sp><p:nvSpPr><p:cNvPr id="${id}" name="${name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="${type}"/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm><a:off x="${E(x)}" y="${E(y)}"/><a:ext cx="${E(w)}" cy="${E(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0"${type==='title'?' anchor="ctr"':''}><a:normAutofit/></a:bodyPr><a:lstStyle/><a:p><a:r><a:rPr lang="${LG}"/><a:t>${txt}</a:t></a:r></a:p></p:txBody></p:sp>`;
 const T=ph(2,'title','标题',120,84,1680,130,'单击编辑标题'),B=ph(3,'body','正文',120,280,1680,680,'单击编辑正文');
 const f=[['[Content_Types].xml',HEAD+`<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>${em.length?'<Default Extension="fntdata" ContentType="application/x-fontdata"/>':''}<Default Extension="xlsx" ContentType="${CT}spreadsheetml.sheet"/>${[...pack.ext].map(x=>`<Default Extension="${x}" ContentType="image/${x}"/>`).join('')}<Override PartName="/ppt/presentation.xml" ContentType="${CT}presentationml.presentation.main+xml"/><Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="${CT}presentationml.slideMaster+xml"/><Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="${CT}presentationml.slideLayout+xml"/><Override PartName="/ppt/slideLayouts/slideLayout2.xml" ContentType="${CT}presentationml.slideLayout+xml"/><Override PartName="/ppt/theme/theme1.xml" ContentType="${CT}theme+xml"/><Override PartName="/ppt/presProps.xml" ContentType="${CT}presentationml.presProps+xml"/><Override PartName="/ppt/viewProps.xml" ContentType="${CT}presentationml.viewProps+xml"/><Override PartName="/ppt/tableStyles.xml" ContentType="${CT}presentationml.tableStyles+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/><Override PartName="/docProps/app.xml" ContentType="${CT}extended-properties+xml"/>${list(i=>`<Override PartName="/ppt/slides/slide${i}.xml" ContentType="${CT}presentationml.slide+xml"/>`)}${Array.from({length:pack.charts},(_,i)=>`<Override PartName="/ppt/charts/chart${i+1}.xml" ContentType="${CT}drawingml.chart+xml"/>`).join('')}</Types>`],
 ['_rels/.rels',rels([['rId1','officeDocument','ppt/presentation.xml'],['rId2','http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties','docProps/core.xml'],['rId3','extended-properties','docProps/app.xml']])],
 ['docProps/core.xml',HEAD+`<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>${title}</dc:title><dcterms:created xsi:type="dcterms:W3CDTF">${new Date().toISOString().slice(0,19)}Z</dcterms:created></cp:coreProperties>`],
 ['docProps/app.xml',HEAD+`<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Office PowerPoint</Application><Slides>${n}</Slides></Properties>`],
 ['ppt/presentation.xml',HEAD+`<p:presentation ${NS} saveSubsetFonts="1"><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:sldIdLst>${list(i=>`<p:sldId id="${255+i}" r:id="rId${i+5}"/>`)}</p:sldIdLst><p:sldSz cx="12192000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/>${em.length?`<p:embeddedFontLst>${em.map((x,i)=>`<p:embeddedFont><p:font typeface="${esc(x)}"/><p:regular r:id="rId${n+6+i}"/></p:embeddedFont>`).join('')}</p:embeddedFontLst>`:''}</p:presentation>`],
 ['ppt/_rels/presentation.xml.rels',rels([['rId1','slideMaster','slideMasters/slideMaster1.xml'],['rId2','presProps','presProps.xml'],['rId3','viewProps','viewProps.xml'],['rId4','theme','theme/theme1.xml'],['rId5','tableStyles','tableStyles.xml'],...Array.from({length:n},(_,i)=>['rId'+(i+6),'slide',`slides/slide${i+1}.xml`]),...em.map((_,i)=>['rId'+(n+6+i),'font',`fonts/font${i+1}.fntdata`])])],...ef.map(([z,b],i)=>[`ppt/fonts/font${i+1}.fntdata`,z,b]),
 ['ppt/presProps.xml',HEAD+`<p:presentationPr ${NS}/>`],['ppt/viewProps.xml',HEAD+`<p:viewPr ${NS}/>`],['ppt/tableStyles.xml',HEAD+'<a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"/>'],['ppt/theme/theme1.xml',theme(t)],
 ['ppt/slideMasters/slideMaster1.xml',HEAD+`<p:sldMaster ${NS}><p:cSld><p:bg><p:bgPr><a:solidFill><a:schemeClr val="bg1"/></a:solidFill><a:effectLst/></p:bgPr></p:bg><p:spTree>${TREE}${T}${B}</p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/><p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/><p:sldLayoutId id="2147483650" r:id="rId2"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle>${lv(3200,'mj')}</p:titleStyle><p:bodyStyle>${lv(2000,'mn')}</p:bodyStyle><p:otherStyle>${lv(1800,'mn')}</p:otherStyle></p:txStyles></p:sldMaster>`],
 ['ppt/slideMasters/_rels/slideMaster1.xml.rels',rels([['rId1','slideLayout','../slideLayouts/slideLayout1.xml'],['rId2','slideLayout','../slideLayouts/slideLayout2.xml'],['rId3','theme','../theme/theme1.xml']])],
 ...[['仅标题','titleOnly',T],['标题和正文','obj',T+B]].flatMap(([name,type,body],i)=>[[`ppt/slideLayouts/slideLayout${i+1}.xml`,HEAD+`<p:sldLayout ${NS} type="${type}" preserve="1"><p:cSld name="${name}"><p:spTree>${TREE}${body}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>`],[`ppt/slideLayouts/_rels/slideLayout${i+1}.xml.rels`,rels([['rId1','slideMaster','../slideMasters/slideMaster1.xml']])]]),
 ...out,...pack.files];
 return zip(f)};
window.exportDeckPPTX=async function(opt){const bytes=await buildPPTX(opt),url=URL.createObjectURL(new Blob([bytes],{type:CT+'presentationml.presentation'})),a=document.createElement('a');a.href=url;a.download=(opt.meta.download_name||opt.meta.title||'演示文稿').replace(/\.html?$/i,'')+'.pptx';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),60000)};
})();
