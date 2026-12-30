/* 下载 PPTX：把这一页写成 PowerPoint / WPS 的原生对象。不依赖任何库，断网可用。
   （1920×1080 画布，1px = 6350 EMU，1px 字号 = 0.5pt）
   - 每段字（data-edit）      → 文本框，能直接改；第一个 h2 是标题占位符；斜着、竖着的照原样
   - 细线、卡片底、边框        → 原生线条和形状
   - 水彩画、贴纸、带影子的画   → 透明底图片，一幅一张，能单独挪、删、换；照片是原图，换图不用重新裁
   - 纸底                     → 幻灯片背景
   - <i data-chart='…'>       → 原生图表（带内嵌表格，右键“编辑数据”）；data-n 标的是图表要代替的那些画，data-n="组-第几个" 的画拿去当柱子的填充 */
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
let scheme={};
const colorXML=(c,op=1)=>{const a=Math.round(c.a*op*100000),al=a<99500?`<a:alpha val="${a}"/>`:'',s=scheme[c.hex];return s?`<a:schemeClr val="${s}">${al}</a:schemeClr>`:`<a:srgbClr val="${c.hex}">${al}</a:srgbClr>`};
const fill=(c,op)=>c?`<a:solidFill>${colorXML(c,op)}</a:solidFill>`:'<a:noFill/>';
const line=(c,w,op,dash,cap)=>c&&w>0?`<a:ln w="${E(w)}"${cap==='round'?' cap="rnd"':''}>${fill(c,op)}${dash?'<a:prstDash val="dash"/>':''}${cap==='round'?'<a:round/>':''}</a:ln>`:'<a:ln><a:noFill/></a:ln>';

/* ---------- 动效：网页上的入场动效（data-m）换成 PPT 自带的动画，翻到这一页自动播 ---------- */
const ease=t=>{let a=0,b=1,m=.5;for(let i=0;i<24;i++){m=(a+b)/2;const x=3*(1-m)**2*m*.2+3*(1-m)*m*m*.2+m**3;x<t?a=m:b=m}return t<=0?0:t>=1?1:3*(1-m)**2*m*.8+3*(1-m)*m*m*1+m**3};
const when=(p,E)=>{let a=0,b=1;for(let i=0;i<20;i++){const m=(a+b)/2;E(m)<p?a=m:b=m}return (a+b)/2};
/* 一帧画面：位移、缩放、转角、透明度 */
function frame(F,p){const O=F.map((f,i)=>f.offset??i/(F.length-1));let i=0;while(i<F.length-2&&p>O[i+1])i++;const u=Math.max(0,Math.min(1,(p-O[i])/(O[i+1]-O[i]||1))),A=F[i],B=F[i+1],mix=(a,b)=>a+(b-a)*u,two=(v,d)=>{const s=String(v??d).split(' ').map(parseFloat);return[s[0],s[1]??(d===1?s[0]:0)]},t=[two(A.translate,0),two(B.translate,0)],s=[two(A.scale,1),two(B.scale,1)];
 return{x:mix(t[0][0],t[1][0]),y:mix(t[0][1],t[1][1]),sx:mix(s[0][0],s[1][0]),sy:mix(s[0][1],s[1][1]),r:mix(parseFloat(A.rotate)||0,parseFloat(B.rotate)||0)}}
class Motion{
 constructor(slide){this.s=slide;this.list=[]}
 /* 元素（或它外面一层）写的动效；一层套一层时，等外面那层也开始了才动 */
 of(el){const K=window.deckMoves||{};let e=el.closest('[data-m]'),kind,late=0;const root=this.s.root,own=e&&root.contains(e)?e:null;for(;e&&root.contains(e);e=e.parentElement?.closest('[data-m]')){const [k,d]=e.dataset.m.split(' ');kind=kind||k;late=Math.max(late,+d||0)}
  if(!own){const S=[...el.querySelectorAll?.('[data-m]')||[]].map(x=>+x.dataset.m.split(' ')[1]||0);return S.length&&el.tagName.toLowerCase()==='svg'?{kind:'fade',delay:Math.min(...S),el}:null}
  return K[kind]?{kind,delay:late,el:own}:null}
 /* 动效的支点，换到页面上的位置 */
 pivot(e){const s=this.s,o=getComputedStyle(e).transformOrigin.split(' ').map(parseFloat),b=e.getBoundingClientRect?s.box(e.getBoundingClientRect()):{x:0,y:0},m=e.parentElement&&e!==s.root?s.mat(e.parentElement):I;return pt(m,b.x+(o[0]||0),b.y+(o[1]||0))}
 add(xml,el){const id=+xml.match(/<p:cNvPr id="(\d+)"/)?.[1],q=xml.match(/<a:off x="(-?\d+)" y="(-?\d+)"\/><a:ext cx="(\d+)" cy="(\d+)"/)||xml.match(/<a:off x="(-?\d+)" y="(-?\d+)"\/>\s*<a:ext cx="(\d+)" cy="(\d+)"/),chart=xml.startsWith('<p:graphicFrame');if(!id||!q)return;let m=this.of(el);
  const b={x:q[1]/6350,y:q[2]/6350,w:q[3]/6350,h:q[4]/6350},text=/<a:t>/.test(xml);
  if(chart){const d=JSON.parse(el.dataset.chart),all=[...this.s.root.querySelectorAll('[data-n][data-m],[data-n] [data-m]')].concat([...this.s.root.querySelectorAll('[data-n]')].map(e=>e.closest('[data-m]')).filter(Boolean)).map(e=>+e.dataset.m.split(' ')[1]||0);return this.list.push({id,b,chart:d.kind,delay:all.length?Math.min(...all):300})}
  if(m)this.list.push({id,b,text,pic:xml.startsWith('<p:pic'),...m})}
 xml(){
  if(!this.list.length)return'';const K=window.deckMoves;let n=2;const id=()=>++n,tgt=i=>`<p:tgtEl><p:spTgt spid="${i}"/></p:tgtEl>`,ms=v=>Math.max(1,Math.round(v)),f=v=>String(+v.toFixed(5));
  const show=i=>`<p:set><p:cBhvr><p:cTn id="${id()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>${tgt(i)}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>`;
  const eff=(i,filter,dur)=>`<p:animEffect transition="in" filter="${filter}"><p:cBhvr><p:cTn id="${id()}" dur="${ms(dur)}"/>${tgt(i)}</p:cBhvr></p:animEffect>`;
  const run=(i,attr,dur,V,num)=>V.every(v=>v[1]===V.at(-1)[1])?'':`<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="${id()}" dur="${ms(dur)}" fill="hold"/>${tgt(i)}<p:attrNameLst><p:attrName>${attr}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst>${V.map(([t,v])=>`<p:tav tm="${Math.round(t*100000)}"><p:val>${num?`<p:fltVal val="${v}"/>`:`<p:strVal val="${v}"/>`}</p:val></p:tav>`).join('')}</p:tavLst></p:anim>`;
  const out=[],build=[];
  const one=(q,preset,sub,delay,make)=>{const g=q.pic?'':' grpId="0"',me=id();out.push({delay,make:first=>`<p:par><p:cTn id="${me}" presetID="${preset}" presetClass="entr" presetSubtype="${sub}" fill="hold"${g} nodeType="withEffect"><p:stCondLst><p:cond delay="${ms(delay)-1}"/></p:stCondLst><p:childTnLst>${make}</p:childTnLst></p:cTn></p:par>`});if(q.chart)build.push(`<p:bldGraphic spid="${q.id}" grpId="0"><p:bldAsOne/></p:bldGraphic>`);else if(!q.pic)build.push(`<p:bldP spid="${q.id}" grpId="0"${q.text?'':' animBg="1"'}/>`)};
  for(const q of this.list){
   if(q.chart){const [p,sub,fl]={col:[22,4,'wipe(down)'],bar:[22,8,'wipe(left)'],ring:[21,1,'wheel(1)'],steps:[22,8,'wipe(left)']}[q.chart]||[10,0,'fade'];one(q,p,sub,q.delay,show(q.id)+eff(q.id,fl,1200));continue}
   const [F,dur]=K[q.kind],E1=q.kind==='swing'?t=>t<.5?2*t*t:1-2*(1-t)**2:ease,clip=F[0].clipPath;
   if(clip){      /* 展开：外面一整块一起展开时，里面每一件按自己的位置先后露出来 */
    const v=clip.match(/inset\(([^)]*)\)/)[1].split(' ').map(parseFloat),[sub,fl,h]=v[0]>0?[4,'wipe(down)',0]:v[2]>0?[1,'wipe(up)',0]:v[1]>0?[8,'wipe(left)',1]:[2,'wipe(right)',1],B=this.s.box(q.el.getBoundingClientRect()),a=h?B.x:B.y,w=h?B.w:B.h,lo=h?q.b.x:q.b.y,hi=lo+(h?q.b.w:q.b.h),c=v=>Math.max(0,Math.min(1,v));let p0=c((lo-a)/w),p1=c((hi-a)/w);if(sub===4||sub===2)[p0,p1]=[1-p1,1-p0];
    const t0=when(p0,E1),t1=p1>.995?.72:when(p1,E1);one(q,22,sub,q.delay+t0*dur,show(q.id)+eff(q.id,fl,Math.max(160,(t1-t0)*dur)));continue}
   const move=F.some(f=>f.translate||f.scale||f.rotate);if(!move){one(q,10,0,q.delay,show(q.id)+eff(q.id,'fade',dur*.7));continue}
   const P=this.pivot(q.el),cx=q.b.x+q.b.w/2,cy=q.b.y+q.b.h/2,T=[...new Set([0,.05,.11,.18,.27,.4,.6,1,...F.filter(f=>f.offset).map(f=>+when(f.offset,E1).toFixed(3))])].sort((a,b)=>a-b);
   const S=T.map(t=>{const s=frame(F,E1(t)),r=s.r*R2,dx=(cx-P.x)*s.sx,dy=(cy-P.y)*s.sy;return{t,x:P.x+dx*Math.cos(r)-dy*Math.sin(r)+s.x-cx,y:P.y+dx*Math.sin(r)+dy*Math.cos(r)+s.y-cy,sx:s.sx,sy:s.sy,r:s.r}}),near=(v,e)=>Math.abs(v)<e?0:v,str=(k,get,e)=>S.map(s=>{const v=near(get(s),e);return[s.t,v?`#${k}${v>0?'+':'-'}${f(Math.abs(v))}`:`#${k}`]}),mul=(k,get)=>S.map(s=>[s.t,Math.abs(get(s)-1)<.0008?`#${k}`:`#${k}*${f(get(s))}`]);
   const spin=F.some(f=>f.rotate),zoom=F.some(f=>f.scale);
   /* 没有淡入的（多米诺立着等、火车停在远处）：一翻页就在起点等着，轮到它再动 */
   let wait=q.delay,len=dur;if(F[0].opacity===undefined&&wait>0){len=wait+dur;for(const s of S)s.t=(wait+s.t*dur)/len;S.unshift({...S[0],t:0});wait=0}
   one(q,spin?49:zoom?53:42,0,wait,show(q.id)+(F[0].opacity===0?eff(q.id,'fade',Math.min(420,dur*.45)):'')+run(q.id,'ppt_w',len,mul('ppt_w',s=>s.sx))+run(q.id,'ppt_h',len,mul('ppt_h',s=>s.sy))+run(q.id,'ppt_x',len,str('ppt_x',s=>s.x/W,.0001))+run(q.id,'ppt_y',len,str('ppt_y',s=>s.y/H,.0001))+(spin?run(q.id,'style.rotation',len,S.map(s=>[s.t,f(near(s.r,.01))]),true):''))}
  out.sort((a,b)=>a.delay-b.delay);const a=++n,b=++n;
  return `<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst><p:par><p:cTn id="${a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst><p:par><p:cTn id="${b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>${out.map(o=>o.make()).join('')}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>${build.length?`<p:bldLst>${build.join('')}</p:bldLst>`:''}</p:timing>`}
}
/* ---------- 字体：网页里的字体名 → PPTX 里嵌的字体名 ---------- */
const LG=(document.documentElement.lang||'zh').startsWith('en')?'en-US':'zh-CN',KAI='Warm Kai',HAND='Warm Hand',TYPE='Warm Type',BODY=LG==='en-US'?'Warm Sans':KAI;
const used=new Set();
function face(fam,w=400){const f=String(fam).split(',')[0].replace(/["']/g,'').trim(),n=f==='WarmHand'?(+w>=550?HAND+' Semi':+w>=450?HAND+' Medium':HAND):f==='WarmCJK'?KAI:f==='WarmType'?TYPE:'Warm Sans';used.add(n);return n}
const typeface=n=>`<a:latin typeface="${n===BODY?'+mn-lt':n}"/><a:ea typeface="${BODY===KAI?'+mn-ea':KAI}"/>`;

/* ---------- 位置：先把所有旋转、翻面关掉量一遍，再把每一层的变换按顺序乘回去 ---------- */
const I=new DOMMatrix(),R2=Math.PI/180;
const turn=m=>({a:Math.atan2(m.b,m.a),s:Math.hypot(m.a,m.b),flip:m.a*m.d-m.b*m.c<0}),plain=m=>Math.abs(m.b)<.0005&&Math.abs(m.c)<.0005&&m.a>0;
const pt=(m,x,y)=>({x:m.a*x+m.c*y+m.e,y:m.b*x+m.d*y+m.f});
const round=(b,r,cs)=>{const v=['TopLeft','TopRight','BottomRight','BottomLeft'].map(k=>parseFloat(cs[`border${k}Radius`])||0);return v.reduce((a,x)=>a+x,0)/4*(/%/.test(cs.borderTopLeftRadius)?Math.min(b.w,b.h)/100:1)};
const shadowOf=s=>{const m=s&&s!=='none'&&!/inset/.test(s)&&s.match(/^(rgba?\([^)]+\)) (-?[\d.]+)px (-?[\d.]+)px ([\d.]+)px (-?[\d.]+)px$/);if(!m)return null;const c=rgba(m[1]),x=+m[2],y=+m[3];return c?{c,x,y,blur:+m[4]}:null};
const effect=s=>s?`<a:effectLst><a:outerShdw blurRad="${E(s.blur)}" dist="${E(Math.hypot(s.x,s.y))}" dir="${Math.round((Math.atan2(s.y,s.x)/R2+360)%360*60000)}" algn="ctr" rotWithShape="0">${colorXML(s.c)}</a:outerShdw></a:effectLst>`:'';

/* ---------- 画：把这一件东西连同它外面的壳（旋转、裁切、投影）单独画一遍，得到和网页一样的透明底图片 ---------- */
let sheetCSS='';
/* 导出用的字体放在 #pptx-fonts 里，不写成网页字体：不拖慢翻页和 PDF */
const packed=()=>JSON.parse(document.getElementById('pptx-fonts')?.textContent||'{}');
const css=()=>[...document.querySelectorAll('style')].map(s=>s.textContent).join('\n');
const fontURL=(all,n)=>all.match(new RegExp(`@font-face\\s*\\{[^{}]*?font-family:\\s*["']?${n}["']?\\s*;[^{}]*?url\\(["']?([^"')]+)`))?.[1];
function styles(){sheetCSS=css().replace(/@font-face\s*\{[^}]*\}/g,'').replace(/&/g,'&amp;').replace(/</g,'&lt;')}
/* 水彩填在字里的大字要画成图：把它用的那款字体一起带上（中文用小一些的导出字体） */
function inkFace(e){const t=e.querySelector('[data-edit]')||e,n=getComputedStyle(t).fontFamily.split(',')[0].trim().replace(/["']/g,''),all=css(),u=n==='WarmCJK'&&packed()[KAI]||fontURL(all,n);if(!u)return'';const w=all.match(new RegExp(`@font-face\\s*\\{[^{}]*?font-family:\\s*["']?${n}["']?\\s*;[^{}]*?(font-weight:[^;}]+)`))?.[1];return`@font-face{font-family:${n};src:url(${u})${w?';'+w:''}}`}
const REF=/url\(\s*["']?#([^"')]+)["']?\s*\)/g;
function refs(node){const out=new Set();for(const e of [node,...node.querySelectorAll('*')])for(const a of e.attributes||[]){for(const m of a.value.matchAll(REF))out.add(m[1]);if(/(^|:)href$/.test(a.name)&&a.value[0]==='#')out.add(a.value.slice(1))}return out}
const SVGNS='http://www.w3.org/2000/svg';
async function paint(src,b,k){
 const im=new Image();im.src=src(b,k);await im.decode();const c=document.createElement('canvas');c.width=Math.max(1,Math.round(b.w*k));c.height=Math.max(1,Math.round(b.h*k));c.getContext('2d',{willReadFrequently:true}).drawImage(im,0,0,c.width,c.height);return c}
/* 有颜色的范围 */
function inkBox(c,floor=2){const w=c.width,h=c.height,d=new Uint32Array(c.getContext('2d').getImageData(0,0,w,h).data.buffer);let x0=w,y0=h,x1=-1,y1=-1,solid=true;
 for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i++){const a=d[i]>>>24;if(a<250)solid=false;if(a>floor){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}}
 return x1<0?null:{x:x0,y:y0,w:x1-x0+1,h:y1-y0+1,solid}}

/* 透明底图片压成 256 色 PNG（带抖动）：水彩的纸纹让普通 PNG 很大，这样只有三四成大小，肉眼看不出差别 */
const HI=new Uint32Array(1<<20),HS=[0,1,2,3].map(()=>new Float64Array(1<<20)),LUT=new Int16Array(1<<20);
async function png8(c){
 const w=c.width,h=c.height,d=c.getContext('2d').getImageData(0,0,w,h).data,n=w*h,P=new Float32Array(n*4);HI.fill(0);for(const s of HS)s.fill(0);LUT.fill(-1);
 for(let i=0,j=0;i<n;i++,j+=4){const a=d[j+3];if(!a)continue;const k=a/255,r=P[j]=d[j]*k,g=P[j+1]=d[j+1]*k,b=P[j+2]=d[j+2]*k;P[j+3]=a;const q=r>>3<<15|g>>3<<10|b>>3<<5|a>>3;HI[q]++;HS[0][q]+=r;HS[1][q]+=g;HS[2][q]+=b;HS[3][q]+=a}
 const B=[];for(let q=0;q<HI.length;q++)if(HI[q])B.push({n:HI[q],v:HS.map(s=>s[q]/HI[q])});
 const stat=L=>{const m=[0,0,0,0],e=[0,0,0,0];let t=0;for(const b of L){const f=Math.sqrt(b.n);t+=f;for(let k=0;k<4;k++)m[k]+=b.v[k]*f}for(let k=0;k<4;k++)m[k]/=t;for(const b of L){const f=Math.sqrt(b.n);for(let k=0;k<4;k++)e[k]+=(b.v[k]-m[k])**2*f}const ax=e.indexOf(Math.max(...e));return{L,m,ax,cost:L.length>1?e[ax]:0}};
 const box=[stat(B)];while(box.length<255){let i=0;for(let j=1;j<box.length;j++)if(box[j].cost>box[i].cost)i=j;const x=box[i];if(x.cost<=0)break;const lo=[],hi=[];for(const b of x.L)(b.v[x.ax]<=x.m[x.ax]?lo:hi).push(b);if(!lo.length||!hi.length){x.cost=0;continue}box[i]=stat(lo);box.push(stat(hi))}
 const pal=box.map(x=>{const t=x.L.reduce((a,b)=>a+b.n,0);return[0,1,2,3].map(k=>x.L.reduce((a,b)=>a+b.v[k]*b.n,0)/t)}),N=pal.length,F=new Float32Array(N*4);pal.forEach((p,i)=>F.set(p,i*4));
 const near=(r,g,b,a)=>{let m=1e9,z=0;for(let i=0,j=0;i<N;i++,j+=4){const x=F[j]-r,y=F[j+1]-g,u=F[j+2]-b,v=F[j+3]-a,e=x*x+y*y+u*u+v*v;if(e<m){m=e;z=i}}return z};
 const out=new Uint8Array((w+1)*h),clip=v=>v<0?0:v>255?255:v;
 for(let y=0;y<h;y++){const back=y&1,s=back?-1:1;for(let t=0;t<w;t++){const x=back?w-1-t:t,i=y*w+x,j=i*4;if(!d[j+3])continue;const r=clip(P[j]),g=clip(P[j+1]),b=clip(P[j+2]),a=clip(P[j+3]),q=r>>3<<15|g>>3<<10|b>>3<<5|a>>3;let z=LUT[q];if(z<0)z=LUT[q]=near((q>>15&31)*8+4,(q>>10&31)*8+4,(q>>5&31)*8+4,(q&31)*8+4);out[y*(w+1)+x+1]=z+1;
   for(let k=0;k<4;k++){const e=([r,g,b,a][k]-F[z*4+k])*.8;if(e>-.3&&e<.3)continue;const nx=x+s;if(nx>=0&&nx<w&&d[j+s*4+3])P[j+s*4+k]+=e*.4375;if(y+1<h){const v=j+w*4;if(d[v+3])P[v+k]+=e*.3125;if(x>0&&d[v-1])P[v-4+k]+=e*(back?.0625:.1875);if(x+1<w&&d[v+7])P[v+4+k]+=e*(back?.1875:.0625)}}}}
 const PL=new Uint8Array((N+1)*3),TR=new Uint8Array(N+1);pal.forEach((p,i)=>{const a=p[3]||1;for(let k=0;k<3;k++)PL[i*3+3+k]=Math.min(255,Math.round(p[k]*255/a));TR[i+1]=Math.round(p[3])});
 const z=new Uint8Array(await new Response(new Blob([out]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer()),part=(t,b)=>{const o=new Uint8Array(b.length+12),v=new DataView(o.buffer);v.setUint32(0,b.length);o.set(enc.encode(t),4);o.set(b,8);v.setUint32(b.length+8,crc(o.subarray(4,b.length+8)));return o},H8=new Uint8Array(13),v=new DataView(H8.buffer);v.setUint32(0,w);v.setUint32(4,h);H8.set([8,3,0,0,0],8);
 return new Blob([new Uint8Array([137,80,78,71,13,10,26,10]),part('IHDR',H8),part('PLTE',PL),part('tRNS',TR),part('IDAT',z),part('IEND',new Uint8Array(0))],{type:'image/png'})}

const UP=Object.fromEntries([...'，、。：；！？（）「」—'].map((c,i)=>[c,[...'︐︑︒︓︔︕︖︵︶﹁﹂︱'][i]]));
class Slide{
 constructor(pack,root,pure){this.pack=pack;this.root=root;this.pure=pure;this.o=root.getBoundingClientRect();this.k=W/this.o.width;this.xml=[];this.rels=[];this.id=1;this.titled=false;this.M=new Map()}
 nid(n,alt){return `<p:cNvPr id="${++this.id}" name="${esc(n)} ${this.id}"${alt?` descr="${esc(alt)}"`:''}/>`}
 rel(type,target){const old=this.rels.find(r=>r[1]===type&&r[2]===target);if(old)return old[0];const id='rId'+(this.rels.length+2);this.rels.push([id,type,target]);return id}
 box(r){return{x:(r.left-this.o.left)*this.k,y:(r.top-this.o.top)*this.k,w:r.width*this.k,h:r.height*this.k}}
 /* 关掉旋转之前先记下每一层自己的变换；关掉以后再量它的位置，合成一个总的 */
 still(){
  const L=[];for(const e of this.root.querySelectorAll('*')){if(e.ownerSVGElement)continue;const cs=getComputedStyle(e);if(cs.transform!=='none')L.push([e,new DOMMatrix(cs.transform),cs.transformOrigin.split(' ').map(parseFloat)])}
  for(const [e] of L){e.style.setProperty('transition','none','important');e.style.setProperty('transform','none','important')}
  for(const [e,m,o] of L){const b=this.box(e.getBoundingClientRect()),x=b.x+o[0],y=b.y+o[1];this.M.set(e,I.translate(x,y).multiply(m).translate(-x,-y))}}
 mat(el){let m=I;for(let e=el;e&&e!==this.root;e=e.parentElement){const t=this.M.get(e);if(t)m=t.multiply(m)}return m}
 xfrm(b,m=I,tag='a',attr=''){const t=turn(m),c=pt(m,b.x+b.w/2,b.y+b.h/2),w=b.w*t.s,h=b.h*t.s;let a=t.a;if(t.flip){attr+=' flipH="1"';a+=Math.PI}
  const r=Math.round(((a/R2)%360+360)%360*60000)%21600000;return `<${tag}:xfrm${r?` rot="${r}"`:''}${attr}><a:off x="${E(c.x-w/2)}" y="${E(c.y-h/2)}"/><a:ext cx="${Math.max(0,E(w))}" cy="${Math.max(0,E(h))}"/></${tag}:xfrm>`}
 /* 圆角：正圆才用椭圆，药丸形用圆角矩形 */
 corner(b,r){const q=Math.min(b.w,b.h)/2;return r>=q*.98&&r>0&&Math.abs(b.w-b.h)<q*.06?'<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom>':r>.5?`<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val ${Math.round(Math.min(r,q)/(q*2)*100000)}"/></a:avLst></a:prstGeom>`:'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'}
 rect(b,f,l,r,m,name,ef=''){this.xml.push(`<p:sp><p:nvSpPr>${this.nid(name)}<p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr>${this.xfrm(b,m)}${this.corner(b,r)}${f}${l}${ef}</p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="${LG}"/></a:p></p:txBody></p:sp>`)}

 /* ---- 字 ---- */
 runXML(text,cs,op,k=1){const px=parseFloat(cs.fontSize)*k,ls=(parseFloat(cs.letterSpacing)||0)*k;
  return `<a:r><a:rPr lang="${LG}" altLang="${LG==='zh-CN'?'en-US':'zh-CN'}" sz="${Math.round(px*50)}" b="0"${ls?` spc="${Math.round(ls*50)}"`:''} dirty="0">${fill(rgba(cs.__c||cs.color)||{hex:'000000',a:1},op)}${typeface(face(cs.fontFamily,cs.fontWeight))}</a:rPr><a:t>${esc(text)}</a:t></a:r>`}
 lines(el){const out=[[]],walk=n=>{for(const c of n.childNodes){if(c.nodeType===3){const t=c.nodeValue.replace(/[ \t\r\n]+/g,' ');if(t&&!(t===' '&&!out.at(-1).length))out.at(-1).push({t,cs:getComputedStyle(n)})}else if(c.nodeType===1){if(c.tagName==='BR')out.push([]);else if(getComputedStyle(c).display!=='none'){if(/^(DIV|P)$/.test(c.tagName)&&out.at(-1).length)out.push([]);walk(c)}}}};walk(el);
  for(const r of out)if(r.length){r[0].t=r[0].t.replace(/^ /,'');r.at(-1).t=r.at(-1).t.replace(/ $/,'')}while(out.length>1&&!out.at(-1).length)out.pop();return out}
 tbox(b,m,body,{title,wrap,anchor='t',name='文字',vert}){this.xml.push(`<p:sp><p:nvSpPr>${this.nid(title?'标题':name)}<p:cNvSpPr${title?'':' txBox="1"'}/><p:nvPr>${title?'<p:ph type="title"/>':''}</p:nvPr></p:nvSpPr><p:spPr>${this.xfrm(b,m)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr${vert?` vert="${vert}"`:''} wrap="${wrap?'square':'none'}" lIns="0" tIns="0" rIns="0" bIns="0" anchor="${anchor}"><a:noAutofit/></a:bodyPr><a:lstStyle/>${body}</p:txBody></p:sp>`)}
 text(el,op){
  if(!el.textContent.trim())return;const cs=getComputedStyle(el),m=this.mat(el),k=turn(m).s,title=!this.titled&&/^H[12]$/.test(el.tagName);if(title)this.titled=true;
  if(cs.writingMode.startsWith('vertical'))return this.vertical(el,cs,m,k,op,title);
  const fs=parseFloat(cs.fontSize),lh=parseFloat(cs.lineHeight)||fs*1.3,al={center:'ctr',right:'r',end:'r'}[cs.textAlign]||'l',L=this.lines(el),n=L.length,b=this.box(el.getBoundingClientRect()),range=document.createRange();range.selectNodeContents(el);const ink=Math.max(0,...[...range.getClientRects()].map(r=>r.width*this.k));
  /* 每行在哪儿断，网页里已经定好了，照着断。一行没占满的允许折行，改字时不会冲出去；快占满的不折行，免得换了字体把最后一个字挤到下一行 */
  const p=`<a:pPr algn="${al}">${n>1?`<a:lnSpc><a:spcPts val="${Math.round(lh*k*50)}"/></a:lnSpc>`:'<a:lnSpc><a:spcPct val="100000"/></a:lnSpc>'}<a:spcBef><a:spcPts val="0"/></a:spcBef><a:buNone/></a:pPr>`;
  const body=`<a:p>${p}${L.map(r=>r.filter(x=>x.t).map(x=>this.runXML(x.t,x.cs,op,k)).join('')).join(`<a:br><a:rPr lang="${LG}" sz="${Math.round(fs*k*50)}"/></a:br>`)}</a:p>`;
  if(n===1){const h=Math.max(lh,fs*1.34);b.y+=(b.h-h)/2;b.h=h}else b.h=Math.max(b.h,n*lh);      /* 框比字矮时，有的软件会把字往下推 */
  const wrap=ink<b.w*.9;if(!wrap&&ink*1.03>b.w){const add=ink*1.03+4-b.w;b.x-=al==='ctr'?add/2:al==='r'?add:0;b.w+=add}
  this.tbox(b,m,body,{title,wrap,anchor:n>1?'t':'ctr'})}
 /* 竖排：内嵌字体没有竖排信息，WPS 的竖排文本框会让汉字躺倒，所以汉字一列一个文本框、一行一个字；西文整行转 90 度 */
 vertical(el,cs,m,k,op,title){const cols=new Map(),w=document.createTreeWalker(el,4),r=document.createRange();let n;
  while(n=w.nextNode())for(let i=0;i<n.length;i++){if(!n.data[i].trim()&&!cols.size)continue;r.setStart(n,i);r.setEnd(n,i+1);const q=this.box(r.getBoundingClientRect());if(!q.w&&!q.h)continue;const key=[...cols.keys()].find(x=>Math.abs(x-q.x-q.w/2)<8)??q.x+q.w/2;if(!cols.has(key))cols.set(key,[]);cols.get(key).push({t:n.data[i],...q,cs:getComputedStyle(n.parentElement)})}
  const fs=parseFloat(cs.fontSize);[...cols].forEach(([x,C],i)=>{const y0=Math.min(...C.map(c=>c.y)),y1=Math.max(...C.map(c=>c.y+c.h)),t=title&&!i;
   if(/[\u3400-\u9fff]/.test(C.map(c=>c.t).join(''))){const pitch=C.length>1?(C.at(-1).y-C[0].y)/(C.length-1):fs*1.1,cs2={fontSize:cs.fontSize,color:cs.color,fontFamily:cs.fontFamily,fontWeight:cs.fontWeight};
    this.tbox({x:x-fs*.6,y:y0,w:fs*1.2,h:pitch*C.length},m,C.map(c=>({t:UP[c.t]||c.t})).map(c=>`<a:p><a:pPr algn="ctr"><a:lnSpc><a:spcPts val="${Math.round(pitch*k*50)}"/></a:lnSpc><a:buNone/></a:pPr>${this.runXML(c.t,cs2,op,k)}</a:p>`).join(''),{title:t,wrap:true,name:'竖排文字'})}
else{const len=y1-y0,cy=(y0+y1)/2,h=fs*1.3,q=m.multiply(I.translate(x,cy).rotate(90).translate(-x,-cy));this.tbox({x:x-len/2,y:cy-h/2,w:len,h},q,`<a:p><a:pPr algn="ctr"><a:buNone/></a:pPr>${this.runXML(C.map(c=>c.t).join('').trim(),cs,op,k)}</a:p>`,{title:t,wrap:false,anchor:'ctr',name:'竖排文字'})}})}

 /* ---- 简单的线条、形状 ---- */
 shapes(svg){if(svg.querySelector('image,use,foreignObject,mask,clipPath,filter,pattern,linearGradient,radialGradient,[filter],[mask],[clip-path],text'))return null;const S=[...svg.querySelectorAll('rect,line,circle,ellipse,polygon,polyline,path')].filter(n=>!n.closest('defs'));return S.length&&S.length<=10&&!/url\(/.test(svg.innerHTML)&&S.every(n=>!/[^MLHVCSQTAZmlhvcsqtaz\d\s.,e+-]/.test(n.getAttribute('d')||''))?S:null}
 geom(n){const v=a=>n[a].baseVal.value,q=.5522847,arc=(cx,cy,rx,ry)=>[['M',cx+rx,cy],['C',cx+rx,cy+ry*q,cx+rx*q,cy+ry,cx,cy+ry],['C',cx-rx*q,cy+ry,cx-rx,cy+ry*q,cx-rx,cy],['C',cx-rx,cy-ry*q,cx-rx*q,cy-ry,cx,cy-ry],['C',cx+rx*q,cy-ry,cx+rx,cy-ry*q,cx+rx,cy],['Z']];
  switch(n.tagName){case'path':return pathAbs(n.getAttribute('d'));case'line':return[['M',v('x1'),v('y1')],['L',v('x2'),v('y2')]];case'circle':return arc(v('cx'),v('cy'),v('r'),v('r'));case'ellipse':return arc(v('cx'),v('cy'),v('rx'),v('ry'));
   case'rect':{const x=v('x'),y=v('y'),w=v('width'),h=v('height');return[['M',x,y],['L',x+w,y],['L',x+w,y+h],['L',x,y+h],['Z']]}default:return[...n.points].map((p,i)=>[i?'L':'M',p.x,p.y]).concat(n.tagName==='polygon'?[['Z']]:[])}}
 vector(svg,S,op){const M=this.mat(svg),made=[];
  for(const n of S){const cs=getComputedStyle(n);if(cs.display==='none'||cs.visibility==='hidden')continue;let o=op;for(let e=n;e&&e!==svg;e=e.parentElement)o*=+getComputedStyle(e).opacity;
   const c=n.getScreenCTM(),m=M.multiply(new DOMMatrix([c.a*this.k,c.b*this.k,c.c*this.k,c.d*this.k,(c.e-this.o.left)*this.k,(c.f-this.o.top)*this.k])),sc=Math.sqrt(Math.abs(m.a*m.d-m.b*m.c)),sw=parseFloat(cs.strokeWidth)*sc,f=rgba(cs.fill),st=rgba(cs.stroke);if(!f&&!(st&&sw>0))continue;
   const P=this.geom(n).map(s=>{const o=[s[0]];for(let i=1;i<s.length;i+=2)o.push(pt(m,s[i],s[i+1]));return o}),all=P.flatMap(s=>s.slice(1));if(!all.length)continue;
   const D=cs.strokeDasharray!=='none'&&cs.strokeDasharray.split(/[ ,]+/).map(parseFloat),w0=parseFloat(cs.strokeWidth),dash=D?D[0]<=w0*1.8?(D[1]??D[0])>=w0*2?'dot':'sysDot':D[0]<=w0*3.6&&(D[1]??D[0])<w0*2?'sysDash':'dash':'';
   /* 粗的点线、有洞的色块、二维码这类：各家软件画法不一，当画处理 */
   if(D&&sw>=4||f&&P.filter(s=>s[0]==='M').length>1||P.length>80)return null;
   const style=`${fill(f,o*+cs.fillOpacity)}${st&&sw>0?`<a:ln w="${E(sw)}"${cs.strokeLinecap==='round'&&!D?' cap="rnd"':''}>${fill(st,o*+cs.strokeOpacity)}${dash?`<a:prstDash val="${dash}"/>`:''}<a:round/></a:ln>`:'<a:ln><a:noFill/></a:ln>'}`,open=f?0:1,last=made.at(-1);
   /* 挨着的、颜色粗细都一样的，合成一条；不用“组合”，有的软件画不全 */
   if(open&&last?.style===style)last.P.push(...P);else made.push({style,open,P:[...P]})}
  return made}
 drawn(made){for(const {style,open,P} of made){const all=P.flatMap(s=>s.slice(1)),x0=Math.min(...all.map(p=>p.x)),y0=Math.min(...all.map(p=>p.y)),w=Math.max(...all.map(p=>p.x))-x0,h=Math.max(...all.map(p=>p.y))-y0,q=p=>`<a:pt x="${E(p.x-x0)}" y="${E(p.y-y0)}"/>`,tag={M:'moveTo',L:'lnTo',C:'cubicBezTo'};
  this.xml.push(`<p:sp><p:nvSpPr>${this.nid(open?'线条':'形状')}<p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="${E(x0)}" y="${E(y0)}"/><a:ext cx="${E(w)}" cy="${E(h)}"/></a:xfrm><a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="${E(w)}" h="${E(h)}"${open?' fill="none"':''}>${P.map(s=>s[0]==='Z'?'<a:close/>':`<a:${tag[s[0]]}>${s.slice(1).map(q).join('')}</a:${tag[s[0]]}>`).join('')}</a:path></a:pathLst></a:custGeom>${style}</p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="${LG}"/></a:p></p:txBody></p:sp>`)}}

 /* ---- 画 ---- */
 /* 只留下 keep 里的东西和它们外面的壳，整页其他东西都去掉 */
 shell(keep){const K=new Set(keep.map(e=>e.dataset.zxI)),up=new Set();for(const e of keep)for(let p=e.parentElement;p&&p!==this.root;p=p.parentElement)up.add(p.dataset.zxI);
  const copy=n=>{const out=n.cloneNode(false);for(const c of n.children){const i=c.dataset.zxI;if(K.has(i)){const d=c.cloneNode(true);for(const t of d.matches('[data-edit]')?[d]:this.ink(this.root.querySelector(`[data-zx-i="${i}"]`))?[]:d.querySelectorAll('[data-edit],svg text'))t.style.visibility='hidden';out.append(d)}else if(up.has(i)){const d=copy(c);d.style.background='none';d.style.borderColor='transparent';d.style.boxShadow='none';out.append(d)}}return out};
  const page=copy(this.pure);page.style.background='none';page.setAttribute('class',page.getAttribute('class')+' active');page.style.cssText+=';position:absolute;inset:0;width:1920px;height:1080px;visibility:visible;opacity:1;transform:none;translate:none;scale:none;border:0;box-shadow:none;overflow:visible';
  /* 图案、滤镜有时写在同一页别的画里：缺哪个补哪个 */
  const box=document.createElementNS(SVGNS,'svg');box.setAttribute('style','position:absolute;width:0;height:0');const have=new Set([...page.querySelectorAll('[id]')].map(e=>e.id));let todo=[...refs(page)];
  while(todo.length){const id=todo.pop();if(have.has(id))continue;have.add(id);const d=this.pure.querySelector('#'+CSS.escape(id));if(d){const c=d.cloneNode(true);box.append(c);for(const e of c.querySelectorAll('[id]'))have.add(e.id);todo.push(...refs(c))}}
  if(box.childNodes.length)page.prepend(box);
  const html=new XMLSerializer().serializeToString(page);
  return (b,k)=>'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="${SVGNS}" width="${Math.max(1,Math.round(b.w*k))}" height="${Math.max(1,Math.round(b.h*k))}" viewBox="${b.x} ${b.y} ${b.w} ${b.h}"><foreignObject x="0" y="0" width="1920" height="1080" style="overflow:visible"><div xmlns="http://www.w3.org/1999/xhtml" style="position:relative;width:1920px;height:1080px"><style>${keep.filter(e=>e.dataset.edit===undefined&&this.ink(e)).map(inkFace).join('')}${sheetCSS}</style>${html}</div></foreignObject></svg>`)}
 /* 先用小图找出画在哪儿，再把那一块画清楚 */
 async picture(els,tight){
  const src=this.shell(els),P=32,all={x:-P,y:-P,w:W+P*2,h:H+P*2},small=await paint(src,all,.25),q=inkBox(small,0);if(!q)return null;
  let b={x:q.x*4-P-6,y:q.y*4-P-6,w:q.w*4+12,h:q.h*4+12};const x1=Math.min(W+P,b.x+b.w),y1=Math.min(H+P,b.y+b.h);b.x=Math.max(-P,b.x);b.y=Math.max(-P,b.y);b.w=x1-b.x;b.h=y1-b.y;
  /* 大的画跟着页面走，不超出页边 */
  if(b.w*b.h>W*H*.5){const x2=Math.min(W,b.x+b.w),y2=Math.min(H,b.y+b.h);b.x=Math.max(0,b.x);b.y=Math.max(0,b.y);b.w=x2-b.x;b.h=y2-b.y}
  b={x:Math.floor(b.x),y:Math.floor(b.y),w:Math.ceil(b.w),h:Math.ceil(b.h)};const k=Math.max(1.34,Math.min(2,Math.sqrt(3.6e6/(b.w*b.h))));
  let c=await paint(src,b,k);const i=inkBox(c);if(!i)return null;
  if(tight||i.w<c.width-6||i.h<c.height-6){const d=document.createElement('canvas');d.width=i.w;d.height=i.h;d.getContext('2d').drawImage(c,-i.x,-i.y);b={x:b.x+i.x/k,y:b.y+i.y/k,w:i.w/k,h:i.h/k};c=d}
  return{c,b,solid:i.solid}}
 async art(els,name='水彩画'){const p=await this.picture(els);if(!p)return;const id=this.rel('image',await this.pack.addCanvas(p.c,p.solid)),alt=els.map(e=>e.getAttribute('aria-label')||e.querySelector?.('img[alt]:not([alt=""])')?.alt||e.alt||'').find(Boolean);
  this.xml.push(`<p:pic><p:nvPicPr>${this.nid(name,alt)}<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="${id}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>${this.xfrm(p.b)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>`)}
 /* 照片、没有特效的画：用原图，换图不变形 */
 async image(el,op){
  const b=this.box(el.getBoundingClientRect()),cs=getComputedStyle(el),iw=el.naturalWidth,ih=el.naturalHeight;let crop='';if(!iw||!ih||!b.w||!b.h)return;
  if(cs.objectFit==='contain'){const s=Math.min(b.w/iw,b.h/ih),w=iw*s,h=ih*s;b.x+=(b.w-w)/2;b.y+=(b.h-h)/2;b.w=w;b.h=h}
  if(cs.objectFit==='cover'){const s=Math.max(b.w/iw,b.h/ih),cx=1-b.w/(iw*s),cy=1-b.h/(ih*s),[px,py]=cs.objectPosition.split(' ').map(v=>/%/.test(v)?parseFloat(v)/100:.5),q=v=>Math.round(Math.max(0,v)*100000);if(cx>.0005||cy>.0005)crop=`<a:srcRect l="${q(cx*px)}" t="${q(cy*py)}" r="${q(cx*(1-px))}" b="${q(cy*(1-py))}"/>`}
  const r=round(b,0,getComputedStyle(el.closest('.wp-photo')||el)),t=turn(this.mat(el)),back=Math.abs(t.a)>2.4;let M=this.mat(el),id;
  /* 左右翻、倒过来的图：先把像素转好，有的软件不认翻转 */
  if(t.flip||back){const x=b.x+b.w/2,y=b.y+b.h/2,fx=t.flip?-1:1,k=Math.min(2,iw/b.w),c=document.createElement('canvas');c.width=Math.round(b.w*k);c.height=Math.round(b.h*k);const g=c.getContext('2d'),T=turn(M=M.multiply(I.translate(x,y).scale(fx,1).translate(-x,-y))),half=Math.abs(T.a)>2.4;if(half)M=M.multiply(I.translate(x,y).rotate(180).translate(-x,-y));
   g.translate(c.width/2,c.height/2);if(half)g.rotate(Math.PI);g.scale(fx,1);const s=cs.objectFit==='cover'?Math.max(b.w/iw,b.h/ih):0,w=(s?iw*s:b.w)*k,h=(s?ih*s:b.h)*k;g.drawImage(el,-w/2,-h/2,w,h);crop='';id=this.rel('image',await this.pack.addCanvas(c,!!el.closest('.wp-photo')))}
  else id=this.rel('image',await this.pack.addMedia(el.currentSrc||el.src,b.w*2));
  this.xml.push(`<p:pic><p:nvPicPr>${this.nid(el.closest('.wp-photo')?'照片':'水彩画',el.alt)}<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="${id}">${op<.995?`<a:alphaModFix amt="${Math.round(op*100000)}"/>`:''}</a:blip>${crop}<a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>${this.xfrm(b,M)}${this.corner(b,r)}</p:spPr></p:pic>`)}

 /* ---- 原生图表 ---- */
 async chart(el){
  const d=JSON.parse(el.dataset.chart),media=[],pics={};
  for(const n of this.root.querySelectorAll('svg[data-n]')){const key=n.dataset.n;if(!key)continue;const p=await this.picture([n],true);if(!p)continue;const t=await this.pack.addCanvas(p.c,p.solid);let j=media.indexOf(t);if(j<0)j=media.push(t)-1;pics[key]='rId'+(j+2)}
  const {xml,sheet,frame}=CHART[d.kind](d,pics),n=this.pack.addChart(xml,media,sheet),id=this.rel('chart',`../charts/chart${n}.xml`);
  this.xml.push(`<p:graphicFrame><p:nvGraphicFramePr>${this.nid('图表',(d.series?.[0]?.name||'')+' '+d.cats.join('、'))}<p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr>${this.xfrm(frame,I,'p')}<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:chart xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" r:id="${id}"/></a:graphicData></a:graphic></p:graphicFrame>`)}

 /* ---- 整页：按网页里谁压着谁的顺序排好，再一件一件写 ---- */
 order(root,op=1){const L=[];let k=0;const rec=el=>{for(const c of el.children){const cs=getComputedStyle(c);if(c.dataset.chart){L.push({z:2,lay:1,k:k++,el:c,op,cs,chart:true});continue}if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0||c.dataset.pptx==='skip')continue;
   const atom=c instanceof SVGSVGElement||c.tagName==='IMG'||c.dataset.edit!==undefined,pos=cs.position!=='static',group=!atom&&this.group(c,cs),ctx=atom||group||pos&&cs.zIndex!=='auto'||+cs.opacity<1||this.M.has(c),z=pos&&cs.zIndex!=='auto'?+cs.zIndex:0;
   L.push({z,lay:pos||ctx?1:0,k:k++,el:c,op:op*+cs.opacity,cs,atom,group,ctx});if(!ctx)rec(c)}};rec(root);
  L.sort((a,b)=>a.z-b.z||a.lay-b.lay||a.k-b.k);return L.flatMap(q=>q.ctx&&!q.atom&&!q.group?[q,...this.order(q.el,q.op)]:[q])}
 ink(el){const c=getComputedStyle(el);return (c.webkitBackgroundClip||c.backgroundClip)==='text'}
 /* 整组有投影、或者被外框裁掉一部分的：里面的画要合在一起画，字单独拿出来 */
 group(el,cs){if(this.ink(el))return true;const f=cs.filter;if(f!=='none'&&!/^drop-shadow\(rgba\(0, 0, 0, 0\) 0px 0px 0px\)$/.test(f))return true;if(/url|gradient/.test(cs.backgroundImage)||/inset/.test(cs.boxShadow)||/, rgba?\(/.test(cs.boxShadow))return true;return cs.overflow!=='visible'&&el.children.length>0&&!el.matches('.wp-photo')}
 plain(el){const cs=getComputedStyle(el),b=this.box(el.getBoundingClientRect()),bg=rgba(cs.backgroundColor),w=parseFloat(cs.borderTopWidth),c=cs.borderTopStyle!=='none'&&w>0?rgba(cs.borderTopColor):null;return bg||c?{b,bg,w:c?w:0,c,r:round(b,0,cs),sh:shadowOf(cs.boxShadow)}:null}
 async page(){
  this.pure=this.root.cloneNode(true);this.still();
  const L=this.order(this.root),isArt=q=>!q.chart&&!q.el.hasAttribute('data-n')&&(q.group||q.atom&&!(q.el.dataset.edit!==undefined)&&(q.el.tagName==='IMG'?!this.clean(q):(q.made=this.shapes(q.el)&&this.vector(q.el,this.shapes(q.el),q.op),!q.made||q.made.length>4||q.cs.filter!=='none')));
  /* 垫在最底下、铺满大半页的画并进背景，点字的时候不会误点到它 */
  const moves=e=>{const m=e.closest('[data-m]');return this.inner(e)||!!m&&this.root.contains(m)&&!/^(fade|light)/.test(m.dataset.m)};
  const base=[],wide=async q=>{if(q.el.matches('.wx-paper'))return true;if(isArt(q)){if(q.group&&q.el.querySelector('[data-edit]'))return false;const p=await this.picture([q.el]);return !p||p.b.w*p.b.h>=W*H*.6}
   return !!q.made?.length&&q.made.some(m=>{const a=m.P.flatMap(s=>s.slice(1));return !m.open&&(Math.max(...a.map(p=>p.x))-Math.min(...a.map(p=>p.x)))*(Math.max(...a.map(p=>p.y))-Math.min(...a.map(p=>p.y)))>=W*H*.6})};
  for(;L.length;L.shift()){const q=L[0];if(q.chart||q.el.hasAttribute('data-n'))break;if(!q.atom&&!q.group){if(this.plain(q.el))break;continue}if(q.el.dataset.edit!==undefined||moves(q.el)||!await wide(q))break;base.push(q.el)}
  const bg=rgba(getComputedStyle(this.root).backgroundColor)||{hex:'FFFFFF',a:1};this.bg=`<p:bg><p:bgPr>${fill(bg)}<a:effectLst/></p:bgPr></p:bg>`;
  if(base.length){const c=await paint(this.shell(base),{x:0,y:0,w:W,h:H},1),d=document.createElement('canvas'),g=d.getContext('2d');d.width=W;d.height=H;g.fillStyle='#'+bg.hex;g.fillRect(0,0,W,H);g.drawImage(c,0,0);this.bg=`<p:bg><p:bgPr><a:blipFill dpi="0" rotWithShape="1"><a:blip r:embed="${this.rel('image',await this.pack.addCanvas(d,true,.86))}"/><a:srcRect/><a:stretch><a:fillRect/></a:stretch></a:blipFill><a:effectLst/></p:bgPr></p:bg>`}
  this.motion=new Motion(this);this.seen=new Set();for(const q of L)await this.mark(q.el,()=>this.put(q,isArt(q)));this.timing=this.motion.xml()}
 clean(q){return q.cs.filter==='none'&&!/^data:image\/svg/.test(q.el.src)}
 /* 一张图里有几组各自会动的（一颗颗爱心、一排排鱼）：按前后顺序拆成几张，各动各的 */
 async split(el){
  const Q='path,rect,circle,ellipse,line,polygon,polyline,use,image,img',leaf=r=>[...r.querySelectorAll(Q)].filter(n=>!n.closest('defs,symbol,clipPath,mask,pattern,marker')),A=leaf(el),B=leaf(this.pure.querySelector(`[data-zx-i="${el.dataset.zxI}"]`)),own=A.map(n=>{const g=n.closest('[data-m]');return g&&g!==el&&el.contains(g)?g:el});
  const R=[];own.forEach((o,i)=>{const r=R.at(-1);r&&r.o===o?r.S.add(i):R.push({o,S:new Set([i])})});if(R.length>60)return false;
  for(const r of R){B.forEach((n,i)=>{if(!r.S.has(i))n.style.visibility='hidden'});await this.mark(r.o,()=>this.art([el]));B.forEach((n,i)=>{n.style.visibility=A[i].style.visibility})}return true}
 inner(el){const G=[...el.querySelectorAll('[data-m]')];if(!G.length||el.dataset.edit!==undefined)return false;const bare=e=>e instanceof SVGSVGElement||e.tagName==='IMG'||!this.plain(e)&&getComputedStyle(e).backgroundImage==='none'&&getComputedStyle(e).boxShadow==='none';if([el,...el.querySelectorAll('*')].every(e=>e.ownerSVGElement||e.closest('[data-edit]')||bare(e)))return true;(window.zxNote=window.zxNote||[]).push([el.tagName,el.className?.baseVal??el.className,G.length,G.map(g=>g.tagName+' '+g.dataset.m+(g.dataset.edit!==undefined?' 字':'')).join('|')]);return false}
 /* 记下每个形状是哪个元素画出来的：动效要用 */
 async mark(el,job){const n=this.xml.length;await job();for(const x of this.xml.slice(n))if(!this.seen.has(x)){this.seen.add(x);this.motion.add(x,el)}}
 async put(q,art){const el=q.el;
  if(q.chart)return this.chart(el);if(el.hasAttribute('data-n'))return;if(el.dataset.edit!==undefined)return this.text(el,q.op);
  if(art){const S=[...(el.matches('svg')?[el]:el.querySelectorAll('svg'))].flatMap(s=>[...s.querySelectorAll('text')]);if(!this.inner(el)||!await this.split(el))await this.mark(el,()=>this.art([el]));for(const t of S)await this.mark(t,()=>this.label(t,q.op));
   if(q.group&&!this.ink(el))for(const t of this.order(el,q.op))if(t.atom&&t.el.dataset.edit!==undefined)await this.mark(t.el,()=>this.text(t.el,t.op));return}
  if(el.tagName==='IMG')return this.image(el,q.op);if(el instanceof SVGSVGElement)return this.drawn(q.made);
  const p=this.plain(el);if(p){const i=p.w/2;this.rect({x:p.b.x+i,y:p.b.y+i,w:p.b.w-p.w,h:p.b.h-p.w},fill(p.bg,q.op),p.c?line(p.c,p.w,q.op):'<a:ln><a:noFill/></a:ln>',p.r,this.mat(el),'底板',effect(p.sh))}}
 /* 图里的字（<text>） */
 label(t,op){const cs=getComputedStyle(t),s=t.textContent.trim();if(!s)return;const svg=t.ownerSVGElement,c=t.getScreenCTM(),m=this.mat(svg).multiply(new DOMMatrix([c.a*this.k,c.b*this.k,c.c*this.k,c.d*this.k,(c.e-this.o.left)*this.k,(c.f-this.o.top)*this.k])),g=t.getBBox(),k=turn(m).s;for(let e=t;e&&e!==svg;e=e.parentElement)op*=+getComputedStyle(e).opacity;
  const f={fontSize:cs.fontSize,__c:cs.fill,letterSpacing:cs.letterSpacing,fontFamily:cs.fontFamily,fontWeight:cs.fontWeight};this.tbox({x:g.x,y:g.y,w:g.width,h:g.height},m,`<a:p><a:pPr algn="ctr"><a:buNone/></a:pPr>${this.runXML(s,f,op,k)}</a:p>`,{wrap:false,anchor:'ctr'})}
}
/* 路径统一成绝对坐标的 M / L / C / Z */
function pathAbs(d){const t=d.match(/[a-zA-Z]|[-+]?(?:\d*\.\d+|\d+\.?)(?:e[-+]?\d+)?/g)||[],o=[];let i=0,c='',x=0,y=0,sx=0,sy=0,px=0,py=0,last='';const N=()=>+t[i++];
 const quad=(a,b,X,Y)=>{o.push(['C',x+2/3*(a-x),y+2/3*(b-y),X+2/3*(a-X),Y+2/3*(b-Y),X,Y]);px=a;py=b;x=X;y=Y};
 while(i<t.length){if(/[a-zA-Z]/.test(t[i]))c=t[i++];const r=c===c.toLowerCase(),C=c.toUpperCase(),ox=r?x:0,oy=r?y:0;
  if(C==='Z'){o.push(['Z']);x=sx;y=sy}else if(C==='M'){x=ox+N();y=oy+N();sx=x;sy=y;o.push(['M',x,y]);c=r?'l':'L'}else if(C==='L'){x=ox+N();y=oy+N();o.push(['L',x,y])}else if(C==='H'){x=ox+N();o.push(['L',x,y])}else if(C==='V'){y=oy+N();o.push(['L',x,y])}
  else if(C==='C'||C==='S'){let a,b;if(C==='C'){a=ox+N();b=oy+N()}else{const h=/[CS]/.test(last);a=h?2*x-px:x;b=h?2*y-py:y}px=ox+N();py=oy+N();x=ox+N();y=oy+N();o.push(['C',a,b,px,py,x,y])}
  else if(C==='Q'){const a=ox+N(),b=oy+N();quad(a,b,ox+N(),oy+N())}else if(C==='T'){const h=/[QT]/.test(last),a=h?2*x-px:x,b=h?2*y-py:y;quad(a,b,ox+N(),oy+N())}
  else if(C==='A'){let rx=Math.abs(N()),ry=Math.abs(N());const f=N()*R2,big=N(),sw=N(),X=ox+N(),Y=oy+N(),co=Math.cos(f),si=Math.sin(f),dx=(x-X)/2,dy=(y-Y)/2,u=co*dx+si*dy,v=-si*dx+co*dy,l=u*u/(rx*rx)+v*v/(ry*ry);if(l>1){rx*=Math.sqrt(l);ry*=Math.sqrt(l)}
   const q=(big===sw?-1:1)*Math.sqrt(Math.max(0,(rx*rx*ry*ry-rx*rx*v*v-ry*ry*u*u)/(rx*rx*v*v+ry*ry*u*u))),cx=q*rx*v/ry,cy=-q*ry*u/rx,mx=co*cx-si*cy+(x+X)/2,my=si*cx+co*cy+(y+Y)/2,a0=Math.atan2((v-cy)/ry,(u-cx)/rx);let da=Math.atan2((-v-cy)/ry,(-u-cx)/rx)-a0;if(sw&&da<0)da+=Math.PI*2;if(!sw&&da>0)da-=Math.PI*2;
   const n=Math.ceil(Math.abs(da)/(Math.PI/2)-1e-9)||1,s=da/n,h=4/3*Math.tan(s/4),at=(a,e,g)=>[mx+co*rx*(Math.cos(a)-e*Math.sin(a)*g)-si*ry*(Math.sin(a)+e*Math.cos(a)*g),my+si*rx*(Math.cos(a)-e*Math.sin(a)*g)+co*ry*(Math.sin(a)+e*Math.cos(a)*g)];
   for(let j=0;j<n;j++){const a=a0+s*j,b=a+s;o.push(['C',...at(a,1,h),...at(b,-1,h),...at(b,0,0)])}x=X;y=Y}
  else throw new Error('路径里有不支持的命令 '+c);last=C}
 return o}


/* ---------- 图表：XML 和内嵌表格一起写，表格里改一个数，柱子、数字跟着变 ---------- */
const CN='xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="'+REL.slice(0,-1)+'"';
const col=i=>String.fromCharCode(65+i),cell=(c,r1,r2)=>`Sheet1!$${col(c)}$${r1}${r2?`:$${col(c)}$${r2}`:''}`;
const strRef=(f,v)=>`<c:strRef><c:f>${f}</c:f><c:strCache><c:ptCount val="${v.length}"/>${v.map((x,i)=>`<c:pt idx="${i}"><c:v>${esc(x)}</c:v></c:pt>`).join('')}</c:strCache></c:strRef>`;
const numRef=(f,v)=>`<c:numRef><c:f>${f}</c:f><c:numCache><c:formatCode>General</c:formatCode><c:ptCount val="${v.length}"/>${v.map((x,i)=>x==null?'':`<c:pt idx="${i}"><c:v>${+(+x).toFixed(6)}</c:v></c:pt>`).join('')}</c:numCache></c:numRef>`;
const NONE='<a:ln><a:noFill/></a:ln>',noShape='<c:spPr><a:noFill/>'+NONE+'</c:spPr>';
const txPr=(px,color,fam,wrap)=>`<c:txPr><a:bodyPr${wrap?` wrap="${wrap}"`:''}/><a:lstStyle/><a:p><a:pPr><a:defRPr sz="${Math.round(px*50)}" b="0">${fill(rgba(color))}${typeface(fam)}</a:defRPr></a:pPr><a:endParaRPr lang="${LG}"/></a:p></c:txPr>`;
const show=v=>`<c:showLegendKey val="0"/><c:showVal val="${v}"/><c:showCatName val="0"/><c:showSerName val="0"/><c:showPercent val="0"/><c:showBubbleSize val="0"/>`;
/* 数字标签：l = {size, sizes, color, weight, fmt}，pos 是放在哪儿；each = {第几个: {color, size} 或 null（不显示）} */
function labels(l,pos,each={}){if(!l)return`<c:dLbls>${show(0)}</c:dLbls>`;const fam=face('WarmHand',l.weight||400),one=(o={})=>`<c:numFmt formatCode="${esc(o.fmt||l.fmt)}" sourceLinked="0"/>${noShape}${txPr(o.size||l.size,o.color||l.color,fam,'none')}<c:dLblPos val="${pos}"/>${show(1)}`;
 return `<c:dLbls>${Object.entries(each).map(([i,o])=>`<c:dLbl><c:idx val="${i}"/>${o?one(o):'<c:delete val="1"/>'}</c:dLbl>`).join('')}${one()}</c:dLbls>`}
const blip=r=>`<c:spPr><a:blipFill><a:blip r:embed="${r}"/><a:stretch><a:fillRect/></a:stretch></a:blipFill>${NONE}</c:spPr>`,STR='<c:pictureOptions><c:pictureFormat val="stretch"/></c:pictureOptions>';
/* 一组柱子：pics 是每根的水彩填充，没有就用平涂色；at = 用表格的第几列 */
function ser(i,at,name,cats,vals,{pics=[],color,hidden,lab=''}){const n=cats.length,last=pics.filter(Boolean).at(-1),base=hidden?noShape+'<c:invertIfNegative val="0"/>':last?blip(last)+'<c:invertIfNegative val="0"/>'+STR:`<c:spPr>${fill(rgba(color))}${NONE}</c:spPr><c:invertIfNegative val="0"/>`;
 return `<c:ser><c:idx val="${i}"/><c:order val="${i}"/><c:tx>${strRef(cell(at,1),[name])}</c:tx>${base}${hidden?'':pics.map((r,j)=>r?`<c:dPt><c:idx val="${j}"/><c:invertIfNegative val="0"/><c:bubble3D val="0"/>${blip(r)}${STR}</c:dPt>`:'').join('')}${lab||labels(null)}<c:cat>${strRef(cell(0,2,n+1),cats)}</c:cat><c:val>${numRef(cell(at,2,n+1),vals)}</c:val></c:ser>`}
const bars=(dir,grouping,S,gap,overlap,ax=[111,222])=>`<c:barChart><c:barDir val="${dir}"/><c:grouping val="${grouping}"/><c:varyColors val="0"/>${S}<c:gapWidth val="${Math.round(Math.min(500,gap))}"/>${overlap==null?'':`<c:overlap val="${Math.round(overlap)}"/>`}<c:axId val="${ax[0]}"/><c:axId val="${ax[1]}"/></c:barChart>`;
const catAx=(d,{pos='b',hide,rev,ids=[111,222]}={})=>`<c:catAx><c:axId val="${ids[0]}"/><c:scaling><c:orientation val="${rev?'maxMin':'minMax'}"/></c:scaling><c:delete val="${hide?1:0}"/><c:axPos val="${pos}"/><c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="${hide==='line'?'none':'low'}"/><c:spPr><a:noFill/>${d.grid?.[0]?line(rgba(d.grid[0]),2,.7):NONE}</c:spPr>${d.cat?txPr(d.cat.size,d.cat.color,face(LG==='en-US'?'WarmSans':'WarmCJK')):''}<c:crossAx val="${ids[1]}"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="60"/><c:noMultiLvlLbl val="0"/></c:catAx>`;
const valAx=(d,{pos='l',hide,far,max,step,ids=[111,222]}={})=>{const V=(d.values||d.series.flatMap(s=>s.values)).map(Math.abs);return `<c:valAx><c:axId val="${ids[1]}"/><c:scaling><c:orientation val="minMax"/>${max?`<c:max val="${max}"/>`:''}<c:min val="0"/></c:scaling><c:delete val="${hide?1:0}"/><c:axPos val="${pos}"/>${d.grid?.[1]&&!hide?`<c:majorGridlines><c:spPr><a:ln w="${E(1.4)}">${fill(rgba(d.grid[1]),.5)}<a:prstDash val="sysDash"/></a:ln></c:spPr></c:majorGridlines>`:''}<c:numFmt formatCode="${Math.max(...V)<8?'General':'#,##0'}" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/><c:spPr><a:noFill/>${NONE}</c:spPr>${d.val?txPr(d.val.size,d.val.color,face('WarmType')):''}<c:crossAx val="${ids[0]}"/><c:crosses val="${far?'max':'autoZero'}"/><c:crossBetween val="between"/>${step?`<c:majorUnit val="${step}"/>`:''}</c:valAx>`};
const space=(plot,frame,body)=>HEAD+`<c:chartSpace ${CN}><c:date1904 val="0"/><c:roundedCorners val="0"/><c:chart><c:autoTitleDeleted val="1"/><c:plotArea><c:layout><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="${((plot[0]-frame.x)/frame.w).toFixed(5)}"/><c:y val="${((plot[1]-frame.y)/frame.h).toFixed(5)}"/><c:w val="${(plot[2]/frame.w).toFixed(5)}"/><c:h val="${(plot[3]/frame.h).toFixed(5)}"/></c:manualLayout></c:layout>${body}<c:spPr><a:noFill/>${NONE}</c:spPr></c:plotArea><c:plotVisOnly val="1"/><c:dispBlanksAs val="gap"/></c:chart><c:spPr><a:noFill/>${NONE}</c:spPr><c:txPr><a:bodyPr/><a:lstStyle/><a:p><a:pPr><a:defRPr>${typeface(face(LG==='en-US'?'WarmSans':'WarmCJK'))}</a:defRPr></a:pPr><a:endParaRPr lang="${LG}"/></a:p></c:txPr><c:externalData r:id="rId1"><c:autoUpdate val="0"/></c:externalData></c:chartSpace>`;
const around=(p,l,t,r,b)=>{const x=Math.max(0,p[0]-l),y=Math.max(0,p[1]-t);return{x,y,w:Math.min(W,p[0]+p[2]+r)-x,h:Math.min(H,p[1]+p[3]+b)-y}};
const table=d=>[['',...d.series.map(s=>s.name)],...d.cats.map((c,i)=>[c,...d.series.map(s=>s.values[i])])],own=(pics,s,n)=>Array.from({length:n},(_,i)=>pics[`${s}-${i}`]);
function workbook(rows){const ss=[],si=s=>{let i=ss.indexOf(s);if(i<0)i=ss.push(s)-1;return i};
 const one=(v,j,i)=>v==null?'':typeof v==='object'?`<c r="${col(j)}${i+1}"${v.t?` t="${v.t}"`:''}><f>${esc(v.f)}</f><v>${v.v}</v></c>`:typeof v==='number'?`<c r="${col(j)}${i+1}"><v>${v}</v></c>`:`<c r="${col(j)}${i+1}" t="s"><v>${si(v)}</v></c>`;
 const body=rows.map((r,i)=>`<row r="${i+1}">${r.map((v,j)=>one(v,j,i)).join('')}</row>`).join(''),M='http://schemas.openxmlformats.org/spreadsheetml/2006/main',wide=Math.max(...rows.map(r=>r.length))-1;
 return zip([['[Content_Types].xml',HEAD+`<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${CT}spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="${CT}spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="${CT}spreadsheetml.styles+xml"/><Override PartName="/xl/sharedStrings.xml" ContentType="${CT}spreadsheetml.sharedStrings+xml"/></Types>`],
 ['_rels/.rels',HEAD+`<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="${REL}officeDocument" Target="xl/workbook.xml"/></Relationships>`],
 ['xl/workbook.xml',HEAD+`<workbook xmlns="${M}" xmlns:r="${REL.slice(0,-1)}"><sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>`],
 ['xl/_rels/workbook.xml.rels',HEAD+`<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="${REL}worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="${REL}styles" Target="styles.xml"/><Relationship Id="rId3" Type="${REL}sharedStrings" Target="sharedStrings.xml"/></Relationships>`],
 ['xl/worksheets/sheet1.xml',HEAD+`<worksheet xmlns="${M}"><dimension ref="A1:${col(wide)}${rows.length}"/><sheetData>${body}</sheetData></worksheet>`],
 ['xl/styles.xml',HEAD+`<styleSheet xmlns="${M}"><fonts count="1"><font><sz val="11"/><name val="微软雅黑"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/></cellXfs><cellStyles count="1"><cellStyle name="常规" xfId="0" builtinId="0"/></cellStyles></styleSheet>`],
 ['xl/sharedStrings.xml',HEAD+`<sst xmlns="${M}" count="${ss.length}" uniqueCount="${ss.length}">${ss.map(s=>`<si><t>${esc(s)}</t></si>`).join('')}</sst>`]])}
const CHART={
 col(d,pics){const n=d.cats.length,frame=around(d.plot,140,Math.max(...d.series.map(s=>s.label.size))*1.4,30,d.cat.size*2.9+24),S=d.series.map((s,i)=>ser(i,i+1,s.name,d.cats,s.values,{pics:own(pics,i,n),lab:labels(s.label,'outEnd')})).join('');
  return{frame,sheet:table(d),xml:space(d.plot,frame,bars('col','clustered',S,d.gap,d.series.length>1?d.overlap:null)+catAx(d)+valAx(d))}},
 bar(d,pics){const n=d.cats.length,k=d.series.length,frame=around(d.plot,60,20,260,80),sheet=table(d),pc=d.stack&&!d.total;
  let S=d.series.map((s,i)=>ser(i,i+1,s.name,d.cats,s.values,{pics:own(pics,i,n),lab:d.stack?labels({...s.label,size:Math.max(...s.label.sizes)||30},'ctr',Object.fromEntries(s.label.sizes.map((z,j)=>[j,z?{size:z}:null]))):labels(s.label,'outEnd')})).join(''),
   body=bars('bar',d.stack?'stacked':'clustered',S,d.gap,d.stack?100:null)+(d.total?'@@':'')+catAx(d,{pos:'l',hide:true,rev:true})+valAx(d,{pos:'b',far:true,max:pc?100:0,step:pc?25:0});
  if(d.total){/* 每条末尾的合计：另一组看不见的条，只留数字；合计是公式，跟着变 */const T=d.cats.map((_,i)=>d.series.reduce((a,s)=>a+s.values[i],0));sheet[0].push(d.total.name);T.forEach((v,i)=>sheet[i+1].push({f:`SUM(B${i+2}:${col(k)}${i+2})`,v}));
   body=body.replace('@@',bars('bar','clustered',ser(k,k+1,d.total.name,d.cats,T,{hidden:true,lab:labels(d.total,'outEnd')}),d.gap,null,[333,444]))+catAx({},{pos:'l',hide:true,rev:true,ids:[333,444]})+valAx({...d,values:T},{pos:'t',hide:true,ids:[333,444]})}
  return{frame,sheet,xml:space(d.plot,frame,body)}},
 ring(d){const n=d.cats.length,s=d.series[0],frame=around(d.plot,0,0,0,0),e=line(rgba(d.edge),3);
  return{frame,sheet:table(d),xml:space(d.plot,frame,`<c:doughnutChart><c:varyColors val="1"/><c:ser><c:idx val="0"/><c:order val="0"/><c:tx>${strRef(cell(1,1),[s.name])}</c:tx>${s.colors.map((c,i)=>`<c:dPt><c:idx val="${i}"/><c:bubble3D val="0"/><c:spPr>${fill(rgba(c[0]))}${e}</c:spPr></c:dPt>`).join('')}<c:cat>${strRef(cell(0,2,n+1),d.cats)}</c:cat><c:val>${numRef(cell(1,2,n+1),s.values)}</c:val></c:ser><c:firstSliceAng val="0"/><c:holeSize val="${Math.round(d.hole)}"/></c:doughnutChart>`)}},
 /* 增减累计：表格里只改“增减”那一列，起点、合计和柱子顶上的数字都是公式 */
 steps(d,pics){const n=d.cats.length,m=n-1,V=d.values,N=d.names,frame=around(d.plot,140,d.label.big*1.4,20,d.cat.size*2.9+24),run=[0];V.forEach(v=>run.push(run.at(-1)+v));const sum=run[m],up=[],down=[],base=[],tot=[],hiU=[],hiD=[],end=[],rows=[];
  for(let i=0;i<n;i++){const r=i+2,t=i===m,v=t?sum:V[i],a=t?0:run[i],z=t?sum:run[i+1];base.push(t?0:Math.min(a,z));up.push(t?0:Math.max(v,0));down.push(t?0:Math.max(-v,0));tot.push(t?sum:0);hiU.push(t||!i?0:Math.max(v,0));hiD.push(t||!i?0:Math.max(-v,0));end.push(t?sum:i?null:v);
   const S=q=>q<2?'0':`SUM($B$2:B${q})`,f=(x,y)=>({f:x,v:y});
   rows.push([d.cats[i],t?f(`SUM(B2:B${m+1})`,sum):v,t?0:f(`MIN(${S(r-1)},${S(r)})`,base[i]),t?0:f(`MAX(B${r},0)`,up[i]),t?0:f(`MAX(-B${r},0)`,down[i]),t?f(`B${r}`,sum):0,t||!i?0:f(`MAX(B${r},0)`,hiU[i]),t||!i?0:f(`MAX(-B${r},0)`,hiD[i]),t||!i?f(`B${r}`,v):null])}
  const L=d.label,plus='+'+L.fmt,sheet=[['',N[0],N[1],N[2],N[3],N[4],N[2]+' ·',N[3]+' ·',N[4]+' ·'],...rows],P=k=>own(pics,k,n),lab=(c,f,s=L.size)=>labels({size:s,color:c,fmt:f},'inBase');
  const S=ser(0,2,N[1],d.cats,base,{hidden:true})+ser(1,3,N[2],d.cats,up,{pics:P(1),color:d.colors[0]})+ser(2,4,N[3],d.cats,down,{pics:P(2),color:d.colors[1]})+ser(3,5,N[4],d.cats,tot,{pics:P(3),color:d.colors[2]})
   +ser(4,6,N[2]+' ·',d.cats,hiU,{hidden:true,lab:lab(L.up,plus+';;')})+ser(5,7,N[3]+' ·',d.cats,hiD,{hidden:true,lab:lab(L.down,`"−"${L.fmt};;`)});
  const T=`<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/><c:ser><c:idx val="6"/><c:order val="6"/><c:tx>${strRef(cell(8,1),[N[4]+' ·'])}</c:tx><c:spPr>${NONE}</c:spPr><c:marker><c:symbol val="none"/></c:marker>${labels({size:L.size,color:L.up,fmt:L.first?plus:L.fmt},'t',{[m]:{size:L.big,color:L.total,fmt:L.fmt}})}<c:cat>${strRef(cell(0,2,n+1),d.cats)}</c:cat><c:val>${numRef(cell(8,2,n+1),end)}</c:val><c:smooth val="0"/></c:ser><c:marker val="1"/><c:axId val="111"/><c:axId val="222"/></c:lineChart>`;
  return{frame,sheet,xml:space(d.plot,frame,bars('col','stacked',S,d.gap,100)+T+catAx(d)+valAx({...d,values:run}))}}
};

/* ---------- 内嵌字体 ----------
   PPTX 里的 .fntdata 就是不压缩的 EOT：一个头 + 原样的 TTF。网页里带的是同一批字体的 WOFF（每张表单独压过），用的时候解开；只嵌这份稿子真的用到的。 */
function eot(t){const v=new DataView(t.buffer,t.byteOffset,t.byteLength),T={};for(let i=0,n=v.getUint16(4);i<n;i++){const p=12+i*16;T[String.fromCharCode(...t.subarray(p,p+4))]=v.getUint32(p+8)}
 const o=T['OS/2'],nm=T.name,names={};for(let i=0,c=v.getUint16(nm+2),so=nm+v.getUint16(nm+4);i<c;i++){const p=nm+6+i*12;if(v.getUint16(p)!==3)continue;const l=v.getUint16(p+8),s=so+v.getUint16(p+10),b=new Uint8Array(l);for(let k=0;k<l;k+=2){b[k]=t[s+k+1];b[k+1]=t[s+k]}names[v.getUint16(p+6)]??=b}
 const out=[],u8=x=>out.push(x&255),u16=x=>{u8(x);u8(x>>8)},u32=x=>{u16(x&65535);u16(x>>>16)},str=b=>{u16(b.length);b.forEach(u8)},N=i=>names[i]||new Uint8Array(0),ver=v.getUint16(o);
 u32(0);u32(t.length);u32(0x00020001);u32(0);for(let i=0;i<10;i++)u8(t[o+32+i]);u8(1);u8(0);u32(v.getUint16(o+4));u16(0);u16(0x504C);
 for(let i=0;i<4;i++)u32(v.getUint32(o+42+i*4));u32(ver>0?v.getUint32(o+78):0);u32(ver>0?v.getUint32(o+82):0);u32(v.getUint32(T.head+8));for(let i=0;i<4;i++)u32(0);u16(0);
 str(N(1));u16(0);str(N(2));u16(0);str(N(5));u16(0);str(N(4));u16(0);u16(0);
 const r=new Uint8Array(out.length+t.length);r.set(out);r.set(t,out.length);new DataView(r.buffer).setUint32(0,r.length,true);return r}
async function unwoff(b){const v=new DataView(b.buffer,b.byteOffset,b.byteLength);if(v.getUint32(0)!==0x774F4646)return b;const n=v.getUint16(12),T=[];let size=12+n*16;
 for(let i=0;i<n;i++){const p=44+i*20,off=v.getUint32(p+4),z=v.getUint32(p+8),raw=v.getUint32(p+12),d=b.subarray(off,off+z);T.push({tag:v.getUint32(p),sum:v.getUint32(p+16),d:z<raw?new Uint8Array(await new Response(new Blob([d]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()):d,at:size});size+=raw+3&~3}
 const o=new Uint8Array(size),w=new DataView(o.buffer),e=Math.floor(Math.log2(n));w.setUint32(0,v.getUint32(4));w.setUint16(4,n);w.setUint16(6,16<<e);w.setUint16(8,e);w.setUint16(10,n*16-(16<<e));T.forEach((t,i)=>{const p=12+i*16;w.setUint32(p,t.tag);w.setUint32(p+4,t.sum);w.setUint32(p+8,t.at);w.setUint32(p+12,t.d.length);o.set(t.d,t.at)});return o}
async function embedded(names){const F=packed(),r=[];for(const n of names){const u=F[n];if(!u)continue;const e=eot(await unwoff(new Uint8Array(await (await fetch(u)).arrayBuffer())));r.push([n,await deflate(e),e])}return r}

const COLORS={dk1:'#482D1E',lt1:'#FFFFFF',dk2:'#6F5636',lt2:'#F3EDDF',accent1:'#D7825E',accent2:'#97B86B',accent3:'#EABB5B',accent4:'#EBA29C',accent5:'#8FB6CC',accent6:'#CDB18F',hlink:'#B35A35',folHlink:'#84603A'};
/* ---------- 整个文件 ---------- */
/* 不用 canvas.toBlob：浏览器要等空闲了才压图，一张白等半秒，一百页要多等几分钟 */
async function toBlob(c,t,q){const u=c.toDataURL(t,q);if(u.length<20)throw Error('图片太大，浏览器画不出来');return (await fetch(u)).blob()}
class Pack{
 constructor(){this.media=new Map();this.files=[];this.charts=0;this.ext=new Set()}
 /* 同一张图只存一份 */
 async add(blob){const b=new Uint8Array(await blob.arrayBuffer()),key=[...new Uint8Array(await crypto.subtle.digest('SHA-1',b))].join();if(this.media.has(key))return this.media.get(key);const ext=blob.type==='image/png'?'png':'jpeg',name=`image${++this.count||(this.count=1)}.${ext}`;this.ext.add(ext);this.files.push(['ppt/media/'+name,b]);this.media.set(key,'../media/'+name);return '../media/'+name}
 async addCanvas(c,solid,q=.9){return this.add(solid?await toBlob(c,'image/jpeg',q):await png8(c))}
 async addMedia(src,need=1e9){const key=src+'|'+(need<1e9?Math.ceil(need/200):0);if(this.media.has(key))return this.media.get(key);const blob=await (await fetch(src)).blob(),im=new Image();im.src=src;await im.decode();const iw=im.naturalWidth||1200,ih=im.naturalHeight||iw,k=/svg/.test(blob.type)?Math.max(1,1200/iw):Math.min(1,Math.max(need,400)/iw*1.05);let t;
  if(k===1&&/^image\/(png|jpeg)$/.test(blob.type))t=await this.add(blob);else{const c=document.createElement('canvas');c.width=Math.round(iw*k);c.height=Math.round(ih*k);const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';g.drawImage(im,0,0,c.width,c.height);t=await this.addCanvas(c,inkBox(c)?.solid)}this.media.set(key,t);return t}
 addChart(x,media,rows){const n=++this.charts;this.files.push([`ppt/charts/chart${n}.xml`,x],[`ppt/charts/_rels/chart${n}.xml.rels`,rels([['rId1','package',`../embeddings/chart${n}.xlsx`],...media.map((m,i)=>['rId'+(i+2),'image',m])])],[`ppt/embeddings/chart${n}.xlsx`,workbook(rows)]);return n}
}
const rels=l=>HEAD+`<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">${l.map(([id,t,to])=>`<Relationship Id="${id}" Type="${/^http/.test(t)?t:REL+t}" Target="${to}"/>`).join('')}</Relationships>`;
const TREE='<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>';
function theme(t){const c=(k,v)=>`<a:${k}><a:srgbClr val="${v.replace('#','').toUpperCase()}"/></a:${k}>`,f=(l,e)=>`<a:latin typeface="${l}"/><a:ea typeface="${e}"/><a:cs typeface=""/>`,g='<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>',ln=w=>`<a:ln w="${w}">${g}</a:ln>`,ef='<a:effectStyle><a:effectLst/></a:effectStyle>';
 return HEAD+`<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="${esc(t.name)}"><a:themeElements><a:clrScheme name="${esc(t.name)}">${['dk1','lt1','dk2','lt2','accent1','accent2','accent3','accent4','accent5','accent6','hlink','folHlink'].map(k=>c(k,t.colors[k])).join('')}</a:clrScheme><a:fontScheme name="${esc(t.name)}"><a:majorFont>${f(t.fonts.headLatin,t.fonts.head)}</a:majorFont><a:minorFont>${f(t.fonts.bodyLatin,t.fonts.body)}</a:minorFont></a:fontScheme><a:fmtScheme name="Office"><a:fillStyleLst>${g.repeat(3)}</a:fillStyleLst><a:lnStyleLst>${ln(6350)}${ln(12700)}${ln(19050)}</a:lnStyleLst><a:effectStyleLst>${ef.repeat(3)}</a:effectStyleLst><a:bgFillStyleLst>${g.repeat(3)}</a:bgFillStyleLst></a:fmtScheme></a:themeElements></a:theme>`}
window.buildPPTX=async function({slides,meta,progress=()=>{}}){
 await document.fonts.ready;const t={name:'Warm Watercolour',colors:COLORS,fonts:{head:KAI,headLatin:LG==='en-US'?HAND:KAI,body:KAI,bodyLatin:BODY}};scheme={};used.clear();[t.fonts.headLatin,BODY].forEach(n=>used.add(n));styles();
 const M={accent1:'accent1',accent2:'accent2',accent3:'accent3',accent4:'accent4',accent5:'accent5',accent6:'accent6',lt2:'bg2',dk2:'tx2',lt1:'bg1',dk1:'tx1'};for(const k in M)scheme[t.colors[k].replace('#','').toUpperCase()]=M[k];delete scheme.FFFFFF;
 const pack=new Pack(),out=[],host=document.createElement('div');host.id='pptx-export-host';host.setAttribute('aria-hidden','true');host.style.cssText='position:fixed;left:-24000px;top:0;width:1920px;height:1080px;pointer-events:none';document.body.append(host);
 try{for(let i=0;i<slides.length;i++){progress(i+1,slides.length);await new Promise(r=>setTimeout(r,0));
  const copy=slides[i].cloneNode(true);copy.classList.add('active');copy.style.cssText+=';position:relative;inset:auto;width:1920px;height:1080px;visibility:visible;opacity:1;transform:none;translate:none;scale:none';copy.querySelectorAll('.restart,.slide-dots,#tools-toggle').forEach(e=>e.remove());copy.querySelectorAll('[contenteditable]').forEach(e=>e.removeAttribute('contenteditable'));copy.querySelectorAll('*').forEach((e,j)=>e.dataset.zxI=j);host.replaceChildren(copy);await Promise.all([...copy.querySelectorAll('img')].map(im=>im.decode().catch(()=>{})));
  const s=new Slide(pack,copy);await s.page();
  out.push([`ppt/slides/slide${i+1}.xml`,HEAD+`<p:sld ${NS}><p:cSld>${s.bg}<p:spTree>${TREE}${s.xml.join('')}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>${s.timing}</p:sld>`],[`ppt/slides/_rels/slide${i+1}.xml.rels`,rels([['rId1','slideLayout','../slideLayouts/slideLayout1.xml'],...s.rels])]);
 }}finally{host.remove()}
 const ef=await embedded([...used]),em=ef.map(x=>x[0]);
 const n=slides.length,list=k=>Array.from({length:n},(_,i)=>k(i+1)).join(''),title=esc(meta.title||'演示文稿'),lv=(sz,f)=>Array.from({length:9},(_,i)=>`<a:lvl${i+1}pPr marL="0" algn="l"><a:buNone/><a:defRPr sz="${sz}"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill><a:latin typeface="+${f}-lt"/><a:ea typeface="+${f}-ea"/></a:defRPr></a:lvl${i+1}pPr>`).join('');
 const ph=(id,type,name,x,y,w,h,txt)=>`<p:sp><p:nvSpPr><p:cNvPr id="${id}" name="${name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="${type}"/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm><a:off x="${E(x)}" y="${E(y)}"/><a:ext cx="${E(w)}" cy="${E(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0"${type==='title'?' anchor="ctr"':''}><a:normAutofit/></a:bodyPr><a:lstStyle/><a:p><a:r><a:rPr lang="${LG}"/><a:t>${txt}</a:t></a:r></a:p></p:txBody></p:sp>`;
 const T=ph(2,'title','标题',120,84,1680,130,'单击编辑标题'),B=ph(3,'body','正文',120,280,1680,680,'单击编辑正文');
 const f=[['[Content_Types].xml',HEAD+`<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>${em.length?'<Default Extension="fntdata" ContentType="application/x-fontdata"/>':''}<Default Extension="xlsx" ContentType="${CT}spreadsheetml.sheet"/>${[...pack.ext].map(x=>`<Default Extension="${x}" ContentType="image/${x}"/>`).join('')}<Override PartName="/ppt/presentation.xml" ContentType="${CT}presentationml.presentation.main+xml"/><Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="${CT}presentationml.slideMaster+xml"/><Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="${CT}presentationml.slideLayout+xml"/><Override PartName="/ppt/slideLayouts/slideLayout2.xml" ContentType="${CT}presentationml.slideLayout+xml"/><Override PartName="/ppt/theme/theme1.xml" ContentType="${CT}theme+xml"/><Override PartName="/ppt/presProps.xml" ContentType="${CT}presentationml.presProps+xml"/><Override PartName="/ppt/viewProps.xml" ContentType="${CT}presentationml.viewProps+xml"/><Override PartName="/ppt/tableStyles.xml" ContentType="${CT}presentationml.tableStyles+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/><Override PartName="/docProps/app.xml" ContentType="${CT}extended-properties+xml"/>${list(i=>`<Override PartName="/ppt/slides/slide${i}.xml" ContentType="${CT}presentationml.slide+xml"/>`)}${Array.from({length:pack.charts},(_,i)=>`<Override PartName="/ppt/charts/chart${i+1}.xml" ContentType="${CT}drawingml.chart+xml"/>`).join('')}</Types>`],
 ['_rels/.rels',rels([['rId1','officeDocument','ppt/presentation.xml'],['rId2','http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties','docProps/core.xml'],['rId3','extended-properties','docProps/app.xml']])],
 ['docProps/core.xml',HEAD+`<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>${title}</dc:title><dcterms:created xsi:type="dcterms:W3CDTF">${new Date().toISOString().slice(0,19)}Z</dcterms:created></cp:coreProperties>`],
 ['docProps/app.xml',HEAD+`<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Office PowerPoint</Application><Slides>${n}</Slides></Properties>`],
 ['ppt/presentation.xml',HEAD+`<p:presentation ${NS} saveSubsetFonts="1"><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:sldIdLst>${list(i=>`<p:sldId id="${255+i}" r:id="rId${i+5}"/>`)}</p:sldIdLst><p:sldSz cx="12192000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/>${em.length?`<p:embeddedFontLst>${em.map((x,i)=>`<p:embeddedFont><p:font typeface="${esc(x)}"/><p:regular r:id="rId${n+6+i}"/></p:embeddedFont>`).join('')}</p:embeddedFontLst>`:''}</p:presentation>`],
 ['ppt/_rels/presentation.xml.rels',rels([['rId1','slideMaster','slideMasters/slideMaster1.xml'],['rId2','presProps','presProps.xml'],['rId3','viewProps','viewProps.xml'],['rId4','theme','theme/theme1.xml'],['rId5','tableStyles','tableStyles.xml'],...Array.from({length:n},(_,i)=>['rId'+(i+6),'slide',`slides/slide${i+1}.xml`]),...em.map((_,i)=>['rId'+(n+6+i),'font',`fonts/font${i+1}.fntdata`])])],...ef.map(([,z,b],i)=>[`ppt/fonts/font${i+1}.fntdata`,z,b]),
 ['ppt/presProps.xml',HEAD+`<p:presentationPr ${NS}/>`],['ppt/viewProps.xml',HEAD+`<p:viewPr ${NS}/>`],['ppt/tableStyles.xml',HEAD+'<a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"/>'],['ppt/theme/theme1.xml',theme(t)],
 ['ppt/slideMasters/slideMaster1.xml',HEAD+`<p:sldMaster ${NS}><p:cSld><p:bg><p:bgPr><a:solidFill><a:schemeClr val="bg1"/></a:solidFill><a:effectLst/></p:bgPr></p:bg><p:spTree>${TREE}${T}${B}</p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/><p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/><p:sldLayoutId id="2147483650" r:id="rId2"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle>${lv(3200,'mj')}</p:titleStyle><p:bodyStyle>${lv(2000,'mn')}</p:bodyStyle><p:otherStyle>${lv(1800,'mn')}</p:otherStyle></p:txStyles></p:sldMaster>`],
 ['ppt/slideMasters/_rels/slideMaster1.xml.rels',rels([['rId1','slideLayout','../slideLayouts/slideLayout1.xml'],['rId2','slideLayout','../slideLayouts/slideLayout2.xml'],['rId3','theme','../theme/theme1.xml']])],
 ...[['仅标题','titleOnly',T],['标题和正文','obj',T+B]].flatMap(([name,type,body],i)=>[[`ppt/slideLayouts/slideLayout${i+1}.xml`,HEAD+`<p:sldLayout ${NS} type="${type}" preserve="1"><p:cSld name="${name}"><p:spTree>${TREE}${body}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>`],[`ppt/slideLayouts/_rels/slideLayout${i+1}.xml.rels`,rels([['rId1','slideMaster','../slideMasters/slideMaster1.xml']])]]),
 ...out,...pack.files];
 return zip(f)};
window.exportDeckPPTX=async function(opt){const bytes=await buildPPTX(opt),url=URL.createObjectURL(new Blob([bytes],{type:CT+'presentationml.presentation'})),a=document.createElement('a');a.href=url;a.download=(opt.meta.download_name||opt.meta.title||'演示文稿').replace(/\.html?$/i,'')+'.pptx';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),60000)};
})();
