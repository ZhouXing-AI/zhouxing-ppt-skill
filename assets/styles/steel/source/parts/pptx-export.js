/* 下载 PPTX：把这一页写成 PowerPoint / WPS 的原生对象。不依赖任何库，断网可用。
   （1920×1080 画布，1px = 6350 EMU，1px 字号 = 0.5pt）
   - 每段字（data-edit）  → 文本框，能直接改；第一个 h1 / h2 是标题占位符
   - 转动的主视觉        → 视频（入场接循环，一段放到底），上面盖一张静止画面给编辑和打印看
   - 钢片柱              → 原生图表，右键“编辑数据”改数，柱子和数字跟着变
   - 进场动效            → PPT 自带的动画，翻到这一页自动播 */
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

const SWEEP={"a":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,[306,1044],[282,1062],[258,1074],[240,1080],[216,1080],[198,1080],[174,1080],[156,1080],[132,1080],[114,1080],[90,1080],[72,1080],[48,1080],[24,1080],[6,1080],[0,1062],[0,1020],[0,984],[0,948],[0,906],[0,870],[0,834],[0,798]],"b":[[1062,1080],[1032,1080],[1002,1080],[966,1080],[936,1080],[900,1080],[870,1080],[834,1080],[798,1080],[768,1080],[732,1080],[696,1080],[660,1080],[624,1080],[588,1080],[558,1080],[516,1080],[486,1074],[444,1062],[414,1050],[372,1032],[336,1020],[300,1008],[264,996],[228,978],[192,966],[150,954],[114,942],[78,930],[42,918],[0,900],[0,888],[0,876],[0,864],[0,852],[0,840],[0,828],[0,816],[0,798],[0,786]],"c":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,[366,678],[210,834],[114,924],[48,996],[0,1050],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080]],"d":[[462,678],[456,678],[450,678],[438,678],[432,678],[420,678],[414,678],[402,678],[396,678],[390,678],[378,678],[0,678],[0,678],[0,684],[0,684],[0,684],[0,684],[0,720],[0,768],[0,768],[72,744],[204,702],[312,666],[306,642],[300,642],[288,642],[282,642],[276,636],[270,636],[258,636],[252,636],[246,636],[234,636],[228,636],[222,636],[216,636],[450,594],[456,528],0,0],"f":[0,0,[504,588],[492,654],[402,696],[390,708],[378,720],[372,720],[372,708],[384,696],[402,702],[402,714],[402,714],[414,708],[444,702],[456,702],[654,720],[672,726],[684,732],[672,732],[654,786],[420,774],[360,756],[342,738],[324,726],[306,708],[288,690],[270,678],[252,660],[234,642],[216,624],[198,606],[180,594],[162,576],[144,558],[132,540],[132,528],[144,510],[180,486],[222,462]],"j":[0,0,0,0,0,0,[690,810],[0,804],[0,792],[0,780],[0,762],[0,750],[0,732],[0,720],[0,876],[0,900],[0,906],[0,906],[0,906],[0,900],[0,888],[0,870],[0,852],[0,810],[0,744],[246,678],[372,642],0,0,0,0,0,0,0,0,0,0,0,0,0],"m":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,[396,828],[204,876],[120,924],[90,942],[72,954],[54,1080],[54,1080],[54,1080],[54,1080],[60,1080],[66,912],[84,894],[114,828],[228,600],0,0,0],"n":[[264,654],[264,654],[258,654],[258,660],[252,660],[252,660],[252,660],[252,666],[246,666],[252,666],[252,666],[252,660],[252,660],[252,660],[258,660],[264,654],[264,654],[264,660],[246,666],[246,666],[246,666],[252,660],[252,660],[246,666],[246,666],[246,666],[246,666],[246,666],[252,666],[252,666],[246,666],[246,666],[246,666],[246,666],[264,654],[324,594],0,0,0,0],"o":[[456,504],[342,504],[252,504],[210,510],[204,510],[198,516],[198,516],[198,522],[204,522],[204,528],[204,528],[210,534],[210,534],[210,540],[216,540],[216,546],[216,546],[216,552],[222,552],[222,558],[228,558],[222,564],[228,564],[246,570],[522,570],[252,576],[528,576],[252,582],[252,582],[264,582],[258,588],[540,588],[264,594],[270,594],[270,600],[264,600],[558,606],[270,606],[270,612],[564,612]],"p":[[444,654],[450,654],[444,654],[450,654],[444,654],[444,654],[444,654],[444,654],[444,654],[444,654],[444,654],[444,654],[444,660],[444,1080],[444,1080],[450,1080],[450,1080],[468,1080],[468,1080],[468,1080],[468,1080],[462,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,1080],[0,714],[468,666],[468,660],[468,648],[468,636],[468,636],[468,636],[468,636],[468,636],[468,642],[468,642],[468,642],[468,642]],"r":[[366,774],[366,786],[360,798],[354,810],[348,822],[342,828],[342,840],[336,852],[330,864],[324,870],[324,882],[318,894],[312,906],[306,912],[306,918],[312,924],[306,930],[300,942],[294,954],[294,966],[288,972],[282,984],[282,996],[276,1002],[270,1014],[264,1026],[264,1038],[258,1044],[252,1056],[246,1068],[246,1080],[240,1080],[234,1080],[228,1080],[228,1080],[222,1080],[216,1080],[210,1080],[210,1080],[204,1080]],"v":[0,0,0,0,0,0,0,0,0,0,0,0,[438,816],[366,888],[324,930],[288,966],[246,990],[228,1002],[222,1014],[216,1032],[216,1038],[240,1032],[252,1014],[264,1008],[288,966],[324,936],[372,888],[438,822],0,0,0,0,0,0,0,0,0,0,0,0],"x":[0,[840,1080],[774,1080],[744,1080],[726,1080],[714,1080],[714,1080],[714,1080],[726,1080],[756,1080],[738,1080],[690,1080],[660,1080],[636,1080],[618,1080],[612,1080],[612,1080],[612,1080],[618,1080],[636,1080],[660,1080],[696,1080],[744,1080],[696,1080],[642,1080],[606,1080],[576,1080],[552,1080],[528,1080],[516,1080],[510,1080],[504,1080],[504,1080],[510,1080],[516,1080],[528,1080],[552,1080],[576,1080],[612,1080],[654,1080]],"y":[[282,744],[282,744],[282,756],[282,774],[282,774],[282,774],[282,762],[288,738],[306,696],[336,672],[378,666],[378,660],[378,636],[396,612],[402,612],[402,606],[402,612],[402,612],[402,606],[402,612],[402,618],[402,618],[402,630],[402,630],[402,648],[402,768],[360,834],[696,846],[696,846],[696,846],[696,840],[570,840],[372,840],[330,834],[330,750],[330,738],[336,732],[366,720],[444,702],[516,618]],"z":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,[528,840],[246,846],[234,858],[234,864],[222,870],[210,876],[210,882],[210,888],[210,894],[210,900],[210,912],[210,918],[210,924],[210,930],[210,936],[210,942],[210,948],[210,954],[210,954],[210,954],[210,954],[210,954],[210,954]]};
/* ---------- 转动的画面：把“入场”和“循环”两段视频首尾接成一段 ----------
   只重写 MP4 的目录表，画面数据原样照搬、只存一份，循环那段在目录里重复引用很多遍：放映时一直转、没有接缝，文件不变大。
   cut = 每段用前几帧（要落在能干净切开的位置，由 cleanCut 往前找） */
const MP4={
 u32:(b,o)=>(b[o]<<24|b[o+1]<<16|b[o+2]<<8|b[o+3])>>>0,
 box(b,from,to,name){for(let o=from;o<to;){const n=this.u32(b,o);if(String.fromCharCode(...b.subarray(o+4,o+8))===name)return{o,n,b:b.subarray(o,o+n)};if(n<8)break;o+=n}return null},
 path(b,p){let r={o:0,n:b.length};for(const k of p){const q=this.box(b,r.o+(r.top?8:0),r.o+r.n,k);if(!q)return null;r={...q,top:true}}return r},
 read(b){const T='moov.trak.mdia.minf.stbl'.split('.'),g=k=>this.path(b,[...T,k])?.b,u=(x,o)=>this.u32(x,o),S=[],sz=g('stsz'),n=u(sz,16),fix=u(sz,12);for(let i=0;i<n;i++)S.push({size:fix||u(sz,20+i*4),cto:0,sync:false});
  let i=0;const tt=g('stts');for(let k=0,m=u(tt,12);k<m;k++)for(let c=u(tt,16+k*8);c--;)S[i++].dur=u(tt,20+k*8);const ct=g('ctts');i=0;if(ct)for(let k=0,m=u(ct,12);k<m;k++)for(let c=u(ct,16+k*8);c--;)S[i++].cto=u(ct,20+k*8);
  const ss=g('stss');if(ss)for(let k=0,m=u(ss,12);k<m;k++)S[u(ss,16+k*4)-1].sync=true;else S.forEach(s=>s.sync=true);
  const co=g('stco'),sc=g('stsc'),C=u(co,12),R=[];for(let k=0,m=u(sc,12);k<m;k++)R.push([u(sc,16+k*12),u(sc,20+k*12)]);i=0;for(let c=1;c<=C;c++){let per=R[0][1];for(const [f,p] of R)if(c>=f)per=p;let o=u(co,16+(c-1)*4);for(let k=0;k<per&&i<n;k++){S[i].off=o;o+=S[i].size;i++}}
  const el=this.path(b,['moov','trak','edts','elst'])?.b;return{S,start:el?u(el,20):Math.min(...S.map(s=>s.cto)),b}},
 /* 前 k 个包正好是前 k 帧，这样的 k 里不超过 want 的最大一个 */
 cleanCut(f,want){let t=0,m=0,best=1;const step=f.S[0].dur;for(let i=0;i<f.S.length&&i<want;i++){m=Math.max(m,Math.round((t+f.S[i].cto-f.start)/step));t+=f.S[i].dur;if(m===i)best=i+1}return best},
 /* 只露出画面的一块：不重新压缩，只改视频头里的“裁切参数”，画面数据一个字节不动。
    q = {x,y,w,h}，单位是视频像素：x 要 64 的倍数、其余要偶数；顺便把颜色写成 sRGB，和图片的颜色对齐。
    两处都要写：苹果的解码器只认 MP4 里的 clap（有效画面），别家认 H.264 头里的裁切；所以 stsd 里的尺寸仍写整幅的 */
 sps(nal,q){const b=[];for(let i=0;i<nal.length;i++){if(i>1&&nal[i]===3&&nal[i-1]===0&&nal[i-2]===0)continue;b.push(nal[i])}
  let p=8,o=[];const bit=()=>b[p>>3]>>(7-(p++&7))&1,u=n=>{let v=0;while(n--)v=v*2+bit();return v},ue=()=>{let z=0;while(!bit())z++;return 2**z-1+u(z)},se=()=>{const k=ue();return k&1?(k+1)/2:-k/2},put=(v,n)=>{for(let i=n-1;i>=0;i--)o.push(Math.floor(v/2**i)&1)},pue=v=>{const k=Math.floor(Math.log2(v+1));put(0,k);put(v+1,k+1)},copy=(a,z)=>{for(let i=a;i<z;i++)o.push(b[i>>3]>>(7-(i&7))&1)};
  const prof=u(8);u(16);ue();if([100,110,122,244,44,83,86,118,128].includes(prof)){if(ue()===3)bit();ue();ue();bit();if(bit())for(let i=0;i<8;i++)if(bit()){let a=8,n=8;for(let j=0;j<(i<6?16:64);j++){if(n)n=(a+se()+256)%256;a=n||a}}}
  ue();const poc=ue();if(poc===0)ue();else if(poc===1){bit();se();se();for(let n=ue();n--;)se()}ue();bit();const W=(ue()+1)*16,h=ue()+1,fr=bit(),H=h*16*(2-fr);if(!fr)bit();bit();
  copy(0,p);const c=bit()?[ue(),ue(),ue(),ue()]:[0,0,0,0],vw=W-2*(c[0]+c[1]),vh=H-2*(c[2]+c[3]);
  o.push(1);[c[0]+q.x/2,c[1]+(vw-q.x-q.w)/2,c[2]+q.y/2,c[3]+(vh-q.y-q.h)/2].forEach(pue);
  const vui=p;if(bit()){if(bit()&&u(8)===255)u(32);if(bit())bit();if(bit()){u(4);if(bit()){copy(vui,p+8);p+=16;put(13,8)}else copy(vui,p)}else copy(vui,p)}else copy(vui,p);
  let end=b.length*8;while(!(b[end-1>>3]>>(7-(end-1&7))&1))end--;copy(p,end);while(o.length%8)o.push(0);
  const out=[nal[0]];for(let i=0,z=0;i<o.length;i+=8){const v=parseInt(o.slice(i,i+8).join(''),2);if(i===0){continue}if(z>=2&&v<=3){out.push(3);z=0}out.push(v);z=v?0:z+1}return Uint8Array.from(out)},
 window(stsd,q){let i=0;for(;i<stsd.length-4;i++)if(stsd[i]===97&&stsd[i+1]===118&&stsd[i+2]===99&&stsd[i+3]===67)break;const at=i-4,len=this.u32(stsd,at),c=stsd.subarray(at,at+len),n=c[13]&31,parts=[c.subarray(8,14)];let o=14;for(let k=0;k<n;k++){const L=c[o]<<8|c[o+1],s=this.sps(c.subarray(o+2,o+2+L),q);parts.push(Uint8Array.of(s.length>>8,s.length&255),s);o+=2+L}parts.push(c.subarray(o));
  const body=parts.reduce((a,x)=>[...a,...x],[]),d=body.length+8-len,r=new Uint8Array(stsd.length+d),v=new DataView(r.buffer);r.set(stsd.subarray(0,at));v.setUint32(at,body.length+8);r.set([97,118,99,67],at+4);r.set(body,at+8);r.set(stsd.subarray(at+len),at+8+body.length);
  v.setUint32(0,r.length);v.setUint32(16,this.u32(stsd,16)+d);const FW=v.getUint16(48),FH=v.getUint16(50);for(let k=0;k<r.length-14;k++)if(r[k]===99&&r[k+1]===111&&r[k+2]===108&&r[k+3]===114)v.setUint16(k+10,13);
  const z=new Uint8Array(r.length+40),V=new DataView(z.buffer);z.set(r);V.setUint32(r.length,40);z.set([99,108,97,112],r.length+4);[q.w,1,q.h,1,2*q.x+q.w-FW,2,2*q.y+q.h-FH,2].forEach((n,k)=>V.setInt32(r.length+8+k*4,n));V.setUint32(0,z.length);V.setUint32(16,V.getUint32(16)+40);return z},
 /* 只要入场的前 n 帧，最后 8 帧越放越慢，像自己停稳了一样；最后一帧多留 6 秒 */
 settle(a,n,asis=false/* 原样放完，不再另外减速 */){const A=this.read(a),d=A.S[0].dur,slow=[1.05,1.2,1.45,1.75,2.1,2.6,3.2,3.9],T=[0];for(let i=0;i<n-1;i++)T.push(Math.round(T[i]+d*(!asis&&i>=n-9?slow[i-n+9]:1)));const S=A.S.slice(0,n);let t=0;const pts=S.map(s=>{const p=t+s.cto;t+=s.dur;return p}),rank=pts.map(p=>pts.filter(q=>q<p).length),lag=Math.max(...rank.map((r,i)=>T[i]-T[r])),last=this.u32(this.path(a,['moov','trak','mdia','mdhd']).b,20)*6;
  const L=S.map((s,i)=>({...s,dur:i<n-1?T[i+1]-T[i]:last,cto:T[rank[i]]-T[i]+lag})),st=this.path(a,['moov','trak','mdia','minf','stbl','stsd']).b,W=st[48]<<8|st[49],H=st[50]<<8|st[51];const f=this.join(a,a,n,0,0,{x:0,y:0,w:W,h:H},{S:L,start:lag});return{...f,seconds:T[n-1]/this.u32(this.path(a,['moov','trak','mdia','mdhd']).b,20)}},
 join(a,b,cutA,cutB,times,win,use){
  const A=use||this.read(a),B=use||this.read(b),start=Math.max(A.start,B.start),SA=A.S.slice(0,cutA),SB=B.S.slice(0,cutB),bytes=S=>S.reduce((q,s)=>q+s.size,0),nA=bytes(SA),nB=bytes(SB),put=(o,v)=>{o.push(v>>>24&255,v>>>16&255,v>>>8&255,v&255)},cat=L=>{const r=new Uint8Array(L.reduce((q,x)=>q+x.length,0));let p=0;for(const x of L){r.set(x,p);p+=x.length}return r},box=(name,...P)=>{const body=cat(P.map(x=>x instanceof Uint8Array?x:Uint8Array.from(x))),r=new Uint8Array(body.length+8);new DataView(r.buffer).setUint32(0,r.length);for(let i=0;i<4;i++)r[4+i]=name.charCodeAt(i);r.set(body,8);return r};
  const table=(name,w,rows,head=[0,0,0,0])=>{const r=new Uint8Array(16+rows.length*w*4),v=new DataView(r.buffer);v.setUint32(0,r.length);for(let i=0;i<4;i++)r[4+i]=name.charCodeAt(i);r.set(head,8);v.setUint32(12,rows.length);let p=16;for(const x of rows)for(let k=0;k<w;k++){v.setUint32(p,x[k]);p+=4}return r};
  const runs=L=>{const R=[];for(const v of L){const r=R.at(-1);if(r&&r[1]===v)r[0]++;else R.push([1,v])}return R},all=[...SA.map(s=>({...s,cto:s.cto+start-A.start}))],loop=SB.map(s=>({...s,cto:s.cto+start-B.start}));for(let i=0;i<times;i++)all.push(...loop);
  const total=all.reduce((q,s)=>q+s.dur,0),per=24,chunks=(S,base)=>{const r=[];let o=base;for(let i=0;i<S.length;i+=per){const g=S.slice(i,i+per);r.push([o,g.length]);o+=bytes(g)}return r};
  const CA=chunks(SA,0),CB=chunks(SB,nA),CH=[...CA];for(let i=0;i<times;i++)CH.push(...CB);const stsc=[];CH.forEach(([,k],i)=>{if(!stsc.length||stsc.at(-1)[1]!==k)stsc.push([i+1,k,1])});
  const sync=[];let k=0;for(const s of all){k++;if(s.sync)sync.push([k])}
  const pick=q=>{const s=this.path(q,['moov','trak','mdia','minf','stbl','stsd']).b;let i=0;for(;i<s.length-4;i++)if(s[i]===97&&s[i+1]===118&&s[i+2]===99&&s[i+3]===67)break;return{s,level:s[i+7]}},da=pick(a),db=pick(b),stsd0=(da.level>=db.level?da:db).s,stsd=win?this.window(stsd0,win):stsd0;
  const G=(...p)=>this.path(a,p).b.slice(),mvhd=G('moov','mvhd'),tkhd=G('moov','trak','tkhd'),mdhd=G('moov','trak','mdia','mdhd'),set=(x,o,v)=>new DataView(x.buffer).setUint32(o,v),scale=this.u32(mdhd,20),film=Math.round(total/scale*this.u32(mvhd,20));set(mvhd,24,film);set(tkhd,28,film);set(mdhd,24,total);if(win){set(tkhd,tkhd.length-8,win.w*65536);set(tkhd,tkhd.length-4,win.h*65536)}
  const stsz=(()=>{const r=new Uint8Array(20+all.length*4),v=new DataView(r.buffer);v.setUint32(0,r.length);r.set([115,116,115,122],4);v.setUint32(16,all.length);all.forEach((s,i)=>v.setUint32(20+i*4,s.size));return r})();
  const elst=[0,0,0,0,0,0,0,1];put(elst,film);put(elst,start);elst.push(0,1,0,0);
  const moov=at=>box('moov',mvhd,box('trak',tkhd,box('edts',box('elst',elst)),box('mdia',mdhd,G('moov','trak','mdia','hdlr'),box('minf',G('moov','trak','mdia','minf','vmhd'),G('moov','trak','mdia','minf','dinf'),box('stbl',stsd,table('stts',2,runs(all.map(s=>s.dur))),table('ctts',2,runs(all.map(s=>s.cto))),table('stss',1,sync),table('stsc',3,stsc),stsz,table('stco',1,CH.map(([o])=>[at+o])))))));
  const ftyp=this.box(a,0,a.length,'ftyp').b,size=moov(0).length,at=ftyp.length+size+8,head=new Uint8Array(8);new DataView(head.buffer).setUint32(0,nA+nB+8);head.set([109,100,97,116],4);
  const raw=(q,S)=>cat(S.map(s=>q.subarray(s.off,s.off+s.size)));return{bytes:cat([ftyp,moov(at),head,raw(a,SA),raw(b,SB)]),seconds:total/scale,enter:SA.reduce((q,s)=>q+s.dur,0)/scale}}
};
/* ---------- 字体：正文 = 次要字体，粗体标题 = 主要字体；中文、西文各一款，四款都嵌在文件里 ---------- */
const LG=(document.documentElement.lang||'zh').startsWith('en')?'en-US':'zh-CN',FONT={hei:'Steel Hei',heiB:'Steel Hei Bold',din:'Steel Din',dinB:'Steel Din Bold'};
/* 字体里“一个字号”= 网页的 1.1 倍（见 mkfonts.py） */
const PT=px=>Math.round(px*50*1.1);
const bold=w=>+w>=550||w==='bold',typeface=(b,hei)=>`<a:latin typeface="+${b?'mj':'mn'}-${hei?'ea':'lt'}"/><a:ea typeface="+${b?'mj':'mn'}-ea"/>`;
const ruler=document.createElement('canvas').getContext('2d'),pairGap=(a,b,cs)=>{if(!b||!/[!-~]/.test(a)||!/[!-~]/.test(b))return 0;ruler.font=`${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;const w=t=>ruler.measureText(t).width;return w(a+b)-w(a)-w(b)};
/* 网页里中圆点、中文引号、破折号用的是汉字那款字；PPT 会把它们当西文，所以单独成一段写明 */
const HEI=LG==='zh-CN'?/([ \u00b7\u2010-\u203f]*[\u00b7\u2010-\u203f][ \u00b7\u2010-\u203f]*)/:/(\u00b7)/;
const packed=()=>JSON.parse(document.getElementById('pptx-fonts')?.textContent||'{}');
const SVGNS='http://www.w3.org/2000/svg',sleep=ms=>new Promise(r=>setTimeout(r,ms));

/* ---------- 画：把留下来的东西单独画一遍，得到和网页一样的图 ---------- */
/* 只带这一页真的用到的样式（样式里有几兆的贴图，全带上会很慢） */
function cssFor(root){const out=[],use=s=>{try{const q=s.replace(/::?(before|after|first-line|first-letter)\b/g,'');return root.matches(q)||!!root.querySelector(q)}catch{return false}};
 const walk=L=>{for(const r of L){if(r.type===1){/* 离开网页以后外面没有 html 标签了，英文专用的样式改挂在外层的 div 上 */if(use(r.selectorText))out.push(r.cssText.replace(/html\[lang=/g,'div[lang='))}else if(r.type===4&&matchMedia(r.conditionText).matches&&!/print/.test(r.conditionText))walk(r.cssRules)}};for(const s of document.styleSheets)try{walk(s.cssRules)}catch{}
 const v=getComputedStyle(document.documentElement);return ':root{'+[...v].filter(k=>k.startsWith('--')).map(k=>k+':'+v.getPropertyValue(k)).join(';')+'}*{box-sizing:border-box}'+out.join('\n')}
/* node = 改好的整页（1920×1080）；b = 要的那一块；k = 倍数 */
async function paint(node,css,b,k){node.style.cssText+=';position:absolute;inset:0;width:1920px;height:1080px;visibility:visible;opacity:1;transform:none;translate:none;scale:none';
 const html=new XMLSerializer().serializeToString(node),w=Math.max(1,Math.round(b.w*k)),h=Math.max(1,Math.round(b.h*k)),svg=`<svg xmlns="${SVGNS}" width="${w}" height="${h}" viewBox="${b.x} ${b.y} ${b.w} ${b.h}"><foreignObject x="0" y="0" width="1920" height="1080" style="overflow:visible"><div xmlns="http://www.w3.org/1999/xhtml" lang="${document.documentElement.lang}" style="position:relative;width:1920px;height:1080px"><style>${css.replace(/&/g,'&amp;').replace(/</g,'&lt;')}</style>${html}</div></foreignObject></svg>`;
 const im=new Image();im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);await im.decode();const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d',{willReadFrequently:true}).drawImage(im,0,0,w,h);return c}
const crop=(c,x,y,w,h)=>{const d=document.createElement('canvas');d.width=Math.round(w);d.height=Math.round(h);d.getContext('2d',{willReadFrequently:true}).drawImage(c,-Math.round(x),-Math.round(y));return d};

/* ---------- 视频 ---------- */
const filmBytes=async id=>new Uint8Array(await (await fetch('data:video/mp4;base64,'+document.getElementById('steel-film-'+id).textContent.trim())).arrayBuffer());
/* 入场 + 循环接成一段，放映半小时也不会停；每个主视觉只拼一次 */
const reels={},WHOLE=new Set(['f'])/* 这几段入场要放到最后一格才算完（回形针弯好），不能提前停 */;
async function reel(key){return reels[key]??=(async()=>{const a=await filmBytes(key+'-in'),b=await filmBytes(key+'-lp'),lap=k=>+document.getElementById('steel-film-'+key+k).dataset.lap||0,A=MP4.read(a),B=MP4.read(b),step=f=>Math.round(f.S[0].dur),T=15360,na=lap('-in')?MP4.cleanCut(A,Math.round(lap('-in')*T/step(A))):A.S.length,nb=lap('-lp')?MP4.cleanCut(B,Math.round(lap('-lp')*T/step(B))+1):B.S.length;
 return{first:await frameOf(a),enter:()=>WHOLE.has(key)?MP4.settle(a,A.S.length,true):MP4.settle(a,MP4.cleanCut(A,Math.round((lap('-in')||2.2)*.86*T/step(A)))),cut:q=>MP4.join(a,b,na,nb,Math.ceil(1800/(nb*step(B)/T)),{x:q.x*4/3,y:q.y*4/3,w:q.w*4/3,h:q.h*4/3})}})()}
/* WPS 放映时，正在播的视频永远盖在最上面，字压不住它。所以分两种：
   1. 主体经过的地方能用一条“整高”或“整宽”的长条框住、里面又没有字：视频只占这一条，入场接循环，一直转。
      （WPS 会把视频框取整到屏幕的点，多出来的一点露黑底，像一条细线。长条的两头都在页面外，黑线就看不见）
   2. 框不住（字在对角、主体横穿整页）：返回 null，改用 enterOnly，整页视频只放入场那一下，停稳以后让开，字再出来。
      试过拆成几块视频同时播：WPS 里各块差 1—3 帧，快转时会裂开，不能用。
   M = 每 48 像素一列，主体经过的上下范围；T = 每段字的框 */
function strip(M,T){const cols=M.map((m,i)=>m&&[i*48,m[0],m[1]]).filter(Boolean);if(!cols.length)return null;const x0=cols[0][0],x1=cols.at(-1)[0]+48,y0=Math.floor(Math.min(...cols.map(c=>c[1]))/3)*3,y1=Math.ceil(Math.max(...cols.map(c=>c[2]))/3)*3,free=r=>!T.some(t=>t.x-6<r.x+r.w&&t.x+t.w+6>r.x&&t.y-6<r.y+r.h&&t.y+t.h+6>r.y);
 return[{x:x0,y:0,w:x1-x0,h:H,pad:'y'},{x:0,y:y0,w:W,h:y1-y0,pad:'x'}].filter(free).sort((a,b)=>a.w*a.h-b.w*b.h)[0]||null}
/* 视频在页面上的框。WPS：宽高 = 四舍五入 + 1 点，位置取整。按这台电脑的屏幕反着补，让取整以后正好对上；
   和视频内容差的那一点写成裁切（可正可负），PowerPoint 按裁切放，也不变形 */
function frameFor(q){const s=Math.min((globalThis.screen?.width||1470)/W,(globalThis.screen?.height||956)/H),p=s>.4&&s<2.2?s:.77,g=6,fit=(a,n)=>{const u=Math.round((a+n)*p)-Math.round(a*p);return[a,(u-1)/p]},wide=(a,n)=>[a-g,n+2*g-1/p],[x,w]=q.pad==='x'?wide(q.x,q.w):fit(q.x,q.w),[y,h]=q.pad==='y'?wide(q.y,q.h):fit(q.y,q.h),e=v=>Math.round(v*1e5);
 return{b:{x,y,w,h},src:`<a:srcRect l="${e((x-q.x)/q.w)}" t="${e((y-q.y)/q.h)}" r="${e((q.x+q.w-x-w)/q.w)}" b="${e((q.y+q.h-y-h)/q.h)}"/>`}}
/* 视频里某一刻的画面 */
async function frameOf(bytes,at=0,k=1){const v=document.createElement('video'),u=URL.createObjectURL(new Blob([bytes],{type:'video/mp4'})),on=(e,f)=>new Promise((ok,no)=>{v['on'+e]=ok;v.onerror=()=>no(Error('视频读不出来'));f()});v.muted=true;v.playsInline=true;v.preload='auto';await on('loadeddata',()=>v.src=u);if(at)await on('seeked',()=>v.currentTime=at);const c=document.createElement('canvas');c.width=1920*k;c.height=1080*k;for(let i=0;i<40&&v.readyState<2;i++)await sleep(50);await sleep(30);c.getContext('2d',{willReadFrequently:true}).drawImage(v,0,0,c.width,c.height);v.removeAttribute('src');v.load();URL.revokeObjectURL(u);return c}

/* ---------- 动效：换成 PPT 自带的动画，翻到这一页自动播 ---------- */
const OUT=t=>{let a=0,b=1,m=.5;for(let i=0;i<24;i++){m=(a+b)/2;const x=3*(1-m)**2*m*.16+3*(1-m)*m*m*.3+m**3;x<t?a=m:b=m}return t<=0?0:t>=1?1:3*(1-m)**2*m*1+3*(1-m)*m*m*1+m**3};
const KEYS=[0,.05,.1,.16,.24,.34,.48,.7,1];
class Motion{
 constructor(){this.main=[];this.build=[];this.films=[];this.hidden=[];this.n=2}
 id(){return ++this.n} ms(v){return Math.max(1,Math.round(v))}
 tgt(i,inner=''){return `<p:tgtEl>${inner?`<p:spTgt spid="${i}">${inner}</p:spTgt>`:`<p:spTgt spid="${i}"/>`}</p:tgtEl>`}
 show(t){return `<p:set><p:cBhvr><p:cTn id="${this.id()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>${t}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>`}
 filter(t,f,dur,more=''){return `<p:animEffect transition="in" filter="${f}"><p:cBhvr><p:cTn id="${this.id()}" dur="${this.ms(dur)}"${more}/>${t}</p:cBhvr></p:animEffect>`}
 track(t,attr,dur,V){return `<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="${this.id()}" dur="${this.ms(dur)}" fill="hold"/>${t}<p:attrNameLst><p:attrName>${attr}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst>${V.map(([a,v])=>`<p:tav tm="${Math.round(a*100000)}"><p:val><p:strVal val="${v}"/></p:val></p:tav>`).join('')}</p:tavLst></p:anim>`}
 effect(preset,sub,delay,kids,{grp=true,cls='entr',iterate=''}={}){const me=this.id();this.main.push([delay,`<p:par><p:cTn id="${me}" presetID="${preset}" presetClass="${cls}" presetSubtype="${sub}" fill="hold"${grp?' grpId="0"':''} nodeType="withEffect"><p:stCondLst><p:cond delay="${Math.max(0,Math.round(delay))}"/></p:stCondLst>${iterate}<p:childTnLst>${kids}</p:childTnLst></p:cTn></p:par>`])}
 /* 标题：一个字一个字从下沿升起来（英文一个词一个词） */
 letters(id,delay,word){const t=this.tgt(id);this.effect(12,4,delay,this.show(t)+this.filter(t,'slide(fromBottom)',900,' decel="100000"'),{iterate:`<p:iterate type="${word?'wd':'lt'}"><p:tmAbs val="${word?90:62}"/></p:iterate>`});this.build.push(`<p:bldP spid="${id}" grpId="0"/>`)}
 /* 其他文字：淡入，同时往上走一小段 */
 rise(id,delay,px=22,dur=900){const t=this.tgt(id),y=px/H;this.effect(42,0,delay,this.show(t)+this.filter(t,'fade',dur*.45)+this.track(t,'ppt_y',dur,KEYS.map(k=>[k,k===1?'#ppt_y':`#ppt_y+${(y*(1-OUT(k))).toFixed(5)}`])));this.build.push(`<p:bldP spid="${id}" grpId="0"/>`)}
 /* 放映开始 ms 毫秒后藏起来 */
 hide(id,ms){this.effect(1,0,ms,this.show(this.tgt(id)).replace('"visible"','"hidden"'),{grp:false,cls:'exit'})}
 /* 慢慢淡掉，再藏起来 */
 out(id,ms,dur){const t=this.tgt(id);this.effect(10,0,ms,this.filter(t,'fade',dur).replace('transition="in"','transition="out"')+`<p:set><p:cBhvr><p:cTn id="${this.id()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="${dur-1}"/></p:stCondLst></p:cTn>${t}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="hidden"/></p:to></p:set>`,{grp:false,cls:'exit'})}
 /* 视频：先挪到页面外面开始播，画面出来了再挪回来。不然 WPS 会先黑一下。end = 放完入场就让开 */
 film(id,sec,cx,end){const go=(v,ms)=>this.effect(0,0,ms,`<p:set><p:cBhvr><p:cTn id="${this.id()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>${this.tgt(id)}<p:attrNameLst><p:attrName>ppt_x</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="${v}"/></p:to></p:set>`,{grp:false,cls:'emph'});go('3',0);
  this.effect(1,0,0,`<p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="${this.id()}" dur="${Math.round(sec*1000)}" fill="hold"/>${this.tgt(id)}</p:cBhvr></p:cmd>`,{grp:false,cls:'mediacall'});go(cx.toFixed(6),130);if(end)go('3',end+130);this.films.push(id)}
 /* 只在编辑、缩略图、打印时看得见：放映时要点它自己才出现，而它是藏着的，所以永远点不到 */
 never(id){this.hidden.push(id)}
 /* 图表从下往上长：矮的先到顶，高的后到顶。WPS 不认“按类别一根一根来”，会整张重播，所以整张一起 */
 grow(id,delay,dur){const t=this.tgt(id);this.effect(22,4,delay,this.show(t)+this.filter(t,'wipe(down)',dur));this.build.push(`<p:bldGraphic spid="${id}" grpId="0"><p:bldAsOne/></p:bldGraphic>`)}
 wipe(id,delay,dur,slow=0,dir='left'){const t=this.tgt(id);this.effect(22,{left:8,right:2,up:1,down:4}[dir],delay,this.show(t)+this.filter(t,`wipe(${dir})`,dur,slow?` decel="${Math.round(slow*100000)}"`:''));this.build.push(`<p:bldGraphic spid="${id}" grpId="0"><p:bldAsOne/></p:bldGraphic>`)}
 fade(id,delay,dur){const t=this.tgt(id);this.effect(10,0,delay,this.show(t)+this.filter(t,'fade',dur));this.build.push(`<p:bldGraphic spid="${id}" grpId="0"><p:bldAsOne/></p:bldGraphic>`)}
 /* 图片：从 (dx,dy) 像素外滑到位 */
 slide(id,delay,dx,dur,dy=0,soft){const t=this.tgt(id),K=(a,v)=>KEYS.map(k=>[k,k===1?'#ppt_'+a:`#ppt_${a}${v*(1-OUT(k))<0?'-':'+'}${Math.abs(v*(1-OUT(k))).toFixed(5)}`]);this.effect(42,0,delay,this.show(t)+(soft?this.filter(t,'fade',dur*.35):'')+(dx?this.track(t,'ppt_x',dur,K('x',dx/W)):'')+(dy?this.track(t,'ppt_y',dur,K('y',dy/H)):''),{grp:false})}
 xml(){if(!this.main.length&&!this.hidden.length)return'';const L=this.main.sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join(''),a=this.id(),b=this.id();
  const seq=`<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst><p:par><p:cTn id="${a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst><p:par><p:cTn id="${b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>${L}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>`;
  const off=this.hidden.map(i=>{const t=this.tgt(i),q=`<p:cond evt="onClick" delay="0">${t}</p:cond>`,[s,u,v,w]=[1,2,3,4].map(()=>this.id());return `<p:seq concurrent="1" nextAc="seek"><p:cTn id="${s}" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq"><p:stCondLst>${q}</p:stCondLst><p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync><p:childTnLst><p:par><p:cTn id="${u}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="${v}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="${w}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" nodeType="clickEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>${this.show(t)}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn><p:nextCondLst>${q}</p:nextCondLst></p:seq>`}).join('');
  const media=this.films.map(i=>`<p:video><p:cMediaNode vol="0" mute="1"><p:cTn id="${this.id()}" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst></p:cTn>${this.tgt(i)}</p:cMediaNode></p:video>`).join('');
  return `<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>${this.main.length?seq:''}${off}${media}</p:childTnLst></p:cTn></p:par></p:tnLst>${this.build.length?`<p:bldLst>${this.build.join('')}</p:bldLst>`:''}</p:timing>`}
}

/* ---------- 一页 ---------- */
/* 只留有东西的那一块；整张都是空的就返回 null */
function trim(c,full){const k=c.width/full.w,g=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let x0=c.width,y0=c.height,x1=-1,y1=-1;for(let y=0;y<c.height;y++)for(let x=y&1;x<c.width;x+=2)if(g[(y*c.width+x)*4+3]>2){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}if(x1<0)return null;x0=Math.max(0,x0-3);y0=Math.max(0,y0-3);x1=Math.min(c.width,x1+4);y1=Math.min(c.height,y1+4);return{c:crop(c,x0,y0,x1-x0,y1-y0),b:{x:full.x+x0/k,y:full.y+y0/k,w:(x1-x0)/k,h:(y1-y0)/k}}}
class Slide{
 constructor(pack,root){this.pack=pack;this.root=root;this.o=root.getBoundingClientRect();this.k=W/this.o.width;this.xml=[];this.rels=[];this.id=1;this.titled=false;this.motion=new Motion()}
 nid(n,alt,more=''){return `<p:cNvPr id="${++this.id}" name="${esc(n)} ${this.id}"${alt?` descr="${esc(alt)}"`:''}${more}/>`}
 rel(type,target){const old=this.rels.find(r=>r[1]===type&&r[2]===target);if(old)return old[0];const id='rId'+(this.rels.length+2);this.rels.push([id,type,target]);return id}
 box(r){return{x:(r.left-this.o.left)*this.k,y:(r.top-this.o.top)*this.k,w:r.width*this.k,h:r.height*this.k}}
 xfrm(b,tag='a'){return `<${tag}:xfrm><a:off x="${E(b.x)}" y="${E(b.y)}"/><a:ext cx="${Math.max(0,E(b.w))}" cy="${Math.max(0,E(b.h))}"/></${tag}:xfrm>`}

 /* ---- 字 ---- */
 /* 大标题里的西文：网页会按字母组合收紧（“r.”“Le”），PowerPoint 靠字体里的间距表，WPS 不认，所以直接写在字距上；这时把软件自己的那份关掉（kern=0），免得收两遍 */
 runXML(text,cs,gap=0){if(!text)return'';const px=parseFloat(cs.fontSize),ls=(parseFloat(cs.letterSpacing)||0)+gap,lat=/[A-Za-z]{2}/.test(text),big=lat&&px>=60,run=(t,hei,sp)=>`<a:r><a:rPr lang="${LG}" altLang="${LG==='zh-CN'?'en-US':'zh-CN'}" sz="${PT(px)}" b="0" kern="${lat?0:1200}"${Math.round(sp*50)?` spc="${Math.round(sp*50)}"`:''} dirty="0">${fill(rgba(cs.color)||{hex:'000000',a:1})}${typeface(bold(cs.fontWeight),hei)}</a:rPr><a:t>${esc(t)}</a:t></a:r>`;
  return text.split(HEI).map((t,i)=>{if(!t)return'';if(!lat||i%2)return run(t,i%2,ls);const A=[...t],K=A.map((c,j)=>pairGap(c,A[j+1],cs));/* 小字：字母之间收紧的总量平均摊开，不然一行越往后越偏 */if(!big)return run(t,0,ls+K.reduce((x,k)=>x+k,0)/A.length);const far=k=>Math.abs(k)>=px*.045,near=K.filter(k=>!far(k)),avg=near.reduce((x,k)=>x+k,0)/Math.max(1,near.length),out=[];/* 特别明显的单独收，其余的差额平均摊到整行：段数少，改字才顺手 */A.forEach((c,j)=>{const sp=ls+(far(K[j])?K[j]:avg),z=out.at(-1);if(z&&Math.abs(z[1]-sp)<.1)z[0]+=c;else out.push([c,sp])});return out.map(([a,sp])=>run(a,0,sp)).join('')}).join('')}
 lines(el){const out=[[]],walk=n=>{for(const c of n.childNodes){if(c.nodeType===3){const t=c.nodeValue.replace(/[ \t\r\n]+/g,' ');if(t&&!(t===' '&&!out.at(-1).length))out.at(-1).push({t,cs:getComputedStyle(n),node:c})}else if(c.nodeType===1){const d=getComputedStyle(c).display;if(c.tagName==='BR')out.push([]);else if(d!=='none'){if(d==='block'&&out.at(-1).length)out.push([]);walk(c);if(d==='block'&&c.nextSibling)out.push([])}}}};walk(el);
  for(const r of out)if(r.length){r[0].t=r[0].t.replace(/^ /,'');r.at(-1).t=r.at(-1).t.replace(/ $/,'')}while(out.length>1&&!out.at(-1).length)out.pop();return this.soft(out)}
 /* 网页自己折的行，在同一个地方断开；两段字之间的空隙记在前一段上 */
 soft(out){const g=document.createRange(),res=[];for(const row of out){let cur=[],pr=null;for(const r of row){if(!r.node){cur.push(r);continue}let t='',last=null;const s=r.node.nodeValue;for(let i=0;i<s.length;i++){const c=s[i];if(/\s/.test(c)){if(t&&!t.endsWith(' ')||!t&&cur.length)t+=' ';continue}g.setStart(r.node,i);g.setEnd(r.node,i+1);const q=[...g.getClientRects()].at(-1);if(!q||!q.width&&!q.height){t+=c;continue}
   if(pr&&q.left<pr.right-q.width*.5&&q.top>pr.top+pr.height*.45){if(t.trim())cur.push({t:t.replace(/ $/,''),cs:r.cs});else if(cur.length)cur.at(-1).t=cur.at(-1).t.replace(/ $/,'');if(cur.length)res.push(cur);cur=[];t=''}else if(pr&&!t&&cur.length){const d=(q.left-pr.right)*this.k;if(Math.abs(d)>.7)cur.at(-1).gap=d}
   t+=c;pr=q}if(t)cur.push({t,cs:r.cs})}if(cur.length)res.push(cur)}return res.length?res:[[]]}
 text(el){
  if(!el.textContent.trim())return 0;const cs=getComputedStyle(el),title=!this.titled&&/^H[12]$/.test(el.tagName);if(title)this.titled=true;
  const fs=parseFloat(cs.fontSize),lh=parseFloat(cs.lineHeight)||fs*1.3,al={center:'ctr',right:'r',end:'r'}[cs.textAlign]||'l',L=this.lines(el),n=L.length,b=this.box(el.getBoundingClientRect()),range=document.createRange();range.selectNodeContents(el);/* 每一行实际有多宽：同一行的几段字要连起来量 */const rows=[];for(const q of [...range.getClientRects()].sort((a,b)=>a.top-b.top)){const z=rows.find(o=>q.top<o.b-(o.b-o.t)*.45&&q.bottom>o.t);if(z){z.l=Math.min(z.l,q.left);z.r=Math.max(z.r,q.right);z.b=Math.max(z.b,q.bottom)}else rows.push({l:q.left,r:q.right,t:q.top,b:q.bottom})}const ink=Math.max(0,...rows.map(o=>(o.r-o.l)*this.k));
  /* 每行在哪儿断，网页里已经定好了，照着断。一行没占满的允许折行，改字时不会冲出去；快占满的不折行 */
  const p=`<a:pPr algn="${al}">${n>1?`<a:lnSpc><a:spcPts val="${Math.round(lh*50)}"/></a:lnSpc>`:'<a:lnSpc><a:spcPct val="100000"/></a:lnSpc>'}<a:spcBef><a:spcPts val="0"/></a:spcBef><a:buNone/></a:pPr>`;
  const body=`<a:p>${p}${L.map(r=>r.filter(x=>x.t).map(x=>x.gap?this.runXML([...x.t].slice(0,-1).join(''),x.cs)+this.runXML([...x.t].at(-1),x.cs,x.gap):this.runXML(x.t,x.cs)).join('')).join(`<a:br><a:rPr lang="${LG}" sz="${PT(fs)}"/></a:br>`)}</a:p>`;
  if(n===1){const h=Math.max(lh,fs*1.46),q=range.getBoundingClientRect(),m=q.height?this.box(q):b,zh=Math.max(0,...L[0].map(x=>/[\u3400-\u9fff]/.test(x.t)?parseFloat(x.cs.fontSize):0));/* 汉字的基线比数字高 5% 个字号，补下来（WPS 里量的） */b.y=m.y+m.h/2-h/2+fs*(zh>fs*.8?.073:.025);b.h=h}else{/* 只量字本身：每行外面可能还包着一层带留白的框 */const tw=document.createTreeWalker(el,4),tr=document.createRange();let tn=tw.nextNode();while(tn&&!tn.data.trim())tn=tw.nextNode();if(tn)tr.selectNodeContents(tn);const q0=tn&&[...tr.getClientRects()].filter(q=>q.height)[0];if(q0){const m=this.box(q0);b.y=m.y-(lh-m.h)/2}b.h=n*lh;/* 固定行距时 PPT 把基线放在行高的 80% 处，网页是居中：补上差额。纯西文的行，WPS 会再低 4% 个字号 */b.y+=(/[\u3400-\u9fff]/.test(el.textContent)?.436:.398)*fs-.301*lh}
  const free=el.closest('.st-title,.st-note,.st-lead,.st-sum')?830:0;if(free&&al==='l'&&b.w<free&&b.x+free<W-60&&n===1&&!title)b.w=Math.max(b.w,Math.min(free,ink*1.35));
  b.x+=.5;const wrap=ink<b.w*.9;if(!wrap&&ink*1.03>b.w){const add=ink*1.03+4-b.w;b.x-=al==='ctr'?add/2:al==='r'?add:0;b.w+=add}
  this.xml.push(`<p:sp><p:nvSpPr>${this.nid(title?'标题':'文字')}<p:cNvSpPr${title?'':' txBox="1"'}/><p:nvPr>${title?'<p:ph type="title"/>':''}</p:nvPr></p:nvSpPr><p:spPr>${this.xfrm(b)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="${wrap?'square':'none'}" lIns="0" tIns="0" rIns="0" bIns="0" anchor="${n>1?'t':'ctr'}"><a:noAutofit/></a:bodyPr><a:lstStyle/>${body}</p:txBody></p:sp>`);return this.id}

 /* ---- 图 ---- */
 pic(rid,b,name,alt,{lock,inner='',nv=''}={}){this.xml.push(`<p:pic><p:nvPicPr>${this.nid(name,alt)}<p:cNvPicPr><a:picLocks noChangeAspect="1"${lock?' noMove="1" noResize="1" noRot="1"':''}/></p:cNvPicPr><p:nvPr${nv?`>${nv}</p:nvPr>`:'/>'}</p:nvPicPr><p:blipFill><a:blip r:embed="${rid}"/>${inner}<a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>${this.xfrm(b)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>`);return this.id}
 /* 一层看不见的膜：放映时点到画面也照常翻页，不会把视频按停 */
 glass(){this.xml.push(`<p:sp><p:nvSpPr>${this.nid('透明保护层')}<p:cNvSpPr><a:spLocks noMove="1" noResize="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr><p:spPr>${this.xfrm({x:0,y:0,w:W,h:H})}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="FFFFFF"><a:alpha val="0"/></a:srgbClr></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="${LG}"/></a:p></p:txBody></p:sp>`)}
 /* at = 视频占的长条；null = 只放入场。返回字从第几毫秒开始出来（只放入场时要等视频让开） */
 async film(key,still,c,at){
  const f=await reel(key),full={x:0,y:0,w:W,h:H},k=c.width/W,q=at||{...full,pad:'y'},m=at?f.cut(q):f.enter(),end=at?0:Math.round(m.seconds*1000);
  if(end)this.pic(this.rel('image',await this.pack.addCanvas(await frameOf(m.bytes,m.seconds+.5,4/3),true,.94)),full,'入场停下来的画面（放映时看）','',{lock:true});
  const z=frameFor(q),name=this.pack.film([key,q.x,q.y,q.w,q.h,!!at].join(),m.bytes),poster=this.rel('image',await this.pack.addCanvas(crop(c,q.x*k,q.y*k,q.w*k,q.h*k),true,.92)),media=this.rel('http://schemas.microsoft.com/office/2007/relationships/media',name),video=this.rel('video',name);
  this.motion.film(this.pic(poster,z.b,'转动的画面（视频）','',{lock:true,inner:z.src,nv:`<a:videoFile r:link="${video}"/><p:extLst><p:ext uri="{DAA4B4D4-6D71-4841-9C94-3DE7FCFB9230}"><p14:media xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" r:embed="${media}"/></p:ext></p:extLst>`}),m.seconds+(end?6:0),(z.b.x+z.b.w/2)/W,end);
  /* 视频的封面图是转完的画面（WPS 翻走时会露一下）；刚翻到这页、视频还没出来的一瞬间，用第一帧盖住它 */
  this.motion.hide(this.pic(this.rel('image',await this.pack.addCanvas(f.first,true,.92)),full,'第一帧（放映一开始就藏起来）','',{lock:true}),150);
  this.motion.never(this.pic(still,full,'静止画面（编辑、打印时看）',this.root.querySelector('.st-pic img')?.alt,{lock:true}));this.glass();return end}

 /* 只画这一页里的某几样东西，别的都藏起来（底是透明的） */
 async only(els,css,b,k=2){const page=this.root.cloneNode(true),ids=new Set(els.map(e=>e.dataset.zxI));this.blank(page);page.classList.add('zx-only');page.querySelectorAll('[data-zx-i]').forEach(e=>{if(ids.has(e.dataset.zxI))e.classList.add('zx-show')});
  return paint(page,css+'.zx-only,.zx-only *,.zx-only *::before,.zx-only *::after,.zx-only::before,.zx-only::after{visibility:hidden!important}.zx-only{background:none!important}.zx-only .zx-show,.zx-only .zx-show *,.zx-only .zx-show::before,.zx-only .zx-show::after,.zx-only .zx-show *::before,.zx-only .zx-show *::after{visibility:visible!important}',b,k)}
 /* 单独的一张图；box 不给就画整页再裁到有东西的地方 */
 async piece(els,css,name,box,alt){const full=box||{x:0,y:0,w:W,h:H};const c=await this.only(els,css,full,box?2:4/3);const t=trim(c,full);return t?this.pic(this.rel('image',await this.pack.addCanvas(t.c,false)),t.b,name,alt||''):0}
 /* 一段字只导出一次：里外两层都标了可编辑时，外层自己没有别的字就用里层的 */
 leaves(){const A=[...this.root.querySelectorAll('[data-edit]')],inn=e=>[...e.querySelectorAll('[data-edit]')],own=e=>{let t=e.textContent;for(const x of inn(e))t=t.replace(x.textContent,'');return t.trim()};return A.filter(e=>{const D=inn(e);if(D.length&&!own(e))return false;const up=e.parentElement.closest('[data-edit]');return !(up&&own(up))})}
 /* 把字拿掉，但位置、边线都留着，旁边的东西才不会跑 */
 blank(page,keep){const A=[...this.root.querySelectorAll('[data-edit]')];[...page.querySelectorAll('[data-edit]')].forEach((e,i)=>{const o=A[i];if(keep&&o.closest(keep)||e.parentElement?.closest('[data-edit]'))return;const w=o.offsetWidth,h=o.offsetHeight,flow=getComputedStyle(o).display==='inline';e.replaceChildren();e.style.cssText+=`;width:${w}px;height:${h}px;box-sizing:border-box;flex:none;max-width:none;min-width:0;color:transparent;${flow?'display:inline-block;vertical-align:middle;':''}`})}
 async page(){
  const R=this.root,key=R.dataset.film,films=!R.dataset.still&&!!R.querySelector('.st-pic')&&!!document.getElementById('steel-film-'+key+'-in'),piles=R.querySelector('.st-piles'),css=cssFor(R),job=JOBS[R.dataset.layoutId]||{};
  /* 背景：这一页去掉字和图表以后的样子 */
  const bare=R.cloneNode(true);this.blank(bare,job.keep);bare.querySelectorAll('.st-piles'+(job.drop?','+job.drop:'')).forEach(e=>e.remove());const moving=films&&!!SWEEP[key],full={x:0,y:0,w:W,h:H};
  /* 会动的页：画面上另有的细线、圆点单独留一层，放在动画上面，不然放映时会被盖住 */
  let deco=null;if(moving){const d=bare.cloneNode(true);d.classList.add('zx-dec');deco=trim(await paint(d,css+'.zx-dec{background:none!important}.zx-dec .st-pic{visibility:hidden!important}.zx-dec::before,.zx-dec::after{display:none!important}',full,4/3),full);if(deco)bare.classList.add('zx-nod')}
  const c=await paint(bare,css+(job.css||'')+(deco?'.zx-nod>*:not(.st-pic),.zx-nod>*:not(.st-pic) *{visibility:hidden!important}':''),full,4/3),plain=(this.plain=c),still=this.rel('image',await this.pack.addCanvas(c,true,.92));
  this.bg=`<p:bg><p:bgPr><a:blipFill dpi="0" rotWithShape="1"><a:blip r:embed="${still}"/><a:srcRect/><a:stretch><a:fillRect/></a:stretch></a:blipFill><a:effectLst/></p:bgPr></p:bg>`;
  const words=this.leaves().filter(e=>!e.closest('.st-piles')&&e.textContent.trim()).map(e=>{const g=document.createRange();g.selectNodeContents(e);const b=[...g.getClientRects()].map(q=>this.box({left:q.left,top:q.top,width:q.width,height:q.height})),x=Math.min(...b.map(q=>q.x)),y=Math.min(...b.map(q=>q.y));return{x,y,w:Math.max(...b.map(q=>q.x+q.w))-x,h:Math.max(...b.map(q=>q.y+q.h))-y}}),at0=films&&SWEEP[key]?strip(SWEEP[key],words):null,wait=moving?await this.film(key,still,c,at0):0;if(deco)this.motion.slide(this.pic(this.rel('image',await this.pack.addCanvas(deco.c,false)),deco.b,LG==='zh-CN'?'细线':'Lines','',{lock:true}),wait?wait+130:200,0,600,0,true);
  const at=wait?wait+130:!moving?200:key==='c'?350:'dpwkngqursyovjxzmf'.includes(key)?300:900;let end=null;
  if(piles)end=await this.piles(piles,css);const chart=job.draw?await job.draw(this,css):0;
  const T=[...this.leaves().filter(el=>!el.closest('.st-piles')&&!(job.skip&&el.matches(job.skip))),...(job.split?R.querySelectorAll(job.split):[])],same=[],nth=el=>{const k=el.parentElement.closest('.st-title')||el.parentElement;let i=same.indexOf(k);return i<0?same.push(k)-1:i};T.filter(e=>!e.matches('.st-title')).forEach(nth);const step=Math.min(430,1400/Math.max(1,same.length)),lead=wait?350:same.length>4||job.draw?500:900;for(const el of T){const id=this.text(el);if(!id)continue;if(job.move?.(this,el,id))continue;
   if(el.matches('.st-title'))this.motion.letters(id,at,LG==='en-US');else if(end!==null&&el.closest('.st-sum')){const u=[...el.closest('.st-sum').children].findIndex(e=>e.contains(el));this.motion.rise(id,end-350+u*110,22,800)}else this.motion.rise(id,at+lead+step*nth(el))}
  await job.last?.(this,css);
  this.timing=this.motion.xml()}

 /* ---- 钢片柱 ----  一格 = 一片钢（网页上 10 像素高）。从下到上：底座（带影子）、钢片、红片的接缝、红片、顶面。
    表格里只改“数值”一列，其余都是公式；数字、名称是跟着柱子走的标签 */
 async piles(el,css){
  const C=[...el.querySelectorAll('.st-col')],n=C.length,kk=+(getComputedStyle(el).getPropertyValue('--k')||1),P=10*kk,per=+el.dataset.per||1,B=C.map(c=>this.box(c.querySelector('.st-stack').getBoundingClientRect())),w=B[0].w,pitch=n>1?(B[n-1].x-B[0].x)/(n-1):w*2,foot=B[0].y+B[0].h;
  const V=C.map(c=>+c.dataset.v||+(parseFloat(c.style.getPropertyValue('--n'))*per).toFixed(4)),val=C.map(c=>c.querySelector('.st-val')),names=C.map(c=>c.querySelector('.st-cat').innerText.trim()),txt=val.map(e=>e.innerText.trim()),vs=getComputedStyle(val[0]),cs=getComputedStyle(C[0].querySelector('.st-cat')),red=getComputedStyle(C[n-1].querySelector('.st-cat'));
  /* 尺寸，单位是片 */
  const low=16,wedge=30.5*kk,head=53.8*kk,lid=head+P,U=x=>x/P,base=U(low+wedge),top=U(lid),y0=foot+low,y1=66,most=Math.floor(U(foot-y1-head-60)),max=U(y0-y1),bw=Math.min(w+52,pitch),TILE=Math.ceil(most/10)*10+10;
  const N=V.map(v=>Math.round(v/per)),up=V[n-1]>V[0],B0=up?N[0]:0,gain=N[n-1];
  /* 贴图：从网页的钢片柱上切。照原来的位置切，明暗和网页一样；往上多备几十片，数字改大也够用 */
  const cap=async(list)=>{const page=this.root.cloneNode(false);page.style.background='none';const host=el.cloneNode(false);host.style.cssText+=`;left:0;right:0;top:0;bottom:0;display:block`;page.append(host);const S=2.4/kk*Math.min(1,1),r=[];
   list.forEach((q,i)=>{const d=document.createElement('div');d.className='st-col'+(q.gain?' st-gain':'');d.style.cssText=`position:absolute;left:${40+i*(w+80)}px;top:0;--n:${q.n}${q.gain?';--base:'+q.b:''}`;const s=document.createElement('div');s.className='st-stack';s.innerHTML=q.gain?'<div class="st-pile low"><i></i></div><div class="st-pile up"><i></i></div>':'<div class="st-pile"><i></i></div>';if(q.gain&&q.b===0)s.firstChild.remove();d.append(s);host.append(d)});
   const h=Math.max(...list.map(q=>q.n))*P+head+low+30,c=await paint(page,css,{x:0,y:0,w:Math.min(W,40+list.length*(w+80)),h:Math.min(H*1.2,h)},2);
   return list.map((q,i)=>{const H0=q.n*P+head,x=40+i*(w+80)-(bw-w)/2,cut=(y,hh)=>{const g=crop(c,x*2,y*2,bw*2,hh*2);return g};return{H:H0,cut}})};
  /* 影子只留给底座，柱身两侧要干净 */
  const clean=(c)=>{const g=c.getContext('2d'),m=Math.round((bw-w)*c.width/bw/2);g.clearRect(0,0,m-1,c.height);g.clearRect(c.width-m+1,0,m,c.height);return c};
  const body=(q,from,len,tall)=>{/* 从柱子的 y=from 往下 len 像素；上面用最上面一片的花纹补到 tall */const src=clean(q.cut(from,len)),d=document.createElement('canvas');d.width=src.width;d.height=Math.round(tall*2);const g=d.getContext('2d'),step=Math.round(P*2);g.drawImage(src,0,d.height-src.height);for(let y=d.height-src.height-step;y>-step;y-=step)g.drawImage(src,0,0,src.width,step,0,y,src.width,step);return d};
  const uniq=[...new Set(N)],shots=await cap([...uniq.map(v=>({n:Math.max(v,8)})),{n:Math.max(gain,B0+12),b:Math.max(B0,8),gain:true},{n:Math.max(up?gain-B0:gain,20),b:0,gain:true}]),of=i=>shots[uniq.indexOf(N[i])],G=shots[uniq.length],Rr=shots[uniq.length+1],gb=Math.max(B0,8);
  const media=[],pic=async(c,q)=>{const t=await this.pack.addCanvas(c,false,q);let j=media.indexOf(t);if(j<0)j=media.push(t)-1;return'rId'+(j+2)},tall=TILE*P;
  const steel=[];for(let i=0;i<n;i++){const s=i===n-1&&up?shots[uniq.indexOf(N[0])]:of(i),len=s.H-wedge-lid;steel.push(await pic(body(s,lid,len,tall)))}
  const footS=await pic(of(0).cut(of(0).H-wedge,wedge+low)),footR=await pic(Rr.cut(Rr.H-wedge,wedge+low)),capS=await pic(clean(of(n>1?n-2:0).cut(0,lid))),capR=await pic(clean(Rr.cut(0,lid)));
  /* 接缝：红片的尖角压在钢片上，从钢片顶往下 1 片到往上 3 片多 */
  const jU=1+wedge/P,joint=await pic(clean(G.cut(G.H-gb*P-wedge,jU*P))),redT=await pic(body(Rr,lid,Rr.H-wedge-lid,tall));
  /* 表格 */
  const zh=LG==='zh-CN',H1=zh?['','数值（只改这一列）','钢片数','底座','红底座','钢片','接缝','红片','顶面','标签高度','标签文字','名称高度']:['','Value (edit this column only)','Plates','Foot','Red foot','Steel','Joint','Red','Top','Label height','Label','Name height'],e=n+1,f=(x,v)=>({f:x,v:+(+v).toFixed(4)}),D=(txt[0].match(/\.(\d+)/)||['',''])[1].length;
  const unit=txt[0].replace(/[−\-\d,.\s]/g,''),rate=`IF(AND(MAX($B$2:$B$${e})/${per}<=${most},MAX($B$2:$B$${e})/${per}>=${Math.round(most*.35)}),${per},MAX($B$2:$B$${e})/${Math.min(74,most)})`,wU=wedge/P,r4=x=>+x.toFixed(4),/* 标签和它的点之间，软件自己会留一点空，这里先让出来 */gap=r4(U(11));
  /* 像数字的字后面垫一个零宽空格，改数以后 WPS 才不会把“42%”读成数字（原因见 charts.js 的 keep） */const Z='\u200b',nz=names.map(x=>/\d/.test(x)?x+Z:x);
  const rows=V.map((v,i)=>{const r=i+2,L=i===n-1,b=up?N[0]:0,q=N[i],up2=`$C$${e}>$C$2`,S={foot:L&&!up?0:base,footR:L&&!up?base:0,steel:L?(up?Math.max(0,Math.min(b,q-1-wU)-1-wU):0):Math.max(0,q-1-wU),joint:L&&up?jU:0,red:L?Math.max(0,(up?q-b:q)-1-wU):0};
   const F=L?[`IF(${up2},${r4(base)},0)`,`IF(${up2},0,${r4(base)})`,`IF(${up2},MAX(0,MIN($C$2,C${r}-${r4(1+wU)})-${r4(1+wU)}),0)`,`IF(${up2},${r4(jU)},0)`,`MAX(0,C${r}-IF(${up2},$C$2,0)-${r4(1+wU)})`]:[r4(base),0,`MAX(0,C${r}-${r4(1+wU)})`,0,0],sum=S.foot+S.footR+S.steel+S.joint+S.red+top;
   return[nz[i],v,f(`ROUND(B${r}/(${rate}),0)`,q),L?f(F[0],S.foot):base,L?f(F[1],S.footR):0,f(F[2],S.steel),L?f(F[3],S.joint):0,L?f(F[4],S.red):0,r4(top),f(`SUM(D${r}:I${r})-${gap}`,sum-gap),{f:`TEXT(B${r},"#,##0${D?'.'+'0'.repeat(D):''}")&"${unit.replace(/"/g,'""')}${Z}"`,v:esc(txt[i])+Z,t:"str"},r4(U(7))]}),sheet=[H1,...rows];
  const col1=k=>rows.map(r=>typeof r[k]==='object'?r[k].v:r[k]),cats=nz,one=(i,at,name,pics)=>ser(i,at,name,cats,col1(at),{pics,size:TILE});
  const S=one(0,3,H1[3],Array(n).fill(footS))+one(1,4,H1[4],Array(n).fill(footR))+one(2,5,H1[5],steel)+one(3,6,H1[6],Array(n).fill(joint))+one(4,7,H1[7],Array(n).fill(redT))+one(5,8,H1[8],C.map((_,i)=>i===n-1?capR:capS));
  const lab=(cs,pos,each)=>labels({size:parseFloat(cs.fontSize),color:cs.color,bold:bold(cs.fontWeight)},pos,each),last=n-1,redL={color:red.color,bold:true};
  const topLine=(ids)=>lineSer(6,9,H1[9],cell(10,2,e),txt.map(t=>t+Z),col1(9),lab(vs,'t',{[last]:redL}),e,ids),botLine=lineSer(7,11,H1[11],cell(0,2,e),nz,col1(11),lab(cs,'b',{[last]:redL}),e);
  const plot=[B[0].x+w/2-pitch/2,y1,pitch*n,y0-y1],frame={x:plot[0]-20,y:y1-46,w:plot[2]+40,h:y0-y1+46+76};
  const xml=space(plot,frame,bars('col','stacked',S,(pitch-bw)/bw*100,100)+lineChart(botLine,[111,222])+lineChart(topLine(),[333,444])+axes([111,222],max)+axes([333,444],max,true));
  const k=this.pack.addChart(xml,media,sheet),rid=this.rel('chart',`../charts/chart${k}.xml`);
  this.xml.push(`<p:graphicFrame><p:nvGraphicFramePr>${this.nid('图表（右键“编辑数据”）',el.getAttribute('aria-label'))}<p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr>${this.xfrm(frame,'p')}<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:chart xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" r:id="${rid}"/></a:graphicData></a:graphic></p:graphicFrame>`);
  /* 动效 */
  this.motion.grow(this.id,350,1700);return 1500}
}

/* ---------- 图表 XML ---------- */
const CN='xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="'+REL.slice(0,-1)+'"';
const col=i=>(i>25?col(Math.floor(i/26)-1):'')+String.fromCharCode(65+i%26),cell=(c,r1,r2)=>`Sheet1!$${col(c)}$${r1}${r2?`:$${col(c)}$${r2}`:''}`;
const strRef=(f,v)=>`<c:strRef><c:f>${f}</c:f><c:strCache><c:ptCount val="${v.length}"/>${v.map((x,i)=>`<c:pt idx="${i}"><c:v>${esc(x)}</c:v></c:pt>`).join('')}</c:strCache></c:strRef>`;
const numRef=(f,v)=>`<c:numRef><c:f>${f}</c:f><c:numCache><c:formatCode>General</c:formatCode><c:ptCount val="${v.length}"/>${v.map((x,i)=>x==null?'':`<c:pt idx="${i}"><c:v>${+(+x).toFixed(6)}</c:v></c:pt>`).join('')}</c:numCache></c:numRef>`;
const NONE='<a:ln><a:noFill/></a:ln>',noShape='<c:spPr><a:noFill/>'+NONE+'</c:spPr>';
const txPr=(px,color,b,ls)=>`<c:txPr><a:bodyPr wrap="none" lIns="0" tIns="0" rIns="0" bIns="0" anchor="ctr"/><a:lstStyle/><a:p><a:pPr><a:defRPr sz="${PT(px)}" b="0"${ls?` spc="${Math.round(ls*50)}"`:''}>${fill(rgba(color))}${typeface(b)}</a:defRPr></a:pPr><a:endParaRPr lang="${LG}"/></a:p></c:txPr>`;
const flags=(val,cat)=>`<c:showLegendKey val="0"/><c:showVal val="${val}"/><c:showCatName val="${cat}"/><c:showSerName val="0"/><c:showPercent val="0"/><c:showBubbleSize val="0"/>`;
/* 标签写的是“分类名”：每条隐形折线自己带一列文字，表格里变，标签就变 */
function labels(l,pos,each={}){const one=o=>`${noShape}${txPr(l.size,o.color,o.bold)}<c:dLblPos val="${pos}"/>${flags(0,1)}`;return `<c:dLbls>${Object.entries(each).map(([i,o])=>`<c:dLbl><c:idx val="${i}"/>${one({...l,...o})}</c:dLbl>`).join('')}${one(l)}</c:dLbls>`}
/* 贴图按数值叠放：一张图管 size 片，数字小就只露出下面一截，钢片的厚薄不变 */
const blip=r=>`<c:spPr><a:blipFill><a:blip r:embed="${r}"/><a:stretch><a:fillRect/></a:stretch></a:blipFill>${NONE}</c:spPr>`;
function ser(i,at,name,cats,vals,{pics,size}){const n=cats.length,tile=/5|7/.test(at)?`<c:pictureOptions><c:pictureFormat val="stackScale"/><c:pictureStackUnit val="${size}"/></c:pictureOptions>`:'<c:pictureOptions><c:pictureFormat val="stretch"/></c:pictureOptions>';
 return `<c:ser><c:idx val="${i}"/><c:order val="${i}"/><c:tx>${strRef(cell(at,1),[name])}</c:tx>${blip(pics.at(-1))}<c:invertIfNegative val="0"/>${tile}${pics.map((r,j)=>`<c:dPt><c:idx val="${j}"/><c:invertIfNegative val="0"/><c:bubble3D val="0"/>${blip(r)}${tile}</c:dPt>`).join('')}<c:cat>${strRef(cell(0,2,n+1),cats)}</c:cat><c:val>${numRef(cell(at,2,n+1),vals)}</c:val></c:ser>`}
const bars=(dir,grouping,S,gap,overlap,ax=[111,222])=>`<c:barChart><c:barDir val="${dir}"/><c:grouping val="${grouping}"/><c:varyColors val="0"/>${S}<c:gapWidth val="${Math.max(0,Math.round(Math.min(500,gap)))}"/><c:overlap val="${overlap}"/><c:axId val="${ax[0]}"/><c:axId val="${ax[1]}"/></c:barChart>`;
const lineSer=(i,at,name,catRef,cats,vals,lab,e)=>`<c:ser><c:idx val="${i}"/><c:order val="${i}"/><c:tx>${strRef(cell(at,1),[name])}</c:tx><c:spPr>${NONE}</c:spPr><c:marker><c:symbol val="none"/></c:marker>${lab}<c:cat>${strRef(catRef,cats)}</c:cat><c:val>${numRef(cell(at,2,e),vals)}</c:val><c:smooth val="0"/></c:ser>`;
const lineChart=(S,ax)=>`<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>${S}<c:marker val="1"/><c:axId val="${ax[0]}"/><c:axId val="${ax[1]}"/></c:lineChart>`;
const axes=(id,max,second)=>`<c:catAx><c:axId val="${id[0]}"/><c:scaling><c:orientation val="minMax"/></c:scaling><c:delete val="1"/><c:axPos val="b"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="none"/><c:crossAx val="${id[1]}"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="100"/><c:noMultiLvlLbl val="0"/></c:catAx><c:valAx><c:axId val="${id[1]}"/><c:scaling><c:orientation val="minMax"/><c:max val="${max.toFixed(3)}"/><c:min val="0"/></c:scaling><c:delete val="1"/><c:axPos val="${second?'r':'l'}"/><c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="none"/><c:crossAx val="${id[0]}"/><c:crosses val="${second?'max':'autoZero'}"/><c:crossBetween val="between"/></c:valAx>`;
const space=(plot,frame,body)=>HEAD+`<c:chartSpace ${CN}><c:date1904 val="0"/><c:roundedCorners val="0"/><c:chart><c:autoTitleDeleted val="1"/><c:plotArea><c:layout><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="${((plot[0]-frame.x)/frame.w).toFixed(5)}"/><c:y val="${((plot[1]-frame.y)/frame.h).toFixed(5)}"/><c:w val="${(plot[2]/frame.w).toFixed(5)}"/><c:h val="${(plot[3]/frame.h).toFixed(5)}"/></c:manualLayout></c:layout>${body}<c:spPr><a:noFill/>${NONE}</c:spPr></c:plotArea><c:plotVisOnly val="1"/><c:dispBlanksAs val="gap"/></c:chart><c:spPr><a:noFill/>${NONE}</c:spPr><c:txPr><a:bodyPr/><a:lstStyle/><a:p><a:pPr><a:defRPr>${typeface(false)}</a:defRPr></a:pPr><a:endParaRPr lang="${LG}"/></a:p></c:txPr><c:externalData r:id="rId1"><c:autoUpdate val="0"/></c:externalData></c:chartSpace>`;
/* ================= 各种图表页 =================
   共同的办法：钢件切成“会伸缩的一段 + 大小不变的一段”，贴在原生的堆积柱（条）上；数字是图表自己的标签；
   表格里黑字那几列给人改，灰字全是公式。伸缩的一段 = 数值，所以改数以后和网页重画出来的一样 */
const cssN=(e,k)=>parseFloat(getComputedStyle(e).getPropertyValue(k)),/* 小于 1 的数留六位有效数字：数据上百万时，一个单位只有零点几像素，按小数点后四位就成 0 了 */r4=x=>{x=+x;return Math.abs(x)>=1?+x.toFixed(4):+x.toPrecision(6)},F=(f,v)=>({f,v:typeof v==='number'?r4(v):v,...(typeof v==='string'?{t:'str'}:{})}),raw=x=>x&&typeof x==='object'?x.v:x,ZH=LG==='zh-CN',T2=(a,b)=>ZH?a:b;
const numOf=t=>{const m=String(t).replace(/−/g,'-').replace(/,/g,'').match(/-?\d+(\.\d+)?/);return m?+m[0]:0},decOf=t=>(String(t).match(/\d\.(\d+)/)||['',''])[1].length;
/* 用户写的字放进公式：里面的双引号要写两遍 */
const QT=s=>'"'+String(s).replace(/"/g,'""')+'"';
/* 标签的数字格式：小数位、单位、正负号 */
const FMT=(dec,unit='',plus)=>{const n='#,##0'+(dec?'.'+'0'.repeat(dec):''),u=unit?`"${unit.replace(/"/g,'″')}"`:'';return plus?`+${n}${u};−${n}${u};${n}${u}`:n+u},TXT=(c,dec,unit='')=>`TEXT(${c},"#,##0${dec?'.'+'0'.repeat(dec):''}")${unit?`&${QT(unit)}`:''}`;
/* 一串数字有多宽（几个字号），一份给现在用，一份写成公式：改了数，后面的小“%”跟着挪 */
const DIG=[['1',.184],['7',.056],['.',.346],[',',.368]],numW=(t,px)=>px*[...String(t)].reduce((a,c)=>a+.559-(DIG.find(d=>d[0]===c)?.[1]||0),0),widF=(c,dec,px)=>{const t=TXT(c,dec);return `(LEN(${t})*0.559${DIG.filter(d=>d[0]!=='.'||dec).map(([k,w])=>`-(LEN(${t})-LEN(SUBSTITUTE(${t},"${k}","")))*${w}`).join('')})*${r4(px)}`};
const INGAP={x:9.6,y:0};      /* 软件在标签和它靠着的那条边之间自己留的空（WPS 里量的） */
class Chart{
 constructor(s,name,alt,plot,rows,{pad=30,padB=pad,padT=pad,edit=[0,1]}={}){Object.assign(this,{s,name,alt,plot,rows,media:[],S:[],frame:{x:plot.x-pad,y:plot.y-padT,w:plot.w+2*pad,h:plot.h+padT+padB}});rows.edit=edit}
 async pic(c){const t=await this.s.pack.addCanvas(c,false);let j=this.media.indexOf(t);if(j<0)j=this.media.push(t)-1;return'rId'+(j+2)}
 vals([c,a,b=a]){return Array.from({length:b-a+1},(_,i)=>raw(this.rows[a-1+i]?.[c]))}
 num(r){return numRef(cell(...r),this.vals(r).map(v=>v===''||v===undefined?null:v))} str(r){return strRef(cell(...r),this.vals(r).map(v=>v??''))}
 /* 标签：by = v 数值 / c 分类名 / s 系列名；each = 每个点单独的样子，dx、dy 是在原位上再挪多少像素 */
 lab(l,n){if(!l)return'';const by=k=>`<c:showLegendKey val="0"/><c:showVal val="${+(k==='v')}"/><c:showCatName val="${+(k==='c')}"/><c:showSerName val="${+(k==='s')}"/><c:showPercent val="0"/><c:showBubbleSize val="0"/>`,one=o=>`${o.fmt?`<c:numFmt formatCode="${esc(o.fmt)}" sourceLinked="0"/>`:''}${noShape}${txPr(o.size,o.color,o.bold,o.ls)}${o.pos?`<c:dLblPos val="${o.pos}"/>`:''}${by(o.by||'v')}`;
  return `<c:dLbls>${Array.from({length:n},(_,i)=>{const e=l.each?.[i];if(e===null)return`<c:dLbl><c:idx val="${i}"/><c:delete val="1"/></c:dLbl>`;if(!e)return'';const o={...l,...e};return `<c:dLbl><c:idx val="${i}"/>${o.dx||o.dy?`<c:layout><c:manualLayout><c:x val="${((o.dx||0)/this.frame.w).toFixed(5)}"/><c:y val="${((o.dy||0)/this.frame.h).toFixed(5)}"/></c:manualLayout></c:layout>`:''}${one(o)}</c:dLbl>`}).join('')}${one(l)}</c:dLbls>`}
 head(name,i){return `<c:idx val="${i}"/><c:order val="${i}"/><c:tx>${Array.isArray(name)?this.str(name):`<c:v>${esc(name)}</c:v>`}</c:tx>`}
 /* 分类名当标签时，WPS 改完数会把像数字的字读成数字：“+16”变“16”、“3.0”变“3”、“1,400”丢逗号。后面垫一个零宽空格就还是字（WPS 里试过 12 种，只有这类管用） */
 keep(cats,label){if(label?.by!=='c'||!cats)return;const Z='\u200b';for(let r=cats[1];r<=(cats[2]??cats[1]);r++){const q=this.rows[r-1],v=q?.[cats[0]];if(v&&v.f&&v.t==='str'){if(!v.v.endsWith(Z)){v.f=`(${v.f})&"${Z}"`;v.v+=Z}}else if(typeof v==='string'&&/\d/.test(v)&&!v.endsWith(Z))q[cats[0]]=v+Z}}
 /* 钉在某个像素上的字：左边（side = r）或右边（l）对齐，横竖位置都能是公式。row、c = 位置写在哪一行、哪两列；cell = 字在哪一格。用在 {xr:[0,宽],yr:[0,高]} 的那套坐标轴上 */
 pin(ax,cell,o,row,c,x,y,side='r'){while(this.rows.length<row)this.rows.push([]);const q=this.rows[row-1];while(q.length<c+2)q.push(null);q[c]=x;q[c+1]=y;const big=o.size>60?5.5:3;this.xy(ax,{name:cell,x:[c,row],y:[c+1,row],label:{...o,by:'s',pos:side,each:{0:{dx:side==='r'?-INGAP.x-big:INGAP.x+big,dy:.026*o.size}}}})}
 /* 一段柱子（条）。pics = 每个点的贴图，不给就是隐形的；unit = 按数值叠放，一张图管多少 */
 bar(ax,{name,at,cats,pics,unit,label}){this.keep(cats,label);this.S.push([ax,'bar',i=>{const n=(at[2]??at[1])-at[1]+1,opt=u=>u?`<c:pictureOptions><c:pictureFormat val="stackScale"/><c:pictureStackUnit val="${r4(u)}"/></c:pictureOptions>`:'<c:pictureOptions><c:pictureFormat val="stretch"/></c:pictureOptions>',U=j=>Array.isArray(unit)?unit[j]:unit;
  return `<c:ser>${this.head(name,i)}${noShape}<c:invertIfNegative val="0"/>${(pics||[]).map((r,j)=>r?`<c:dPt><c:idx val="${j}"/><c:invertIfNegative val="0"/><c:bubble3D val="0"/>${blip(r)}${opt(U(j))}</c:dPt>`:'').join('')}${this.lab(label,n)}${cats?`<c:cat>${this.str(cats)}</c:cat>`:''}<c:val>${this.num(at)}</c:val></c:ser>`}])}
 /* 横向图上的“大数字 + 小单位”：副坐标轴按像素走，每个数字占一行，再挪到该在的高度。
    items: ref 数值格 / dec / unit / num、sub 两段字的样子 / x0 从图左边到数字的像素（公式+现值） */
 tags(ax,items,{col0,noun='T'}){const n=items.length,H=this.plot.h,c=col0,R=i=>{while(this.rows.length<i+2)this.rows.push([]);const q=this.rows[i+1];while(q.length<c+4)q.push(null);return q};R(-1).splice(c,4,T2('字','Text'),T2('字的起点','Text start'),T2('字宽','Text width'),T2('单位','Unit'));
  items.forEach((o,i)=>{const q=R(i),t=numW(o.wide??o.text,o.num.size),k=o.sub?o.sub.l-o.num.l-t:0;q[c]=o.tf?F(o.tf,o.text):F(TXT(o.ref,o.dec,o.sub?'':o.unit),o.text+(o.sub?'':o.unit||''));q[c+1]=F(o.x0.f,Math.max(0,o.x0.v));q[c+2]=o.sub?F(`${widF(o.ref,o.dec,o.num.size)}+${r4(k)}`,t+k):1;q[c+3]=1});
  const at=j=>[c+j,2,n+1],y=i=>this.plot.y+H*(i+.5)/n,on=(k)=>Object.fromEntries(items.map((o,i)=>[i,o[k]?{size:o[k].size,color:o[k].color,bold:o[k].bold,ls:o[k].ls,dx:-INGAP.x,dy:o[k].y-y(i)}:null])),a=items[0];
  this.bar(ax,{name:[c+1,1],at:at(1),cats:at(0)});this.bar(ax,{name:[c+2,1],at:at(2),cats:at(0),label:{...a.num,pos:'inBase',by:'c',each:on('num')}});const u=items.find(o=>o.sub);if(u)this.bar(ax,{name:u.unit,at:at(3),cats:at(0),label:{...u.sub,pos:'inBase',by:'s',each:on('sub')}})}
 area(ax,{name,at,cats,color}){this.S.push([ax,'area',i=>`<c:ser>${this.head(name,i)}${color?`<c:spPr>${fill(rgba(color))}<a:ln><a:noFill/></a:ln></c:spPr>`:noShape}<c:cat>${this.num(cats)}</c:cat><c:val>${this.num(at)}</c:val></c:ser>`])}
 pen(w,color,cap='flat',alpha){return w?`<c:spPr><a:ln w="${Math.round(w*6350)}" cap="${cap}">${fill({...rgba(color),...(alpha!=null?{a:alpha}:{})})}<a:round/></a:ln></c:spPr>`:`<c:spPr>${NONE}</c:spPr>`}
 line(ax,{name,at,cats,w,color,label}){this.keep(cats,label);this.S.push([ax,'line',i=>`<c:ser>${this.head(name,i)}${this.pen(w,color)}<c:marker><c:symbol val="none"/></c:marker>${this.lab(label,at[2]-at[1]+1)}${cats?`<c:cat>${this.str(cats)}</c:cat>`:''}<c:val>${this.num(at)}</c:val><c:smooth val="0"/></c:ser>`])}
 xy(ax,{name,x,y,w,color,cap,alpha,label}){this.S.push([ax,'xy',i=>`<c:ser>${this.head(name,i)}${this.pen(w,color,cap,alpha)}<c:marker><c:symbol val="none"/></c:marker>${this.lab(label,(y[2]??y[1])-y[1]+1)}<c:xVal>${this.num(x)}</c:xVal><c:yVal>${this.num(y)}</c:yVal><c:smooth val="0"/></c:ser>`])}
 /* dir = col 竖 / bar 横；ax = 主、副两套坐标轴 */
 put({dir='col',ax,raw=''}){let i=0;const two=ax.length>1;/* 两套坐标轴都要“在”、只是看不见：藏掉一套，WPS 会让两组共用另一套 */const ID=[[111,222],[333,444]],body=ax.map((g,k)=>['area','bar','line','xy'].map(t=>{const L=this.S.filter(s=>s[0]===k&&s[1]===t).map(s=>s[2](i++)).join(''),id=`<c:axId val="${ID[k][0]}"/><c:axId val="${ID[k][1]}"/>`;if(!L)return'';
   return t==='area'?`<c:areaChart><c:grouping val="stacked"/><c:varyColors val="0"/>${L}${id}</c:areaChart>`:t==='bar'?`<c:barChart><c:barDir val="${dir}"/><c:grouping val="${g.grouping||'stacked'}"/><c:varyColors val="0"/>${L}<c:gapWidth val="${Math.max(0,Math.min(500,Math.round(g.gap||0)))}"/><c:overlap val="100"/>${id}</c:barChart>`:t==='line'?`<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>${L}<c:marker val="1"/>${id}</c:lineChart>`:`<c:scatterChart><c:scatterStyle val="lineMarker"/><c:varyColors val="0"/>${L}${id}</c:scatterChart>`}).join('')).join('');
  const val=(id,cross,g,pos,sec)=>`<c:valAx><c:axId val="${id}"/><c:scaling><c:orientation val="minMax"/><c:max val="${r4(g[1])}"/><c:min val="${r4(g[0])}"/></c:scaling><c:delete val="${+!two}"/><c:axPos val="${pos}"/><c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="none"/>${two?noShape:''}<c:crossAx val="${cross}"/><c:crosses val="${sec?'max':'autoZero'}"/>`,
   axs=ax.map((g,k)=>{const [a,b]=ID[k];return g.xr?val(a,b,g.xr,'b')+`<c:crossBetween val="midCat"/></c:valAx>`+val(b,a,g.yr,'l')+`<c:crossBetween val="midCat"/></c:valAx>`:g.days?`<c:dateAx><c:axId val="${a}"/><c:scaling><c:orientation val="minMax"/><c:max val="${g.days}"/><c:min val="0"/></c:scaling><c:delete val="${+!two}"/><c:axPos val="b"/><c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="none"/>${two?noShape:''}<c:crossAx val="${b}"/><c:crosses val="autoZero"/><c:auto val="0"/><c:lblOffset val="100"/><c:baseTimeUnit val="days"/></c:dateAx>`+val(b,a,[g.min||0,g.max],'l',k)+`<c:crossBetween val="midCat"/></c:valAx>`:`<c:catAx><c:axId val="${a}"/><c:scaling><c:orientation val="${dir==='bar'?'maxMin':'minMax'}"/></c:scaling><c:delete val="${+!two}"/><c:axPos val="${dir==='bar'?'l':'b'}"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="none"/>${two?noShape:''}<c:crossAx val="${b}"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="100"/><c:noMultiLvlLbl val="0"/></c:catAx>`+val(b,a,[g.min||0,g.max],dir==='bar'?'b':k?'r':'l',k)+`<c:crossBetween val="${g.mid?'midCat':'between'}"/></c:valAx>`}).join('');
  const p=this.plot,f=this.frame,s=this.s,n=s.pack.addChart(space([p.x,p.y,p.w,p.h],f,raw+body+axs),this.media,this.rows),rid=s.rel('chart',`../charts/chart${n}.xml`);
  s.xml.push(`<p:graphicFrame><p:nvGraphicFramePr>${s.nid(this.name,this.alt)}<p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr>${s.xfrm(f,'p')}<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:chart xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" r:id="${rid}"/></a:graphicData></a:graphic></p:graphicFrame>`);return s.id}
}
const HOW=T2('图表（右键“编辑数据”）','Chart (right-click, Edit Data)'),ED=t=>t+T2('（只改这一列）',' (edit this column only)');
/* 一个网页元素的字：字号、颜色、粗细、中心点 */
const look=(s,e)=>{const c=getComputedStyle(e),g=document.createRange();g.selectNodeContents(e);const q=s.box(g.getBoundingClientRect());return{size:parseFloat(c.fontSize),color:c.color,bold:bold(c.fontWeight),x:q.x+q.w/2,y:q.y+q.h/2,l:q.x,r:q.x+q.w,t:q.y,b:q.y+q.h,ls:parseFloat(c.letterSpacing)||0}};
/* 数字和它后面的小单位分开量 */
const parts=(s,e)=>{const u=e.querySelector('span'),g=document.createRange(),c=getComputedStyle(e);if(!u)return{num:look(s,e),sub:null,text:e.textContent.trim(),unit:''};g.setStart(e,0);g.setEndBefore(u);const q=s.box(g.getBoundingClientRect());return{num:{size:parseFloat(c.fontSize),color:c.color,bold:bold(c.fontWeight),ls:parseFloat(c.letterSpacing)||0,x:q.x+q.w/2,y:q.y+q.h/2,l:q.x,r:q.x+q.w},sub:look(s,u),text:g.toString().trim(),unit:u.textContent}};
const all=(s,q)=>[...s.root.querySelectorAll(q)],kids=(e,q)=>[...e.querySelectorAll(q)];

const HM=428;      /* 弹簧最高多少像素，和网页的排版程序一致 */
const JOBS={
/* ---- 按钮阵：每一行是一张小图表 ---- */
'touchpoint-heatmap':{drop:'.st-pin',skip:'.st-pin b',async draw(s,css){
 const box=s.root.querySelector('.st-touch'),B=s.box(box.getBoundingClientRect()),pins=all(s,'.st-pin'),nc=cssN(box,'--cols'),nr=cssN(box,'--rows'),em=parseFloat(getComputedStyle(pins[0]).fontSize),U=cssN(box,'--up')*em,px=1396/nc,py=478/(nr-1),full=+box.dataset.full,low=.482*em,up=.56*em,names=all(s,'.st-touch h3').map(e=>e.innerText.replace(/\n/g,ZH?'':' ')),cols=all(s,'.st-turn').map(e=>e.innerText),W0=1.66*em;let end=0;
 /* 一颗按钮分三截：贴着孔沿的底部（高矮不变）、中段（直的，随便拉长）、顶盖。按得低的时候孔沿会切到顶盖，单独备 K 档整张的图 */
 const cap=low+up,vm=low/U,K=5,mm=r4(vm),look0=[pins.find(p=>!p.matches('.pick')),pins.find(p=>p.matches('.pick'))],art=await Promise.all(look0.map(async p=>{if(!p)return null;const i=pins.indexOf(p),X=B.x+300+px*(i%nc+.5)-W0/2,Y=B.y+82+Math.floor(i/nc)*py,H=full*U+up+6,was=p.style.getPropertyValue('--v'),at=async(v,L)=>{p.style.setProperty('--v',v);const job=s.only(kids(p,'.well'),css,{x:X,y:Y-H,w:W0,h:H+low},2);p.style.setProperty('--v',was);const w=await job;return Promise.all(L.map(([y,h])=>crop(w,0,(H+y)*2,W0*2,Math.max(1,h*2))))};
  const [bot,mid,top]=await at(full,[[0,low],[low-full*U,(full-vm)*U],[-full*U-up,cap]]),lows=[];for(let k=0;k<K;k++){const v=vm*(k+.5)/K;lows.push((await at(v,[[-v*U-up,v*U+cap]]))[0])}return{bot,mid,top,lows}}));
 for(let r=0;r<nr;r++){const row=pins.slice(r*nc,(r+1)*nc),V=row.map(p=>+p.style.getPropertyValue('--v')),b=row.map(p=>look(s,p.querySelector('b'))),dec=Math.max(...row.map(p=>decOf(p.querySelector('b').textContent))),y0=B.y+82+r*py,q={x:B.x+300,y:y0-.75*em,w:1396,h:Math.min(1.5*em,py*.98+.75*em)};
  s.pic(s.rel('image',await s.pack.addCanvas(await s.only(row.flatMap(p=>kids(p,'.mir,.rim')),css,q,2),false)),q,T2('孔位','Sockets'),'',{lock:true});
  const top=y0+low-full*U-low-up-6,plot={x:q.x,y:top,w:1396,h:y0+low-top},w=await s.only(row.flatMap(p=>kids(p,'.well')),css,plot,2),cut=(j,y,h)=>crop(w,(px*(j+.5)-W0/2)*2,(y-top)*2,W0*2,Math.max(1,h*2)),A=row.map(p=>art[p.matches('.pick')?1:0]),bin=V.map(v=>v<vm?Math.min(K-1,Math.floor(v/vm*K)):-1);
  const c=new Chart(s,`${names[r]} · ${HOW}`,names[r]+': '+cols.map((x,j)=>x+' '+V[j]).join(', '),plot,[[names[r],ED(T2('得分','Score')),T2('顶盖','Cap'),T2('底部','Base'),T2('中段','Middle'),...Array.from({length:K},(_,k)=>T2('按低 ','Low ')+(k+1))],...V.map((v,j)=>{const q='B'+(j+2),hi=v>=vm;return[cols[j],v,F(`IF(${q}>=${mm},${r4(cap/U)},0)`,hi?cap/U:0),F(`IF(${q}>=${mm},${mm},0)`,hi?vm:0),F(`MAX(0,${q}-${mm})`,Math.max(0,v-vm)),...Array.from({length:K},(_,k)=>F(k<K-1?`IF(AND(${q}>=${k?r4(vm*k/K):-9999},${q}<${r4(vm*(k+1)/K)}),MAX(0,${q})+${r4(cap/U)},0)`:`IF(AND(${q}>=${r4(vm*k/K)},${q}<${mm}),${q}+${r4(cap/U)},0)`,bin[j]===k?v+cap/U:0))]})]),at=k=>[k,2,nc+1];
  const put=async(col,f)=>c.bar(0,{name:[col,1],at:at(col),cats:at(0),pics:await Promise.all(V.map((v,j)=>c.pic(f(v,j))))});
  await put(3,(v,j)=>A[j].bot);await put(4,(v,j)=>A[j].mid);await put(2,(v,j)=>v>=vm?cut(j,y0-v*U-up,cap):A[j].top);for(let k=0;k<K;k++)await put(5+k,(v,j)=>bin[j]===k?cut(j,y0-v*U-up,v*U+cap):A[j].lows[k]);
  c.line(1,{name:T2('标签','Label'),at:at(1),cats:at(0),label:{...b[0],pos:'ctr',fmt:FMT(dec),each:Object.fromEntries(b.map((o,j)=>[j,{color:o.color}]))}});
  const M=plot.h/U;s.motion.grow(c.put({ax:[{gap:(px-W0)/W0*100,max:M},{gap:0,min:-low/U,max:M-low/U}]}),300+r*160,900);end=300+r*160+900}
 return end}},

/* ---- 弹簧：柱子是弹簧，上面的红板是一条跟着算的曲线 ---- */
'response-trend':{drop:'.st-coil,.st-press svg',skip:'.st-hour,.st-wk',async draw(s,css){
 const B=s.box(s.root.querySelector('.st-press').getBoundingClientRect()),hr=all(s,'.st-hour'),wk=all(s,'.st-wk'),V=hr.map(e=>numOf(e.textContent)),dec=Math.max(...hr.map(e=>decOf(e.textContent))),n=V.length,Y0=B.y+560,L=hr.map(e=>look(s,e)),N=wk.map(e=>look(s,e)),H=hr.map(e=>560-48-parseFloat(e.style.top)),iM=V.indexOf(Math.max(...V)),k=H[iM]/V[iM],P=1712/n,low=20,top=B.y-110,plot={x:B.x,y:top,w:1712,h:Y0+low-top};
 /* 和网页同一条规矩：最高的那根不顶到标题，大数字下面的那几根再矮一点，别撞上 */
 const rise=s.root.classList.contains('rise'),near=V.map((_,i)=>i).filter(i=>{const x=1712*(i+.5)/n;return rise?x<582:x>1130}),FK=`MIN(${r4(HM/k)}/MAX($B$2:$B$${n+1})${near.length?`,${r4(268/k)}/MAX(0.0001,$B$${near[0]+2}:$B$${near.at(-1)+2})`:''})`;
 const w=await s.only(all(s,'.st-coil'),css,plot,2),wide=Math.min(212,P),X=V.map((_,i)=>P*(i+.5)),m=160,K=n+2;      /* 曲线：n 个柱顶 + 两头伸出去的点 */
 const dn=T2(['','每期数值（只改这一列）','弹簧','留空','标签','名称','板高','斜率','','点','红板','亮边','侧面','棱'],['','Value (edit this column only)','Spring','Gap','Label','Name','Plate height','Slope','','Point','Plate','Highlight','Side','Edge']);
 const e=n+1,rows=[dn];for(let i=0;i<Math.max(n,m+1);i++)rows.push(Array(14).fill(null));
 const gap=(48-low)/1;V.forEach((v,i)=>{const r=i+2,R=rows[r-1];R[0]=wk[i].innerText;R[1]=v;R[2]=F(`MAX(${r4(40/k)},B${r}*${FK})+${r4(low/k)}`,H[i]/k+low/k);R[3]=r4((48-18)/k);R[4]=F(`B${r}`,v);R[5]=r4(3/k);R[6]=F(`MAX(40,B${r}*${r4(k)}*${FK})`,H[i])});
 const d=H.slice(1).map((h,i)=>(h-H[i])/P),S=H.map((_,i)=>i===0?d[0]:i===n-1?d[n-2]:d[i-1]*d[i]<=0?0:2*d[i-1]*d[i]/(d[i-1]+d[i])),D=i=>`(G${i+3}-G${i+2})/${r4(P)}`;
 S.forEach((v,i)=>{rows[i+1][7]=F(i===0?D(0):i===n-1?D(n-2):`IF(${D(i-1)}*${D(i)}<=0,0,2*${D(i-1)}*${D(i)}/(${D(i-1)}+${D(i)}))`,v)});
 const E0=108;for(let j=0;j<=m;j++){const x=1712*j/m,R=rows[j+1];R[9]=j;let i=X.findIndex(q=>q>x);i=i<0?n:i;const g=4,out=x<X[0]-E0-g||x>X[n-1]+E0+g;if(out)continue;
  const x0=i===0?X[0]-E0:X[i-1],x1=i===n?X[n-1]+E0:X[i],dx=x1-x0,t=Math.min(1,Math.max(0,(x-x0)/dx)),a=2*t**3-3*t**2+1,b=t**3-2*t*t+t,c=-2*t**3+3*t*t,q=t**3-t*t;
  const ya=i===0?H[0]-S[0]*E0*.55:H[i-1],yb=i===n?H[n-1]+S[n-1]*E0*.55:H[i],ma=i===0?S[0]*.35:S[i-1],mb=i===n?S[n-1]*.35:S[i],y=a*ya+b*dx*ma+c*yb+q*dx*mb;
  const fa=i===0?`(G2-H2*${r4(E0*.55)})`:`G${i+1}`,fb=i===n?`(G${e}+H${e}*${r4(E0*.55)})`:`G${i+2}`,fma=i===0?'(H2*0.35)':`H${i+1}`,fmb=i===n?`(H${e}*0.35)`:`H${i+2}`,f=`${r4(a)}*${fa}+${r4(b*dx)}*${fma}+${r4(c)}*${fb}+${r4(q*dx)}*${fmb}`;
  [14,29,-10,-2.5].forEach((o,z)=>R[10+z]=F(`${f}+${o+low}`,y+o+low))}
 const c=new Chart(s,HOW,wk.map((x,i)=>x.innerText+' '+V[i]).join(', '),plot,rows,{padB:110}),at=q=>[q,2,e],lines=q=>[q,2,m+2],cut=i=>crop(w,(X[i]-wide/2)*2,(Y0-H[i]-top)*2,wide*2,(H[i]+low)*2);
 c.bar(0,{name:[2,1],at:at(2),cats:at(0),pics:await Promise.all(V.map((_,i)=>c.pic(cut(i))))});c.bar(0,{name:[3,1],at:at(3),cats:at(0)});
 c.bar(0,{name:[4,1],at:at(4),cats:at(0),label:{...L[0],pos:'inBase',by:'v',fmt:FMT(dec),each:Object.fromEntries(L.map((o,i)=>[i,{color:o.color,dy:-3}]))}});c.line(0,{name:[5,1],at:at(5),cats:at(0),label:{...N[0],pos:'b',by:'c',each:Object.fromEntries(N.map((o,i)=>[i,{dy:-4}]))}});
 [[10,33,'#E82323'],[11,2.5,'#FF6A66'],[12,17,'#A8121A'],[13,2.5,'#FF7C78']].forEach(([q,z,o])=>c.line(1,{name:[q,1],at:lines(q),w:z,color:o}));
 s.motion.grow(c.put({ax:[{gap:(P-wide)/wide*100,max:plot.h/k},{mid:true,max:plot.h}]}),350,1500);return 1500}},

/* ---- 钢卷排名：横条 = 展开的钢带，条的末尾是钢卷。钢卷比一行高，高出来的那截放在上一行的副坐标轴上 ---- */
'demand-ranking':{drop:'.st-run',skip:'.st-run strong',async draw(s,css){
 const box=s.root.querySelector('.st-rolls'),B=s.box(box.getBoundingClientRect()),run=all(s,'.st-run'),n=run.length,em=parseFloat(getComputedStyle(run[0]).fontSize),py=n>1?(s.box(run[1].getBoundingClientRect()).y-s.box(run[0].getBoundingClientRect()).y):134,full=cssN(box,'--full'),per=+box.dataset.per,N=run.map(r=>cssN(r,'--v')),ro=run.map(r=>cssN(r,'--ro')*em),st=run.map(r=>r.querySelector('strong')),V=st.map(e=>numOf(e.firstChild.nodeValue)),unit=st.map(e=>e.querySelector('span')?.textContent||'')[0],dec=Math.max(...st.map(e=>decOf(e.textContent))),U=full/per,L=st.map(e=>look(s,e)),nm=run.map(r=>r.querySelector('h3').innerText);
 const over=Math.min(py,.8*em),y0=B.y-py,rows=[['',ED(T2('数值','Value')),T2('钢带','Strip'),T2('钢卷','Coil'),T2('标签','Label'),T2('错位','Offset'),T2('钢卷上沿','Coil top')],['',null,0,0,null,0,0]],a=1.5*em,b=ro.map(r=>r+34),wide=2.85*em,C=[];
 for(const r of run)C.push(await s.only(kids(r,'.tape,.reel'),css,{x:B.x,y:y0,w:1712+200,h:B.h+py+60},2));
 const FIT=`MIN(1,${r4(Math.max(...V))}/MAX($B$3:$B$${n+2}))`,tip=N.map(v=>v*full),aa=tip.map(t=>Math.min(a,t));
 V.forEach((v,i)=>{const r=i+3;rows.push([nm[i],v,F(`MAX(0,B${r}*${FIT}-${r4(aa[i]/U)})`,Math.max(0,v-aa[i]/U)),r4((aa[i]+b[i])/U),F(`B${r}`,v),0,0])});
 const e=n+2,plot={x:B.x,y:y0,w:1712,h:(n+1)*py},c=new Chart(s,HOW,nm.map((x,i)=>x+' '+V[i]+unit).join(', '),plot,rows),at=q=>[q,2,e],cut=(i,x,y,w,h)=>crop(C[i],Math.round(x*2),Math.round(y*2),Math.max(2,Math.round(w*2)),Math.round(h*2));
 for(let i=0;i<n;i++){const r=i+3;rows[i+1][5]=F(`MAX(0,B${r}*${FIT}-${r4(aa[i]/U)})`,Math.max(0,V[i]-aa[i]/U));rows[i+1][6]=r4(wide/U)}
 const p1=[null],p2=[null],q=[];for(let i=0;i<n;i++){p1.push(tip[i]-aa[i]>1?await c.pic(cut(i,0,py*(i+1),tip[i]-aa[i],py)):null);p2.push(await c.pic(cut(i,tip[i]-aa[i],py*(i+1),aa[i]+b[i],py)));q.push(await c.pic(cut(i,tip[i]-aa[i],py*i,wide,py)))}q.push(null);
 const mid=i=>y0+py*(i+1.5);c.bar(0,{name:[2,1],at:at(2),cats:at(7),pics:p1});c.bar(0,{name:[3,1],at:at(3),cats:at(7),pics:p2});
 const Z=st.map(e=>parts(s,e)),lk=k=>Object.fromEntries([[0,null],...Z.map((o,i)=>[i+1,o[k]&&{size:o[k].size,color:o[k].color,ls:o[k].ls,dy:o[k].y-mid(i),dx:k==='num'?o.num.l-B.x-tip[i]-b[i]-INGAP.x:-INGAP.x}])]),K=Z.map(o=>o.sub?o.sub.l-o.num.l+(o.num.l-B.x-tip[ZI(o)]-b[ZI(o)])-numW(o.text,o.num.size):0);function ZI(o){return Z.indexOf(o)}
 rows[0].push(T2('字','Text'),T2('字宽','Text width'));rows[1].push('',0);Z.forEach((o,i)=>rows[i+2].push(F(TXT('B'+(i+3),dec,o.sub?'':unit),o.text+(o.sub?'':unit)),F(`(${widF('B'+(i+3),dec,o.num.size)}+${r4(K[i])})/${r4(U)}`,(numW(o.text,o.num.size)+K[i])/U)));
 c.bar(0,{name:[8,1],at:at(8),cats:at(7),label:{...Z[n-1].num,pos:'inBase',by:'c',each:lk('num')}});if(unit)c.bar(0,{name:unit,at:at(4),cats:at(7),label:{...Z[n-1].sub,pos:'inBase',by:'s',each:lk('sub')}});
 c.bar(1,{name:[5,1],at:at(5),cats:at(0)});c.bar(1,{name:[6,1],at:at(6),cats:at(0),pics:q});
 s.motion.wipe(c.put({dir:'bar',ax:[{max:1712/U},{max:1712/U}]}),350,1300);return 1400}},

/* ---- 钢锭占比 ---- */
'resource-allocation':{drop:'.st-metal',skip:'.st-cut>strong',async draw(s,css){
 const cut=all(s,'.st-cut'),n=cut.length,Q=cut.map(e=>s.box(e.querySelector('.st-metal').getBoundingClientRect())),V=cut.map(e=>+e.dataset.v),st=cut.map(e=>e.querySelector(':scope>strong')),sum=V.reduce((a,b)=>a+b,0),x0=Q[0].x,x1=Q[n-1].x+Q[n-1].w,net=Q.reduce((a,q)=>a+q.w,0),tail=26,low=36,plot={x:x0,y:Q[0].y,w:x1+tail-x0,h:Q[0].h+low},e=n+1;
 const w=await s.only(all(s,'.st-metal'),css,plot,2),piece=(x,z)=>crop(w,(x-x0)*2,0,z*2,plot.h*2),W2=st.map(o=>o&&parts(s,o)),dec=Math.max(...W2.map(o=>o?decOf(o.text):0),...V.map(v=>decOf(String(v)))),nm=cut.map((c,i)=>(c.querySelector('h3')||all(s,'.st-use h3')[i])?.innerText.replace(/\n/g,' ')||String(i+1));
 const px=r4(net),tot=`SUM($B$2:$B$${e})`,rows=[['',ED(T2('数值','Value')),T2('缝','Gap')],...V.map((v,i)=>[nm[i],v,F(`${tot}*${r4((i<n-1?Q[i+1].x-Q[i].x-Q[i].w:tail)/net)}`,sum*(i<n-1?Q[i+1].x-Q[i].x-Q[i].w:tail)/net)])],c=new Chart(s,HOW,nm.map((x,i)=>x+' '+V[i]).join(', '),plot,rows,{padT:170,padB:170});
 for(let i=0;i<n;i++){const r=i+2;c.bar(0,{name:[0,r],at:[1,r],pics:[await c.pic(piece(Q[i].x,Q[i].w))]});c.bar(0,{name:T2('缝','Gap')+r,at:[2,r],pics:[await c.pic(i<n-1?piece(Q[i].x+Q[i].w,Q[i+1].x-Q[i].x-Q[i].w):piece(x1,tail))]})}
 const it=[];let gap=0;for(let i=0;i<n;i++){const o=W2[i],r=i+2;if(o){const w0=numW(o.text,o.num.size),k=o.num.l-Q[i].x-Q[i].w/2+w0/2;it.push({...o,ref:'B'+r,dec,x0:{v:o.num.l-x0,f:`${px}*(${i?`SUM($B$2:$B$${r-1})+`:''}B${r}/2)/${tot}+${r4(gap+k)}-${widF('B'+r,dec,o.num.size/2)}`}})}if(i<n-1)gap+=Q[i+1].x-Q[i].x-Q[i].w}
 if(it.length)c.tags(1,it,{col0:4});
 s.motion.wipe(c.put({dir:'bar',ax:[{grouping:'percentStacked',max:1},{max:plot.w}]}),350,1200);return 1300}},

/* ---- 卡尺计划：钢条从第几格到第几格 ---- */
'timeline':{drop:'.st-rod,.st-jaw',skip:'.st-rod span',async draw(s,css){
 const g=s.root.querySelector('.st-gauge'),G=s.box(g.getBoundingClientRect()),n=cssN(g,'--weeks'),rod=all(s,'.st-rod'),m=rod.length,x0=cssN(g,'--x0'),w=cssN(g,'--w'),A=rod.map(r=>cssN(r,'--a')),Z=rod.map(r=>cssN(r,'--b')),U=w/n,Q=rod.map(r=>s.box(r.getBoundingClientRect())),hr=m>1?Q[1].y-Q[0].y:496,y0=Q[0].y+Q[0].h/2-hr/2,tail=24,plot={x:Q[0].x-A[0]*U,y:y0,w:w+tail,h:hr*m},T=rod.map(r=>r.querySelector('span')),nm=all(s,'.st-job h3').map(e=>e.innerText.replace(/\n/g,' ')),e=m+1,wrd=T.map(t=>t?.innerText||'');
 const C=await s.only(rod.map(r=>r.querySelector('i')),css,plot,2),cut=(i,x,z)=>crop(C,(x-plot.x)*2,hr*i*2,z*2,hr*2),P=all(s,'.st-weeks p').map(p=>p.innerText);
 const rows=[['',T2('从第几格开始（改这列）','Starts in column (edit)'),T2('到第几格结束（改这列）','Ends in column (edit)'),T2('条上的字（可改）','Word on the bar (edit)'),T2('起点','Start'),T2('长度','Length'),T2('影子','Shadow')],...A.map((a,i)=>[nm[i],a+1,Z[i],wrd[i],F(`B${i+2}-1`,a),F(`MAX(0,C${i+2}-E${i+2})`,Z[i]-a),r4(tail/U)])],c=new Chart(s,HOW,nm.map((x,i)=>`${x}: ${P[A[i]]}–${P[Z[i]-1]}`).join(', '),plot,rows,{edit:[0,1,2,3]}),at=q=>[q,2,e],L=T.map(t=>t&&look(s,t)),o0=L.find(Boolean)||{size:30,color:'#12171D',bold:true};
 const inn=L.map((o,i)=>o&&!rod[i].classList.contains('out')),each=ok=>Object.fromEntries(L.map((o,i)=>[i,!o||!wrd[i]||!ok(i)?null:{size:o.size,color:o.color}])),shift=(O,f)=>{for(const i in O)if(O[i])O[i].dx=f(+i);return O};
 c.bar(0,{name:[4,1],at:at(4),cats:at(3),label:{...o0,pos:'inEnd',by:'c',each:shift(each(i=>!inn[i]&&rod[i].classList.contains('left')),i=>L[i].r-Q[i].x+INGAP.x)}});
 c.bar(0,{name:[5,1],at:at(5),cats:at(3),pics:await Promise.all(Q.map((q,i)=>c.pic(cut(i,q.x,q.w)))),label:{...o0,pos:'inBase',by:'c',each:shift(each(i=>inn[i]),i=>L[i].l-Q[i].x-INGAP.x)}});
 c.bar(0,{name:[6,1],at:at(6),cats:at(3),pics:await Promise.all(Q.map((q,i)=>c.pic(cut(i,q.x+q.w,tail)))),label:{...o0,pos:'inBase',by:'c',each:shift(each(i=>!inn[i]&&!rod[i].classList.contains('left')),i=>L[i].l-Q[i].x-Q[i].w-INGAP.x)}});
 s.motion.wipe(c.put({dir:'bar',ax:[{max:plot.w/U}]}),500,1500);const j=await s.piece([s.root.querySelector('.st-jaw')],css,T2('卡尺游标','Caliper jaw'));s.motion.slide(j,350,-w*.86,1500);return 1500}},

/* ---- 仪表盘：指针、红弧都是按数值算出来的线 ---- */
'before-after-chart':{drop:'.st-meter .up,.st-meter .nd,.st-meter .hub',skip:'.st-read strong,.st-read b,.st-say strong,.st-say p',async draw(s,css){
 const M=all(s,'.st-meter'),wrap=s.root.querySelector('.st-meters'),B=s.box(wrap.getBoundingClientRect()),own=wrap.dataset.own,mx=cssN(M[0],'--max'),plot={x:B.x,y:B.y-20,w:B.w,h:B.h+20},n=M.length-1,dec=+wrap.dataset.dec,d0=+wrap.dataset.dec0,A=M.map(m=>+m.style.getPropertyValue('--a')),Z=M.map(m=>+m.style.getPropertyValue('--b')),nm=all(s,'.st-say h3').map(e=>e.innerText.replace(/\n/g,' ')),deg=v=>-135+270*v/mx,e=n+2;
 const st=[s.root.querySelector('.st-read strong'),...all(s,'.st-say strong')],bf=all(s,'.st-say p'),li=s.root.querySelector('.st-read b'),bt=bf.map(p=>p.innerText.replace(/[\d.,]+\s*$/,'')),K=40,J=9;
 const rows=[['',T2('改进前（改这列）','Before (edit)'),T2('改进后（改这列）','After (edit)'),T2('起角','From'),T2('止角','To'),T2('标签·后','Label after'),T2('标签·前','Label before'),T2('标签·差','Label change'),'']];
 M.forEach((_,i)=>{const r=i+2,avg=c=>`ROUND(AVERAGE(${c}3:${c}${e}),${d0})`,dd=i?dec:d0;rows.push([i?nm[i-1]:T2('总评','Overall'),i||own?A[i]:F(avg('B'),A[0]),i||own?Z[i]:F(avg('C'),Z[0]),F(`-135+270*B${r}/${mx}`,deg(A[i])),F(`-135+270*C${r}/${mx}`,deg(Z[i])),F(TXT('C'+r,dd),st[i].innerText.trim()),i?F(`${QT(bt[i-1])}&${TXT('B'+r,dd)}`,bf[i-1].innerText):'',i?'':F(`TEXT(C2-B2,"+#,##0${d0?'.'+'0'.repeat(d0):''};−#,##0${d0?'.'+'0'.repeat(d0):''}")`,li.innerText.trim()),''])});
 const c=new Chart(s,HOW,nm.map((x,i)=>`${x} ${A[i+1]} → ${Z[i+1]}`).join(', '),plot,rows,{edit:[0,1,2]}),at=(r,c)=>{while(rows.length<r)rows.push([]);const R=rows[r-1];while(R.length<c)R.push(null);return R};let col0=9;
 const geo=M.map(m=>{const q=s.box(m.getBoundingClientRect());return{x:q.x+q.w/2-plot.x,y:plot.y+plot.h-(q.y+q.h/2),k:q.w/580}}),sin=Math.sin,cos=Math.cos,rad=d=>d*Math.PI/180;
 /* 一条线：把几个表盘的点接着写在两列里，中间空一行就断开 */
 const track=(ids,pts,name,w,color,cap,alpha)=>{const cx=col0,cy=col0+1;col0+=2;at(1,cy+1)[cx]=name+' X';at(1,cy+1)[cy]=name+' Y';let r=2;for(const i of ids){for(const [ang,ra] of pts(i)){const R=at(r,cy+1),g=geo[i],f=(q,fn)=>`${r4(q)}+${r4(ra*g.k)}*${fn}((${ang.f})*PI()/180)`;R[cx]=F(f(g.x,'SIN'),g.x+ra*g.k*sin(rad(ang.v)));R[cy]=F(f(g.y,'COS'),g.y+ra*g.k*cos(rad(ang.v)));r++}r++}c.xy(0,{name,x:[cx,2,r-2],y:[cy,2,r-2],w,color,cap,alpha})};
 const big=[0],small=M.map((_,i)=>i).slice(1),DA=i=>({f:'D'+(i+2),v:deg(A[i])}),DZ=i=>({f:'E'+(i+2),v:deg(Z[i])}),/* 只有涨了才有红弧，和网页一样 */mix=(i,t)=>({f:`D${i+2}+MAX(0,E${i+2}-D${i+2})*${r4(t)}`,v:deg(A[i])+Math.max(0,deg(Z[i])-deg(A[i]))*t});
 for(const [ids,R,sw] of [[big,170,18],[small,214,30]])track(ids,i=>Array.from({length:K+1},(_,j)=>[mix(i,j/K),R]),T2('红弧','Arc')+ids[0],sw*geo[ids[0]].k,'#E82323');
 for(const [ids,q,la,lb] of [[big,1,152,162],[small,1.75,184,200]]){const k=geo[ids[0]].k,needle=(D,w0,l,t,color,tag)=>{for(let j=0;j<J;j++){const w=4+(2*w0-4)*(1-(j+.5)/J),to=-t+(l+t)*(j+1)/J;track(ids,i=>[[D(i),-t],[D(i),to]],tag+j,w*k,color)}};needle(DA,6*q,la,34,'#8C96A1',T2('旧针','Old')+ids[0]+'-');needle(DZ,8*q,lb,46,'#E82323',T2('新针','New')+ids[0]+'-')}
 const say=(el,ref,tag)=>{const o=look(s,el),cx=col0,cy=col0+1;col0+=2;at(1,cy+1)[cx]=tag+' X';at(1,cy+1)[cy]=tag+' Y';at(2,cy+1)[cx]=r4(o.x-plot.x);at(2,cy+1)[cy]=r4(plot.y+plot.h-o.y);c.xy(0,{name:ref,x:[cx,2,2],y:[cy,2,2],label:{...o,pos:'ctr',by:'s'}})};
 st.forEach((el,i)=>say(el,[5,i+2],T2('字','T')+i));bf.forEach((el,i)=>say(el,[6,i+3],T2('旧','B')+i));say(li,[7,2],T2('差','D'));
 s.motion.fade(c.put({ax:[{xr:[0,plot.w],yr:[0,plot.h]}]}),450,700);await s.piece(all(s,'.st-meter .hub'),css,T2('轴心','Hubs'));return 700}},

/* ---- 算盘：每行 100%，一颗珠子约 2% ---- */
'feedback-distribution':{drop:'.st-bd',skip:'.st-bd strong',async draw(s,css){
 const ln=all(s,'.st-line'),n=ln.length,box=s.root.querySelector('.st-aba'),rp=643/n,z=Math.min(1,rp/128),bd=ln.map(l=>kids(l,'.st-bd')),m=bd[0].length,X0=s.box(ln[0].getBoundingClientRect()).x,ly=ln.map(l=>s.box(l.getBoundingClientRect()).y),y0=ly[0]-25*z-rp/2,st=bd.map(r=>r.map(b=>b.querySelector('strong'))),V=st.map(r=>r.map(e=>numOf(e.textContent))),p=bd.map(r=>r.map(b=>+b.style.getPropertyValue('--v'))),cn=bd.map(r=>r.map(b=>+b.style.getPropertyValue('--c'))),U=11.4,gp=42*(m===2?2:1)/U,tl=26,total=100+84/U+tl/U,plot={x:X0,y:y0,w:total*U,h:rp*n},nm=ln.map(l=>l.querySelector('h3').innerText),dec=Math.max(...st.flat().map(e=>decOf(e.textContent))),e=n+1,L=st.map(r=>r.map(x=>look(s,x)));
 const kd=all(s,'.st-kinds>span').map(x=>x.innerText.trim()),AZ=q=>col(q),sum=r=>`SUM($B${r}:$${AZ(m)}${r})`,off=(L[0][0].l-X0)/U;
 const Y=st.map(r=>r.map(x=>parts(s,x))),rows=[['',...kd.map(k=>k+T2('（可改）',' (edit)')),...kd.map(k=>k+' %'),T2('空隙','Gap'),T2('影子','Shadow')]],P0=m+1,G=2*m+1;
 V.forEach((v,i)=>{const r=i+2;rows.push([nm[i],...v,...v.map((_,j)=>F(`${AZ(j+1)}${r}/${sum(r)}*100`,p[i][j])),r4(gp),r4(tl/U)])});
 const big=await s.only(bd.flat(),css,{x:X0,y:y0,w:total*U,h:rp*(n+1)},2),px=big.getContext('2d').getImageData(0,0,20,Math.round(rp*2)).data;let sk=0;while(sk<rp*2-1&&px[(sk*20+12)*4+3]<200)sk++;sk=Math.max(0,sk/2-5);plot.y=y0+sk;const w=crop(big,0,Math.round(sk*2),total*U*2,rp*n*2);
 const c=new Chart(s,HOW,nm.map((x,i)=>x+' '+V[i].map((v,j)=>kd[j]+' '+v+'%').join(' ')).join('; '),plot,rows,{padT:70,edit:Array.from({length:m+1},(_,i)=>i)}),at=q=>[q,2,e];
 for(let j=0;j<m;j++){const pics=[],unit=[];for(let i=0;i<n;i++){const q=s.box(bd[i][j].getBoundingClientRect()),k=cn[i][j],one=q.w/k,mid=Math.floor(k/2);pics.push(p[i][j]>0?await c.pic(crop(w,(q.x-X0+one*mid)*2,rp*i*2,one*2,rp*2)):null);unit.push(p[i][j]/k)}c.bar(0,{name:[P0+j,1],at:at(P0+j),cats:at(0),pics,unit});const z=j<m-1?gp*U:tl,ends=[];for(let i=0;i<n;i++){const q=s.box(bd[i][j].getBoundingClientRect());ends.push(p[i][j]>0?await c.pic(crop(w,(q.x+q.w-X0)*2,rp*i*2,z*2,rp*2)):null)}c.bar(0,{name:[j<m-1?G:G+1,1],at:at(j<m-1?G:G+1),cats:at(0),pics:ends})}
 const it=[];Y.forEach((o,i)=>{let was='';const gap=x=>r4((x.sub?x.sub.size*.86:0)+28),z=o[m-1],zw=p[i][m-1]>0?`${r4(z.num.l-X0+numW(z.text,z.num.size))}-${widF(AZ(m)+(i+2),dec,z.num.size)}`:'';o.forEach((x,j)=>{if(!(p[i][j]>0))return;const r=i+2,end=j===m-1,w0=numW(x.text,x.num.size),run=Array.from({length:j},(_,k)=>`${AZ(P0+k)}${r}`).join('+'),base=p[i].slice(0,j).reduce((a,b)=>a+b,0)*U,v=x.num.l-X0;it.push({...x,ref:AZ(j+1)+r,dec,x0:end?{v,f:`${r4(v+w0)}-${widF(AZ(j+1)+r,dec,x.num.size)}`}:{v,f:run?(q=>{q=was?`MAX(${q},${was})`:q;return zw?`MIN(${q},${zw}-${gap(x)}-${widF(AZ(j+1)+r,dec,x.num.size)})`:q})(`(${run})*${U}+${r4(v-base)}`):r4(v)+'+0'}});was=`${it[it.length-1].x0.f}+${widF(AZ(j+1)+r,dec,x.num.size)}+${gap(x)}`})});
 c.tags(1,it,{col0:G+3});
 s.motion.wipe(c.put({dir:'bar',ax:[{max:total},{max:plot.w}]}),400,1500);return 1500}},

/* ---- 推子 ---- */
'capability-radar':{drop:'.st-fader>.rl,.st-fader>.gh,.st-fader>.cp',skip:'.st-fader p strong,.st-fader p span',async draw(s,css){
 const d=s.root.querySelector('.st-desk'),D=s.box(d.getBoundingClientRect()),f=all(s,'.st-fader'),n=f.length,w=1150/n,z=Math.min(1,w/222),mx=cssN(d,'--max'),U=350/mx,A=f.map(e=>+e.style.getPropertyValue('--v')),B=f.map(e=>+e.style.getPropertyValue('--t')),k=f.findIndex(e=>e.classList.contains('pick')),now=f.map(e=>e.querySelector('strong')),tg=f.map(e=>e.querySelector('p span')),La=now.map(e=>look(s,e)),Lb=tg.map(e=>look(s,e)),nm=f.map(e=>e.querySelector('h3').innerText),dec=Math.max(...now.map(e=>decOf(e.textContent))),tl=tg[0].innerText.replace(/\s*[\d.,]+\s*$/,'')+' ',e=n+1;
 const low=600,plot={x:D.x+66,y:D.y-40,w:1150,h:low+40},c0=(149-121*z)/U,t0=85/U,gh=82*z/U,g0=(185-32.8*z)/U,cp=220*z,wide=Math.min(w,cp),wg=wide,tr=v=>(63+v*U)/U;
 const rows=[['',T2('当前（改这列）','Now (edit)'),T2('目标（改这列）','Target (edit)'),T2('底','Base'),T2('红轨','Red track'),T2('空','Gap'),T2('目标框','Target box'),T2('推子底','Cap base'),T2('推子','Cap'),T2('标签·当前','Label now'),T2('标签·目标','Label target'),T2('标签高度','Label height')],...A.map((a,i)=>{const r=i+2,pk=i===k,gb=g0+B[i];return[nm[i],a,B[i],r4(t0),pk?F(`MIN(B${r}+${r4(63/U)},C${r}+${r4(g0-t0)})`,Math.min(tr(a),gb-t0)):0,F(`MAX(0,C${r}+${r4(g0-t0)}-E${r})`,Math.max(0,gb-t0-(pk?Math.min(tr(a),gb-t0):0))),r4(gh),F(`B${r}+${r4(c0)}`,a+c0),r4(cp/U),F(TXT('B'+r,dec),now[i].innerText.trim()),F(`${QT(tl)}&${TXT('C'+r,dec)}`,tg[i].innerText.trim()),0]})];
 const c=new Chart(s,HOW,nm.map((x,i)=>`${x} ${A[i]} / ${B[i]}`).join(', '),plot,rows,{padB:Math.max(30,Lb[0].b+14-(plot.y+plot.h)),edit:[0,1,2]}),at=q=>[q,2,e],sheet=async q=>s.only(all(s,q),css,plot,2),[R,Gh,Cp]=[await sheet('.st-fader.pick>.rl'),await sheet('.st-fader>.gh'),await sheet('.st-fader>.cp')],bot=low+40,cut=(C,i,b0,h)=>crop(C,(w*(i+.5)-wide/2)*2,(bot-b0-h)*2,wide*2,h*2);
 c.bar(0,{name:[3,1],at:at(3),cats:at(9)});c.bar(0,{name:[4,1],at:at(4),cats:at(9),pics:await Promise.all(A.map(async(a,i)=>i===k?c.pic(cut(R,i,85,raw(rows[i+1][4])*U)):null))});c.bar(0,{name:[5,1],at:at(5),cats:at(9)});c.bar(0,{name:[6,1],at:at(6),cats:at(9),pics:await Promise.all(B.map((b,i)=>c.pic(cut(Gh,i,(g0+b)*U,82*z))))});
 c.bar(1,{name:[7,1],at:at(7),cats:at(10)});c.bar(1,{name:[8,1],at:at(8),cats:at(10),pics:await Promise.all(A.map((a,i)=>c.pic(cut(Cp,i,(a+c0)*U,cp))))});
 const yb=plot.y+plot.h,ea=L=>Object.fromEntries(L.map((o,i)=>[i,{color:o.color,dy:o.y-yb}]));c.line(0,{name:T2('当前','Now'),at:at(11),cats:at(9),label:{...La[0],pos:'ctr',by:'c',each:ea(La)}});c.line(1,{name:T2('目标','Target'),at:at(11),cats:at(10),label:{...Lb[0],pos:'ctr',by:'c',each:ea(Lb)}});
 s.motion.grow(c.put({ax:[{gap:(w-wide)/wide*100,max:plot.h/U},{gap:(w-wide)/wide*100,max:plot.h/U}]}),400,1300);return 1400}},

/* ---- 望远镜漏斗：第一节固定，后面每一节的粗细跟着数走。前一节的口圈会盖到下一格，那截放在副坐标轴上 ---- */
'cohort-funnel':{drop:'.st-tube,.st-tubes>.sh',skip:'.st-stage strong',async draw(s,css){
 const box=s.root.querySelector('.st-scope'),B=s.box(box.getBoundingClientRect()),tb=all(s,'.st-tube'),n=tb.length,w=966/n,D=470,d=tb.map(t=>+t.style.getPropertyValue('--d')),sg=all(s,'.st-stage'),st=sg.map(e=>e.querySelector('strong')),V=st.map(e=>numOf(e.textContent)),dec=Math.max(...st.map(e=>decOf(e.textContent))),L=st.map(e=>look(s,e)),nm=sg.map(e=>e.querySelector('h3').innerText.replace(/\n/g,ZH?'':' ')),R0=1.234*D/2+6,cy=B.y,x0=B.x+150,plot={x:x0,y:cy-R0,w:w*(n+1),h:2*R0},e=n+2;
 const C=[];for(let i=0;i<n;i++)C.push(await s.only([tb[i]],css,plot,2));const Sh=await s.only(kids(box,'.sh'),css,{x:0,y:0,w:W,h:H},4/3);s.pic(s.rel('image',await s.pack.addCanvas(Sh,false)),{x:0,y:0,w:W,h:H},T2('影子','Shadow'),'',{lock:true});
 const rows=[['',ED(T2('数值','Value')),T2('粗细','Size'),T2('空','Gap'),T2('这一节','Tube'),T2('空','Gap'),T2('口圈','Ring'),T2('标签','Label'),T2('标签高度','Label height')]],hi=v=>v*1.234*D,sz=i=>F(`MAX(0.12,B${i+2}/MAX($B$2:$B$${n+1}))`,d[i]);
 for(let i=0;i<=n;i++){const r=i+2,own=i>0&&i<n,ring=i>1;rows.push([i<n?nm[i]:'',i<n?V[i]:null,i<n?sz(i):null,own?F(`${r4(R0)}-C${r}*${r4(1.234*D/2)}`,R0-hi(d[i])/2):0,own?F(`C${r}*${r4(1.234*D)}`,hi(d[i])):0,ring?F(`${r4(R0)}-C${r-1}*${r4(1.234*D/2)}`,R0-hi(d[i-1])/2):0,ring?F(`C${r-1}*${r4(1.234*D)}`,hi(d[i-1])):0,i<n?F(TXT('B'+r,dec),st[i].innerText.trim()):'',0])}
 const yl=Math.max(...L.map(o=>o.b)),c=new Chart(s,HOW,nm.map((x,i)=>x+' '+V[i]).join(', '),plot,rows,{pad:300,padB:Math.max(30,yl+14-(plot.y+plot.h))}),at=q=>[q,2,e],cut=(t,i)=>{const h=hi(d[t]);return crop(C[t],w*i*2,(R0-h/2)*2,w*2,h*2)};
 c.bar(0,{name:[3,1],at:at(3),cats:at(7)});c.bar(0,{name:[4,1],at:at(4),cats:at(7),pics:await Promise.all(Array.from({length:n+1},async(_,i)=>i>0&&i<n?c.pic(cut(i,i)):null))});c.bar(1,{name:[5,1],at:at(5),cats:at(7)});c.bar(1,{name:[6,1],at:at(6),cats:at(7),pics:await Promise.all(Array.from({length:n+1},async(_,i)=>i>1?c.pic(cut(i-1,i)):null))});
 const yb=plot.y+plot.h;c.line(1,{name:[7,1],at:at(8),cats:at(7),label:{...L[0],pos:'ctr',by:'c',each:Object.fromEntries([...L.map((o,i)=>[i,{color:o.color,dx:o.x-(x0+w*(i+.5)),dy:o.y-yb}]),[n,null]])}});
 s.motion.wipe(c.put({ax:[{max:2*R0},{max:2*R0}]}),400,1300);await s.piece([tb[0]],css,T2('镜筒','Front tube'),{x:40,y:cy-330,w:x0+w+160-40,h:660});return 1400}},

/* ---- 砝码、钢球：一个一张图，可以自己拖 ---- */
'comparison':{drop:'.st-weight',async draw(s,css){const w=all(s,'.st-weight');for(let i=0;i<w.length;i++)s.motion.slide(await s.piece([w[i]],css,T2('砝码','Weight')+(i+1)),250+i*170,0,750,-70,true);return 0}},
'priority-matrix':{drop:'.st-ball i',async draw(s,css){const w=all(s,'.st-ball').sort((a,b)=>(+a.style.zIndex)-(+b.style.zIndex)),em=300;for(let i=0;i<w.length;i++){const q=s.box(w[i].getBoundingClientRect());s.motion.slide(await s.piece(kids(w[i],'.rf,.bl'),css,w[i].innerText.trim()||T2('钢球','Ball'),{x:q.x-90,y:q.y-125,w:180,h:260}),em+i*110,0,650,-46,true)}return 0}},
/* ---- 计数器：每一位数字是单独的字，滚轮和露出来的半截数字在底图里 ---- */
'outcome-summary':{keep:'.st-digits',css:'.st-digits>i{color:#0000!important}.st-digits>i::before,.st-digits>i::after{color:#fff}',skip:'.st-digits',split:'.st-digits>i'},

/* ---- 台阶：红色的面都是平涂的色块，用一张叠起来的面积图画；两头的钢块是副坐标轴上的贴图柱子 ---- */
'improvement-waterfall':{drop:'.st-post>i,.st-rise>i,.st-bead',skip:'.st-post strong,.st-post h3,.st-rise strong,.st-rise h3',async draw(s,css){
 const box=s.root.querySelector('.st-climb'),B=s.box(box.getBoundingClientRect()),n=cssN(box,'--n'),U=cssN(box,'--u'),w=Math.min(340,1619/(n+2)),post=all(s,'.st-post'),rise=all(s,'.st-rise'),V=[cssN(post[0],'--l'),...rise.map(e=>cssN(e,'--v'))],L=[V[0]];V.slice(1).forEach((v,i)=>L.push(+(L[i]+v).toFixed(4)));
 const dec=+box.dataset.dec||0,mx=Math.max(...L),X0=B.x-17,Y0=B.y,cap=186,lap=20,slots=n+3,top=Y0-mx*U-cap-10,plot={x:X0,y:top,w:slots*w,h:Y0-top},u=x=>r4(x/U),nm=[post[0],...rise,post[1]].map(e=>e.querySelector('h3')),nt=[post[0],...rise,post[1]].map(e=>e.querySelector('strong')),e=n+3,name=nm.map(x=>x.innerText.replace(/\n/g,ZH?'':' '));
 const lv=k=>`$D$${k+2}`,rows=[['',ED(T2('数值','Value')),T2('累计','Total'),T2('高度','Height'),T2('字','Text'),T2('数字高度','Number y'),T2('名称高度','Name y'),T2('字（跌）','Text (down)')]],fit=`MIN(1,${r4(mx)}/MAX($C$2:$C$${n+2}))`;
 const N=nt.map(x=>parts(s,x)),M=nm.map(x=>look(s,x)),hv=[...L,L[n]],off=(o,i)=>r4((o.y-(Y0-hv[i]*U))/U),sg=(c,d)=>`TEXT(${c},"+#,##0${d?'.'+'0'.repeat(d):''};−#,##0${d?'.'+'0'.repeat(d):''};0")`;
 hv.forEach((h,i)=>{const r=i+2,end=i===n+1;const tx=i&&!end?sg('B'+r,dec):TXT('B'+r,dec),mid=i&&!end;rows.push([name[i],end?F(`C${n+2}`,L[n]):V[i],end?F(`C${n+2}`,L[n]):i?F(`C${r-1}+B${r}`,L[i]):F('B2',L[0]),end?F(`D${n+2}`,L[n]):F(`C${r}*${fit}`,L[i]),F(mid?`IF(B${r}<0," ",${tx})`:tx,mid&&V[i]<0?' ':N[i].text),F(`D${r}-${off(N[i].num,i)}`,h-off(N[i].num,i)),F(`D${r}-${off(M[i],i)}`,h-off(M[i],i)),mid?F(`IF(B${r}<0,${tx}," ")`,V[i]<0?N[i].text:' '):null])});
 const c=new Chart(s,HOW,name.map((x,i)=>x+' '+N[i].text+N[i].unit).join(', '),plot,rows,{padB:60}),put=(r,q,v)=>{while(rows.length<r)rows.push([]);const R=rows[r-1];while(R.length<=q)R.push(null);R[q]=v};
 /* 两头的钢块 */
 const P0=8,box2={x:X0,y:top,w:Math.min(slots*w,W-X0+40),h:plot.h},shot=f=>{const P=post[0],was=P.classList.contains('fall');P.classList.toggle('fall',f);const q=s.only([P.querySelector('i')],cssFor(s.root),box2,2);P.classList.toggle('fall',was);return q},/* 起点钢块两张：后面是红台阶的（有反光）、第一级就跌的（没有） */a=await shot(false),whole=await shot(true),bead=s.root.querySelector('.st-bead'),b=await s.only([post[1].querySelector('i'),bead,...kids(bead,'i')],css,box2,2),yy=l=>(Y0-l*U-top)*2,erase=(cv,pts)=>{const g=cv.getContext('2d');g.save();g.globalCompositeOperation='destination-out';g.beginPath();pts.forEach(([x,y],i)=>g[i?'lineTo':'moveTo'](x,y));g.fill();g.restore()};
 const fall=k=>`$B$${k+2}<0`;{const x=w*2,y=yy(L[0]);erase(a,[[x+1,y-200],[x+1,y-196],[x+185,y+1],[x+221,y+1],[x+221,y-200]])}{const x=w*(n+1)*2,y=yy(L[n]);erase(b,[[x-1,y-197],[x+33,y-197],[x+218,y+0],[x+218,y+32],[x-1,y+32]])}
 const heads=['','',T2('脚','Foot'),T2('身','Body'),T2('顶','Top'),T2('顶（下降）','Top (falling)')];heads.forEach((h,j)=>j>1&&put(1,P0+j,h));for(let j=0;j<slots;j++)put(j+2,P0+1,j+1);
 const bar=[[],[],[],[]],slot=async(j,cv,k,x,ww,tp)=>{const h=hv[k]*U,v=lv(k),foot=Math.min(99,Math.max(0,h-lap)),body=Math.max(0,h-lap-foot),r=j+2,f1=`MIN(${u(99)},MAX(0,${v}-${u(lap)}))`;put(r,P0+2,F(f1,foot/U));put(r,P0+3,F(`MAX(0,${v}-${u(lap)}-${f1})`,body/U));put(r,P0+4,u(tp+lap));const cut=async(y,hh)=>hh<1?null:c.pic(crop(cv,x*2,(y-top)*2,ww*2,hh*2));bar[0][j]=await cut(Y0-foot,foot);bar[1][j]=await cut(Y0-foot-body,body);bar[2][j]=await cut(Y0-h-tp,tp+lap)};
 await slot(0,a,0,0,w,99);await slot(1,a,0,w,w,99);await slot(n+1,b,n+1,w*(n+1),w,cap);await slot(n+2,b,n+1,w*(n+2),w,cap);{const t=99+lap,y=(Y0-L[0]*U-99-top)*2;for(const j of [0,1]){bar[3][j]=await c.pic(crop(whole,j*w*2,y,w*2,t*2));put(j+2,P0+4,F(`IF(${fall(1)},0,${u(t)})`,V[1]<0?0:u(t)));put(j+2,P0+5,F(`IF(${fall(1)},${u(t)},0)`,V[1]<0?u(t):0))}}for(let j=0;j<slots;j++)for(let q=2;q<6;q++)if(!rows[j+1]||rows[j+1][P0+q]==null)put(j+2,P0+q,0);
 const rg=q=>[q,2,slots+1];['a','b','c','d'].forEach((_,q)=>c.bar(1,{name:[P0+2+q,1],at:rg(P0+2+q),cats:rg(P0+1),pics:Array.from({length:slots},(_,j)=>bar[q][j]||null)}));
 /* 台阶的面：每隔几像素一行，位置单位是半个像素。涨的台阶红、跌的台阶灰，由数的正负决定，改了表格颜色自己换 */
 const A0=P0+6,LIP=17,EDGE=[1.8,11.4,3.8].map(u),RED=['#8D1010','#BD1B1B','#E62424','#EA2D2D'],GREY=['#9AA1AB','#B9BFC6','#C6CBD0','#C8CBD1'],nmF=[T2('暗边','Dark edge'),T2('侧边','Lip'),T2('亮边','Bright edge'),T2('踏面前','Tread, front')],R1=T2('（涨）',' (up)'),G1=T2('（跌）',' (down)');
 const band=[[T2('垫高','Base'),null],[T2('侧墙','Wall'),'#7F8388'],[T2('侧墙边','Wall edge'),'#B7BCC5'],...nmF.flatMap((t,q)=>[[t+R1,RED[q]],[t+G1,GREY[q]]]),[T2('立面','Riser'),'#BE1D1C'],[T2('踏面后','Tread, back')+R1,RED[3]],[T2('踏面后','Tread, back')+G1,GREY[3]]];put(1,A0,T2('横向位置','x'));band.forEach((b,q)=>put(1,A0+1+q,b[0]));let r=2;
 const pt=(x,v)=>{put(r,A0,Math.round(x*2));band.forEach((_,q)=>put(r,A0+1+q,v?v[q]??0:0));r++};
 /* 第 k 级（0 = 起点钢块，不画）的侧边和踏面前半；fr = 踏面前半有多厚（公式, 数） */
 const face=(k,fr)=>[...EDGE.map(e=>[r4(e)+'',e]),fr].flatMap(([f,v])=>{const d=V[k]<0;return[F(`IF(${fall(k)},0,${f})`,d?0:v),F(`IF(${fall(k)},${f},0)`,d?v:0)]}),plain=(k,h)=>[F(`${lv(k)}-${u(LIP)}`,L[k]-LIP/U),0,0,...face(k,[u(h)+'',u(h)])];
 for(let k=1;k<=n+1;k++){const x=w*k;if(k===1)pt(x-.5);else pt(x-.5,plain(k-1,99));
  if(k>n){pt(x+17,plain(n,99));pt(x+110,plain(n,0));pt(x+110.5);continue}
  const p=L[k-1],q=L[k],dn=V[k]<0,Lp=lv(k-1),Lk=lv(k),T=[0,...Array.from({length:16},(_,i)=>(i+1)*5.5),92.5,93,98,103,108,109,110];
  for(const t of T){const sh=Math.max(0,99*(1-t/92.5)),fd=t<=17?99:Math.max(0,99*(1-(t-17)/93)),cw=u(Math.min(0,t*99/93-99)),wf=`IF(${fall(k)},MAX(0,${Lp}-${Lk}+${cw}),0)`,wv=dn?Math.max(0,p-q+cw):0,edge=t>=93&&t<108.5,hi=F(`MAX(0,${Lk}-${Lp})`,Math.max(0,q-p));
   pt(x+t,k===1?[F(`IF(${fall(1)},${Lk},${Lp}+${u(sh)})`,dn?q:p+u(sh)),0,0,0,0,0,0,0,0,0,0,hi,F(`IF(${fall(1)},0,${u(99-sh)})`,dn?0:u(99-sh)),F(`IF(${fall(1)},${u(99)},0)`,dn?u(99):0)]
    :[F(`${Lp}-${u(LIP)}-${wf}`,p-LIP/U-wv),edge?0:F(wf,wv),edge?F(wf,wv):0,...face(k-1,[`IF(${fall(k)},${u(fd)},${u(sh)})`,dn?u(fd):u(sh)]),hi,F(`IF(${fall(k)},0,${u(99-sh)})`,dn?0:u(99-sh)),F(`IF(${fall(k)},MAX(0,${u(99-fd)}-${Lp}+${Lk}),0)`,dn?Math.max(0,u(99-fd)-p+q):0)])}
  {const v=plain(k,0);v[12]=F(`IF(${fall(k)},0,${u(99)})`,dn?0:u(99));v[13]=F(`IF(${fall(k)},${u(99)},0)`,dn?u(99):0);pt(x+110.5,v)}pt(x+111,plain(k,99))}
 const ar=q=>[q,2,r-1];band.forEach((b,q)=>c.area(0,{name:[A0+1+q,1],at:ar(A0+1+q),cats:ar(A0),color:b[1]}));
 /* 字：数字、小单位、名称，跟着台阶上下走 */
 const dx=(o,i)=>o-(X0+w*(i+.5)),nx=N.map((o,i)=>dx(o.sub?(o.num.r+o.sub.l)/2:o.num.x,i)),yb=x=>plot.y+plot.h-x,one=(i,f)=>Object.fromEntries(hv.map((_,j)=>[j,j===i?f:null]));
 hv.forEach((_,i)=>{const o=N[i],r=i+2;for(const [q,hue] of i&&i<=n?[[4,'#E82323'],[7,'#4C5661']]:[[4,o.num.color]])c.line(1,{name:[q,r],at:[5,2,e],cats:rg(P0+1),label:{...o.num,color:hue,by:'s',pos:o.sub?'l':'ctr',each:one(i,{dx:nx[i]+(o.sub?(o.num.r-o.sub.l)/2+INGAP.x+6:0)})}});if(o.sub)c.line(1,{name:o.unit,at:[5,2,e],cats:rg(P0+1),label:{...o.sub,by:'s',pos:'r',each:one(i,{dx:nx[i]+(o.sub.l-o.num.r)/2-INGAP.x,dy:o.sub.y-o.num.y})}});
  c.line(1,{name:[0,r],at:[6,2,e],cats:rg(P0+1),label:{...M[i],by:'s',pos:'ctr',each:one(i,{dx:dx(M[i].x,i)})}})});
 s.motion.wipe(c.put({ax:[{days:Math.round(slots*w*2),max:plot.h/U},{gap:0,max:plot.h/U}]}),350,1500);return 1300}},
};
/* ================= 第 30–32 页：棋子、钢管风铃、拨杆开关 ================= */
/* 从上往下露出来（挂着的东西） */
Motion.prototype.drop=function(id,delay,dur){const t=this.tgt(id);this.effect(22,1,delay,this.show(t)+this.filter(t,'wipe(up)',dur));this.build.push(`<p:bldGraphic spid="${id}" grpId="0"><p:bldAsOne/></p:bldGraphic>`)};
/* 到时间直接换上（dur 很短的淡入，看着就是“咔”一下） */
Motion.prototype.swap=function(id,delay,dur=70){const t=this.tgt(id);this.effect(10,0,delay,this.show(t)+this.filter(t,'fade',dur),{grp:false})};
Object.assign(JOBS,{
/* ---- 棋子：一颗一张图，先后落下来；可以自己拖、自己删 ---- */
'numbered-steps':{drop:'.st-chess img',async draw(s,css){const L=all(s,'.st-chess');for(let i=0;i<L.length;i++){const e=L[i].querySelector('img'),q=s.box(e.getBoundingClientRect());s.motion.slide(await s.piece([e],css,T2('棋子','Piece ')+(i+1),{x:q.x-4,y:q.y-4,w:q.w+8,h:q.h+8},L[i].querySelector('h3').innerText.trim()),250+i*230,0,680,-190,true)}return 0}},
/* ---- 风铃：管长 = 数值。从下往上叠：留空、管口、管身、管顶；最大的一根换成红管，由公式决定 ---- */
'monthly-chart':{drop:'.st-pipe .tb',skip:'.st-pipe strong,.st-most[data-auto="1"] p,.st-most strong',async draw(s,css){
 const box=s.root.querySelector('.st-chime'),T=all(s,'.st-pipe'),n=T.length,e=n+1,P=1712/n,tb=T.map(t=>t.querySelector('.tb')),st=T.map(t=>t.querySelector('strong')),V=st.map(x=>numOf(x.textContent)),dec=+box.dataset.dec||0,auto=!!box.dataset.auto,pk=T.findIndex(t=>t.classList.contains('pick')),k=cssN(box,'--k'),FULL=cssN(box,'--full'),q0=s.box(tb[pk].getBoundingClientRect()),TOP=q0.y,tw=q0.w,MIN=34*k,D=V.map(v=>v>0?Math.max(MIN,v/Math.max(...V)*FULL):0),low=112,W0=tw+6,plot={x:104,y:TOP,w:1712,h:FULL+low},CAP=46*k,HAT=8*k,L=st.map(x=>look(s,x)),name=T.map(t=>t.querySelector('h3').innerText.trim());
 /* 贴图：钢管、红管各切一套，切之前先拉到最长 */
 const sk=pk?0:1,shot=async i=>{const old=T[i].style.getPropertyValue('--v');T[i].style.setProperty('--v',1);const b={x:104+P*(i+.5)-W0/2,y:TOP,w:W0,h:FULL},w=s.only([tb[i]],css,b,2);T[i].style.setProperty('--v',old);const c=await w,cut=(y,h)=>crop(c,0,Math.round(y*2),Math.round(W0*2),Math.max(2,Math.round(h*2)));return[cut(FULL-CAP,CAP),cut(FULL*.5,8),cut(0,HAT)]},A=await shot(sk),R=await shot(pk);
 const mean=V.reduce((a,b)=>a+b,0)/n,pc=Math.round((V[pk]/mean-1)*100),most=s.root.querySelector('.st-most'),show=most&&getComputedStyle(most).visibility!=='hidden',lead=show&&most.dataset.auto==='1'?look(s,most.querySelector('p')):null,big=show?parts(s,most.querySelector('strong')):null;
 const B=`$B$2:$B$${e}`,oy=[L[sk].y-(TOP+Math.max(MIN,D[sk])),L[pk].y-(TOP+D[pk])],H=plot.h,rows=[['',ED(T2('数值','Value')),T2('管长','Length'),T2('红管','Red'),T2('留空','Gap'),T2('钢管口','Mouth'),T2('钢管身','Tube'),T2('钢管顶','Top'),T2('红管口','Red mouth'),T2('红管身','Red tube'),T2('红管顶','Red top'),T2('标签高度','Label y'),T2('字','Text'),T2('字（红）','Text (red)'),T2('小字高度','Lead y'),T2('大字高度','Figure y'),T2('比平均','Above average')]];
 V.forEach((v,i)=>{const r=i+2,h=D[i],p=i===pk,on=a=>p?a:0,off=a=>p?0:a,cap=Math.min(CAP,h),hat=Math.min(HAT,Math.max(0,h-cap)),body=Math.max(0,h-cap-hat),c1=`MIN(${r4(CAP)},C${r})`,c3=`MIN(${r4(HAT)},MAX(0,C${r}-${c1}))`,c2=`MAX(0,C${r}-${c1}-${c3})`,t=TXT('B'+r,dec);
  rows.push([name[i],v,F(`IF(B${r}>0,MAX(${r4(MIN)},B${r}/MAX(${B})*${r4(FULL)}),0)`,h),auto?F(`IF(MATCH(MAX(${B}),${B},0)=${i+1},1,0)`,+p):+p,F(`${r4(H)}-C${r}`,H-h),...[[0,c1,cap],[0,c2,body],[0,c3,hat]].map(([,f,a])=>F(`IF(D${r}=1,0,${f})`,off(a))),...[[c1,cap],[c2,body],[c3,hat]].map(([f,a])=>F(`IF(D${r}=1,${f},0)`,on(a))),F(`${r4(H)}-MAX(${r4(MIN)},C${r})-IF(D${r}=1,${r4(oy[1])},${r4(oy[0])})`,H-Math.max(MIN,h)-oy[+p]),F(`IF(D${r}=1," ",${t})`,p?' ':st[i].textContent.trim()),F(`IF(D${r}=1,${t}," ")`,p?st[i].textContent.trim():' '),lead?r4(H-(lead.y-TOP)):null,big?r4(H-(big.num.y-TOP)):null])});
 const c=new Chart(s,HOW,name.map((x,i)=>x+' '+st[i].textContent.trim()).join(', '),plot,rows,{padB:20}),at=j=>[j,2,e],same=async a=>{const r=await c.pic(a);return Array(n).fill(r)};
 c.bar(0,{name:[4,1],at:at(4),cats:at(0)});for(const [j,a] of [[5,A[0]],[6,A[1]],[7,A[2]],[8,R[0]],[9,R[1]],[10,R[2]]])c.bar(0,{name:[j,1],at:at(j),cats:at(0),pics:await same(a)});
 const one=(i,f)=>Object.fromEntries(V.map((_,j)=>[j,j===i?f:null]));for(let i=0;i<n;i++){const r=i+2;c.line(1,{name:[12,r],at:at(11),cats:at(0),label:{...L[sk],by:'s',pos:'ctr',each:one(i,{})}});c.line(1,{name:[13,r],at:at(11),cats:at(0),label:{...L[pk],by:'s',pos:'ctr',each:one(i,{})}})}
 /* 空角里的“比平均多百分之几”：跟着表格重新算 */
 if(big){const x0=104+P/2,put=(r,v)=>{rows[r-1][16]=v},pf=`ROUND((SUMPRODUCT(${B},$D$2:$D$${e})/AVERAGE(${B})-1)*100,0)`,txt=String(big.text),LB=(cell,yy,o,x,dy=0)=>c.line(1,{name:cell,at:at(yy),cats:at(0),label:{...o,by:'s',pos:'r',each:one(0,{dx:x-x0-INGAP.x-(o.size>60?5.5:3),dy:dy+.026*o.size/* WPS 里量的 */})}});
  put(2,F(pf,pc));put(3,F(`TEXT(ABS(Q2),"#,##0")`,txt));LB([16,3],15,big.num,big.num.l);
  if(lead){const nm=`INDEX($A$2:$A$${e},MATCH(1,$D$2:$D$${e},0))`;put(4,F(ZH?`${nm}&"比平均"&IF(Q2<0,"少","多")`:`${nm}&" is "&IF(Q2<0,"below","above")&" average by"`,most.querySelector('p').innerText.trim()));LB([16,4],14,lead,lead.l)}
  if(big.sub){const g=big.sub.l-big.num.l-numW(txt,big.num.size),len=txt.length;[1,2,3,5].forEach((w,j)=>{const sample=w===len?txt:'8'.repeat(Math.min(w,3))+(w>3?',8':'');put(5+j,F(`IF(LEN(Q3)=${w},"%"," ")`,w===len?'%':' '));LB([16,5+j],15,big.sub,big.num.l+numW(sample,big.num.size)+g,big.sub.y-big.num.y)})}}
 const id=c.put({ax:[{gap:(P-W0)/W0*100,max:H},{gap:0,max:H}]});s.motion.drop(id,450,1500);return 1100}},
/* ---- 开关：每只两张图，底下一张是拨之前的样子，上面一张带着一小块面板，到时间换上来 ---- */
'checklist':{drop:'.st-switch .lv',async draw(s,css){
 const L=all(s,'.st-switch'),pl=s.root.querySelector('.st-switches>.pl'),soft=(c,m=10)=>{const g=c.getContext('2d'),w=c.width,h=c.height,edge=(x0,y0,x1,y1,x,y,a,b)=>{const q=g.createLinearGradient(x0,y0,x1,y1);q.addColorStop(0,'rgba(0,0,0,1)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(x,y,a,b)};g.save();g.globalCompositeOperation='destination-out';edge(0,0,m,0,0,0,m,h);edge(w,0,w-m,0,w-m,0,m,h);edge(0,0,0,m,0,0,w,m);edge(0,h,0,h-m,0,h-m,w,m);g.restore();return c};
 for(let i=0;i<L.length;i++){const lv=L[i].querySelector('.lv'),off=L[i].classList.contains('off'),q=s.box(lv.getBoundingClientRect()),nm=T2('开关','Switch ')+(i+1),t=900+i*230;lv.style.backgroundPositionX=off?'0%':'100%';const a=s.piece([lv],css,nm+T2('（拨之前）',' (before)'),q);lv.style.backgroundPositionX='';const under=await a;s.motion.hide(under,t+40);
  const c=soft(await s.only([pl,lv],css,q,2)),up=i?L[i-1].querySelector('.lv').getBoundingClientRect():null,over=up?Math.max(0,s.box(up).y+s.box(up).h-q.y):0;
  if(over){/* 和上一只重叠的那一条：螺母上方的面板擦掉，只留这一只自己的拨杆 */const g=c.getContext('2d');g.clearRect(c.width*.27,0,c.width,over*2);const lever=await s.only([lv],css,q,2);g.save();g.beginPath();g.rect(c.width*.27,0,c.width,over*2);g.clip();g.drawImage(lever,0,0);g.restore()}
  s.motion.swap(s.pic(s.rel('image',await s.pack.addCanvas(c,false)),q,nm,L[i].querySelector('h3').innerText.trim()),t)}
 return 0}}
});
/* ================= 第 33–35 页：柜门、麦克风（走默认的短片）、拉链 ================= */
/* 一张图从左往右露出来（图不是图表，不进图表的动画清单） */
Motion.prototype.reveal=function(id,delay,dur){const t=this.tgt(id);this.effect(22,8,delay,this.show(t)+this.filter(t,'wipe(left)',dur),{grp:false})};
Object.assign(JOBS,{
/* ---- 柜门：门框留在底图里，每扇门一张图，从左到右一扇扇关上 ---- */
'agenda':{drop:'.st-locker .dr',async draw(s,css){const L=all(s,'.st-locker');for(let i=0;i<L.length;i++){const e=L[i].querySelector('.dr'),q=s.box(e.getBoundingClientRect());q.h=Math.min(q.h,1080-q.y);s.motion.reveal(await s.piece([e],css,T2('柜门','Door ')+(i+1),q,L[i].querySelector('h3').innerText.trim()),300+i*170,520)}return 700}},
/* ---- 拉链：底下一条整条合上的链；上面一张长图 = 拉头 + 张开的链 + 这一块底色，盖住还没拉上的部分。
   长图挂在横条图上，前面空出来的一段 = 完成了多少，所以改数以后拉头自己走 ---- */
'goal-progress':{drop:'.st-zip',skip:'.st-done p,.st-done strong,.st-left p,.st-left strong',async draw(s,css){
 const z=s.root.querySelector('.st-zip'),{pose,at,plan}=window.__steelZip,xs=at(z),Y=580,X0=-26,BACK=130,LEN=1946,top=204,h=870/* 框要包住大数字：标签碰到图表框，WPS 会把整张图缩歪 */,svg=z.querySelector('svg'),th=z.querySelector('.th'),sl=z.querySelector('.sl'),v=+z.dataset.v,g=+z.dataset.goal,K=2;
 const wait=async(x,els,b)=>{pose(z,x);const w=s.only(els,css,b,K);pose(z,xs);return w};
 const shut=await wait(9999,[svg,th],{x:0,y:430,w:1920,h:300});s.motion.reveal(s.pic(s.rel('image',await s.pack.addCanvas(shut,false)),{x:0,y:430,w:1920,h:300},T2('合上的链','Closed chain'),'',{lock:true}),300,1500);
 /* 长图：先铺这一块的页面底色（上下边缘化开），再画张开的链（从拉头正中往右），最后画拉头 */
 const open=await wait(104,[svg,th],{x:0,y:top,w:1920,h}),head=await wait(104+200,[sl],{x:104+200-BACK,y:top,w:300,h}),c=document.createElement('canvas');c.width=LEN*K;c.height=h*K;const G=c.getContext('2d');
 {const t=document.createElement('canvas');t.width=c.width;t.height=c.height;const q=t.getContext('2d');q.setTransform(K,0,0,K,0,0);q.translate(-(xs-BACK),-top);q.save();q.translate(.66*1920,.46*1080);q.scale(1100,900);const r=q.createRadialGradient(0,0,0,0,0,1);r.addColorStop(0,'#2B3036');r.addColorStop(.46,'#1A1D21');r.addColorStop(1,'#111316');q.fillStyle=r;q.fillRect(-4,-4,8,8);q.restore();
  q.setTransform(K,0,0,K,0,0);q.globalCompositeOperation='destination-in';const m=q.createLinearGradient(0,Y-top-200,0,Y-top+200);m.addColorStop(0,'rgba(0,0,0,0)');m.addColorStop(.12,'#000');m.addColorStop(.88,'#000');m.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=m;q.fillRect(0,0,LEN,h);G.drawImage(t,BACK*K,0,(LEN-BACK)*K,h*K,BACK*K,0,(LEN-BACK)*K,h*K)}
 G.drawImage(open,104*K,0,1816*K,h*K,BACK*K,0,1816*K,h*K);G.drawImage(head,0,0);
 const W1=1712+LEN,dec=+z.dataset.dec||0,q1=Math.min(1,Math.max(0,v/g)),rows=[['',ED(T2('数值','Value')),T2('拉头位置','Slider'),T2('拉头和张开的链','Slider and open chain')],[T2('已完成','Done'),v,F('MIN(1,MAX(0,B2/B3))*1712',q1*1712),LEN],[T2('目标','Goal'),g,null,null]],plot={x:X0,y:top,w:W1,h},c1=new Chart(s,HOW,z.getAttribute('aria-label'),plot,rows,{pad:0});
 c1.bar(0,{name:[2,1],at:[2,2]});c1.bar(0,{name:[3,1],at:[3,2],pics:[await c1.pic(c)]});
 /* 字：大数字、已完成多少、还差多少、目标多少，全部跟着表格重算。拉头走到哪儿，字就让到哪儿（和网页同一套规则）：
    每组字按可能站的位置各备一份，公式挑一份用，其余的清空、挪到页面外 */
 const a=s.root.querySelector('.st-done'),b=s.root.querySelector('.st-left'),[lead,big]=[a.querySelector('p'),parts(s,a.querySelector('strong'))],[say,left,goal]=[b.querySelector('p'),b.querySelector('strong'),b.querySelector('.g')],it=[],line=e=>({num:look(s,e),sub:null,text:e.textContent.trim(),unit:''}),qa=s.box(a.getBoundingClientRect()),qb=s.box(b.getBoundingClientRect()),now=plan(xs,qa.w,qb.w,qb.h),OUTSIDE=2600,hid=e=>getComputedStyle(e).display==='none';
 /* 字里的数字换成表格里的数：“目标 5,000 万元” → "目标 "&TEXT(B3,…)&" 万元" */
 const swap=(e,cell)=>{const t=e.textContent.trim(),m=t.match(/[\d,]+(\.\d+)?/);return m?[t.slice(0,m.index)&&QT(t.slice(0,m.index)),TXT(cell,dec),t.slice(m.index+m[0].length)&&QT(t.slice(m.index+m[0].length))].filter(Boolean).join('&'):QT(t)},fig=t=>(t.match(/[\d,]+(\.\d+)?/)||[''])[0],wide=(e,t)=>{const o=e.textContent;e.textContent=t;const q=look(s,e);e.textContent=o;return q.r-q.l};
 const pc='B2/B3*100',P=F(`IF(AND(${pc}>0,${pc}<0.5),1,IF(AND(${pc}>=99.5,${pc}<100),99,ROUND(${pc},0)))`,numOf(big.text)),D=F('IF(B2=B3,B3,ABS(B3-B2))',v===g?g:Math.abs(g-v)),put=(r,n,x)=>{while(rows.length<r)rows.push([]);const q=rows[r-1];while(q.length<10)q.push(null);q[8]=n;q[9]=x};
 const lim=r4(130+qa.w),step=plan(104,qa.w,qb.w,qb.h).x-104,seen=q=>{const L=[];for(let x=104;x<=1816;x+=2)if(plan(x,qa.w,qb.w,qb.h).at===q)L.push(x-104);return L},[I,U]=[seen('in'),seen('under')],cut=I.length?I[I.length-1]+1:-1,isIn=`$C$2<=${cut}`,wideU=U.length>20/* 太窄的一档不值得单放 */||now.at==='under',[u0,u1]=wideU?[U[0]-1,U[U.length-1]+1]:[0,0];
 /* o 一行字；body = {tf 字的公式, w 从对齐边到字左边要退多少（公式）}；spot = [什么时候用, 对齐边（公式）, 往下挪多少, 现在是不是它] */
 const spread=(o,tf,w,wv,S)=>S.forEach(([when,edge,ev,dy,on])=>{const mv=q=>q&&{...q,y:q.y+dy+.026*q.size/* WPS 里量的 */};it.push({...o,num:mv(o.num),sub:mv(o.sub),text:on?o.text:'',unit:o.sub?o.unit:'',tf:`IF(${when},${tf},"")`,wide:o.text,x0:{f:`IF(${when},${edge}${w},${OUTSIDE})`,v:on?ev+wv:OUTSIDE}})});
 const up=qa.h/2-416,sA=[[`$C$2>=${lim}`,r4(104-X0),104-X0,now.low?-up:0,!now.low],[`$C$2<${lim}`,`$C$2+${r4(104+step-X0)}`,q1*1712+104+step-X0,now.low?0:up,now.low]];
 for(const [o,tf] of [[{...big,ref:'$J$2',dec:0},TXT('$J$2',0)],[line(lead),swap(lead,'$B$2')]]){const off=o.num.l-qa.x;spread(o,tf,`+${r4(off)}`,off,sA)}
 const yIn=580-qb.h/2,yLo=996-qb.h,dy=k=>(k?yIn:yLo)-qb.y,E=1816-X0,sB=[[isIn,r4(E),E,dy(1),now.at==='in'],[wideU?`AND($C$2>${cut},OR($C$2<${u0},$C$2>${u1}))`:`$C$2>${cut}`,`$C$2+${r4(104-118-X0)}`,q1*1712+104-118-X0,dy(0),now.at==='left']];if(wideU)sB.push([`AND($C$2>${cut},$C$2>=${u0},$C$2<=${u1})`,r4(E),E,dy(0),now.at==='under']);
 {const R=qb.x+qb.w,n=line(left),S0=line(say),off=n.num.r-R,m=n.num.r-n.num.l-numW(n.text,n.num.size);spread(n,TXT('$J$3',dec),`+${r4(off-m)}-${widF('$J$3',dec,n.num.size)}`,n.num.l-R,sB);
  const A=[T2('还差','Still to go'),T2('目标全部完成','Goal reached'),T2('超出目标','Beyond the goal')].map(t=>[t,wide(say,t)]),pick=f=>`IF($B$2<$B$3,${f(A[0])},IF($B$2=$B$3,${f(A[1])},${f(A[2])}))`,own=A.some(x=>x[0]===S0.text);spread(S0,own?pick(x=>QT(x[0])):QT(S0.text),own?`-${pick(x=>r4(x[1]))}`:`-${r4(S0.num.r-S0.num.l)}`,S0.num.l-R,sB);
  if(goal&&!hid(goal)){const o=line(goal),w0=numW(fig(o.text),o.num.size);spread(o,`IF($B$2=$B$3,"",${swap(goal,'$B$3')})`,`-${r4(R-o.num.l-w0)}-${widF('$B$3',dec,o.num.size)}`,o.num.l-R,sB)}}
 /* 标签默认先站在自己那一行正中，再挪到该在的地方；行太靠边、字又大，WPS 会先把它推回框里，位置就偏了：大字排中间，小字排两头 */
 const seat=[];it.sort((a,b)=>b.num.size-a.num.size).forEach((o,i)=>i%2?seat.push(o):seat.unshift(o));
 if(seat.length)c1.tags(1,seat,{col0:4});rows[0][8]='';rows[0][9]=T2('完成率、差多少','Percent, gap');put(2,T2('完成率','Percent'),P);put(3,T2('差多少','Gap'),D);
 s.motion.wipe(c1.put({dir:'bar',ax:[{max:W1},{max:W1}]}),300,Math.round(1500*W1/1920));return 1500}}
});
/* ================= 第 36–38 页：卷尺、钢丝（走默认的短片）、锯片 ================= */
/* 从页面下沿升上来，同时顺时针转几圈，停下时角度和原来一样 */
Motion.prototype.spinUp=function(id,delay,dy,dur,turns){const t=this.tgt(id),K=KEYS.map(k=>[k,k===1?'#ppt_y':`#ppt_y+${(dy/H*(1-OUT(k))).toFixed(5)}`]);this.effect(42,0,delay,this.show(t)+this.track(t,'ppt_y',dur,K)+(turns?`<p:animRot by="${turns*21600000}"><p:cBhvr><p:cTn id="${this.id()}" dur="${this.ms(dur+700)}" decel="100000" fill="hold"/>${t}<p:attrNameLst><p:attrName>r</p:attrName></p:attrNameLst></p:cBhvr></p:animRot>`:''),{grp:false})};
/* 样式表里的底图，直接取原图 */
const cssPic=async(e,part)=>{const u=getComputedStyle(e,part).backgroundImage.slice(5,-2),i=new Image();i.src=u;await i.decode();const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;c.getContext('2d').drawImage(i,0,0);return c};
/* 圆环图：从 9 点钟方向开始顺时针切，最后一份是看不见的下半圈。标签 = 名称 + 百分比，软件自己放在环的正中 */
Chart.prototype.donut=function({cats,at,hole,fills,pen,labels:L,hidden}){
 const n=at[2]-at[1]+1,flag='<c:showLegendKey val="0"/><c:showVal val="1"/><c:showCatName val="1"/><c:showSerName val="0"/><c:showPercent val="0"/><c:showBubbleSize val="0"/><c:separator>\n</c:separator>',fmt='<c:numFmt formatCode="[&lt;0.005]&quot;&lt;1%&quot;;0%" sourceLinked="0"/>',one=o=>fmt+noShape+txPr(o.size,o.color,o.bold,o.ls)+flag,ln=`<a:ln w="${Math.round(pen.w*6350)}">${fill(rgba(pen.color))}<a:round/></a:ln>`,I=Array.from({length:n},(_,i)=>i);
 const dPt=I.map(i=>`<c:dPt><c:idx val="${i}"/><c:bubble3D val="0"/>${i===hidden?noShape:`<c:spPr>${fill(fills[i])}${ln}</c:spPr>`}</c:dPt>`).join('');
 const lab=I.map(i=>i===hidden?`<c:dLbl><c:idx val="${i}"/><c:delete val="1"/></c:dLbl>`:`<c:dLbl><c:idx val="${i}"/>${Math.hypot(L[i].dx,L[i].dy)>2?`<c:layout><c:manualLayout><c:x val="${((L[i].dx||0)/this.frame.w).toFixed(5)}"/><c:y val="${((L[i].dy||0)/this.frame.h).toFixed(5)}"/></c:manualLayout></c:layout>`:''}${one(L[i])}</c:dLbl>`).join('');
 return this.put({ax:[],raw:`<c:doughnutChart><c:varyColors val="1"/><c:ser>${this.head([at[0],1],0)}${dPt}<c:dLbls>${lab}${one(L[0])}<c:showLeaderLines val="0"/></c:dLbls><c:cat>${this.str(cats)}</c:cat><c:val>${this.num(at)}</c:val></c:ser><c:firstSliceAng val="270"/><c:holeSize val="${hole}"/></c:doughnutChart>`})};
Object.assign(JOBS,{
/* ---- 卷尺：尺带（连尺钩、刻度）一张图，从尺盒里往左拉出来；尺盒另一张图压在上面；年份是能改的字 ---- */
'milestones':{drop:'.st-tape .bd,.st-tape svg,.st-tape .hk,.st-tape .gw,.st-tape .cs',async draw(s,css){
 const q=e=>s.root.querySelector('.st-tape '+e);
 s.motion.slide(await s.piece([q('.bd'),q('svg'),q('.hk')],css,T2('尺带','Tape'),{x:60,y:532,w:1292,h:200},s.root.querySelector('.st-title').innerText.trim()),420,1244,1500);
 s.motion.slide(await s.piece([q('.cs')],css,T2('尺盒','Case'),{x:1268,y:140,w:652,h:660}),40,640,900);return 1100}},
/* ---- 锯片：齿圈、盘面、轴头三张图；切成几块是原生圆环图，右键“编辑数据”改数，块的大小和百分比跟着变 ---- */
'share-chart':{drop:'.st-saw',skip:'.st-share h3,.st-share strong',async draw(s,css){
 const z=s.root.querySelector('.st-saw'),V=z.dataset.v.split(',').map(Number),n=V.length,sum=V.reduce((a,b)=>a+b,0),pk=+z.dataset.pk,L=all(s,'.st-share'),{cut,R,H:hole}=window.__steelSaw,K=cut(V,pk);
 const up=async(sel,name,b,turns)=>s.motion.spinUp(s.pic(s.rel('image',await s.pack.addCanvas(await cssPic(z.querySelector(sel)),false)),b,name,'',{lock:true}),80,760,1500,turns);
 await up('.dk',T2('锯片盘面','Blade'),{x:296,y:416,w:1328,h:664});await up('.rg',T2('锯齿','Teeth'),{x:234,y:354,w:1452,h:1452},2);
 const plot={x:960-R,y:1080-R,w:2*R,h:2*R},name=L.map(e=>e.querySelector('h3').innerText.trim()),e=n+1,rows=[['',ED(T2('数值','Value')),T2('占比','Share')],...V.map((v,i)=>[name[i],v,F(`B${i+2}/SUM($B$2:$B$${e})`,v/sum)]),[T2('下半圈（别动）','Lower half (leave as is)'),null,1]];
 const c=new Chart(s,HOW,z.getAttribute('aria-label'),plot,rows,{pad:170}),path=[...z.querySelectorAll('path')];
 const lab=L.map((q,i)=>{const o=look(s,q.querySelector('h3')),m=(K[i][0]+K[i][1])/2*Math.PI/180,r=(R+hole)/2,x=parseFloat(q.style.left),y=parseFloat(q.style.top);return{size:o.size,color:o.color,bold:true,ls:o.ls,dx:x-960-r*Math.cos(m),dy:y-1080+r*Math.sin(m)+.045*o.size/* WPS 的行距比网页松一成多，改不了，只能上下居中 */}});
 s.motion.wipe(c.donut({cats:[0,2,e+1],at:[2,2,e+1],hole:Math.round(hole/R*100),hidden:n,fills:path.map(p=>rgba(getComputedStyle(p).fill)),pen:{w:6,color:getComputedStyle(path[0]).stroke},labels:lab}),1180,1500);
 await up('.hb',T2('轴头','Hub'),{x:830,y:950,w:260,h:260});return 2300}}
});
/* ================= 第 39–41 页：折刀、哑铃、安全帽 ================= */
const BZ=(a,b,c,d)=>t=>{if(t<=0)return 0;if(t>=1)return 1;let l=0,h=1,m=.5;for(let i=0;i<24;i++){m=(l+h)/2;3*(1-m)**2*m*a+3*(1-m)*m*m*c+m**3<t?l=m:h=m}return 3*(1-m)**2*m*b+3*(1-m)*m*m*d+m**3};
/* 绕图片中心从 from 度（顺时针为正）弹到 0 度：冲过一点再回来，和网页同一条曲线 */
Motion.prototype.flick=function(id,delay,from,dur){const t=this.tgt(id),g=from<0?1:-1,a=BZ(.3,.05,.25,1),b=BZ(.45,0,.55,1),K=[...[0,.08,.16,.25,.36,.5,.68,1].map(u=>[.72*u,from+(4*g-from)*a(u)]),...[.5,1].map(u=>[.72+.15*u,(4-5.2*b(u))*g]),...[.5,1].map(u=>[.87+.13*u,-1.2*g*(1-b(u))])];
 this.effect(49,0,delay,this.show(t)+`<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="${this.id()}" dur="${this.ms(dur)}" fill="hold"/>${t}<p:attrNameLst><p:attrName>style.rotation</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst>${K.map(([m,v])=>`<p:tav tm="${Math.round(m*100000)}"><p:val><p:fltVal val="${+v.toFixed(2)}"/></p:val></p:tav>`).join('')}</p:tavLst></p:anim>`,{grp:false})};
Object.assign(JOBS,{
/* ---- 折刀：刀身四层，工具夹在层与层之间；每件工具一张以转轴为中心的图，绕着转轴弹出来 ---- */
'toolkit':{drop:'.st-knife4 i',async draw(s,css){
 const z=s.root.querySelector('.st-knife4'),name=all(s,'.st-kit h3').map(e=>e.innerText.trim()),lay={b0:T2('刀身','Body'),b1:T2('夹层 1','Layer 1'),b2:T2('夹层 2','Layer 2'),b3:T2('红柄','Red handle')},px=(e,k)=>parseFloat(e.style[k]);
 for(const e of z.querySelectorAll('i')){
  if(!e.classList.contains('tl')){s.motion.slide(await s.piece([e],css,lay[e.className],{x:360,y:640,w:1500,h:440},e.className==='b3'?z.querySelector('b').innerText.trim():''),60,0,1050,420,true);continue}
  const [ox,oy]=e.style.transformOrigin.split(' ').map(parseFloat),w=px(e,'width'),h=px(e,'height'),rot=parseFloat(e.style.rotate)||0,shut=parseFloat(e.style.getPropertyValue('--shut')),i=+e.dataset.to,x=px(e,'left')+ox,y=px(e,'top')+oy,R=Math.ceil(Math.max(...[[0,0],[w,0],[0,h],[w,h]].map(([a,b])=>Math.hypot(a-ox,b-oy))))+2,c=document.createElement('canvas');c.width=c.height=R*4;
  const g=c.getContext('2d');g.imageSmoothingQuality='high';g.translate(R*2,R*2);g.rotate(rot*Math.PI/180);g.drawImage(await cssPic(e),-ox*2,-oy*2,w*2,h*2);
  s.motion.flick(s.pic(s.rel('image',await s.pack.addCanvas(c,false)),{x:x-R,y:y-R,w:2*R,h:2*R},T2('工具','Tool ')+(i+1),name[i]||''),900+i*150,shut-rot,820)}
 return 0}},
/* ---- 哑铃：主轴 = 留空（带左边的数）、左头、杆、右边留空（带变化量），副轴 = 留空、右头、右边的数。
        长度都是像素，由公式从两列数值算出来；谁大谁小变了，两头的颜色跟着换 ---- */
'dumbbell-chart':{drop:'.st-bell .bell',skip:'.st-bell strong',async draw(s,css){
 const box=s.root.querySelector('.st-bells'),A=all(s,'.st-bell'),n=A.length,e=n+1,k=cssN(box,'--k'),P=cssN(box,'--p'),dec=+box.dataset.dec||0,st=q=>A.map(a=>a.querySelector(q)),rect=q=>s.box(q.getBoundingClientRect()),ta=st('.a').map(x=>x.textContent.trim()),tb=st('.b').map(x=>x.textContent.trim()),td=st('.d').map(x=>x.textContent.trim()),V=ta.map((t,i)=>[numOf(t),numOf(tb[i])]),down=V.map(([a,b])=>b<a),name=A.map(a=>a.querySelector('h3').innerText.trim()),key=all(s,'.st-key2 b').map(x=>x.innerText.trim());
 const pos=i=>{const a=cssN(A[i],'--a'),b=cssN(A[i],'--b');return[Math.min(a,b),Math.max(a,b)]},mid=i=>cssN(A[i],'--y'),[l0,r0]=pos(0),hl=A[0].querySelector('.hl'),q0=rect(hl),q1=rect(A[0].querySelector('.hr'));
 /* 左头：轴心往左 bl，往右 rod（要把整个盘子包进去，盘子最宽处是 66：切少了，改数以后盘子会跟着杆一起拉宽）；两头挨得太近、连盘子都放不下时换成窄的那张（只到 22）；右头：轴心往左 br，整张宽 rw。图比轴心那一行低 up 像素 */
 const bl=l0-q0.x,rod=68*k,near=22*k,br=r0-q1.x,rw=q1.w,HH=q0.h,up=q0.y+HH/2-mid(0),x0=cssN(box,'--x0')-104,x1=cssN(box,'--x1')-104,plot={x:104,y:mid(0)-P/2+up,w:1712,h:P*n},left=i=>{const q=rect(A[i].querySelector(down[i]?'.b':'.a'));return pos(i)[0]-bl-q.x-q.w},reach=rect(A[0].querySelector(down[0]?'.a':'.b')).x-r0;
 const [lo,hi]=window.__steelBell.span(V.flat()),B=`$B$2:$C$${e}`,X=v=>x0+(v-lo)/(hi-lo)*(x1-x0),ED2=t=>t+T2('（改这里）',' (edit)'),none=T2('没变','same'),D0=dec?'.'+'0'.repeat(dec):'',plus=`"+#,##0${D0};−#,##0${D0}"`;
 const rows=[['',ED2(key[0]),ED2(key[1]),T2('变化','Change'),T2('变少了','Down'),T2('左头位置','Left'),T2('右头位置','Right'),T2('左头（银）','Left, steel'),T2('左头（红）','Left, red'),T2('杆','Rod'),T2('右边留空','Rest'),T2('留空','Gap'),T2('右头（红）','Right, red'),T2('右头（银）','Right, steel'),T2('刻度两端','Scale')]],C0=15,E0=C0+4*n,slim=(l,R)=>R-l<17*k,LW=(l,R)=>bl+(slim(l,R)?near:rod);
 V.forEach(([a,b],i)=>{const r=i+2,d=down[i],l=X(Math.min(a,b)),R=X(Math.max(a,b)),at=f=>`${r4(x0)}+(${f}(B${r},C${r})-$O$2)/($O$3-$O$2)*${r4(x1-x0)}`,rl=Math.max(0,R-l-rod),wide=`G${r}-F${r}>=${r4(17*k)}`,sl=slim(l,R);
  rows.push([name[i],a,b,F(`IF(C${r}=B${r},${QT(none)},TEXT(C${r}-B${r},${plus}))`,td[i]),F(`IF(C${r}<B${r},1,0)`,+d),F(at('MIN'),l),F(at('MAX'),R),F(`IF(AND(E${r}=0,${wide}),${r4(bl+rod)},0)`,d||sl?0:bl+rod),F(`IF(AND(E${r}=1,${wide}),${r4(bl+rod)},0)`,d&&!sl?bl+rod:0),F(`MAX(0,G${r}-F${r}-${r4(rod)})`,rl),F(`${plot.w}-F${r}+${r4(bl)}-IF(${wide},${r4(bl+rod)},${r4(bl+near)})-J${r}`,plot.w-l+bl-LW(l,R)-rl),F(`G${r}-${r4(br)}`,R-br),F(`IF(E${r}=1,0,${r4(rw)})`,d?0:rw),F(`IF(E${r}=1,${r4(rw)},0)`,d?rw:0),null,...Array(4*n).fill(0),F(`IF(AND(E${r}=0,NOT(${wide})),${r4(bl+near)},0)`,!d&&sl?bl+near:0),F(`IF(AND(E${r}=1,NOT(${wide})),${r4(bl+near)},0)`,d&&sl?bl+near:0)])});
 rows[1][14]=F(`IF(MIN(${B})<0,MIN(${B}),MIN(MIN(${B}),IF(MAX(${B})>MIN(${B}),MAX(0.5*MAX(${B}),MIN(${B})-1.5*(MAX(${B})-MIN(${B}))),0.5*MAX(${B}))))`,lo);rows[2][14]=F(`IF(MAX(${B})>O2,MAX(${B}),O2+1)`,hi);
 /* 每一行四个系列：左银字、左红字、右红字、右银字；系列名就是那个数，不该出现的是空格 */
 V.forEach((_,i)=>{const r=i+2,d=down[i],c=C0+4*i,b=TXT('B'+r,dec),a=TXT('C'+r,dec),R=rows[r-1],g=`F${r}-${r4(bl)}`,v=pos(i)[0]-104-bl;rows[0].push(F(`IF(E${r}=1," ",${b})`,d?' ':ta[i]),F(`IF(E${r}=1,${a}," ")`,d?tb[i]:' '),F(`IF(E${r}=1," ",${a})`,d?' ':tb[i]),F(`IF(E${r}=1,${b}," ")`,d?ta[i]:' '));R[c]=F(`IF(E${r}=1,0,${g})`,d?0:v);R[c+1]=F(`IF(E${r}=1,${g},0)`,d?v:0);R[c+2]=1;R[c+3]=1});
 rows[0].push(T2('左头（银，挨得近）','Left, steel, close'),T2('左头（红，挨得近）','Left, red, close'));
 /* 贴图：现在的样子从网页上切；换了颜色要用的那一套直接取原图 */
 const other=(q,d)=>{const was=A[0].classList.contains('down');A[0].classList.toggle('down',d);const p=cssPic(A[0].querySelector(q));A[0].classList.toggle('down',was);return p},part=(bl+rod)/parseFloat(getComputedStyle(hl).backgroundSize),part2=(bl+near)/parseFloat(getComputedStyle(hl).backgroundSize),AX={x:104,y:plot.y,w:1712,h:plot.h},L=await s.only(A.flatMap(a=>kids(a,'.hl,.br')),css,AX,2),RR=await s.only(st('.hr'),css,AX,2);
 const c=new Chart(s,HOW,box.getAttribute('aria-label'),plot,rows,{pad:60,padT:30,padB:30,edit:[0,1,2]}),at=j=>[j,2,e],cut=(img,i,x,w)=>crop(img,Math.round((x-104)*2),Math.round((P*(i+.5)-HH/2)*2),Math.max(2,Math.round(w*2)),Math.round(HH*2)),spare={};
 for(const d of [false,true]){const a=await other('.hl',d);spare['l'+d]=await c.pic(crop(a,0,0,a.width*part,a.height));spare['s'+d]=await c.pic(crop(a,0,0,a.width*part2,a.height));spare['r'+d]=await c.pic(await other('.hr',d))}
 const each=async f=>{const r=[];for(let i=0;i<n;i++)r.push(await f(i));return r},len=i=>pos(i)[1]-pos(i)[0],long=V.map((_,i)=>i).reduce((m,i)=>len(i)>len(m)?i:m,0),ok=i=>!slim(...pos(i)),pl=d=>each(async i=>down[i]===d&&ok(i)?c.pic(cut(L,i,pos(i)[0]-bl,bl+rod)):spare['l'+d]),pr=d=>each(async i=>down[i]===d?c.pic(cut(RR,i,pos(i)[1]-br,rw)):spare['r'+d]),bar=await each(async i=>{const j=len(i)<rod+26*k?long:i;return len(j)>rod+2?c.pic(cut(L,j,pos(j)[0]+rod,len(j)-rod)):null});
 const la=look(s,st('.a')[0]),lb=look(s,st('.b')[0]),ld=st('.d').map(x=>look(s,x)),dy=(q,i)=>look(s,A[i].querySelector(q)).y-plot.y-P*(i+.5),one=(i,f)=>Object.fromEntries(V.map((_,j)=>[j,j===i?f:null]));
 V.forEach((_,i)=>{const b=C0+4*i,dx=INGAP.x-left(i);c.bar(0,{name:[b,1],at:at(b),cats:at(3),label:{...la,by:'s',pos:'inEnd',each:one(i,{dx,dy:dy('.a',i)})}});c.bar(0,{name:[b+1,1],at:at(b+1),cats:at(3),label:{...lb,by:'s',pos:'inEnd',each:one(i,{dx,dy:dy('.b',i)})}})});
 c.bar(0,{name:[7,1],at:at(7),cats:at(3),pics:await pl(false)});c.bar(0,{name:[8,1],at:at(8),cats:at(3),pics:await pl(true)});c.bar(0,{name:[E0,1],at:at(E0),cats:at(3),pics:V.map(()=>spare.sfalse)});c.bar(0,{name:[E0+1,1],at:at(E0+1),cats:at(3),pics:V.map(()=>spare.strue)});c.bar(0,{name:[9,1],at:at(9),cats:at(3),pics:bar});
 c.bar(0,{name:[10,1],at:at(10),cats:at(3),label:{...ld[0],by:'c',pos:'inEnd',each:Object.fromEntries(ld.map((o,i)=>[i,{size:o.size,color:o.color,ls:o.ls,dx:INGAP.x,dy:dy('.d',i)}]))}});
 c.bar(1,{name:[11,1],at:at(11),cats:at(0)});c.bar(1,{name:[12,1],at:at(12),cats:at(0),pics:await pr(false)});c.bar(1,{name:[13,1],at:at(13),cats:at(0),pics:await pr(true)});
 V.forEach((_,i)=>{const b=C0+4*i,dx=reach-(rw-br)-INGAP.x;c.bar(1,{name:[b+2,1],at:at(b+2),cats:at(0),label:{...lb,by:'s',pos:'inBase',each:one(i,{dx,dy:dy('.b',i)})}});c.bar(1,{name:[b+3,1],at:at(b+3),cats:at(0),label:{...la,by:'s',pos:'inBase',each:one(i,{dx:dx-1,dy:dy('.a',i)})}})});
 const gap=(P-HH)/HH*100;s.motion.wipe(c.put({dir:'bar',ax:[{gap,max:plot.w},{gap,max:plot.w}]}),420,1700);return 1500}},
/* ---- 安全帽：每顶一张图，先后落下来；倒影跟着淡入 ---- */
'team-roles':{drop:'.st-hat .ht',async draw(s,css){const L=all(s,'.st-hat');
 for(let i=0;i<L.length;i++){const e=L[i],im=e.querySelector('.im'),q=s.box(im.getBoundingClientRect()),t=i?770+(i-1)*150:160,nm=e.querySelector('h3').innerText.trim(),m=await s.piece([e.querySelector('.mr')],css,T2('倒影','Reflection ')+(i+1),{x:q.x-8,y:q.y+q.h-8,w:q.w+16,h:q.h*.5});if(m)s.motion.swap(m,t+200,420);
  s.motion.slide(await s.piece([im],css,T2('安全帽','Hard hat ')+(i+1),{x:q.x-4,y:q.y-4,w:q.w+8,h:q.h+8},nm),t,0,i?520:640,i?-70:-120,true)}
 return 0}}
});
/* ================= 第 42–44 页：吊牌、天平、过山车 ================= */
/* 一条运动轨迹：K = [毫秒, 右移, 下移, 顺时针转几度]，都是和原位比的差。差得很小的中间点去掉，文件小一些 */
const thin=K=>{const out=[K[0]],off=(p,a,b)=>{const u=(p[0]-a[0])/(b[0]-a[0]||1);return Math.max(...[1,2].map(j=>Math.abs(p[j]-a[j]-(b[j]-a[j])*u)/.5),Math.abs(p[3]-a[3]-(b[3]-a[3])*u)/.06)};let i=0;while(i<K.length-1){let j=i+1;while(j+1<K.length&&j-i<24&&K.slice(i+1,j+1).every(p=>off(p,K[i],K[j+1])<1))j++;out.push(K[j]);i=j}return out};
Motion.prototype.path=function(id,delay,K0,{fade=0,text}={}){const t=this.tgt(id),K=thin(K0),T=K.at(-1)[0],go=(a,j,s)=>K.some(k=>Math.abs(k[j])>.01)?this.track(t,a,T,K.map(k=>{const v=+(k[j]/s).toFixed(5);return[k[0]/T,v?`#${a}${v<0?'-':'+'}${Math.abs(v).toFixed(5)}`:'#'+a]})):'';
 const turn=K.some(k=>Math.abs(k[3])>.01)?`<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="${this.id()}" dur="${this.ms(T)}" fill="hold"/>${t}<p:attrNameLst><p:attrName>style.rotation</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst>${K.map(k=>`<p:tav tm="${Math.round(k[0]/T*100000)}"><p:val><p:fltVal val="${+k[3].toFixed(3)}"/></p:val></p:tav>`).join('')}</p:tavLst></p:anim>`:'';
 this.effect(42,0,delay,this.show(t)+(fade?this.filter(t,'fade',fade):'')+go('ppt_x',1,W)+go('ppt_y',2,H)+turn,{grp:!!text});if(text)this.build.push(`<p:bldP spid="${id}" grpId="0"/>`)};
/* 刚加进去的那一样东西，正中在页面的哪里 */
Slide.prototype.mid=function(){const m=this.xml.at(-1).match(/<a:off x="(-?\d+)" y="(-?\d+)"\/><a:ext cx="(\d+)" cy="(\d+)"/).slice(1).map(v=>v/6350);return[m[0]+m[2]/2,m[1]+m[3]/2]};
/* 绕 (px,py) 转 a 度时，正中在 (x,y) 的东西要挪多少 */
const orbit=([x,y],[px,py],a)=>{const r=a*Math.PI/180,u=x-px,v=y-py;return[u*Math.cos(r)-v*Math.sin(r)-u,u*Math.sin(r)+v*Math.cos(r)-v]};
Object.assign(JOBS,{
/* ---- 吊牌：牌子、珠链、影子是一张图，字是能改的文字；图和字绕着同一个点一起落、一起摆 ---- */
'price-plans':{drop:'.st-hangs',async draw(s,css){const L=all(s,'.st-hang'),K=window.__steelNext.hang();this.now=[];
 for(let i=0;i<L.length;i++){const e=L[i],m=e.querySelector('.mt'),px=(q,k)=>parseFloat(q.style[k]),X=px(e,'left'),Y=px(e,'top'),b={x:X+px(m,'left'),y:Y+px(m,'top'),w:px(m,'width'),h:px(m,'height')},c=await cssPic(m),ls=e.querySelector('.ls');
  if(ls){const g=c.getContext('2d'),q=s.box(ls.getBoundingClientRect()),k=c.width/b.w,z=getComputedStyle(ls);g.fillStyle=z.borderTopColor;g.fillRect((q.x-b.x)*k,(q.y-b.y)*k,q.w*k,parseFloat(z.borderTopWidth)*k)}
  const o={K,p:[X+px(e,'width')/2,Y-520],at:120+i*120},id=s.pic(s.rel('image',await s.pack.addCanvas(c,false)),b,T2('吊牌','Tag ')+(i+1),e.querySelector('h3').innerText.trim());this.now.push([e,o]);this.go(s,id,o)}return 0},
 go(s,id,{K,p,at},text){const c=s.mid();s.motion.path(id,at,K.map(([t,y,a])=>{const [u,v]=orbit(c,p,a);return[t,u,v+y,a]}),{text})},
 move(s,el,id){const o=(this.now||[]).find(([e])=>e.contains(el));if(o)this.go(s,id,o[1],true);return !!o}},
/* ---- 天平：底座、横梁、两个托盘、每块砝码各一张图；横梁怎么晃是算出来的，托盘、砝码和字跟着同一条曲线走 ---- */
'pros-cons':{drop:'.st-tilt i',async draw(s,css){
 const z=s.root.querySelector('.st-tilt'),th=+z.dataset.th,k=cssN(z,'--k'),pan=q=>z.querySelector('.st-pan.'+q),wt=q=>[...pan(q).querySelectorAll('.wt')].reverse(),Wt={l:wt('l'),r:wt('r')},{drops,K,end,FALL}=window.__steelNext.tip(Wt.l.length,Wt.r.length,th),rad=a=>a*Math.PI/180,IN=900,up=t=>780*(1-OUT((t-40)/IN)),sg={l:1,r:-1},dy=(q,a)=>sg[q]*455*k*(Math.sin(rad(a))-Math.sin(rad(th)));
 const theta=t=>{const i=Math.min(K.length-2,Math.floor(t/40)),u=Math.min(1,(t-K[i][0])/40);return K[i][1]+(K[i+1][1]-K[i][1])*u},last=K.at(-1)[0],E=[...KEYS.map(u=>[u*IN,0,up(40+u*IN),0])];
 const whole=(e,b,n,alt)=>s.piece([e],css,n,b,alt),box=(e,m=6)=>{const q=s.box(e.getBoundingClientRect());return{x:q.x-m,y:q.y-m,w:q.w+2*m,h:q.h+2*m}};
 s.motion.path(await whole(z.querySelector('.bs'),box(z.querySelector('.bs')),T2('底座','Base'),z.getAttribute('aria-label')),40,E);
 {const e=z.querySelector('.bm'),w=parseFloat(getComputedStyle(e).width),h=parseFloat(getComputedStyle(e).height),R=Math.ceil(Math.hypot(w,h)/2)+2,hh=Math.ceil(h/2+w/2*Math.sin(rad(Math.abs(th))))+4,c=document.createElement('canvas');c.width=R*4;c.height=hh*4;const g=c.getContext('2d');g.imageSmoothingQuality='high';g.translate(R*2,hh*2);g.rotate(-rad(th));g.drawImage(await cssPic(e),-w,-h,w*2,h*2);
  s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(c,false)),{x:960-R,y:764-hh,w:2*R,h:2*hh},T2('横梁','Beam')),40,K.filter(q=>q[0]>=40).map(([t,a])=>[t-40,0,up(t),th-a]))}
 /* 托盘和盘上的东西：t0 = 从什么时候出现；fall = 从多高落下来 */
 const ride=(q,t0,fall)=>{const P=[];for(let t=t0;t<=last+1;t+=t<t0+FALL?20:40){const u=(t-t0)/FALL;P.push([t-t0,0,dy(q,theta(Math.min(t,last)))+up(t)-(fall&&u<1?fall*(1-BZ(.5,0,.85,.45)(u)):0),0])}return P};this.now=[];
 for(const q of ['l','r']){const own=drops.filter(o=>o.s===q),n=q==='l'?T2('左','Left '):T2('右','Right '),e=pan(q);s.motion.path(await whole(e.querySelector('.pn'),box(e.querySelector('.pn')),n+T2('托盘','pan')),40,ride(q,40,0));const h0=own[0].hit-10;s.motion.path(await whole(e.querySelector('.tr'),box(e.querySelector('.tr')),n+T2('托盘（带倒影）','pan with reflection')),h0,ride(q,h0,0),{fade:40});
  for(const o of own){const w=Wt[q][o.l];s.motion.path(await whole(w.querySelector('i'),box(w.querySelector('i')),n+T2('砝码','weight ')+(o.l+1),w.querySelector('p').innerText.trim()),o.at,ride(q,o.at,170),{fade:130});this.now.push([w,o.at,ride(q,o.at,170),130])}
  const t1=own.at(-1).hit+120;this.now.push([e.querySelector('h3'),t1,ride(q,t1,0),500])}
 this.now.push([z.querySelector(':scope>b'),40,E,0]);return 0},
 move(s,el,id){const o=(this.now||[]).find(([e])=>e&&(e===el||e.contains(el)));if(o)s.motion.path(id,o[1],o[2],{fade:o[3],text:true});return !!o}},
/* ---- 过山车：一格一根支架（贴图往上叠），车是最后一期后面两格的贴图；轨道和枕木是算出来的线。
        车先沿着轨道跑进来（两张放在页面外面的图），轨道跟着铺开；到站后图藏起来，换成图表里的车 ---- */
'line-chart':{drop:'.st-ride .tws,.st-ride .crs,.st-ride svg',skip:'.st-mon strong,.st-here p,.st-here strong',async draw(s,css){
 const box=s.root.querySelector('.st-ride'),N5=window.__steelNext,R=N5.read(box),{g,x0,sub,P,n,GY}=R,dec=+box.dataset.dec,[,TOPY,LOW]=box.dataset.y.split(',').map(Number),val=all(s,'.st-mon strong'),V=val.map(e=>steel.signed(e.textContent)),nm=all(s,'.st-mon h3').map(e=>e.innerText.trim()),big=s.root.querySelector('.st-here strong'),tip=s.root.querySelector('.st-here p'),e=n+1,N=(n-1)*sub;
 const lead=Math.max(0,Math.ceil((x0-g/2)/g)),C=Math.ceil((1920-(x0-(lead+.5)*g))/g),plot={x:x0-(lead+.5)*g,y:120,w:C*g,h:GY-120},cell=j=>j+lead,car=94.125/125*g,B=`$B$2:$B$${e}`,px=x=>x-plot.x,W2=T2;
 const D0=dec?'.'+'0'.repeat(dec):'',TN=c=>`TEXT(${c},"#,##0${D0};−#,##0${D0}")`;
 const rows=[['',ED(T2('数值','Value')),T2('轨道高','Height'),T2('斜率','Slope'),T2('刻度两端','Scale'),'',T2('格子','Cell'),T2('支架','Tower'),T2('留空','Gap'),T2('小车','Cars'),T2('大数字','Big figure'),T2('标签位','Label row'),'',T2('点 X','X'),T2('轨道 Y','Track Y'),'',T2('枕木中心','Sleeper Y'),T2('枕木斜率','Sleeper slope'),T2('枕木半长','Half'),T2('枕木 X','Tie X'),T2('枕木 Y','Tie Y')]],at=(r,c)=>{while(rows.length<r)rows.push([]);const q=rows[r-1];while(q.length<=c)q.push(null);return q},put=(r,c,v)=>{at(r,c)[c]=v};
 const mx=Math.max(...V),mn=Math.min(...V),lo0=mn>=0?mn<=.5*mx?0:mn-.6*(mx-mn):mn,lo=mx>lo0?lo0:mx-1,D=r=>`(C${r+1}-C${r})`;
 V.forEach((v,i)=>{const r=i+2;put(r,0,nm[i]);put(r,1,v);put(r,2,F(`${LOW}+(B${r}-$E$2)/($E$3-$E$2)*${GY-TOPY-LOW}`,R.H[i]));put(r,3,!i||i===n-1?0:F(`IF(${D(r-1)}*${D(r)}<=0,0,2*${D(r-1)}*${D(r)}/(${D(r-1)}+${D(r)})/${r4(P)})`,R.S[i]))});
 put(2,4,F(`MIN(IF(MIN(${B})<0,MIN(${B}),IF(MIN(${B})<=0.5*MAX(${B}),0,MIN(${B})-0.6*(MAX(${B})-MIN(${B})))),IF(MAX(${B})>MIN(${B}),MAX(${B}),MAX(${B})-1))`,lo));put(3,4,F(`IF(MAX(${B})>E2,MAX(${B}),E2+1)`,Math.max(mx,lo+1e-9)));
 /* 某个位置的高度、斜率，写成公式 */
 const H_=x=>{const u=(x-x0)/P,i=Math.floor(u+1e-9),t=u-i;if(u<=0)return['C2','0'];if(u>=n-1-1e-9)return['C'+e,'0'];const a=2*t**3-3*t*t+1,b=(t**3-2*t*t+t)*P,c=3*t*t-2*t**3,d=(t**3-t*t)*P,A=(6*t*t-6*t)/P,q=3*t*t-4*t+1,z=3*t*t-2*t,r=i+2;return[`${r4(a)}*C${r}+${r4(b)}*D${r}+${r4(c)}*C${r+1}+${r4(d)}*D${r+1}`,`${r4(A)}*(C${r}-C${r+1})+${r4(q)}*D${r}+${r4(z)}*D${r+1}`]},slope=x=>(R.at(x+.05)-R.at(x-.05))/.1;
 for(let j=0;j<C;j++){const x=x0+(j-lead)*g,r=j+2,i=j-lead,on=x>0&&i>=0;put(r,6,F(i>=0&&i<=N&&i%sub===0?TN('B'+(i/sub+2)):'" "',i>=0&&i<=N&&i%sub===0?val[i/sub].textContent.trim():' '));put(r,7,on?F(`MIN(${H_(x-20)[0]},${H_(x+20)[0]})`,Math.min(R.at(x-20),R.at(x+20))):0);put(r,8,i>N?r4(11-.176*g/5):0);put(r,9,i===N+1||i===N+2?r4(car):0);put(r,10,F(i===N+2?TN('B'+e):'" "',i===N+2?big.textContent.trim():' '));put(r,11,i===N+2?1:0)}
 const S=Math.max(6,Math.round(P/15)),X=[-20,...Array.from({length:(n-1)*S+1},(_,j)=>x0+P*j/S),1945].filter(x=>px(x)>=0&&px(x)<=plot.w);if(px(-20)<0)X.unshift(plot.x);if(X.at(-1)<1920)X.push(plot.x+plot.w);X.forEach((x,j)=>{put(j+2,13,r4(px(x)));put(j+2,14,F(H_(x)[0],R.at(x)))});
 /* 枕木：和网页的虚线同样的间隔（4.5 亮、13 空），沿着轨道量 */
 const T=[];{let x=-20,l=0,next=2.25;while(x<1925){const m=slope(x);if(l>=next){if(px(x)>4)T.push(x);next+=17.5}x+=.25;l+=.25*Math.sqrt(1+m*m)}}
 T.forEach((x,j)=>{const r=j+2,[h,m]=H_(x),y=R.at(x),v=slope(x),c=7.7/Math.sqrt(1+v*v),a=3*j+2;put(r,16,F(h,y));put(r,17,F(m,v));put(r,18,F(`7.7/SQRT(1+R${r}^2)`,c));put(a,19,F(`${r4(px(x))}-R${r}*S${r}`,px(x)-v*c));put(a,20,F(`Q${r}+S${r}`,y+c));put(a+1,19,F(`${r4(px(x))}+R${r}*S${r}`,px(x)+v*c));put(a+1,20,F(`Q${r}-S${r}`,y-c))});
 const pad={padT:20,padB:110},ch=new Chart(s,HOW,box.getAttribute('aria-label'),plot,rows,{pad:0,...pad}),in_=c=>[c,2,C+1],cv=async(q,w,h,x,y,iw,ih)=>{const c=document.createElement('canvas');c.width=Math.round(w*2.4);c.height=Math.round(h*2.4);const z=c.getContext('2d');z.imageSmoothingQuality='high';z.drawImage(q,x*2.4,y*2.4,iw*2.4,ih*2.4);return c},tw=await cssPic(box.querySelector('.tw')),tW=parseFloat(getComputedStyle(box.querySelector('.tw')).width),one=await ch.pic(await cv(tw,g,64,(g-tW)/2,0,tW,64)),cq=[await cssPic(box.querySelector('.cr.car')),await cssPic(box.querySelector('.cr.nose'))],cp=[];for(const q of cq)cp.push(await ch.pic(await cv(q,g,car,0,0,g,car)));
 const cells=f=>Array.from({length:C},(_,j)=>f(j-lead)),lv=val.map(v=>look(s,v)),lb=look(s,big),mid=i=>plot.x+(i+lead+.5)*g,base=GY-R.H[n-1]-11+.176*g/5-car,/* 竖柱里靠底的标签：38、112、160、400 四个字号在 WPS 里量过，落在同一条直线上 */up1=z=>7.7+.724*z;
 ch.bar(0,{name:[7,1],at:in_(7),cats:in_(6),pics:cells(i=>i>=0?one:null),unit:64,label:{...lv[0],pos:'inBase',by:'c',each:Object.fromEntries(cells(i=>i).map((i,j)=>[j,i>=0&&i<=N&&i%sub===0?{dy:lv[i/sub].y-GY+up1(lv[0].size)}:null]))}});ch.bar(0,{name:[8,1],at:in_(8),cats:in_(6)});ch.bar(0,{name:[9,1],at:in_(9),cats:in_(6),pics:cells(i=>i===N+1?cp[0]:i===N+2?cp[1]:null)});
 /* 车头上的大数字和小字：右边对齐，高低跟着最后一个数走；小字写在表格最底下那一行，也能改 */
 const lt=tip&&tip.innerText.trim()?look(s,tip):null,over=o=>GY-R.H[n-1]-o.y,pinAt=(row,cell,o)=>ch.pin(1,cell,o,row,21,r4(px(o.r)),F(`C${e}+${r4(over(o))}`,R.H[n-1]+over(o)),'l');rows[0].push(T2('右上字 X','Tag X'),T2('右上字 Y','Tag Y'));

 [[30,'#8E0F16'],[28,'#E82323'],[24.4,'#FF706B'],[21.6,'#E82323'],[17,'#980F17'],[15,'#0C0E10']].forEach(([w,c],i)=>ch.xy(1,{name:W2('轨道','Track ')+(i+1),x:[13,2,X.length+1],y:[14,2,X.length+1],w,color:c}));ch.xy(1,{name:W2('枕木','Sleepers'),x:[19,2,3*T.length],y:[20,2,3*T.length],w:4.5,color:'#AEB6BF'});
 pinAt(2,[10,N+2+lead+2],lb);if(lt){const r=e+2;put(r,0,T2('车上面的小字（改右边这格）','Note above the cars (edit the next cell)'));put(r,1,tip.innerText.trim());pinAt(3,[1,r],lt)}
 /* 会跑的两节车盖在图表上面，车底被轨道挡住的那一条先裁掉，看起来和图表里的车一样。
    图表里停着的车会比跑动的先露出来：放映时先用一块底色盖住（连大数字一起），车到站了再揭开 */
 const chart=ch.put({ax:[{gap:0,max:plot.h},{xr:[0,plot.w],yr:[0,plot.h]}]}),low=c=>{const h=(4+.0352*g)*2.4;c.getContext('2d').clearRect(0,c.height-h,c.width,h);return c},lid={x:mid(N+1)-g/2-3,y:lb.y-lb.size*.5,w:2*g+40};lid.h=GY-R.H[n-1]-15-lid.y;const kb=s.plain.width/1920,park=-lid.w-470,cover=s.pic(s.rel('image',await s.pack.addCanvas(crop(s.plain,lid.x*kb,lid.y*kb,lid.w*kb,lid.h*kb),false)),{...lid,x:park},W2('底色（放映时先盖住停着的车）','Backdrop (covers the parked cars during the show)'));s.motion.path(cover,0,[[0,lid.x-park,0,0],[3600,lid.x-park,0,0]]);let hush=null;if(lt){const q={x:lt.l-16,y:lt.t-4,w:lt.r-lt.l+32,h:lt.b-lt.t+8},p1=-q.w-470;hush=s.pic(s.rel('image',await s.pack.addCanvas(crop(s.plain,q.x*kb,q.y*kb,q.w*kb,q.h*kb),false)),{...q,x:p1},W2('底色（放映时先盖住小字）','Backdrop (covers the note during the show)'));s.motion.path(hush,0,[[0,q.x-p1,0,0],[3600,q.x-p1,0,0]])}
 const at0=260,Z=2900,fr=ch.frame,K=N5.enter(R,Z,fr.x,fr.w),hh=(3.589-3.765/2)*g/5,half=car/2,moving=[];for(const [j,q] of [[1,cq[1]],[2,cq[0]]]){const pos=k=>{const [x,y,a]=k[j],r=a*Math.PI/180;return[x+hh*Math.sin(r),y-hh*Math.cos(r),a]},p0=[-g*1.2*j-60,GY-R.H[0]-11-hh],id=s.pic(s.rel('image',await s.pack.addCanvas(low(await cv(q,g,car,0,0,g,car)),false)),{x:p0[0]-g/2,y:p0[1]-half,w:g,h:car},W2('小车（放映时跑进来用的）','Car (runs in during the show)'));s.motion.path(id,at0,K.map(k=>{const [x,y,a]=pos(k);return[k[0],x-p0[0],y-p0[1],a]}));moving.push(id)}
 s.motion.wipe(chart,at0,Z,.3);s.motion.out(cover,at0+Z-200,360);if(hush)s.motion.out(hush,at0+Z-200,360);moving.forEach(id=>s.motion.hide(id,at0+Z+200));this.end=at0+Z;return this.end},
 move(s,el,id){if(!el.closest('.st-here'))return false;s.motion.rise(id,this.end-310,24,850);return true}}
});
/* ================= 第 45–47 页：磁铁、翻牌屏、风铃 ================= */
/* 上下压扁再弹开的牌子：K = [毫秒, 高度的几成]。平时放在页面下面（往下 off 像素），放映时搬上来 */
Motion.prototype.flip=function(id,delay,K,off){const t=this.tgt(id),T=K.at(-1)[0],y=`#ppt_y-${(off/H).toFixed(5)}`;this.effect(42,0,delay,this.show(t)+this.track(t,'ppt_y',T,[[0,y],[1,y]])+this.track(t,'ppt_h',T,K.map(([a,v])=>[a/T,`#ppt_h*${Math.max(.001,v).toFixed(3)}`])),{grp:false});this.hide(id,delay+T)};
Motion.prototype.unfold=function(id,delay,dur){const t=this.tgt(id);this.effect(22,1,delay,this.show(t)+this.filter(t,'wipe(up)',dur));this.build.push(`<p:bldP spid="${id}" grpId="0"/>`)};
Object.assign(JOBS,{
/* ---- 磁铁：吸着的和地上的球是一张图表（一颗球 = 一格贴图），两个大数字也是它的标签；磁铁是一张图，压在球上面。
        放映时球从地上跳上去：用的是放在页面外面的几颗球，跳完换成图表里的 ---- */
'x-out-of-y':{drop:'.st-pull',skip:'.st-of strong,.st-of span,.st-of b',async draw(s,css){
 const N6=window.__steelNext,box=s.root.querySelector('.st-pull'),of=s.root.querySelector('.st-of'),A=of.querySelector('strong'),B=of.querySelector('span'),v=parseInt(A.textContent),n=+box.dataset.n,P=N6.pull(v,n),C6=N6.catches(v),{D,cx,y0}=P,FL=968,REST=[-1,2,0,3,-3,-4,-5,-6,-7,-8,1,-2];
 const read=c=>cssPic(c,'::before'),up=await read(box.querySelector('.up i')),e0=document.createElement('i');box.querySelector('.fl0').append(e0);const gd=await read(e0);e0.remove();
 const g=box.querySelector('.fl0 i')||null,tall=212.67/200*D,base=FL+.06*D,lo=Math.min(-10,-Math.floor(cx/D)),C=4-lo,plot={x:cx+lo*D,y:y0,w:C*D,h:base-y0},mid=i=>plot.x+(i+.5)*D,la=look(s,A),lb=look(s,B),eu=of.querySelector('b'),lc=eu?.innerText.trim()?look(s,eu):null;
 const rows=[['',ED(T2('颗数','Balls')),'',T2('格子','Cell'),T2('地上','Floor'),T2('留空','Gap'),T2('吸着','Hanging'),T2('大字','Big text'),T2('大字 X','Text X'),T2('大字 Y','Text Y')],[T2('吸起来的','Pulled up'),v],[T2('一共','In all'),n]],cap=Math.round((FL-y0)/D);while(rows.length<C+1)rows.push([]);
 for(let i=0;i<C;i++){const r=rows[i+1],a=i+lo,k=REST.indexOf(a),R=i+2;while(r.length<8)r.push(null);const w=`MIN($B$2,$B$3)`,m=Math.min(v,n),cnt=a===-2?Math.min(cap,Math.floor((m+1)/2)):a===1?Math.min(cap,Math.floor(m/2)):0,f=a===-2?`MIN(${cap},INT((${w}+1)/2))`:a===1?`MIN(${cap},INT(${w}/2))`:'';
  r[3]=' ';const gv=k>=0&&n-v>k?tall:0;r[4]=k>=0?F(`IF($B$3-$B$2>${k},${r4(tall)},0)`,gv):0;r[6]=f?F(`${f}*${r4(D)}`,cnt*D):0;r[5]=f?F(`${r4(base-y0)}-G${R}-E${R}`,base-y0-cnt*D-gv):0}
 /* 大数字、“/10”、单位：左边对齐排成一行，前面的数变宽，后面的跟着让 */
 const ta=A.textContent.trim(),tb=B.textContent.trim(),xa=la.l-plot.x,xb=lb.l-plot.x,/* 0 到 12 每个数的真实宽度 */pen=document.createElement('canvas').getContext('2d'),wide=(o,e)=>{pen.font=`700 ${o.size}px ${getComputedStyle(e).fontFamily}`;return Array.from({length:13},(_,k)=>pen.measureText(k).width+o.ls*String(k).length)},Wa=wide(la,A),Wb=wide(lb,B),pick=(c,L)=>`CHOOSE(MAX(0,MIN(12,INT(${c})))+1,${L.map(r4).join(',')})`,g1=xb-xa-Wa[v],wb=Wb[n],Y=o=>r4(base-o.y),put=(r,v)=>{rows[r-1][7]=v};put(2,F('TEXT($B$2,"0")',ta));put(3,F('"/"&TEXT($B$3,"0")',tb));if(lc)put(4,eu.innerText.trim())
 const ch=new Chart(s,HOW,box.getAttribute('aria-label'),plot,rows,{pad:60,padT:Math.max(60,y0-la.y+la.size*.95),padB:Math.max(60,la.y+la.size*.76-plot.y-plot.h)}),at=c=>[c,2,C+1],tile=async(q,h)=>{const c=document.createElement('canvas');c.width=Math.round(D*2.4);c.height=Math.round(h*2.4);const z=c.getContext('2d');z.imageSmoothingQuality='high';z.drawImage(q,0,0,c.width,c.height);return c},cu=await tile(up,D),cg=await tile(gd,tall),pu=await ch.pic(cu),pg=await ch.pic(cg),each=f=>Array.from({length:C},(_,i)=>f(i+lo));
 ch.bar(0,{name:[4,1],at:at(4),cats:at(3),pics:each(a=>REST.includes(a)?pg:null)});ch.bar(0,{name:[5,1],at:at(5),cats:at(3)});ch.bar(0,{name:[6,1],at:at(6),cats:at(3),pics:each(a=>a===-2||a===1?pu:null),unit:D});
 const xf=`${r4(xa)}+${pick('$B$2',Wa)}+${r4(g1)}`;ch.pin(1,[7,2],la,2,8,r4(xa),Y(la));ch.pin(1,[7,3],lb,3,8,F(xf,xb),Y(lb));if(lc)ch.pin(1,[7,4],lc,4,8,F(`${xf}+${pick('$B$3',Wb)}+${r4(lc.l-plot.x-xb-wb)}`,lc.l-plot.x),Y(lc));
 const id=ch.put({ax:[{gap:0,max:plot.h},{xr:[0,plot.w],yr:[0,plot.h]}]}),last=C6.at[v-1]+N6.LEAP,Tc=last+430;s.motion.fade(id,Tc,240);this.end=Tc;
 const ball=async(q,h,i,to,K,name)=>{const a=40+i*35,p=[-D*(1.4+1.15*(i%6)),200+Math.floor(i/6)*D*1.3],k=s.pic(s.rel('image',await s.pack.addCanvas(q,false)),{x:p[0]-D/2,y:p[1]-D/2,w:D,h},name),Q=K.filter(z=>z[0]>=a);if(!Q.length||Q[0][0]>a)Q.unshift([a,K[0][1],K[0][2]]);if(Q.at(-1)[0]<Tc+300)Q.push([Tc+300,0,0]);s.motion.path(k,a,Q.map(([t,x,y])=>[t-a,to[0]+x-p[0],to[1]+y-p[1],0]),{fade:240});s.motion.hide(k,Tc+280)},nm=T2('钢球（放映时跳上去用的）','Ball (jumps during the show)');
 for(let i=0;i<n-v;i++)await ball(cg,tall,i,P.gd[i],[[0,0,0],[100,0,0]],nm);
 for(let i=0;i<v;i++){const K=N6.leap(P.from[i],P.up[i],C6.at[i],C6);K.splice(1,0,[C6.at[i],K[0][1],K[0][2]]);await ball(cu,D,n-v+i,P.up[i],K,nm)}
 const m=box.querySelector('.mg');s.motion.path(await s.piece([m],css,T2('磁铁','Magnet'),null),0,C6.K.map(([t,y])=>[t,0,y,0]));return 0},
 move(s,el,id){if(el.closest('.st-of')||el.matches('.st-fine')){s.motion.rise(id,this.end+(el.closest('.st-of')?60:160),24,800);return true}return false}},
/* ---- 翻牌屏：整块屏是一张图，字是能改的文字框；放映时一行一行往下翻，翻的是放在页面下面的半片牌子 ---- */
'data-table':{drop:'.st-flaps',async draw(s,css){
 const N6=window.__steelNext,bd=s.root.querySelector('.st-flaps'),B=s.box(bd.getBoundingClientRect()),rows=all(s,'.st-flaps .rw'),T=N6.F*N6.TURNS,off=1240,box=(e,m)=>{const q=s.box(e.getBoundingClientRect());return{x:q.x-m,y:q.y-3,w:q.w+2*m,h:q.h+6}};this.rows=rows;this.T=T;
 s.motion.slide(await s.piece([bd],css,T2('翻牌屏','Board'),{x:B.x-4,y:B.y-4,w:B.w+8,h:B.h+8}),60,0,900,70,true);
 const tint=(c,col)=>{const g=c.getContext('2d');g.globalCompositeOperation='source-atop';g.fillStyle=col;g.fillRect(0,0,c.width,c.height);return c},A=[],Z=[],st=1/N6.TURNS;for(let i=0;i<N6.TURNS;i++){A.push([i*st*T+(i?1:0),1],[(i+.5)*st*T,0],[(i+1)*st*T,0]);Z.push([i*st*T+(i?1:0),0],[(i+.5)*st*T,0],[(i+1)*st*T,1])}
 for(let r=0;r<rows.length;r++){const b=box(rows[r],6),at=N6.flapAt(r,2);for(const [q,col,K,n] of [['.a','#FFFFFF2E',A,T2('翻下来的上半片（放映时用）','Upper half (used in the show)')],['.b','#00000059',Z,T2('翻下来的下半片（放映时用）','Lower half (used in the show)')]]){const c=tint(await s.only([...rows[r].querySelectorAll(q)],css,b,2),col);s.motion.flip(s.pic(s.rel('image',await s.pack.addCanvas(c,false)),{...b,y:b.y+off},n),at,K,off)}}return 0},
 move(s,el,id){const r=(this.rows||[]).findIndex(w=>w.contains(el));if(r>=0){s.motion.unfold(id,window.__steelNext.flapAt(r,2)+this.T-window.__steelNext.F,window.__steelNext.F);return true}if(el.closest('.hd')){s.motion.rise(id,480,0,500);return true}return false},
 /* 中缝要压在字上面：一行一条细线 */
 async last(s){for(const w of this.rows){const L=[...w.children].map(e=>s.box(e.getBoundingClientRect())),x=L[0].x,W2=L.at(-1).x+L.at(-1).w-x,c=document.createElement('canvas');c.width=Math.round(W2);c.height=2;const g=c.getContext('2d');g.fillStyle='#0A0B0D80';for(const q of L)g.fillRect(q.x-x,0,q.w,2);const id=s.pic(s.rel('image',await s.pack.addCanvas(c,false)),{x,y:L[0].y+L[0].h/2-1,w:W2,h:2},T2('中缝','Seam'));s.motion.slide(id,window.__steelNext.flapAt(this.rows.indexOf(w),2)+this.T,0,200,0,true)}}},
/* ---- 风铃：每根杆、每片（连着吊它的线）一张图，字是能改的文字；怎么晃和网页用同一套算法 ---- */
'org-chart':{drop:'.st-mob',async draw(s,css){
 const N6=window.__steelNext,box=s.root.querySelector('.st-mob');this.now=[];const L=N6.parts(box);
 for(const {e,at} of L){const K=[];for(let t=0;t<=N6.IN;t+=t<800?20:40){const [x,y,a]=at(t);K.push([t,x,y+N6.drop(t),a])}
  /* 停下来的样子就是编辑时看到的样子 */
  const z=K.at(-1);K.push([N6.IN+700,0,0,0]);
  if(e.matches('.ar')){const px=+e.dataset.x,py=+e.dataset.y,q=s.box(e.querySelector('.a1').getBoundingClientRect()),hw=Math.max(px-q.x,q.x+q.w-px)+44,hh=Math.max(py-q.y,q.y+q.h-py)+52,b={x:px-hw,y:py-hh,w:2*hw,h:2*hh},c=await s.only([e],css,b,2);s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(c,false)),b,T2('横杆','Rod')),0,K);continue}
  const D=cssN(e,'--d'),w=cssN(e,'--w'),x=parseFloat(e.style.left),y=parseFloat(e.style.top),k1=e.querySelector('h3,p'),b={x:x-D*.6,y:y-D*.56-w,w:D*1.42,h:D*1.55+w};s.motion.path(await s.piece([e.querySelector('u'),e.querySelector('i')],css,T2('圆片','Disc'),b,k1.innerText.trim()),0,K);this.now.push([e,K])}return 0},
 move(s,el,id){const o=(this.now||[]).find(([e])=>e.contains(el));if(o)s.motion.path(id,0,o[1],{text:true});return !!o}}
});
/* ================= 第 48–50 页：活塞、鱼骨、电话 ================= */
/* 一行字从左往右写出来 */
Motion.prototype.write=function(id,delay,dur){const t=this.tgt(id);this.effect(22,8,delay,this.show(t)+this.filter(t,'wipe(left)',dur));this.build.push(`<p:bldP spid="${id}" grpId="0"/>`)};
Object.assign(JOBS,{
/* ---- 活塞：一张图表。主坐标轴是连杆（会伸缩）加活塞（大小不变），副坐标轴是缸体的前沿，盖住活塞进孔的部分；数字、组名、涨了多少都是图表自己的标签。
        放映时先用放在页面外面的几个活塞上下泵几下，停到位再换成图表里的 ---- */
'paired-bars':{drop:'.st-engine',skip:'.st-pst strong,.st-pst h3,.st-pst p',async draw(s,css){
 const N7=window.__steelNext.n7,en=s.root.querySelector('.st-engine'),lay=s.root.querySelector('.st-pst'),DECK=846,D=cssN(en,'--d'),U=cssN(en,'--u'),w=+en.dataset.w,x0=+en.dataset.x0,G=+en.dataset.g,dec=+en.dataset.dec||0,PS=[...en.querySelectorAll('.ps')],V=PS.map(e=>cssN(e,'--v')),n=V.length/2,e=n+1,C=(n-1)*G+2,mx=Math.max(...V),HI=mx*U;
 const num=[...lay.querySelectorAll('strong')],nm=[...lay.querySelectorAll('h3')],pc=[...lay.querySelectorAll('article p')],key=all(s,'.st-key2 b').map(x=>x.innerText.trim()),unit=s.root.querySelector('.st-ofwhat span')?.innerText.trim()||'',txt=e=>e.textContent.trim(),Lk=num.map(q=>look(s,q)),Ln=nm.map(q=>look(s,q)),Lp=pc.map(q=>txt(q)?look(s,q):null),lp=Lp.find(Boolean)||{...Ln[0],y:Ln[0].y+56,bold:true};
 const pis=await Promise.all([0,1].map(j=>cssPic(PS[j].querySelector('u')))),rod=await cssPic(PS[0],'::before'),ft=await cssPic(en.querySelector('.ft')),bf=s.box(en.querySelector('.ft').getBoundingClientRect()),pt=-15/150*D,ph=155/150*D,rl=-23.46/150*D,rw=46.92/150*D,low=pt+ph;
 const Z=Math.min(233,Math.max(low+6,lp.y-DECK+lp.size*.7)),off=k=>DECK-V[k]*U-Lk[k].y,top=Z+HI+Math.max(off(0),off(1))+12,plot={x:x0,y:DECK+Z-top,w:C*w,h:top},mid=j=>x0+(j+.5)*w,rg=`$B$2:$C$${e}`,at=(i,k)=>i*G+k;
 const none=T2('没变','same'),D0=dec?'.'+'0'.repeat(dec):'',ED2=t=>t+T2('（改这里）',' (edit)'),rows=[['',ED2(key[0]),ED2(key[1]),T2('变化','Change'),T2('数字','Figure'),T2('连杆','Rod'),T2('活塞','Piston'),T2('缸体前沿','Block front'),T2('数字高度','Figure y'),T2('组名高度','Name y'),T2('变化高度','Change y')]];
 for(let i=0;i<Math.max(C,n);i++)rows.push(i<n?[txt(nm[i]),V[2*i],V[2*i+1]]:['',null,null]);
 for(let i=0;i<n;i++){const r=i+2,d=`C${r}-B${r}`,p=`(C${r}-B${r})/B${r}*100`;rows[i+1][3]=unit.includes('%')?F(`IF(ROUND(${d},${dec})=0,${QT(none)},TEXT(${d},"+#,##0${D0};−#,##0${D0}")&${QT(T2(' 个百分点',' pts'))})`,txt(pc[i])):F(`IF(B${r}=0," ",IF(C${r}=B${r},${QT(none)},IF(OR(ABS(${p})>=1,ABS(ROUND(${p},1))=1),TEXT(ROUND(${p},0),"+#,##0;−#,##0")&"%",IF(ROUND(${p},1)=0,${QT(none)},TEXT(${p},"+0.0;−0.0")&"%"))))`,txt(pc[i])||' ')}
 for(let j=0;j<C;j++){const R=rows[j+1],i=Math.floor(j/G),k=j%G;while(R.length<11)R.push(null);if(R[3]==null)R[3]='';if(k>1||i>=n){R[4]=' ';for(let q=5;q<11;q++)R[q]=q>8?1:0}else{const c=(k?'C':'B')+(i+2),h=`IF(MAX(${rg})>0,MAX(0,${c})/MAX(${rg}),0)*${r4(HI)}`,v=V[2*i+k]*U;R[4]=F(TXT(c,dec),txt(num[2*i+k]));R[5]=F(`${h}+${r4(Z-low)}`,v+Z-low);R[6]=r4(ph);R[7]=r4(Z+DECK-bf.y);R[8]=F(`${h}+${r4(Z+off(k))}`,v+Z+off(k))}R[9]=r4(DECK+Z-Ln[0].y);R[10]=r4(DECK+Z-lp.y)}
 const K=2.4,tile=(h,f)=>{const c=document.createElement('canvas');c.width=Math.round(w*K);c.height=Math.max(2,Math.round(h*K));const g=c.getContext('2d');g.imageSmoothingQuality='high';g.scale(c.width/w,c.height/h);f(g);return c},stick=(g,y,h)=>g.drawImage(rod,w/2+rl,y,rw,h),head=(g,k)=>{stick(g,.64*D-pt,ph);g.drawImage(pis[k],w/2-D/2,0,D,ph)};
 const ch=new Chart(s,HOW,en.getAttribute('aria-label'),plot,rows,{pad:60,padT:60,padB:Math.max(44,H-DECK-Z),edit:[0,1,2]}),ar=c=>[c,2,C+1],each=async f=>{const o=[];for(let j=0;j<C;j++)o.push(j%G>1?null:await f(j,j%G));return o};
 const pr=await ch.pic(tile(20,g=>stick(g,0,20))),pp=[await ch.pic(tile(ph,g=>head(g,0))),await ch.pic(tile(ph,g=>head(g,1)))],fh=Z+DECK-bf.y,fx=ft.width/bf.w,pf=await each(async j=>ch.pic(tile(fh,g=>g.drawImage(ft,(x0+j*w-bf.x)*fx,0,w*fx,fh*ft.height/bf.h,0,0,w,fh))));
 ch.bar(0,{name:[5,1],at:ar(5),cats:ar(4),pics:await each(async()=>pr)});ch.bar(0,{name:[6,1],at:ar(6),cats:ar(4),pics:await each(async(j,k)=>pp[k])});ch.bar(1,{name:[7,1],at:ar(7),cats:ar(4),pics:pf});
 const one=(j,o)=>Object.fromEntries(Array.from({length:C},(_,q)=>[q,q===j?o:null]));
 ch.line(1,{name:[8,1],at:ar(8),cats:ar(4),label:{...Lk[0],by:'c',pos:'ctr',each:Object.fromEntries(Array.from({length:C},(_,j)=>[j,j%G>1?null:j%G?{size:Lk[1].size,color:Lk[1].color,bold:Lk[1].bold,ls:Lk[1].ls}:{dx:0}]))}});
 for(let i=0;i<n;i++){const j=at(i,0),dx=w/2;ch.line(1,{name:[0,i+2],at:ar(9),cats:ar(4),label:{...Ln[i],by:'s',pos:'ctr',each:one(j,{dx})}});ch.line(1,{name:[3,i+2],at:ar(10),cats:ar(4),label:{...lp,by:'s',pos:'ctr',each:one(j,{dx})}})}
 /* 从下往上：缸体后面、放映用的活塞、缸体前面、图表 */
 const up=t=>280*(1-OUT(Math.min(1,t/760))),lift=[];for(let t=0;t<=760;t+=40)lift.push([t,0,up(t),0]);const back=await s.piece([en.querySelector('.bk')],css,T2('缸体后沿','Block, back'),{x:bf.x-4,y:DECK-30,w:bf.w+8,h:80}),Tc=1500+(2*n-1)*70+960,tall=Math.max(HI+40,390)+30-pt,pend=[];s.motion.path(back,0,lift);
 for(let q=0;q<2*n;q++){const v=V[q]*U,b={x:-(q+1)*w*1.06-20,y:120,w,h:tall},c=tile(tall,g=>{stick(g,.64*D-pt,tall);g.drawImage(pis[q%2],w/2-D/2,0,D,ph)}),k=s.pic(s.rel('image',await s.pack.addCanvas(c,false)),b,T2('活塞（放映时用的）','Piston (used in the show)')),X=x0+at(Math.floor(q/2),q%2)*w-b.x,Q=[];for(let t=0;t<=Tc+300;t+=30)Q.push([t,X,DECK-N7.rest(q,v,t)+pt+up(t)-b.y,0]);s.motion.path(k,0,Q);s.motion.hide(k,Tc+280)}
 s.motion.path(await s.piece([en.querySelector('.ft')],css,T2('缸体前面','Block, front'),{x:bf.x-4,y:bf.y-4,w:bf.w+8,h:H-bf.y+4}),0,lift);
 s.motion.fade(ch.put({ax:[{gap:0,max:plot.h},{gap:0,max:plot.h}]}),Tc,240);return 0},
 move(s,el,id){if(el.closest('.st-ofwhat,.st-key2')){s.motion.rise(id,420,16,800);return true}return false}},
/* ---- 鱼骨：几节脊椎连着刺一张图，像网页那样一节一节错开摆；停下来的样子就是编辑时看到的样子 ---- */
'root-causes':{drop:'.st-fish',async draw(s,css){
 const N7=window.__steelNext.n7,fish=s.root.querySelector('.st-fish'),P=[...fish.querySelectorAll('.sg')],FY=cssN(fish,'--y'),hx=Math.max(...P.map(e=>+e.dataset.x)),END=5200;this.now=null;
 const way=(x,m)=>{const K=[];for(let t=0;t<=END;t+=t<1800?30:50){const q=1-N7.ease((t-3300)/1800),[X,Y,A]=N7.swim(x,hx,t),[ox,oy]=orbit(m,[x,FY],A*q);K.push([t,X+ox,Y*q+oy,A*q])}K.push([END+20,0,0,0]);return K};
 for(const e of P){const x=+e.dataset.x,hd=e.matches('.hd'),tl=!!e.querySelector('.tl'),b=hd?{x:x-230,y:FY-260,w:560,h:600}:tl?{x:x-240,y:FY-240,w:360,h:480}:{x:x-260,y:FY-250,w:440,h:500},id=await s.piece([...e.querySelectorAll('i')],css,hd?T2('鱼头','Head'):tl?T2('鱼尾','Tail'):T2('鱼骨','Bones'),b);if(id)s.motion.path(id,0,way(x,s.mid()));if(hd)this.head=[x,way]}return 0},
 move(s,el,id){if(el.closest('.hd')){s.motion.path(id,0,this.head[1](this.head[0],s.mid()),{text:true});return true}const a=el.closest('.st-why article');if(a){s.motion.rise(id,1350+[...a.parentNode.children].indexOf(a)*110,22,850);return true}return false}},
/* ---- 电话：机身、拨盘、盘心和指挡、听筒四张图；听筒落下，拨盘转两回，号码跟着写出来，最后响两声 ---- */
'contact':{drop:'.st-tel,.st-qr',async draw(s,css){
 const N7=window.__steelNext.n7,tel=s.root.querySelector('.st-tel'),q=k=>tel.querySelector(k),k=cssN(tel,'--k'),X=parseFloat(getComputedStyle(tel).left),Y=parseFloat(getComputedStyle(tel).top),cy=Y+120.8*k,r=150*k,all4={x:X-440*k,y:Y-250*k,w:840*k,h:580*k};
 s.motion.slide(await s.piece([q('.bd')],css,T2('电话机身','Telephone'),all4),0,0,620,90,true);
 const D={x:X-r,y:cy-r,w:2*r,h:2*r},dl=s.pic(s.rel('image',await s.pack.addCanvas(await s.only([q('.dl')],css,D,2),false)),D,T2('拨盘','Dial')),K=[];for(let t=0;t<=3160;t+=20)K.push([t,0,90*(1-OUT(Math.min(1,t/620))),N7.turned(t)]);s.motion.path(dl,0,K,{fade:217});
 s.motion.slide(await s.piece([q('.cp'),q('.sp')],css,T2('盘心和指挡','Hub and finger stop'),{...D,w:D.w+90*k}),0,0,620,90,true);
 const hq=s.box(q('.hs').getBoundingClientRect()),hs=await s.piece([q('.hs')],css,T2('听筒','Handset'),{x:hq.x-4,y:hq.y-4,w:hq.w+8,h:hq.h+8}),m=s.mid(),c=[hq.x+hq.w/2,hq.y+hq.h/2],go=(t,[x,y,a])=>{const [ox,oy]=orbit(m,c,a);return[t,x+ox,y+oy,a]},L=[];for(let t=0;t<=1800;t+=20)L.push(go(t,N7.hang(t)));for(let t=3592;t<=5480;t+=t>4370&&t<4690?20:10)L.push(go(t,N7.ring(t)));L.push([5500,0,0,0]);s.motion.path(hs,0,L);
 const z=s.root.querySelector('.st-qr');if(z){const b=s.box(z.getBoundingClientRect());s.motion.slide(await s.piece([z,...z.querySelectorAll('img')],css,T2('二维码','QR code'),{x:b.x-2,y:b.y-2,w:b.w+4,h:b.h+4}),2500,0,850,24,true)}return 0},
 move(s,el,id){if(el.matches('.st-call')){s.motion.write(id,1080,1900);return true}const a=el.closest('.st-reach div');if(a){s.motion.rise(id,2500+[...a.parentNode.children].indexOf(a)*110,24,850);return true}return false}}
});
/* ================= 第 51–53 页：口红、金库门、桌铃 ================= */
Object.assign(JOBS,{
/* ---- 口红：一张图表。主坐标轴是钢管壳（壳底、壳身、管口），副坐标轴是红色膏体（插进管口的弧边、暗部、膏身、斜切的头）；数字、月份、合计都是图表自己的标签。
        放映时先用平时放在页面外面的几张图把膏体一支支旋出来，停到位再换成图表 ---- */
'stacked-columns':{drop:'.st-lips .cs,.st-lips .wn',skip:'.st-lips strong,.st-lips b,.st-lips h3,.st-lips p',async draw(s,css){
 const box=s.root.querySelector('.st-lips'),L=all(s,'.st-lips article'),n=L.length,e=n+1,FL=868,U=cssN(box,'--u'),P=+box.dataset.p,dec=+box.dataset.dec||0,inn=box.dataset.in==='1',[FU,FD,NU,ND,T,E0,SH0,LOW]=box.dataset.g.split(',').map(Number),SH=SH0-E0;
 const A=L.map(q=>cssN(q,'--a')),B=L.map(q=>cssN(q,'--b')),mx=Math.max(...A.map((a,i)=>a+B[i])),HI=mx*U,no=L.map(q=>q.querySelector('strong')),ba=inn?L.map(q=>q.querySelector('b')):[],nm=L.map(q=>q.querySelector('h3')),to=L.map(q=>q.querySelector('p')),txt=q=>q.textContent.trim(),one1=q=>q.innerText.replace(/\n/g,ZH?'':' ').trim(),Ln=no.map(q=>look(s,q)),Lb=inn?ba.map(q=>look(s,q)):null,La=nm.map(q=>look(s,q)),Lt=to.map(q=>look(s,q)),key=all(s,'.st-key2 b').map(q=>q.innerText.trim());
 const Z=Lt[0].y-FL+Lt[0].size*.7,W0=Math.min(P-2,(parseFloat(getComputedStyle(L[0].querySelector('.nk')).width))+4),X=j=>104+P*(j+.5),h=A.map(a=>a*U),r=B.map(b=>b*U),up=j=>h[j]+Math.max(r[j],LOW),off=FL-up(0)-Ln[0].y,H=Z+HI+off+Ln[0].size*.62+12,plot={x:104,y:FL+Z-H,w:1712,h:H};
 const D=`$D$2:$D$${e}`,K3=x=>r4(x),rows=[['',key[0]+T2('（改这里）',' (edit)'),key[1]+T2('（改这里）',' (edit)'),T2('合计','Total'),T2('管高','Case height'),T2('膏高','Red height'),T2('合计的字','Total text'),T2('数字','Figure'),T2('管上的数','Case figure'),T2('留空','Gap'),T2('壳底','Foot'),T2('壳身','Case'),T2('管口','Tube'),T2('留空 2','Gap 2'),T2('弧边','Rim'),T2('暗部','Shade'),T2('膏身','Red'),T2('斜头','Tip'),T2('数字高度','Figure y'),T2('名称高度','Name y'),T2('合计高度','Total y'),T2('管上数的高度','Case figure y'),...(inn?[T2('管身太短','Too short'),T2('两部分一起写','Both parts')]:[])]],
  both=j=>`${txt(ba[j]||{textContent:''})} + ${txt(no[j])} = ${txt(to[j]).replace(/^[^\d]*/,'')}`,wide=(t,z)=>numW(t,z)-.32*z*(t.match(/ /g)||[]).length,L2=inn?{...Lt[0],size:[46,44,42,40,38,36,34,32,30,28,26,24,22].find(z=>L.every((_,j)=>wide(both(j),z)<=P-42))}:null,flip=!!(L2&&L2.size),az=cssN(box,'--az'),k=cssN(box,'--k'),SW=`IF(MIN($E$2:$E$${e})<${r4(118*k+.9*az)},1,0)`;
 for(let j=0;j<n;j++){const i=j+2,px=c=>`IF(MAX(${D})>0,MAX(0,${c}${i})/MAX(${D}),0)*${r4(HI)}`,a=h[j],b=r[j],lo=Math.max(a-ND,.3*a),sh=Math.min(SH,Math.max(0,b-T)),TX=c=>TXT(c+i,dec),pre=T2('共 ','Total '),BO=`${TX('B')}&" + "&${TX('C')}&" = "&${TX('D')}`;
  rows.push([one1(nm[j]),A[j],B[j],F(`MAX(0,B${i})+MAX(0,C${i})`,A[j]+B[j]),F(px('B'),a),F(px('C'),b),F(inn?flip?`IF(W${i}=1," ",${QT(pre)}&${TX('D')})`:`${QT(pre)}&${TX('D')}`:BO,txt(to[j])),F(TX('C'),txt(no[j])),inn?F(flip?`IF(W${i}=1," ",${TX('B')})`:TX('B'),txt(ba[j])):null,r4(Z-FD),
   F(`IF(E${i}<=0,0,${r4(FD)}+MIN(${r4(FU)},0.3*E${i}))`,a>0?FD+Math.min(FU,.3*a):0),F(`IF(E${i}<=0,0,MAX(E${i}-${r4(ND)},0.3*E${i})-MIN(${r4(FU)},0.3*E${i}))`,a>0?lo-Math.min(FU,.3*a):0),F(`IF(E${i}<=0,0,E${i}+${r4(NU)}-MAX(E${i}-${r4(ND)},0.3*E${i}))`,a>0?a+NU-lo:0),
   F(`${r4(Z-E0)}+E${i}`,Z-E0+a),F(`IF(F${i}<=0,0,${r4(E0)})`,b>0?E0:0),F(`MIN(${r4(SH)},MAX(0,F${i}-${r4(T)}))`,sh),F(`MAX(0,F${i}-${r4(T+SH)})`,Math.max(0,b-T-SH)),F(`MIN(${r4(T)},F${i})`,Math.min(T,b)),
   F(`${r4(Z+off)}+E${i}+MAX(${r4(LOW)},F${i})`,Z+off+up(j)),r4(FL+Z-La[j].y),r4(FL+Z-Lt[j].y),inn?r4(FL+Z-Lb[j].y):null,...(inn?[flip?F(SW,0):0,flip?F(`IF(W${i}=1,${BO}," ")`,' '):' ']:[])])}
 /* 贴图：钢管三段、膏体四段。弧边、暗部是管口压在膏体上的影子，斜头矮的时候影子会落到斜头上，所以斜头每支各画一张 */
 const q0=L[0],src=async q=>{const o=q0.querySelector(q),c=getComputedStyle(o);return{img:await cssPic(o),x:parseFloat(c.left),w:parseFloat(c.width)}},ft=await src('.ft'),bd=await src('.bd'),nk=await src('.nk'),st=await src('.st'),tp=await src('.tp'),S2=2.4,tile=(hh,f)=>{const c=document.createElement('canvas');c.width=Math.round(W0*S2);c.height=Math.max(2,Math.round(hh*S2));const g=c.getContext('2d');g.imageSmoothingQuality='high';g.scale(c.width/W0,c.height/hh);f(g);return c},put=(g,o,y,hh)=>g.drawImage(o.img,W0/2+o.x,y,o.w,hh),
  dark=(g,y0,hh,d0)=>{/* y0 处离管口弧边的最低点 d0 像素，往下越来越暗 */const t=g.createLinearGradient(0,y0,0,y0+hh),v=d=>`rgba(90,0,0,${(.549*Math.max(0,1-d/SH0)).toFixed(4)})`;t.addColorStop(0,v(d0));t.addColorStop(1,v(d0-hh));g.globalCompositeOperation='source-atop';g.fillStyle=t;g.fillRect(0,y0,W0,hh);g.globalCompositeOperation='source-over'},
  rim=tile(E0,g=>{g.beginPath();g.ellipse(W0/2,0,55.6*E0/7.7,E0,0,0,Math.PI);g.clip();put(g,st,-1,E0+2);dark(g,0,E0,E0)}),shade=tile(SH,g=>{put(g,st,-1,SH+2);dark(g,0,SH,SH0)}),body=tile(20,g=>put(g,st,-1,22)),head=b=>tile(Math.min(T,b)||T,g=>{const t=Math.min(T,b)||T,over=b>0?SH-Math.min(SH,Math.max(0,b-T)):0;put(g,tp,0,t);if(over)dark(g,t-over,over,E0+SH)});
 const cFt=tile(FU+FD,g=>put(g,ft,0,FU+FD)),cBd=tile(20,g=>put(g,bd,-1,22)),cNk=tile(NU+ND,g=>put(g,nk,0,NU+ND));
 const ch=new Chart(s,HOW,box.getAttribute('aria-label'),plot,rows,{pad:40,padT:40,padB:Math.max(24,Math.min(60,H0()-FL-Z)),edit:[0,1,2]}),at=c=>[c,2,e],same=async c=>{const p=await ch.pic(c);return Array(n).fill(p)};function H0(){return 1080}
 ch.bar(0,{name:[9,1],at:at(9),cats:at(0)});for(const [c,p] of [[10,cFt],[11,cBd],[12,cNk]])ch.bar(0,{name:[c,1],at:at(c),cats:at(0),pics:await same(p)});
 ch.bar(1,{name:[13,1],at:at(13),cats:at(0)});for(const [c,p] of [[14,rim],[15,shade],[16,body]])ch.bar(1,{name:[c,1],at:at(c),cats:at(0),pics:await same(p)});const tips=[];for(const b of r)tips.push(await ch.pic(head(b)));ch.bar(1,{name:[17,1],at:at(17),cats:at(0),pics:tips});
 const one=j=>Object.fromEntries(L.map((_,q)=>[q,q===j?{}:null]));for(let j=0;j<n;j++){const i=j+2;for(const [c,y,o] of [[7,18,Ln[j]],[0,19,La[j]],[6,20,Lt[j]],...(inn?[[8,21,Lb[j]]]:[]),...(flip?[[23,20,{...Lt[j],size:L2.size}]]:[])])ch.line(1,{name:[c,i],at:at(y),cats:at(0),label:{...o,by:'s',pos:'ctr',each:one(j)}})}
 /* 放映：钢管先站好，膏体从管子里旋上来（前面再盖一层钢管），全部到位换成图表 */
 const AT=j=>720+j*Math.min(170,1100/n),Tc=AT(n-1)+1150+80,EZ=t=>{let a=0,b=1,m=.5;for(let i=0;i<22;i++){m=(a+b)/2;3*(1-m)**2*m*.3+3*(1-m)*m*m*.2+m**3<t?a=m:b=m}return 3*(1-m)**2*m*.62+3*(1-m)*m*m*1+m**3},cv=async c=>s.rel('image',await s.pack.addCanvas(c,false));
 const full=(j,front)=>{const a=h[j],lo=Math.max(a-ND,.3*a),f=Math.min(FU,.3*a);return tile(a+NU+FD,g=>{const y=v=>a+NU-v;if(lo-f>0)put(g,bd,y(lo)-2,lo-f+4);put(g,ft,y(f),f+FD);put(g,nk,0,a+NU-lo);if(front){g.globalCompositeOperation='destination-out';g.beginPath();g.rect(0,0,W0,NU);g.ellipse(W0/2,NU,55.6*E0/7.7,E0,0,0,Math.PI);g.fill();g.globalCompositeOperation='source-over'}})},cb=j=>({x:X(j)-W0/2,y:FL-h[j]-NU,w:W0,h:h[j]+NU+FD}),nmC=T2('口红管（放映时用的）','Case (used in the show)'),AW=2400,away=b=>({...b,x:b.x-AW});
 for(let j=0;j<n;j++)if(h[j]>0){const id=s.pic(await cv(full(j)),away(cb(j)),nmC);s.motion.path(id,100+j*70,KEYS.map(q=>[q*700,AW,46*(1-OUT(q)),0]),{fade:245});s.motion.hide(id,Tc+280)}
 for(let j=0;j<n;j++)if(r[j]>0){const len=r[j]+E0,go=Math.min(len+4,Math.max(0,h[j]-4)),t=Math.min(T,r[j]),c=tile(len,g=>{if(len-t>0)put(g,st,t-1,len-t+1);put(g,tp,0,t)}),id=s.pic(await cv(c),away({x:X(j)-W0/2,y:FL-h[j]-r[j],w:W0,h:len}),T2('膏体（放映时用的）','Red (used in the show)')),K=[];for(let q=0;q<=1150;q+=40)K.push([q,AW,go*(1-EZ(q/1150)),0]);K.push([1150,AW,0,0]);s.motion.path(id,AT(j),K,go<len?{fade:240}:{});s.motion.hide(id,Tc+280)}
 for(let j=0;j<n;j++)if(h[j]>0&&r[j]>0){const id=s.pic(await cv(full(j,true)),away(cb(j)),nmC);s.motion.path(id,AT(j)-60,[[0,AW,0,0],[40,AW,0,0]]);s.motion.hide(id,Tc+280)}
 s.motion.fade(ch.put({ax:[{gap:(P-W0)/W0*100,max:H},{gap:(P-W0)/W0*100,max:H}]}),Tc,240);return 0},
 move(s,el,id){if(el.closest('.st-ofwhat,.st-key2')){s.motion.rise(id,420,16,800);return true}return false}},
/* ---- 金库门：几根锁舌、门板、把手各一张图；把手转几圈，锁舌一根根弹出来，每弹一根左边多一条 ---- */
'safeguards':{drop:'.st-vault',async draw(s,css){
 const N8=window.__steelNext.n8,va=s.root.querySelector('.st-vault'),B=[...va.querySelectorAll('.bt')],n=B.length,END=N8.SHOT(n-1)+N8.THROW,bx=(q,m=4)=>{const b=s.box(q.getBoundingClientRect());return{x:b.x-m,y:b.y-m,w:b.w+2*m,h:b.h+2*m}};
 for(let i=0;i<n;i++){const id=await s.piece([B[i]],css,T2('锁舌 ','Bolt ')+(i+1),bx(B[i])),K=[];for(let t=0;t<=N8.THROW;t+=20)K.push([t,N8.thrown(t),0,0]);K.push([N8.THROW+20,0,0,0]);s.motion.path(id,N8.SHOT(i),K)}
 const dr=bx(va.querySelector('.dr'));dr.w=Math.min(dr.w,1920-dr.x);s.motion.slide(await s.piece([va.querySelector('.dr')],css,T2('金库门','Vault door'),dr),0,70,720,0,true);
 const hd=va.querySelector('.hd'),b=bx(hd,0),id=s.pic(s.rel('image',await s.pack.addCanvas(await s.only([hd],css,b,2),false)),b,T2('把手','Handle')),K=[];for(let t=0;t<=END;t+=t<720?30:40)K.push([t,70*(1-OUT(Math.min(1,t/720))),0,N8.wound(t,n)]);K.push([END+20,0,0,0]);s.motion.path(id,0,K,{fade:252});return 0},
 move(s,el,id){const a=el.closest('.st-locks article');if(!a)return false;const i=[...a.parentNode.children].indexOf(a);s.motion.path(id,window.__steelNext.n8.SHOT(i)+110,KEYS.map(k=>[k*800,(el.matches('b')?34:60)*(1-OUT(k)),0,0]),{fade:300,text:true});return true}},
/* ---- 桌铃：底座（带影子）、铃罩、按钮、三道声波；按两下，铃罩跟着抖，声波一道道出来 ---- */
'q-and-a':{drop:'.st-ringer',async draw(s,css){
 const N8=window.__steelNext.n8,be=s.root.querySelector('.st-ringer'),q=k=>be.querySelector(k),X=parseFloat(getComputedStyle(be).left),Y=parseFloat(getComputedStyle(be).top),bx=(e,m=6)=>{const b=s.box(e.getBoundingClientRect());return{x:b.x-m,y:b.y-m,w:b.w+2*m,h:b.h+2*m}},END=N8.HIT[1]+1200,in_=t=>80*(1-OUT(Math.min(1,t/900)));
 s.motion.slide(await s.piece([q('.sh'),q('.bs')],css,T2('底座','Base'),{x:X-520,y:Y-240,w:1040,h:380}),0,0,900,80,true);
 for(const [k,name,press] of [['.dm',T2('铃罩','Dome'),0],['.bn',T2('按钮','Button'),1]]){const id=await s.piece([q(k)],css,name,bx(q(k))),m=s.mid(),K=[];for(let t=0;t<=END;){let x=0,a=0,y=in_(t);for(const h of N8.HIT){const [u,v]=N8.shake(t-h);x+=u;a+=v;if(press)y+=N8.press(t-h)}const [ox,oy]=orbit(m,[X,Y],a);K.push([t,x+ox,y+oy,a]);const near=N8.HIT.some(h=>t>=h-20&&t<h+(h===N8.HIT[0]?450:560));t+=near?14:t<900?30:60}K.push([END+20,0,0,0]);s.motion.path(id,0,K,{fade:300})}
 for(const [i,w] of [...be.querySelectorAll('.wv')].entries())s.motion.slide(await s.piece([w],css,T2('声波 ','Sound ')+(i+1),{x:X-400,y:Y-660,w:800,h:460}),N8.HIT[0]+60+i*120,0,900,0,true);return 0},
 move(s,el,id){const p=el.closest('.st-asked');if(p){s.motion.rise(id,1150+[...p.children].indexOf(el)*120,24,850);return true}if(el.matches('.st-ask')){s.motion.rise(id,950,24,850);return true}return false}}
});
/* ================= 第 54–56 页：换挡面板、油漆滚筒、领奖台 ================= */
/* 按一条轨迹走，同时从左往右擦出来（wipe = 擦多久） */
Motion.prototype.pathWipe=function(id,delay,dx,dur){const t=this.tgt(id),v=(dx/W).toFixed(5);this.effect(22,8,delay,this.show(t)+this.track(t,'ppt_x',dur,[[0,'#ppt_x+'+v],[1,'#ppt_x+'+v]])+this.filter(t,'wipe(left)',dur),{grp:false})};
Object.assign(JOBS,{
/* ---- 四象限：面板一张图、挡杆一张图；挡杆沿着槽一格一格走，走到哪一挡，哪一块字出来 ---- */
'swot':{drop:'.st-gate',async draw(s,css){
 const N9=window.__steelNext.n9,g=s.root.querySelector('.st-gate'),pk=+g.dataset.pick,D=N9.drive(pk),[px,py]=N9.GEAR[pk],lv=g.querySelector('.lv');
 s.motion.slide(await s.piece([g.querySelector('.pt')],css,T2('换挡面板','Shift gate'),{x:600,y:410,w:720,h:600}),0,0,720,90,true);
 const id=await s.piece([lv],css,T2('挡杆','Gear lever'),s.box(lv.getBoundingClientRect())),K=[],go=t=>{const [x,y]=N9.where(D.L,t);K.push([t,x-px,y-py+90*(1-OUT(Math.min(1,t/720))),0])};
 for(let t=0;t<D.end;t+=t<720?30:45)go(t);for(const [a,T] of D.L){go(a);go(a+T)}K.sort((a,b)=>a[0]-b[0]);s.motion.path(id,0,K.filter((k,i)=>!i||k[0]>K[i-1][0]+4||i===K.length-1),{fade:252});return 0},
 move(s,el,id){const a=el.closest('.st-four article');if(!a)return false;const N9=window.__steelNext.n9,L=[...a.parentNode.children],i=L.indexOf(a),D=N9.drive(+s.root.querySelector('.st-gate').dataset.pick),j=[...a.querySelectorAll('h3,p')].indexOf(el);s.motion.path(id,D.hit[i]-60+j*60,KEYS.map(k=>[k*640,(i<2?44:-44)*(1-OUT(k)),0,0]),{fade:260,text:true});return true}},
/* ---- 一个百分比：一张横条图。主坐标轴 = 留空、漆、滚筒（连着它压住的那一小段漆）；副坐标轴 = 所有的字，一行里从左往右排。
        字有三种摆法（数字在漆上、剩下的写在滚筒右边；数字在漆上、剩下的写在漆底下；漆太短，数字写在滚筒右边），三种都备好，公式挑一种，其余清空。
        放映时用放在页面外面的漆、滚筒、数字：滚筒推过去，漆跟着出来，停稳换成图表 ---- */
'big-percent':{drop:'.st-coat .pw,.st-coat .rl',skip:'.st-fig strong,.st-fig p,.st-rest b,.st-rest span,.st-under',async draw(s,css){
 const N9=window.__steelNext.n9,box=s.root.querySelector('.st-coat'),q=k=>box.querySelector(k),st=q('.st-fig strong'),lb=q('.st-fig p'),r=q('.st-rest'),nt=q('.st-under'),v=cssN(box,'--v'),dec=+box.dataset.dec||0,x=19.2*v,few0=box.matches('.few'),px0=100,LEFT=-px0,rl=q('.rl'),pt=q('.pt'),R=s.box(rl.getBoundingClientRect()),P=s.box(pt.getBoundingClientRect()),lead=x-R.x,plot={x:LEFT,y:R.y,w:2660,h:R.h},MY=R.y+R.h/2;
 const say=e=>e.innerText.replace(/\n/g,ZH?'':' ').trim(),T0={num:st.childNodes[0].textContent,lab:say(lb),rest:r?say(r.children[0]):'',cap:r?say(r.children[1]):'',note:nt?say(nt):''};
 /* 三种摆法各量一次：把网页临时改成那个数，量完改回去 */
 const keep=[box,q('.st-fig'),r,nt].filter(Boolean).map(e=>[e,e.getAttribute('style'),e.className]),tx=[[st.childNodes[0],T0.num],...(r?[[r.children[0].firstChild,T0.rest]]:[])],back=()=>{for(const [e,a,c] of keep){a==null?e.removeAttribute('style'):e.setAttribute('style',a);e.className=c}for(const [n,t] of tx)n.data=t};
 const geo=u=>{const z=parts(s,st),o={u,num:z.num,pct:z.sub,lab:look(s,lb),nt:z.text};if(r&&getComputedStyle(r).display!=='none'){o.rest=look(s,r.children[0]);o.cap=look(s,r.children[1]);o.rt=r.children[0].textContent.trim()}if(nt)o.note=look(s,nt);return o},side0=r&&!few0&&v<100&&s.box(r.getBoundingClientRect()).x>x,mode0=few0?'C':!r||v>=100||side0?'A':'B',f1=u=>u.toFixed(dec),probe=u=>{st.childNodes[0].data=f1(u);N9.coat(box,true);const g=geo(u);back();return g};
 const G={[mode0]:geo(v)};for(const [m,u] of [['A',50],['B',94],['C',dec?36.6:36]])if(!G[m]&&(m!=='B'||r))G[m]=probe(u);const {B,C}=G,A=mode0==='B'?{...G.A,num:B.num,pct:B.pct,lab:B.lab,nt:B.nt}:G.A,/* 这套数字每个宽窄不一样，按真实宽度一个一个加 */pen=document.createElement('canvas').getContext('2d'),WD={};pen.font=`700 1000px ${getComputedStyle(st).fontFamily}`;for(const c of '0123456789.')WD[c]=pen.measureText(c).width/1000;const dg=(o,t)=>[...t].reduce((a,c)=>a+(WD[c]||0)*o.size+o.ls,0),wf=(c,o)=>'('+[...'0123456789',...(dec?['.']:[])].map(k=>`(LEN(${c})-LEN(SUBSTITUTE(${c},"${k}","")))*${r4(WD[k]*o.size)}`).join('+')+`+LEN(${c})*${r4(o.ls)})`;
 const kp=A.pct.l-A.num.l-dg(A.num,A.nt),pw=A.pct.r-A.pct.l,kc=C.pct.l-C.num.l-dg(C.num,C.nt),big=r?(A.rest||B.rest):null,Wc=r?Math.max(...[A,B].filter(o=>o&&o.cap).map(o=>o.cap.r-o.cap.l)):0,kr=r?(o=>o.rest.r-o.rest.l-dg(o.rest,o.rt.replace('%','')))((A.rest?A:B)):0,krC=r&&C.rest?C.cap.l-C.rest.l-dg(C.rest,C.rt.replace('%','')):0;
 /* 表格 */
 const Q=[],H1=['',T2('百分之几（改这里）','Percent (edit)')],L=c=>(c>=26?String.fromCharCode(64+Math.floor(c/26)):'')+String.fromCharCode(65+c%26),cell=(name,f)=>{const c=H1.push(name)-1;Q[c]=f;return `$${L(c)}$2`},col=()=>H1.length-1;Q[0]=T0.lab;Q[1]=v;
 const inn=mode0!=='C',sd=mode0==='A',hr=!!r&&v<100,wr=(t,o)=>dg(o,t.replace('%','')),val=(a,b)=>a?b:' ';
 const cx=cell(T2('漆刷到哪','Paint ends at'),F('19.2*MAX(0,MIN(100,$B$2))',x)),cr=cell(T2('剩下','Left over'),F('100-MAX(0,MIN(100,$B$2))',100-v)),ctn=cell(T2('数字的字','Figure text'),F(TXT('$B$2',dec),T0.num)),ctr=cell(T2('剩下的字','Left-over text'),F(TXT(cr,dec),(100-v).toFixed(dec))),cw=cell(T2('数字宽','Figure width'),F(wf(ctn,A.num),dg(A.num,T0.num))),ci=cell(T2('数字在漆上','On the paint'),F(`IF(AND($B$2>=38,${cx}-196>=${cw}+${r4(kp+pw)}),1,0)`,+inn)),
  cs=cell(T2('剩下的在右边','Beside'),r?F(`IF(AND(${ci}=1,${cx}+226+MAX(${wf(ctr,big)}+${r4(kr)},${r4(Wc)})<=1817),1,0)`,mode0==='A'&&hr?1:0):F(ci,+inn)),ch_=cell(T2('还有剩','Any left'),r?F(`IF(${cr}>0,1,0)`,+hr):0),ca=cell(T2('字从哪开始','Text starts'),F(`IF(${ci}=1,104,${cx}+590)`,inn?104:x+590));
 const S1=[],tn=ctn,tr=`${ctr}&"%"`,on={AB:`${ci}=1`,C:`${ci}=0`,A:`AND(${cs}=1,${ch_}=1)`,B:`AND(${ci}=1,${cs}=0,${ch_}=1)`,CR:`AND(${ci}=0,${ch_}=1)`,NA:r?`AND(${ci}=1,OR(${cs}=1,${ch_}=0))`:`${ci}=1`,N0:`AND(${ci}=0,${ch_}=0)`},now={AB:inn,C:!inn,A:mode0==='A'&&hr,B:mode0==='B',CR:!inn&&hr,NA:inn&&mode0!=='B',N0:!inn&&!hr};
 let sum=[],cur=0;const gap=(name,f,n)=>{const c=(cell(name,F(f,n)),col());S1.push({c});sum.push(`$${L(c)}$2`);cur+=n},tag=(name,k,f,t,o,at,dx0)=>{/* 一段字：贴在 1 像素宽的隐形条上；at = 这种摆法里这一段的基准，dx0 = 字离基准多远 */const a=(cell(T2('字：','Text: ')+name,F(`IF(${on[k]},${f}," ")`,val(now[k],t))),col()),b=(cell(T2('占位','Anchor'),1),col());S1.push({c:b,t:a,o,dx:dx0-at-INGAP.x,dy:o.y-MY+.026*o.size/* WPS 里量的 */});tagN++};let tagN=0,base=0;
 const put=(name,k,f,t,o,rel)=>tag(name,k,f,t,o,tagN-base,rel);
 gap(T2('留空','Gap'),`${px0}+${ca}`,px0+(inn?104:x+590));base=tagN;
 put(T2('数字','figure'),'AB',tn,T0.num,A.num,A.num.l-104);put(T2('数字（漆外）','figure, off the paint'),'C',tn,T0.num,C.num,C.num.l-19.2*C.u-590);put(T0.lab.slice(0,12),'AB',QT(T0.lab),T0.lab,A.lab,A.lab.l-104);put(T0.lab.slice(0,12),'C',QT(T0.lab),T0.lab,C.lab,C.lab.l-19.2*C.u-590);
 if(nt){put(T2('小字','note'),'NA',QT(T0.note),T0.note,A.note,A.note.l-104);if(r)put(T2('小字（往右让）','note, moved right'),'B',QT(T0.note),T0.note,B.note,B.note.l-104);if(r&&C.rest)put(T2('小字（第二行）','note, second line'),'CR',QT(T0.note),T0.note,C.note,C.note.l-19.2*C.u-590);put(T2('小字（漆外）','note, off the paint'),'N0',QT(T0.note),T0.note,{...C.note,y:812+27},C.note.l-19.2*C.u-590)}
 if(r){put(T2('剩下（底下）','rest, below'),'B',tr,T0.rest,B.rest,B.rest.l-104);put(T0.cap.slice(0,12),'B',QT(T0.cap),T0.cap,B.cap,B.cap.l-104);put(T2('剩下（漆外）','rest, off the paint'),'CR',tr,T0.rest,C.rest,C.rest.l-19.2*C.u-590);
  const g2=!inn&&hr?wr(T0.rest,C.rest)+krC:0;gap(T2('让开','Room'),`IF(${on.CR},${wf(ctr,C.rest)}+${r4(krC)},0)`,g2);put(T0.cap.slice(0,12),'CR',QT(T0.cap),T0.cap,C.cap,0)}
 /* 百分号跟在数字后面 */
 const done=()=>sum.slice(1).join('+')||'0',nowAt=()=>cur-(px0+(inn?104:x+590)),wn=inn?dg(A.num,T0.num)+kp+A.num.l-104:dg(C.num,T0.num)+kc+C.num.l-(few0?x:19.2*C.u)-590;gap(T2('让开数字','Past the figure'),`MAX(0,IF(${ci}=1,${cw}+${r4(kp+A.num.l-104)},${wf(ctn,C.num)}+${r4(kc+C.num.l-19.2*C.u-590)})-(${done()}))`,Math.max(0,wn-nowAt()));
 put('%','AB','"%"','%',A.pct,0);put(T2('%（漆外）','%, off the paint'),'C','"%"','%',C.pct,0);
 if(r){const g3=mode0==='A'&&hr?Math.max(0,x+226-104-nowAt()):0;gap(T2('到滚筒右边','To the right of the roller'),`IF(${on.A},MAX(0,${cx}+226-104-(${done()})),0)`,g3);const a=A.rest?A:probe(50),d=19.2*a.u+226;put(T2('剩下（右边）','rest, beside'),'A',tr,T0.rest,a.rest,a.rest.l-d);put(T0.cap.slice(0,12),'A',QT(T0.cap),T0.cap,a.cap,a.cap.l-d)}
 /* 图：漆一段、滚筒一段（底下带着它压住的漆） */
 const g0=(cell(T2('留空','Gap'),F(`MIN(${px0},${cx}+${r4(px0-lead)})`,Math.min(px0,x+px0-lead))),col()),g1=(cell(T2('漆','Paint'),F(`MAX(0,${cx}-${r4(lead)})`,Math.max(0,x-lead))),col()),g4=(cell(T2('滚筒','Roller'),R.w),col());
 const rows=[H1,Q],ch=new Chart(s,HOW,box.getAttribute('aria-label'),plot,rows,{pad:60,padT:40,padB:40,edit:[0,1]}),at=c=>[c,2,2],pi=await cssPic(pt),ri=await cssPic(rl),k=1.6,cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=Math.max(2,Math.round(w*k));c.height=Math.round(h*k);const g=c.getContext('2d');g.imageSmoothingQuality='high';g.scale(c.width/w,c.height/h);f(g);return c},paint=(g,from,w,y)=>g.drawImage(pi,-from,y,1920,P.h),py=P.y-R.y,body=Math.max(2,x-lead);
 ch.bar(0,{name:[g0,1],at:at(g0),cats:at(0)});ch.bar(0,{name:[g1,1],at:at(g1),cats:at(0),pics:[await ch.pic(cv(body,R.h,g=>paint(g,0,body,py)))]});ch.bar(0,{name:[g4,1],at:at(g4),cats:at(0),pics:[await ch.pic(cv(R.w,R.h,g=>{g.save();g.beginPath();g.rect(0,0,lead,R.h);g.clip();paint(g,x-lead,0,py);g.restore();g.drawImage(ri,0,0,R.w,R.h)}))]});
 for(const o of S1)ch.bar(1,o.t==null?{name:[o.c,1],at:at(o.c),cats:at(0)}:{name:[o.t,2],at:at(o.c),cats:at(0),label:{...o.o,by:'s',pos:'inBase',each:{0:{dx:o.dx,dy:o.dy}}}});
 /* 放映 */
 const E=N9.rollEnd(x),Tc=E+90,AW=2400,add=async(c,b,name)=>s.pic(s.rel('image',await s.pack.addCanvas(c,false)),{...b,x:b.x-AW},name),K=[];for(let t=420;t<=E;t+=35)K.push([t-420,AW+N9.rolled(t,x)-x,0,0]);K.push([E-420,AW,0,0]);K.push([Tc+300-420,AW,0,0]);
 const a1=await add(cv(x,P.h,g=>paint(g,0,x,0)),{x:0,y:P.y,w:x,h:P.h},T2('漆（放映时用的）','Paint (used in the show)'));s.motion.path(a1,420,K);s.motion.hide(a1,Tc+280);
 if(inn){const fb={x:84,y:P.y,w:Math.min(x-60,Math.max(A.pct.r,A.lab.r)+24)-84,h:P.h},ink=(g,t,o)=>{/* 导出时网页上的字会先擦掉，所以自己写一遍 */g.font=`700 ${o.size}px ${getComputedStyle(st).fontFamily}`;g.fillStyle=o.color;let X=o.l-fb.x;const Y=o.y-fb.y+.436*o.size;for(const ch of o.ls?[...t]:[t]){g.fillText(ch,X,Y);X+=g.measureText(ch).width+o.ls}},c=cv(fb.w,fb.h,g=>{ink(g,T0.num,A.num);ink(g,'%',A.pct);ink(g,T0.lab,A.lab)}),when=X=>{let t=420;while(t<E&&N9.rolled(t,x)<X)t+=10;return t},t0=when(fb.x),t1=when(Math.min(x-2,fb.x+fb.w)),id=await add(c,fb,T2('数字（放映时用的）','Figure (used in the show)'));s.motion.pathWipe(id,t0,AW,Math.max(120,t1-t0));s.motion.hide(id,Tc+280)}
 const a2=await add(cv(R.w,R.h,g=>g.drawImage(ri,0,0,R.w,R.h)),R,T2('滚筒（放映时用的）','Roller (used in the show)'));s.motion.path(a2,420,K);s.motion.hide(a2,Tc+280);
 s.motion.fade(ch.put({dir:'bar',ax:[{gap:0,max:plot.w},{gap:0,max:plot.w}]}),Tc,240);return 0}},
/* ---- 前三名：台子和奖杯各一张图；台子带着奖杯从底下冲上来，一停，奖杯往上颠一下再站稳；字跟着台子一起上来 ---- */
'top-three':{drop:'.st-podium .bk,.st-podium .cp',async draw(s,css){
 const N9=window.__steelNext.n9;for(const e of s.root.querySelectorAll('.st-podium article')){const i=+e.style.getPropertyValue('--i'),at=160+(2-i)*360,bk=e.querySelector('.bk'),cp=e.querySelector('.cp'),h=e.offsetHeight+cp.offsetHeight*.85+30,b=s.box(bk.getBoundingClientRect()),K=[];b.h=Math.min(b.h,1080-b.y);for(let t=0;t<=N9.LIFT;t+=34)K.push([t,0,N9.risen(t,h),0]);K.push([N9.LIFT+10,0,0,0]);
  s.motion.path(await s.piece([bk],css,T2('台子 ','Block ')+(i+1),b),at,K);const J=K.slice(0,-1),T=N9.LIFT;J.push([T,0,0,0]);for(let t=20;t<=540;t+=20)J.push([T+t,0,N9.land(t),0]);J.push([T+560,0,0,0]);s.motion.path(await s.piece([cp],css,T2('奖杯 ','Cup ')+(i+1),s.box(cp.getBoundingClientRect()),e.querySelector('h3').innerText.trim()),at,J)}return 0},
 move(s,el,id){const a=el.closest('.st-podium article');if(!a)return false;const N9=window.__steelNext.n9,i=+a.style.getPropertyValue('--i'),at=160+(2-i)*360,h=a.offsetHeight+a.querySelector('.cp').offsetHeight*.85+30,j=[...a.querySelectorAll('h3,strong,p')].indexOf(el),t0=el.matches('b')?N9.LIFT-240:N9.LIFT-160+j*80,d=el.matches('b')?30:24,K=[];for(let t=0;t<=850;t+=t<300?30:70)K.push([t,0,N9.risen(t0+t,h)+d*(1-OUT(t/850)),0]);K.push([850,0,0,0]);s.motion.path(id,at+t0,K,{fade:380,text:true});return true}}
});
/* ================= 第 57–59 页：钢笔对比、捕兽夹、铁链 ================= */
/* 人在页面外面等着，一到时间就平移进来，同时从一头擦到另一头（dir = 从哪边开始擦） */
Motion.prototype.pathWipe=function(id,delay,dx,dur,dir='left'){const t=this.tgt(id),v=(dx/W).toFixed(5);this.effect(22,dir==='left'?8:2,delay,this.show(t)+this.track(t,'ppt_x',dur,[[0,'#ppt_x+'+v],[1,'#ppt_x+'+v]])+this.filter(t,`wipe(${dir})`,dur),{grp:false})};
const AWAY=2400,still=(id,s,from,to)=>s.motion.path(id,from,[[0,AWAY,0,0],[Math.max(30,to-from),AWAY,0,0]]);
Object.assign(JOBS,{
/* ---- 两边对比：一张横条图。主坐标轴从左往右叠：留空（带左边的数）、左笔尖、左笔杆、中间、右笔杆、右笔尖；太短的只露一截笔尖，另用一张图。
        长度都是像素，由公式从两列数值算出来。右边的数在副坐标轴上。笔帽不随数变，是单独的图。
        放映时用放在页面外面的笔杆和笔尖：笔杆擦出来，笔尖同速往外走，停稳换成图表 ---- */
'mirror-bars':{drop:'.st-pen .pl,.st-pen .pr,.st-pen .fl,.st-pen .fr',skip:'.st-pen strong',async draw(s,css){
 const box=s.root.querySelector('.st-pens'),A=all(s,'.st-pen'),n=A.length,e=n+1,k=cssN(box,'--k'),RT=cssN(box,'--rt'),LEN=cssN(box,'--len'),dec=+box.dataset.dec||0,ta=A.map(a=>a.querySelector('.a').textContent.trim()),tb=A.map(a=>a.querySelector('.b').textContent.trim()),pc=/%$/.test(ta[0])?'%':'',V=ta.map((t,i)=>[numOf(t),numOf(tb[i])]),mx=Math.max(...V.flat()),name=A.map(a=>a.querySelector('h3').innerText.trim()),key=all(s,'.st-pens>b').map(x=>x.innerText.trim()),mid=i=>cssN(A[i],'--y'),P=mid(1)-mid(0),q0=s.box(A[0].querySelector('.pr').getBoundingClientRect()),HH=q0.h,up=q0.y+HH/2-mid(0),CX=cssN(box,'--cx'),IN0=q0.x-CX-RT,IN=IN0+13.5*k/* 笔杆在笔帽里多垫的那一段不进图表 */;
 const side=['l','r'].map((c,j)=>{const p=A[0].querySelector('.p'+c),tp=p.querySelector('.tp'),wd=e=>parseFloat(getComputedStyle(e).width),T=wd(tp),EX=wd(p)-LEN*V[0][j]/mx+IN0;return{c,T,EX,sg:j?1:-1}}),W_=(j,v)=>Math.max(0,LEN*v/mx+side[j].EX-IN),plot={x:104,y:mid(0)-P/2+up,w:1712,h:P*n},ED2=t=>t+T2('（改这里）',' (edit)'),B=`MAX($B$2:$C$${e},0.000001)`,/* 每边最长的那支不超出版心 */[RA,RB]=box.dataset.room.split(' ').map(Number),LF=`MIN(${r4(RA)}*${B}/MAX($B$2:$B$${e},0.000001),${r4(RB)}*${B}/MAX($C$2:$C$${e},0.000001))`;
 const cols=[['',ED2(key[0]),ED2(key[1]),T2('左边的字','Left text'),T2('左笔长','Left length'),T2('右笔长','Right length'),T2('留空','Gap'),T2('左笔尖','Left nib'),T2('左笔尖（短）','Left nib, short'),T2('左笔杆','Left barrel'),T2('中间','Middle'),T2('右笔杆','Right barrel'),T2('右笔尖（短）','Right nib, short'),T2('右笔尖','Right nib'),T2('右边留空','Gap to the right text')]],C0=15,root=CX-104-RT-IN,far=CX-104+RT+IN;
 V.forEach(([a,b],i)=>{const r=i+2,wl=W_(0,a),wr=W_(1,b),[L,R]=side,f=(c,j)=>`MAX(0,${LF}*${c}${r}/${B}+${r4(side[j].EX-IN)})`,tip=(c,j,w)=>F(`IF(${c}${r}>=${r4(side[j].T)},${r4(side[j].T)},0)`,w>=side[j].T?side[j].T:0),sh=(c,j,w)=>F(`IF(${c}${r}>=${r4(side[j].T)},0,${c}${r})`,w>=side[j].T?0:w),wood=(c,j,w)=>F(`MAX(0,${c}${r}-${r4(side[j].T)})`,Math.max(0,w-side[j].T));
  cols.push([name[i],a,b,F(TXT('B'+r,dec,pc),ta[i]),F(f('B',0),wl),F(f('C',1),wr),F(`${r4(root)}-E${r}`,root-wl),tip('E',0,wl),sh('E',0,wl),wood('E',0,wl),r4(far-root),wood('F',1,wr),sh('F',1,wr),tip('F',1,wr),F(`${r4(far)}+F${r}`,far+wr),...V.map((_,j)=>+(j===i))])});
 V.forEach((_,i)=>cols[0].push(F(TXT('C'+(i+2),dec,pc),tb[i])));
 const c=new Chart(s,HOW,box.getAttribute('aria-label'),plot,cols,{pad:60,padT:40,padB:40,edit:[0,1,2]}),at=j=>[j,2,e],K=2,cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=Math.max(2,Math.round(w*K));c.height=Math.round(h*K);const g=c.getContext('2d');g.imageSmoothingQuality='high';g.scale(c.width/w,c.height/h);f(g);return c},each=async f=>{const r=[];for(let i=0;i<n;i++)r.push(await f(i));return r};
 for(const o of side){const p=A[0].querySelector('.p'+o.c);o.tp=await cssPic(p.querySelector('.tp'));o.bd=await cssPic(p.querySelector('.bd'));const ov=12*k,un=cv(ov,HH,g=>{g.drawImage(o.bd,0,0,ov,HH);g.globalCompositeOperation='destination-in';const m=g.createLinearGradient(o.sg>0?0:ov,0,o.sg>0?ov:0,0);m.addColorStop(0,'#000');m.addColorStop(1,'#0000');g.fillStyle=m;g.fillRect(0,0,ov,HH)});o.tip=cv(o.T,HH,g=>{g.drawImage(un,o.sg>0?0:o.T-ov,0,ov,HH);g.drawImage(o.tp,0,0,o.T,HH)});o.body=cv(12,HH,g=>g.drawImage(o.bd,0,0,12,HH));o.cut=w=>cv(w,HH,g=>g.drawImage(o.tp,o.sg>0?w-o.T:0,0,o.T,HH))}
 const [L,R]=side,short=(j,v)=>{const w=W_(j,v);return w>0&&w<side[j].T?w:side[j].T*.6},la=look(s,A[0].querySelector('.a')),lb=look(s,A[0].querySelector('.b')),dy=q=>look(s,A[0].querySelector(q)).y-plot.y-P/2,one=(i,f)=>Object.fromEntries(V.map((_,j)=>[j,j===i?f:null])),S=(ax,j,pics,label)=>c.bar(ax,{name:[j,1],at:at(j),cats:at(ax?0:3),pics,label}),same=async q=>{const r=await c.pic(q);return V.map(()=>r)};
 S(0,6,null,{...la,by:'c',pos:'inEnd',dx:0,each:Object.fromEntries(V.map((_,i)=>[i,{size:la.size,color:la.color,ls:la.ls,dx:INGAP.x-18+L.EX,dy:dy('.a')}]))});S(0,7,await same(L.tip));S(0,8,await each(async i=>c.pic(L.cut(short(0,V[i][0])))));S(0,9,await same(L.body));S(0,10);S(0,11,await same(R.body));S(0,12,await each(async i=>c.pic(R.cut(short(1,V[i][1])))));S(0,13,await same(R.tip));
 S(1,14);V.forEach((_,i)=>c.bar(1,{name:[C0+i,1],at:at(C0+i),cats:at(0),label:{...lb,by:'s',pos:'inBase',each:one(i,{dx:18-R.EX-INGAP.x,dy:dy('.b')})}}));
 /* 放映：每支笔两张图 */
 const add=async(cn,b,nm)=>s.pic(s.rel('image',await s.pack.addCanvas(cn,false)),{...b,x:b.x-AWAY},nm),DUR=760,Tc=260+(n-1)*90+360+DUR+90,HD=Tc+300;
 for(let i=0;i<n;i++)for(const [j,o] of side.entries()){const w=W_(j,V[i][j]),go=620+i*90,y=mid(i)+up-HH/2,x0=CX+o.sg*(RT+IN),nm=name[i]+(j?T2('（右）',', right'):T2('（左）',', left'));if(w<=0)continue;const t=Math.min(w,o.T),wd=w-t,dur=Math.max(200,DUR*Math.min(1,.35+.65*w/(LEN+o.EX)));
  if(wd>0){const id=await add(cv(wd+1,HH,g=>g.drawImage(o.bd,0,0,wd+1,HH)),{x:o.sg>0?x0:x0-wd-1,y,w:wd+1,h:HH},T2('笔杆（放映时用的）','Barrel (used in the show) ')+nm);s.motion.pathWipe(id,go,AWAY,dur,o.sg>0?'left':'right');s.motion.hide(id,HD)}
  const tip=await add(w<o.T?o.cut(w):o.tip,{x:o.sg>0?x0+wd:x0-wd-t,y,w:t,h:HH},T2('笔尖（放映时用的）','Nib (used in the show) ')+nm);if(wd>0){s.motion.path(tip,go,[[0,AWAY-o.sg*wd,0,0],[dur,AWAY,0,0],[HD-go,AWAY,0,0]],{fade:90})}else s.motion.pathWipe(tip,go,AWAY,dur,o.sg>0?'left':'right');s.motion.hide(tip,HD)}
 s.motion.fade(c.put({dir:'bar',ax:[{gap:(P-HH)/HH*100,max:plot.w},{gap:(P-HH)/HH*100,max:plot.w}]}),Tc,260);
 for(let i=0;i<n;i++)for(const o of side){const f=A[i].querySelector('.f'+o.c),q=s.box(f.getBoundingClientRect());s.motion.slide(await s.piece([f,A[i].querySelector('.p'+o.c)],css,T2('笔帽 ','Cap ')+name[i],q),260+i*90,-o.sg*40,620,0,true)}
 return 0},
 move(s,el,id){const a=el.closest('.st-pen'),K=(d,y)=>KEYS.map(k=>[k*d,0,y*(1-OUT(k)),0]);if(a)s.motion.path(id,260+[...a.parentNode.querySelectorAll('.st-pen')].indexOf(a)*90,[[0,0,0,0],[620,0,0,0]],{fade:420,text:true});else if(el.closest('.st-pens,.st-ofwhat'))s.motion.path(id,420,K(850,16),{fade:380,text:true});else return false;return true}},
/* ---- 捕兽夹：从合拢到张开挑十来张，一张接一张；张开的那张留在页面上，其余的在页面外面等着 ---- */
'pitfalls':{drop:'.st-trap i,.st-dont .no',async draw(s,css){
 const N=window.__steelNext.n10,tr=s.root.querySelector('.st-trap'),jw=tr.querySelector('.jw'),mv=await cssPic(tr.querySelector('.mv')),q=s.box(jw.getBoundingClientRect()),L=N.notch(all(s,'.st-dont article').length),END=L.at(-1)[0]+L.at(-1)[1],T=[];let was=-1;
 for(let t=0;t<=END;t+=10){const f=N.jaw(L,t);if(f!==was){T.push([t,f]);was=f}}const keep=T.filter(([t,f],i)=>!i||f===15||L.some(l=>l[3]===f)||f%3!==1),w=mv.width/4,h=mv.height/4;
 for(let i=0;i<keep.length;i++){const [t,f]=keep[i],to=keep[i+1]?.[0]??END;if(f===15){const id=await s.piece([jw],css,T2('捕兽夹','Steel trap'),q);s.motion.swap(id,t,40);continue}
  const c=crop(mv,(f%4)*w,(f>>2)*h,w,h),id=s.pic(s.rel('image',await s.pack.addCanvas(c,false)),{...q,x:q.x-AWAY},T2('捕兽夹（放映时用的）','Trap (used in the show) ')+f),K=[];if(!i){for(const k of KEYS)K.push([k*560,AWAY,70*(1-OUT(k)),0]);K.push([to+50,AWAY,0,0]);s.motion.path(id,0,K,{fade:260})}else still(id,s,t,to+50);s.motion.hide(id,to+50)}
 const no=all(s,'.st-dont .no');for(let i=0;i<no.length;i++)s.motion.slide(await s.piece([no[i]],css,T2('叉 ','Cross ')+(i+1),s.box(no[i].getBoundingClientRect())),L[i][0]+110,-30,620,0,true);
 return 0},
 move(s,el,id){const a=el.closest('.st-dont article');if(!a)return false;const N=window.__steelNext.n10,A=[...a.parentNode.children],i=A.indexOf(a),L=N.notch(A.length),j=el.matches('h3')?1:2;s.motion.path(id,L[i][0]+110+60+(j-1)*80,KEYS.map(k=>[k*760,46*(1-OUT(k)),0,0]),{fade:300,text:true});return true}},
/* ---- 铁链：钢链一整张（红环的位置空着），从左边拉进来，绷紧时抖一下；红环一张接一张裂开，断开的那张留在页面上 ---- */
'weak-link':{drop:'.st-chain i',async draw(s,css){
 const N=window.__steelNext.n10,z=s.root.querySelector('.st-chain'),rd=z.querySelector('.rd'),ln=z.querySelector('.ln'),q=s.box(ln.getBoundingClientRect()),r=s.box(rd.getBoundingClientRect()),im=await cssPic(rd),w=im.width/8,[T0,TD]=N.SNAP,E=T0+900,WD=N.from(z),ez=BZ(.2,.75,.25,1),K=[];
 for(let t=0;t<=N.PULL;t+=t<400?25:50)K.push([t,-WD*(1-ez(t/N.PULL)),0,0]);K.push([N.PULL+5,0,0,0]);const jerk=[];for(let t=15;t<=900;t+=15)jerk.push([T0+t,0,N.jerk(t),0]);
 const tl=await cssPic(ln),P=cssN(z,'--p'),kk=1.6,cv=document.createElement('canvas'),g=cv.getContext('2d'),LW=1920+WD;cv.width=Math.round(LW*kk);cv.height=Math.round(q.h*kk);g.imageSmoothingQuality='high';g.scale(cv.width/LW,cv.height/q.h);/* 一节一节接着画，右边多留一段：进场时链子是从左往右抽过去的 */
 for(let x=104-P;x<LW;x+=P)g.drawImage(tl,x,0,P,q.h);g.clearRect(r.x+2,0,r.w-4,q.h);const id=s.pic(s.rel('image',await s.pack.addCanvas(cv,false)),{x:0,y:q.y,w:LW,h:q.h},T2('钢链','Steel chain'));s.motion.path(id,0,[...K,[T0,0,0,0],...jerk,[E+10,0,0,0]]);
 const T=[];let was=-1;for(let t=0;t<=T0+TD;t+=8){const f=N.link(t);if(f!==was){T.push([t,f]);was=f}}
 for(let i=0;i<T.length;i++){const [t,f]=T[i],to=(T[i+1]?.[0]??E)+50,y=t=>N.jerk(t-T0);if(f===7){const last=await s.piece([rd],css,T2('红环','Red link'),r);s.motion.path(last,t,[[0,0,y(t),0],...jerk.filter(k=>k[0]>t).map(k=>[k[0]-t,0,k[2],0]),[E+10-t,0,0,0]]);continue}
  const c=crop(im,f*w,0,w,im.height),p=s.pic(s.rel('image',await s.pack.addCanvas(c,false)),{...r,x:r.x-AWAY},T2('红环（放映时用的）','Red link (used in the show) ')+f);s.motion.path(p,t,(i?[[0,AWAY,y(t),0],...jerk.filter(k=>k[0]>t&&k[0]<to).map(k=>[k[0]-t,AWAY,k[2],0])]:[...K.map(k=>[k[0],AWAY+k[1],0,0]),[T0,AWAY,0,0]]).concat([[Math.max(to-t,40),AWAY,0,0]]));s.motion.hide(p,to)}
 return 0},
 move(s,el,id){const a=el.closest('.st-links article');if(!a)return false;const N=window.__steelNext.n10,i=[...a.parentNode.children].indexOf(a),pk=a.matches('.pick'),fig=el.matches('strong'),at=pk&&fig?N.SNAP[0]+40:520+i*110+(el.matches('p')?90:0),d=pk&&fig?44:30;s.motion.path(id,at,KEYS.map(k=>[k*850,0,d*(1-OUT(k)),0]),{fade:pk&&fig?160:380,text:true});return true}}
});

/* ================= 第 60–62 页：图钉散点图、叉车举数字、计算器按键 ================= */
/* 用图片当数据点：贴在方形的点上，图片最大 144 像素见方（软件规定一个点最大 72 磅） */
Chart.prototype.dot=function(ax,{name,x,y,pic,size}){this.S.push([ax,'xy',i=>`<c:ser>${this.head(name,i)}${this.pen(0)}<c:marker><c:symbol val="square"/><c:size val="${Math.min(72,Math.max(2,Math.round(size/2)))}"/><c:spPr><a:blipFill><a:blip r:embed="${pic}"/><a:stretch><a:fillRect/></a:stretch></a:blipFill><a:ln><a:noFill/></a:ln></c:spPr></c:marker><c:xVal>${this.num(x)}</c:xVal><c:yVal>${this.num(y)}</c:yVal><c:smooth val="0"/></c:ser>`])};
Object.assign(JOBS,{
/* ---- 散点图：每枚图钉、名字、刻度各是一个点，位置都由公式按两列数算；刻度跟着最大的数变。放映时另有一套图钉从右上方扎进来，扎完换成图表 ---- */
'scatter-plot':{drop:'.st-dot .pn,.st-dot b,.st-dot span,.st-scat .tx,.st-scat .ty',skip:'.st-dot b,.st-dot span,.st-scat .tx,.st-scat .ty',async draw(s,css){
 const box=s.root.querySelector('.st-scat'),A=all(s,'.st-dot').map(e=>({e,i:+e.dataset.i})).sort((a,b)=>a.i-b.i),n=A.length,[L,TT,WW,HH]=box.dataset.box.split(' ').map(Number),ax=['x','y'].map(k=>box.dataset[k].split(' ').map(Number)),V=A.map(a=>a.e.dataset.v.split(' ').map(Number)),tx=all(s,'.st-scat .tx'),ty=all(s,'.st-scat .ty'),N=[tx.length-1,ty.length-1],plot={x:40,y:TT-190,w:1860,h:HH+190+70},E=n+1,R0=n+3;
 const unit=['.st-xname span','.st-yname span'].map(q=>s.root.querySelector(q)?.textContent.trim()||''),lab=['.st-xname b','.st-yname b'].map(q=>s.root.querySelector(q).textContent.trim()),ed=(t,u)=>t+(u?T2(`（${u}）`,` (${u})`):'')+T2('（改这里）',' (edit)');
 const rows=[['',ed(lab[0],unit[0]),ed(lab[1],unit[1]),T2('横向像素','x px'),T2('竖向像素','y px'),...[1,2,3,4].flatMap(k=>[T2(`图钉第 ${k} 块 x`,`pin part ${k} x`),T2(`图钉第 ${k} 块 y`,`pin part ${k} y`)])]];
 /* 刻度：起点、每格多少。从 0 开始的按最大的数取整；别的只在数跑出去时放大 */
 const nice=(v,m)=>{const p=10**Math.floor(Math.log10(v/m)),q=v/m/p;return p*(q<=1?1:q<=2?2:q<=2.5?2.5:q<=5?5:10)},LO=[`$B$${R0}`,`$C$${R0}`],ST=[`$B$${R0+1}`,`$C$${R0+1}`],rng=['$B$2:$B$'+E,'$C$2:$C$'+E],st=ax.map((a,j)=>+((a[1]-a[0])/N[j]).toPrecision(9)),mx=[0,1].map(j=>Math.max(...V.map(v=>v[j])));
 const loF=j=>`IF(MIN(${rng[j]})<${ax[j][0]},${ax[j][0]}-${st[j]}*ROUNDUP((${ax[j][0]}-MIN(${rng[j]}))/${st[j]},0),${ax[j][0]})`,far=j=>`${st[j]}*MAX(1,ROUNDUP((MAX(${rng[j]})-${LO[j]})/${+(st[j]*N[j]).toPrecision(9)}-0.000001,0))`,zero=j=>ax[j][0]===0&&mx[j]>0&&Math.abs(nice(mx[j],N[j])/st[j]-1)<1e-6,stF=j=>{const q=`MAX(0.000001,MAX(${rng[j]}))/${N[j]}`,p=`10^INT(LOG10(${q}))`,m=`(${q})/(${p})`;return zero(j)?`IF(${LO[j]}<0,${far(j)},${p}*IF(${m}<=1,1,IF(${m}<=2,2,IF(${m}<=2.5,2.5,IF(${m}<=5,5,10)))))`:far(j)};
 const im={};for(const a of A){const p=a.e.querySelector('.pn'),c=a.c=a.e.matches('.pick')?'rd':'st';if(!im[c])im[c]=await cssPic(p);a.q=s.box(p.getBoundingClientRect());a.X=L+WW*(V[a.i][0]-ax[0][0])/(ax[0][1]-ax[0][0]);a.Y=TT+HH*(1-(V[a.i][1]-ax[1][0])/(ax[1][1]-ax[1][0]))}
 /* 一枚图钉切成四块方图，拼起来正好是网页上那张；每块不超过 144 见方 */
 const cut=(a,j,v)=>{const S=2*Math.ceil(Math.max(a.q.h,a.q.w)/4),w=im[a.c].width,h=im[a.c].height,c=document.createElement('canvas'),K=2,W1=a.q.w/2,H1=a.q.h/2;c.width=c.height=S*K;const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(im[a.c],j*w/2,v*h/2,w/2,h/2,j?0:(S-W1)*K,v?0:(S-H1)*K,W1*K,H1*K);return{S,cv:c,ox:a.q.x-a.X+W1+(j?S/2:-S/2),oy:a.q.y-a.Y+H1+(v?S/2:-S/2)}};
 const bot=plot.y+plot.h;V.forEach(([x,y],i)=>{const r=i+2,a=A[i],P=[[0,0],[1,0],[0,1],[1,1]].map(q=>cut(a,...q)),px=a.X-plot.x,py=bot-a.Y;a.cut=P;rows.push([a.e.querySelector('b').innerText.trim(),x,y,F(`${r4(L-plot.x)}+${WW}*(B${r}-${LO[0]})/(${ST[0]}*${N[0]})`,px),F(`${r4(bot-TT-HH)}+${HH}*(C${r}-${LO[1]})/(${ST[1]}*${N[1]})`,py),...P.flatMap(q=>[F(`D${r}+${r4(q.ox)}`,px+q.ox),F(`E${r}-${r4(q.oy)}`,py-q.oy)])])});
 rows.push([],[T2('刻度从（自动算）','Scale from (automatic)'),F(loF(0),ax[0][0]),F(loF(1),ax[1][0])],[T2('每格（自动算）','Step (automatic)'),F(stF(0),st[0]),F(stF(1),st[1])]);
 const c=new Chart(s,HOW,box.getAttribute('aria-label'),plot,rows,{pad:0,edit:[0,1,2]}),order=[...A].sort((a,b)=>(a.c==='rd')-(b.c==='rd')||a.Y-b.Y);
 for(const a of order)for(const j of [0,1,2,3])c.dot(0,{name:[0,a.i+2],x:[5+2*j,a.i+2],y:[6+2*j,a.i+2],pic:await c.pic(a.cut[j].cv),size:a.cut[j].S});
 /* 刻度上的字、名字、红图钉的两个数：每个字占一行，横竖位置都写在表里 */
 while(rows[0].length<15)rows[0].push(null);rows[0].push(T2('字的位置 x','Text x'),T2('字的位置 y','Text y'),T2('字','Text'));let row=1;
 const num=cc=>{const v=`ROUND(${cc},6)`,t=d=>`TEXT(${v},"#,##0${d}")`;return `SUBSTITUTE(IF(${v}=INT(${v}),${t('')},IF(${v}*10=INT(${v}*10),${t('.0')},${t('.00')})),"-","−")`},word=(o,x,y,side,f)=>{row++;while(rows.length<row)rows.push([]);const q=rows[row-1];while(q.length<18)q.push(null);q[17]=f;if(side!=='c')return c.pin(0,[17,row],o,row,15,x,y,side);q[15]=x;q[16]=y;c.xy(0,{name:[17,row],x:[15,row],y:[16,row],label:{...o,by:'s',pos:'ctr',each:{0:{dy:.026*o.size}}}})};
 tx.forEach((e,i)=>{const o=look(s,e);word(o,r4(o.x-plot.x),r4(bot-o.y),'c',F(num(`(${LO[0]}+${ST[0]}*${i})`),e.textContent))});ty.forEach((e,i)=>{const o=look(s,e);word(o,r4(o.r-plot.x),r4(bot-o.y),'l',F(num(`(${LO[1]}+${ST[1]}*${i})`),e.textContent))});
 for(const a of A){const d=a.e.querySelector('div'),side=d.matches('.l')?'r':d.matches('.r')?'l':'c',r=a.i+2;for(const e of [...d.children]){const o=look(s,e),x=side==='r'?o.l:side==='l'?o.r:o.x,g=(cc,v,u)=>{const t=TXT(cc,Math.min(2,decOf(String(v))));return /^[$€£¥]$/.test(u)?`${QT(u)}&${t}`:u?`${t}&${QT((!ZH&&u.length>1&&/^[a-z]/i.test(u)?'\u00a0':'')+u)}`:t};
  word(o,F(`D${r}+${r4(x-a.X)}`,x-plot.x),F(`E${r}-${r4(o.y-a.Y)}`,bot-o.y),side,e.matches('b')?F(`A${r}`,e.innerText.trim()):F(`${g('B'+r,V[a.i][0],unit[0])}&" · "&${g('C'+r,V[a.i][1],unit[1])}`,e.innerText.trim()))}}
 /* 放映 */
 let end=0;const e1=BZ(.5,0,.9,.6);for(const a of order){a.at=560+cssN(a.e,'--i')*95+(a.c==='rd'?260:0);end=Math.max(end,a.at+520)}
 for(const a of order){const id=s.pic(s.rel('image',await s.pack.addCanvas(im[a.c],false)),{...a.q,x:a.q.x-AWAY},T2('图钉（放映时用的）','Pin (used in the show) ')+(a.i+1)),K=[];for(let t=0;t<=520;t+=20){const u=t/520,p=u<.72?1.05*e1(u/.72):1+.05*(1-(u-.72)/.28);K.push([t,AWAY+62*(1-p),-74*(1-p),0])}s.motion.path(id,a.at,[...K,[end+500-a.at,AWAY,0,0]],{fade:180});s.motion.hide(id,end+500)}
 s.motion.fade(c.put({ax:[{xr:[0,plot.w],yr:[0,plot.h]}]}),end+60,360);return 0},
 move(s,el,id){if(!el.closest('.st-yname,.st-xname'))return false;s.motion.path(id,200,KEYS.map(k=>[k*850,0,14*(1-OUT(k)),0]),{fade:380,text:true});return true}},
/* ---- 叉车：车身、两只轮子、货叉各一张图，开进来时轮子跟着滚；货叉和数字走同一条路线 ---- */
'one-number':{drop:'.st-truck i',async draw(s,css){
 const e=s.root.querySelector('.st-truck'),k=cssN(e,'--k');for(const [q,nm,r] of [['.fk',T2('货叉','Forks'),0],['.tk',T2('叉车','Forklift'),0],['.wr',T2('后轮','Rear wheel'),50],['.wf',T2('前轮','Front wheel'),62]]){const o=e.querySelector(q),id=s.pic(s.rel('image',await s.pack.addCanvas(await cssPic(o),false)),s.box(o.getBoundingClientRect()),nm);s.motion.path(id,0,LIFTK(e,q==='.fk',r*k))}
 return 0},
 move(s,el,id){const e=s.root.querySelector('.st-truck');if(el.closest('.nu')){s.motion.path(id,0,LIFTK(e,true,0),{text:true});return true}const b=el.closest('.st-below');if(!b)return false;const N=window.__steelNext.n11.F,i=[...b.children].indexOf(el);s.motion.path(id,N.DRIVE+N.WAIT+N.LIFT*.62+i*110,KEYS.map(k=>[k*850,0,26*(1-OUT(k)),0]),{fade:380,text:true});return true}},
/* ---- 按键：键座、键帽、键座前沿三张图叠着，键帽按下去时被前沿挡住一截 ---- */
'formula':{drop:'.st-eq i',async draw(s,css){
 const N=window.__steelNext.n11,box=s.root.querySelector('.st-eq'),K=all(s,'.st-eq .kk'),[T0,DT,D]=N.KEY,deep=15*cssN(box,'--k');
 for(let i=0;i<K.length;i++){const at=60+i*70,hit=T0+i*DT+(i===K.length-1?160:0);for(const [q,nm] of [['.bs',T2('键座 ','Socket ')],['.cp',T2('按键 ','Key ')],['.lp',T2('键座前沿 ','Socket lip ')]]){const o=K[i].querySelector(q),id=s.pic(s.rel('image',await s.pack.addCanvas(await cssPic(o),false)),s.box(o.getBoundingClientRect()),nm+(i+1)),L=[];for(let t=0;t<hit+D-at;t+=t<700?20:10)L.push([t,0,40*(1-OUT(Math.min(1,t/700)))+(q==='.cp'?N.press((at+t-hit)/D)*deep:0),0]);L.push([hit+D-at+10,0,0,0]);s.motion.path(id,at,L,{fade:260})}}
 return 0},
 move(s,el,id){const a=el.closest('.st-eq article');if(!a)return false;const N=window.__steelNext.n11,[T0,DT]=N.KEY,A=[...a.parentNode.querySelectorAll('article')],i=A.indexOf(a),last=i===A.length-1,t=i?T0+(i-1)*DT+120+(last?160:0):180,w=el.closest('.wd'),j=w?[...w.children].indexOf(el):-1;s.motion.path(id,w?t+90+j*80:t,KEYS.map(k=>[k*850,0,(w?20:last?46:34)*(1-OUT(k)),0]),{fade:last&&!w?160:380,text:true});return true}}
});
/* 叉车一路的位置：up = 跟着货叉升，r = 轮子半径（要转） */
function LIFTK(e,up,r){const {DRIVE,WAIT,LIFT,roll,lift,FROM}=window.__steelNext.n11.F,u=up?cssN(e,'--u'):0,x=t=>-FROM*(1-roll(Math.min(1,t/DRIVE))),K=[];for(let t=0;t<=DRIVE;t+=t<700?20:40)K.push([t,x(t),u,r?x(t)/r*180/Math.PI:0]);K.push([DRIVE+5,0,u,0]);if(up){const T0=DRIVE+WAIT;K.push([T0,0,u,0]);for(let t=30;t<LIFT;t+=30)K.push([T0+t,0,u*(1-lift(t/LIFT)),0]);K.push([T0+LIFT,0,0,0])}return K}

/* ================= 第 63–65 页：音频线（几条走势）、连环钢圈、五星评分 ================= */
/* 一把会跟着数变的刻度：lo、st = 现在从几开始、每格多少，n 格；LO、ST = 这两个数写在哪一格；rng = 数在哪一片。返回两条公式 */
const NICE=v=>{const p=10**Math.floor(Math.log10(v)),q=v/p;return p*(q<=1?1:q<=2?2:q<=2.5?2.5:q<=5?5:10)};
const SCALEF=(lo,st,n,rng,LO,max)=>{const s=+st.toPrecision(9),far=`${s}*MAX(1,ROUNDUP((MAX(${rng})-${LO})/${+(s*n).toPrecision(9)}-0.000001,0))`,q=`MAX(0.000001,MAX(${rng}))/${n}`,p=`10^INT(LOG10(${q}))`,m=`(${q})/(${p})`;
 return{lo:`IF(MIN(${rng})<${lo},${lo}-${s}*ROUNDUP((${lo}-MIN(${rng}))/${s},0),${lo})`,st:lo===0&&max>0&&Math.abs(NICE(max/n)/s-1)<1e-6?`IF(${LO}<0,${far},${p}*IF(${m}<=1,1,IF(${m}<=2,2,IF(${m}<=2.5,2.5,IF(${m}<=5,5,10)))))`:far}};
const TICKF=cc=>{const v=`ROUND(${cc},6)`,t=d=>`TEXT(${v},"#,##0${d}")`;return `SUBSTITUTE(IF(${v}=INT(${v}),${t('')},IF(${v}*10=INT(${v}*10),${t('.0')},${t('.00')})),"-","−")`};
/* 图表里的一批字：每个字占一行，横竖位置都写在表里（col 起的三列）。side：r 左对齐、l 右对齐、c 居中 */
const WORDS=(c,plot,col)=>{let row=1;const rows=c.rows,cl=i=>{while(rows.length<i)rows.push([]);const q=rows[i-1];while(q.length<col+3)q.push(null);return q};cl(1).splice(col,3,T2('字的位置 x','Text x'),T2('字的位置 y','Text y'),T2('字','Text'));
 return(o,x,y,side,f,ax=0)=>{const q=cl(++row);q[col+2]=f;if(side!=='c')return c.pin(ax,[col+2,row],o,row,col,x,y,side);q[col]=x;q[col+1]=y;c.xy(ax,{name:[col+2,row],x:[col,row],y:[col+1,row],label:{...o,by:'s',pos:'ctr',each:{0:{dy:.026*o.size}}}})}};
const COL=i=>(i>25?COL(Math.floor(i/26)-1):'')+String.fromCharCode(65+i%26);
Object.assign(JOBS,{
/* ---- 音频线：每根线是四条叠着的粗线（影子、暗边、线身、高光），八十来个点都由公式算；插头是两张方图。最新的数挨得太近时，插头按公式错开。
        放映时线从左往右擦出来、插头在前面拖着走，停稳换成图表 ---- */
'multi-line':{drop:'.st-wire svg,.st-wire .jk,.st-wires .ty',skip:'.st-wire b,.st-wire strong,.st-wires .ty',async draw(s,css){
 const N=window.__steelNext.n12,box=s.root.querySelector('.st-wires'),[X0,P,B,H,XP]=box.dataset.box.split(' ').map(Number),[lo,st,ny]=box.dataset.ax.split(' ').map(Number),dec=+box.dataset.dec,W=N.wire(box),n=W.length,V=W.map(q=>q.w.dataset.v.split(' ').map(Number)),m=V[0].length,plot={x:90,y:B-H-40,w:1740,h:H+90},bot=plot.y+plot.h,b0=bot-B,pr=all(s,'.st-wires .tx').map(e=>e.innerText.trim()),nm=W.map(q=>q.w.querySelector('b').innerText.trim());
 const hc=i=>n+1+i,sc=i=>2*n+1+i,xc=3*n+1,yc=i=>3*n+2+2*i,E=m+1,R0=m+4,LO=`$B$${R0}`,ST=`$C$${R0}`,SP=R0+3,rng=`$B$2:$${COL(n)}$${E}`,A=V.flat(),SF=SCALEF(lo,st,ny,rng,LO,Math.max(...A));
 const segs=[...V[0].map((_,j)=>[X0+P*j,j<m-1?X0+P*(j+1):XP+6])],per=Math.max(6,Math.round(84/m)),pts=[];segs.forEach(([a,b],j)=>{for(let q=j?1:0;q<=per;q++)pts.push([j,q/per,a+(b-a)*q/per,b-a])});
 const rows=[['',...nm.map(t=>t+T2('（改这里）',' (edit)')),...nm.map(t=>t+T2(' 高度',' height')),...nm.map(t=>t+T2(' 斜率',' slope')),'x',...nm.flatMap(t=>[t,t+T2(' 高光',' highlight')])]];for(let i=0;i<Math.max(pts.length,SP+n);i++)rows.push(Array(4*n+3+n).fill(null));
 V[0].forEach((_,j)=>{const r=j+2,q=rows[r-1];q[0]=pr[j];for(let i=0;i<n;i++){q[1+i]=V[i][j];const h=k=>`${COL(hc(i))}${k}`,g=k=>`(${h(k+1)}-${h(k)})/${r4(P)}`;q[hc(i)]=F(`${r4(H)}*(${COL(1+i)}${r}-${LO})/(${ST}*${ny})`,H*(V[i][j]-lo)/(st*ny));const a=j?g(r-1):null,b=j<m-1?g(r):null;q[sc(i)]=F(!a?b:!b?a:`IF(${a}*${b}<=0,0,2*${a}*${b}/(${a}+${b}))`,W[i].at(X0+P*j)[1])}});
 rows[m+1][0]=T2('插头','Plug');for(let i=0;i<n;i++){rows[m+1][hc(i)]=F(`INDEX($F$${SP}:$F$${SP+n-1},C${SP+i})`,W[i].E);rows[m+1][sc(i)]=0}
 rows[R0-2].splice(0,3,T2('刻度（自动算）','Scale (automatic)'),T2('从','From'),T2('每格','Step'));rows[R0-1].splice(1,2,F(SF.lo,lo),F(SF.st,+st.toPrecision(9)));
 /* 插头错开：按高低排好，两两至少差 58 像素 */
 const Y=V.map(v=>H*(v.at(-1)-lo)/(st*ny)),ord=Y.map((_,i)=>i).sort((a,b)=>Y[b]-Y[a]||a-b),p=[],gap=58;ord.forEach(i=>p.push(Math.min(Y[i],p.length?p.at(-1)-gap:H)));const q5=[...p];for(let k=n-1;k>=0;k--)q5[k]=Math.max(q5[k],k+1<n?q5[k+1]+gap:6);rows[SP-2].splice(0,6,T2('插头错开（自动算）','Plugs apart (automatic)'),T2('高度','Height'),T2('第几高','Rank'),T2('排好','Sorted'),T2('往下让','Pushed down'),T2('往上让','Pushed up'));
 for(let i=0;i<n;i++){const r=SP+i,yr=`$B$${SP}:$B$${SP+n-1}`;rows[r-1].splice(0,6,nm[i],F(`${COL(hc(i))}${E}`,Y[i]),F(`RANK(B${r},${yr})+COUNTIF($B$${SP}:B${r},B${r})-1`,ord.indexOf(i)+1),F(`LARGE(${yr},${i+1})`,Y[ord[i]]),F(i?`MIN(D${r},E${r-1}-${gap})`:`MIN(D${r},${r4(H)})`,p[i]),F(i<n-1?`MAX(E${r},F${r+1}+${gap})`:`MAX(E${r},6)`,q5[i]))}
 pts.forEach(([j,t,x,d],k)=>{const r=k+2,q=rows[r-1],t2=t*t,t3=t2*t,a=[2*t3-3*t2+1,(t3-2*t2+t)*d,3*t2-2*t3,(t3-t2)*d];q[xc]=r4(x-plot.x);for(let i=0;i<n;i++){const y=W[i].at(Math.min(x,XP+5.99))[0],h=COL(hc(i)),g=COL(sc(i));q[yc(i)]=F(`${r4(b0)}+${r4(a[0])}*${h}${j+2}+${r4(a[1])}*${g}${j+2}+${r4(a[2])}*${h}${j+3}+${r4(a[3])}*${g}${j+3}`,b0+y);q[yc(i)+1]=F(`${COL(yc(i))}${r}+3`,b0+y+3)}});
 const c=new Chart(s,HOW,box.getAttribute('aria-label'),plot,rows,{pad:0,edit:Array.from({length:n+1},(_,i)=>i)}),last=pts.length+1,word=WORDS(c,plot,5*n+3),z=[...W.keys()].sort((a,b)=>cssN(W[a].w,'--i')-cssN(W[b].w,'--i')),J=[];
 for(const i of z){const w=W[i].w,cs=k=>getComputedStyle(w).getPropertyValue(k).trim(),jk=w.querySelector('.jk'),im=await cssPic(jk),q=s.box(jk.getBoundingClientRect()),S=2*Math.ceil(q.w/4),xy=(k,wd,color,al)=>c.xy(0,{name:[1+i,1],x:[xc,2,last],y:[yc(i)+k,2,last],w:wd,color,cap:'rnd',alpha:al});
  xy(0,23,'#000000',.35);xy(0,17,cs('--a'));xy(0,12,cs('--c'));xy(1,3,cs('--e'));
  const RP=pts.length+4+i*2;while(rows.length<RP+2)rows.push([]);for(const j of [0,1]){const cv=document.createElement('canvas');cv.width=cv.height=S*2;const g=cv.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(im,j*im.width/2,0,im.width/2,im.height,j?0:(S-q.w/2)*2,(S-q.h)/2*2,q.w/2*2,q.h*2);const r=RP+j,R=rows[r-1]||(rows[r-1]=[]);while(R.length<2)R.push(null);R[0]=r4(q.x+q.w/2+(j?S/2:-S/2)-plot.x);R[1]=F(`${r4(b0+(B-W[i].E)-(q.y+q.h/2))}+${COL(hc(i))}${m+2}`,bot-q.y-q.h/2);c.dot(0,{name:[1+i,1],x:[0,r],y:[1,r],pic:await c.pic(cv),size:S})}
  const o=look(s,w.querySelector('b')),v=look(s,w.querySelector('strong')),yf=(k)=>F(`${r4(b0+(B-W[i].E)-k.y)}+${COL(hc(i))}${m+2}`,bot-k.y);word(o,r4(o.l-plot.x),yf(o),'r',F(`SUBSTITUTE(${COL(1+i)}$1,"${T2('（改这里）',' (edit)')}","")`,nm[i]));word(v,r4(v.l-plot.x),yf(v),'r',F(TXT(COL(1+i)+E,dec),w.querySelector('strong').innerText.trim()));J.push({i,im,q})}
 all(s,'.st-wires .ty').forEach((e,i)=>{const o=look(s,e);word(o,r4(o.r-plot.x),r4(bot-o.y),'l',F(TICKF(`(${LO}+${ST}*${i})`),e.textContent))});
 /* 放映 */
 const D=N.PULL;let end=0;for(const {i,im,q} of J){const w=W[i].w,at=N.T0+cssN(w,'--i')*160,x0=X0,x1=XP,bx={x:X0-12,y:plot.y-30,w:XP-X0+16,h:plot.h+30};end=Math.max(end,at+D);
  const id=s.pic(s.rel('image',await s.pack.addCanvas(await s.only([w.querySelector('svg')],css,bx,1.6),false)),{...bx,x:bx.x-AWAY},T2('线（放映时用的） ','Cable (used in the show) ')+nm[i]);s.motion.pathWipe(id,at,AWAY,D,'left');J[z.indexOf(i)].id=id;
  const jd=s.pic(s.rel('image',await s.pack.addCanvas(im,false)),{...q,x:q.x-AWAY},T2('插头（放映时用的） ','Plug (used in the show) ')+nm[i]),K=[],cx=q.w/2-4;for(let t=0;t<=D;t+=40){const x=x0+(x1-x0)*t/D,[h,g]=W[i].at(x),a=-Math.atan(g)*.9;K.push([t,AWAY+x-x1-cx*(1-Math.cos(a)),W[i].E-h+cx*Math.sin(a),a*180/Math.PI])}J[z.indexOf(i)].K=K;J[z.indexOf(i)].jd=jd;J[z.indexOf(i)].at=at}
 for(const q of J){s.motion.path(q.jd,q.at,[...q.K,[end+480-q.at,AWAY,0,0]],{fade:140});s.motion.hide(q.jd,end+480);s.motion.hide(q.id,end+480)}
 s.motion.fade(c.put({ax:[{xr:[0,plot.w],yr:[0,plot.h]}]}),end+60,320);return 0},
 move(s,el,id){if(!el.closest('.st-wname'))return false;s.motion.path(id,200,KEYS.map(k=>[k*850,0,14*(1-OUT(k)),0]),{fade:380,text:true});return true}},
/* ---- 连环钢圈：每个圈一张图，压在别的圈上面的那一小段另有一张，跟着自己的圈走 ---- */
'overlap':{drop:'.st-magic i',async draw(s,css){
 const N=window.__steelNext.n12,m=s.root.querySelector('.st-magic'),FR=m.matches('.n3')?N.FROM3:N.FROM,ls=m.querySelector('.ls');s.motion.path(await s.piece([ls],css,T2('共同点（红片）','What they share (red)'),s.box(ls.getBoundingClientRect())),N.GO*.86,KEYS.map(k=>[k*760,0,34*(1-OUT(k)),0]),{fade:220});
 for(const q of m.querySelectorAll('.rg')){const i=+q.className.match(/r(\d)/)[1],id=await s.piece([q],css,(q.matches('.pt')?T2('钢圈压在上面的一段 ','Ring, the piece on top '):T2('钢圈 ','Ring '))+(i+1),s.box(q.getBoundingClientRect())),K=[];for(let t=0;t<=N.GO;t+=t<500?25:50){const u=1-N.ring(t/N.GO);K.push([t,FR[i][0]*u,FR[i][1]*u,0])}K.push([N.GO+10,0,0,0]);q.matches('.pt')?s.motion.path(id,N.GO*.76,[[0,0,0,0],[60,0,0,0]],{fade:200}):s.motion.path(id,0,K,{fade:260})}
 return 0},
 move(s,el,id){const a=el.closest('.st-magic article,.st-magic .mid');if(!a)return false;const G=window.__steelNext.n12.GO,md=a.matches('.mid'),j=el.matches('p')?1:0,i=[...a.parentNode.querySelectorAll('article')].indexOf(a);s.motion.path(id,md?G*.86+220+j*90:G*.55+i*110+j*80,KEYS.map(k=>[k*850,0,(md?18:26)*(1-OUT(k)),0]),{fade:380,text:true});return true}},
/* ---- 五星：红星是一根横条，一颗星贴一格，按数值截断；大数字钉在下面，跟着变 ---- */
'star-rating':{drop:'.st-five div',skip:'.st-rate strong',async draw(s,css){
 const f=s.root.querySelector('.st-five'),q=s.box(f.getBoundingClientRect()),st=s.root.querySelector('.st-rate strong'),o=look(s,st),t=st.innerText.trim(),v=numOf(t),dec=Math.max(1,decOf(t)),U=q.w/5,plot={x:q.x,y:q.y,w:q.w,h:q.h*2},rows=[['',T2('评分，0–5（改这里）','Rating, 0–5 (edit)'),T2('涂红多少','Red')],[T2('评分','Rating'),v,F('INT(MAX(0,MIN(5,B2)))+IF(MAX(0,MIN(5,B2))=INT(MAX(0,MIN(5,B2))),0,0.0802+0.8396*(MAX(0,MIN(5,B2))-INT(MAX(0,MIN(5,B2)))))',Math.floor(v)+(v%1?.0802+.8396*(v%1):0))],['',null,0]];
 const id=await s.piece([f.querySelector('.sh')],css,T2('钢星','Steel stars'),q);s.motion.path(id,0,KEYS.map(k=>[k*760,0,50*(1-OUT(k)),0]),{fade:300});
 const red=await s.only([f.querySelector('.rs'),f.querySelector('.rs div')],css,q,2),c=new Chart(s,HOW,f.getAttribute('aria-label'),plot,rows,{pad:48,padB:60,edit:[1]}),word=WORDS(c,plot,4);c.bar(0,{name:[2,1],at:[2,2,3],cats:[0,2,3],pics:[await c.pic(crop(red,0,0,U*2,q.h*2)),null],unit:[1,1]});
 word(o,r4(o.r-plot.x),r4(plot.y+plot.h-o.y),'l',F(TXT('B2',dec),t),1);s.motion.wipe(c.put({dir:'bar',ax:[{gap:0,max:5},{xr:[0,plot.w],yr:[0,plot.h]}]}),520,1400,.6);return 0},
 move(s,el,id){const a=el.closest('.st-said article'),b=el.closest('.st-rate');if(!a&&!b)return false;const j=el.matches('p')?1:0,at=a?960+cssN(a,'--i')*160+j*70:900+j*90;s.motion.path(id,at,KEYS.map(k=>[k*850,0,24*(1-OUT(k)),0]),{fade:380,text:true});return true}}
});

/* ================= 第 66–68 页：汽车仪表、拆开的手电筒、钢印章 ================= */
Object.assign(JOBS,{
/* ---- 仪表：弧和指针是图表里的线，端点由公式算；刻度字、中间的数字也在图表里。
        放映时指针先打到头再回来，用单独的小图转，停稳换成图表 ---- */
'kpi-gauges':{drop:'.st-dial .nd,.st-dial .ar,.st-dial .tg,.st-dial .hb,.st-dial .tk',skip:'.st-dial strong,.st-dial .tk',async draw(s,css){
 const {G,swing}=window.__steelNext.n13,e=s.root.querySelector('.st-cockpit'),k=cssN(e,'--k'),A=all(s,'.st-dial'),n=A.length,plot={x:60,y:120,w:1800,h:900},bot=plot.y+plot.h,M=36,f=e=>getComputedStyle(e),PI=Math.PI,a0=-.75*PI,da=1.5*PI;
 const V=A.map(a=>+a.dataset.v),AX=A.map(a=>a.dataset.ax.split(' ').map(Number)),nm=A.map(a=>a.querySelector('h3').innerText.trim().replace(/\n/g,' ')),C=A.map(a=>{const q=a.getBoundingClientRect(),r=s.box({left:q.left,top:q.top,width:1,height:1,right:q.left+1,bottom:q.top+1});return[r.x-plot.x,bot-r.y]});
 const tgv=A.map(a=>{const t=a.querySelector('.tg');if(!t)return null;const m=t.getAttribute('d').match(/-?[\d.]+/g).map(Number);return(Math.atan2(m[0],-m[1])-a0)/da});
 const rows=[['',T2('现在（改这里）','Now (edit)'),T2('目标（改这里）','Target (edit)'),T2('满格','Full scale'),T2('走到几成','Share'),T2('角度','Angle')]];
 A.forEach((a,i)=>{const r=i+2,[b,m]=AX[i],pc=/%/.test(a.querySelector('strong').innerText),fr=(v)=>Math.min(1,Math.max(0,v/b)),q=`MAX(0.000001,MAX(B${r},C${r}))/${m}`,p=`10^INT(LOG10(${q}))`,mm=`(${q})/(${p})`,tv=tgv[i]==null?null:+(tgv[i]*b).toPrecision(6);
  rows.push([nm[i],V[i],tv,pc?b:F(`IF(MAX(B${r},C${r})<=${b},${b},${m}*${p}*IF(${mm}<=1,1,IF(${mm}<=2,2,IF(${mm}<=2.5,2.5,IF(${mm}<=5,5,10)))))`,b),F(`MAX(0,MIN(1,B${r}/D${r}))`,fr(V[i])),F(`${a0.toFixed(6)}+${da.toFixed(6)}*E${r}`,a0+da*fr(V[i]))])});
 const c=new Chart(s,HOW,e.getAttribute('aria-label'),plot,rows,{pad:0,edit:[1,2]}),word=WORDS(c,plot,6),R0=n+4,cell=(r,k)=>{while(rows.length<r)rows.push([]);const q=rows[r-1];while(q.length<k+1)q.push(null);return q},ar=[],nd=[],tk=[],AWAY_=AWAY;
 /* 每块表占两列：弧 M+1 个点，接着指针 4 个点（尾、腰、心、尖），目标线 2 个点 */
 for(let i=0;i<n;i++){const [cx,cy]=C[i],r=i+2,X=10+i*2,put=(row,rad,ang,v)=>{const q=cell(row,X+1);q[X]=F(`${r4(cx)}+${r4(rad)}*SIN(${ang})`,cx+rad*Math.sin(v));q[X+1]=F(`${r4(cy)}+${r4(rad)}*COS(${ang})`,cy+rad*Math.cos(v))},ph=a0+da*Math.max(0,Math.min(1,V[i]/AX[i][0])),a=A[i],u=(ph-a0)/da;
  cell(1,X+1)[X]=nm[i]+' x';rows[0][X+1]=nm[i]+' y';for(let j=0;j<=M;j++)put(R0+j,199*k,`${a0.toFixed(6)}+${(da/M*j).toFixed(6)}*E${r}`,a0+da*u*j/M);const Q=R0+M+2;[[-40],[-38],[0],[100],[170],[172]].forEach(([d],j)=>put(Q+j,d*k,`F${r}`,ph));
  const st=q=>f(a.querySelector(q)),xy=(x,y,w,col,cap)=>c.xy(0,{name:[0,r],x:[X,x,y],y:[X+1,x,y],w,color:col,cap}),W=q=>parseFloat(st(q).strokeWidth);
  xy(R0,R0+M,W('.ar'),st('.ar').stroke,'flat');if(tgv[i]!=null){const T=Q+7;[[185],[213]].forEach(([d],j)=>put(T+j,d*k,`${a0.toFixed(6)}+${da.toFixed(6)}*C${r}/D${r}`,a0+da*tgv[i]));xy(T,T+1,W('.tg'),st('.tg').stroke,'flat')}
  xy(Q,Q+3,W('.e'),st('.e').stroke,'rnd');xy(Q+2,Q+5,W('.e2'),st('.e2').stroke,'rnd');xy(Q+1,Q+3,W('.b'),st('.b').stroke,'rnd');xy(Q+2,Q+4,W('.b2'),st('.b2').stroke,'rnd');
  const hb=a.querySelector('.hb'),hq=s.box(hb.getBoundingClientRect()),im=await cssPic(hb),S=2*Math.round(hq.w/2),cv=document.createElement('canvas');cv.width=cv.height=S*3;cv.getContext('2d').drawImage(im,0,0,S*3,S*3);const H=cell(Q+10,X+1);H[X]=r4(cx);H[X+1]=r4(cy);c.dot(0,{name:[0,r],x:[X,Q+10],y:[X+1,Q+10],pic:await c.pic(cv),size:S});
  const dc=+a.dataset.dc,m=AX[i][1];[...a.querySelectorAll('.tk')].forEach((t,j)=>{const o=look(s,t);word(o,r4(o.x-plot.x),r4(bot-o.y),'c',F(TICKF(`(D${r}/${m}*${j})`),t.textContent))});
  const sg=a.querySelector('strong'),o=look(s,sg),t=sg.innerText.trim(),un=t.replace(/^[\d.,\s]+/,'');word(o,r4(o.x-plot.x),r4(bot-o.y),'c',F(TXT('B'+r,+a.dataset.dec)+(un?`&"${un}"`:''),t));
  const box={x:cx+plot.x-300,y:bot-cy-300,w:600,h:600};nd.push(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([a.querySelector('.nd'),hb],css,box,1.5),false)),{...box,x:box.x-AWAY_},T2('指针（放映时用的） ','Needle (used in the show) ')+nm[i]));
  const ab={x:cx+plot.x-215*k,y:bot-cy-215*k,w:430*k,h:430*k};ar.push(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([a.querySelector('.ar')],css,ab,1.5),false)),{...ab,x:ab.x-AWAY_},T2('彩色的弧（放映时用的） ','Coloured arc (used in the show) ')+nm[i]))}
 /* 刻度字、目标线：放映开头用的小图，停稳换成图表里的 */
 for(let i=0;i<n;i++){const [cx,cy]=C[i],a=A[i],b={x:cx+plot.x-225*k,y:bot-cy-225*k,w:450*k,h:450*k},one=async(q,b,t)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only(q,css,b,2),false)),{...b,x:b.x-AWAY_},t+nm[i]);tk.push([await one([...a.querySelectorAll('.tk,.tg')],b,T2('刻度（放映时用的） ','Scale (used in the show) '))])}
 const D=G.UP+G.HOLD+G.BACK,end=G.T0+(n-1)*G.STEP+D;
 /* 指针那张图正着摆是停下时的样子，转的角度从那里算起 */
 for(let i=0;i<n;i++){const u=Math.max(0,Math.min(1,V[i]/AX[i][0])),at=G.T0+i*G.STEP,K=[[0,AWAY_,0,-270*u]];for(let t=0;t<=D;t+=50)K.push([at-i*90+t,AWAY_,0,270*(swing(t,u)-u)]);K.push([end+420-i*90,AWAY_,0,0]);s.motion.path(nd[i],i*90,K,{fade:420});s.motion.hide(nd[i],end+440);
  let t1=G.UP;for(let t=0;t<G.UP;t+=10)if(swing(t,u)>=u){t1=t;break}s.motion.pathWipe(ar[i],at+90,AWAY_,Math.max(120,t1-60),'left');s.motion.hide(ar[i],end+440);s.motion.path(tk[i][0],i*90,[[0,AWAY_,0,0],[60,AWAY_,0,0]],{fade:420});s.motion.hide(tk[i][0],end+440)}
 s.motion.fade(c.put({ax:[{xr:[0,plot.w],yr:[0,plot.h]}]}),end+40,320);return 0},
 move(s,el,id){const a=el.closest('.st-dial');if(!a)return false;const {G}=window.__steelNext.n13,i=cssN(a,'--i'),at=G.T0+i*G.STEP;if(el.matches('em')){s.motion.path(id,at+G.UP,[[0,0,0,0],[60,0,0,0]],{fade:500});return true}const j=el.matches('p')?1:0;s.motion.path(id,at+200+j*90,KEYS.map(k=>[k*850,0,22*(1-OUT(k)),0]),{fade:380,text:true});return true}},
/* ---- 手电筒：一件零件一张图，从合在一起的地方沿着轴线拉开 ---- */
'exploded-view':{drop:'.st-torch .pt,.st-torch article i',async draw(s,css){
 const {X}=window.__steelNext.n13,P=[...s.root.querySelectorAll('.st-torch .pt')],A=all(s,'.st-torch article');for(const q of [...P].reverse()){const j=cssN(q,'--j'),cell=q.dataset.part==='cell',id=await s.piece([q],css,T2('零件 ','Part ')+(P.indexOf(q)+1),s.box(q.getBoundingClientRect())),W=x=>[j*(1-X.out(x)),-j*(1-X.out(x))*.0356],K=[];
   if(cell){const t0=80;for(let t=t0;t<=X.GO;t+=t<500?30:60)K.push([t-t0,...W(t/X.GO),0]);K.push([X.GO-t0+10,0,0,0]);s.motion.path(id,X.WAIT+t0,K,{fade:170})}else{K.push([0,...W(0),0],[X.WAIT,...W(0),0]);for(let t=30;t<=X.GO;t+=t<500?30:60)K.push([X.WAIT+t,...W(t/X.GO),0]);K.push([X.WAIT+X.GO+10,0,0,0]);s.motion.path(id,0,K,{fade:320})}}
 for(const [i,a] of A.entries()){const l=a.querySelector('i'),q=s.box(l.getBoundingClientRect()),b={x:q.x-8,y:q.y-8,w:q.w+16,h:q.h+10};s.motion.wipe(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([l],css,b,2),false)),b,T2('引线 ','Line ')+(i+1)),X.WAIT+560+i*70,420,0,'up')}
 return 0},
 move(s,el,id){const a=el.closest('.st-torch article');if(!a)return false;const {X}=window.__steelNext.n13,i=cssN(a,'--i'),j=[...a.querySelectorAll('div>*')].indexOf(el);s.motion.path(id,X.WAIT+700+i*70+Math.max(0,j)*70,KEYS.map(k=>[k*850,0,20*(1-OUT(k)),0]),{fade:380,text:true});return true}},
/* ---- 钢印章：从上面盖下来、停一下、再提起来让到右边；框和词在盖下去的那一刻出现 ---- */
'definition':{drop:'.st-seal,.st-seal-sh,.st-word .fr',async draw(s,css){
 const {S,arc}=window.__steelNext.n13,st=s.root.querySelector('.st-seal'),sh=s.root.querySelector('.st-seal-sh'),fr=s.root.querySelector('.st-word .fr'),D=S.FALL+S.HOLD+S.FLY,f=s.box(fr.getBoundingClientRect()),dx=f.x+f.w/2-1444,dy=f.y+f.h+6-930;
 s.motion.path(await s.piece([fr],css,T2('印出来的框','Printed frame'),f),S.FALL+20,[[0,0,0,0],[60,0,0,0]],{fade:60});this.late=[st,dx,dy,D];s.motion.path(await s.piece([sh],css,T2('印章的影子','Shadow of the stamp'),s.box(sh.getBoundingClientRect())),D-330,[[0,0,0,0],[60,0,0,0]],{fade:420});return 0},
 async last(s,css){const {S,arc}=window.__steelNext.n13,[st,dx,dy,D]=this.late,id=await s.piece([st],css,T2('钢印章','Steel stamp'),s.box(st.getBoundingClientRect())),q=s.box(st.getBoundingClientRect()),py=930-(q.y+q.h/2),K=[];/* 转动绕着图的中心，网页绕着底边中点，差的这一点补上 */for(let t=0;t<=D;t+=t<S.FALL?30:t<S.FALL+S.HOLD?S.HOLD:40){const [x,y,r]=arc(t,dx,dy),a=r*Math.PI/180;K.push([t,x+py*Math.sin(a),y+py*(1-Math.cos(a)),r])}K.push([D+20,0,0,0]);s.motion.path(id,0,K,{fade:1})},
 move(s,el,id){if(!el.closest('.st-word'))return false;const {S}=window.__steelNext.n13;if(el.matches('h1')){s.motion.path(id,S.FALL+20,[[0,0,0,0],[60,0,0,0]],{fade:60});return true}const i=[...el.parentNode.children].filter(q=>!q.matches('.fr')).indexOf(el);s.motion.path(id,S.FALL+S.HOLD+520+i*130,KEYS.map(k=>[k*850,0,26*(1-OUT(k)),0]),{fade:380,text:true});return true}}
});

/* ================= 第 69–71 页：钢钉、自行车轮、铝箱 ================= */
/* 一根上下一样的杆子从底下往上长：高度从 0 到 h，底边不动（K = [毫秒, 长到几成]） */
Motion.prototype.rod=function(id,delay,dx,h,K){const t=this.tgt(id),T=K.at(-1)[0],x='#ppt_x+'+(dx/W).toFixed(5);this.effect(42,0,delay,this.show(t)+this.track(t,'ppt_x',T,[[0,x],[1,x]])+this.track(t,'ppt_h',T,K.map(([a,u])=>[a/T,`#ppt_h*${Math.max(.001,u).toFixed(4)}`]))+this.track(t,'ppt_y',T,K.map(([a,u])=>[a/T,Math.abs(u-1)>1e-4?`#ppt_y${u>1?'-':'+'}${Math.abs(h*(1-u)/2/H).toFixed(5)}`:'#ppt_y'])),{grp:false})};
Object.assign(JOBS,{
/* ---- 分布：一段一枚钉子。钉身是拉伸的贴图、钉帽是一段固定高的贴图，叠在一根柱子里；放映时用单独的小图往上升，停稳换成图表 ---- */
'histogram':{drop:'.st-nail .nb',skip:'.st-nail strong',async draw(s,css){
 const {A}=window.__steelNext.n14,b=s.root.querySelector('.st-planks'),k=cssN(b,'--k'),L=all(s,'.st-nail'),n=L.length,HH=+b.dataset.h,dec=+b.dataset.dec,V=L.map(a=>+a.dataset.v),mx=Math.max(...V)||1,g=s.box(b.getBoundingClientRect()),B=g.y+cssN(b,'--b')+3,top=B-3-HH-150,P=1712/n,plot={x:104,y:top,w:1712,h:B-top},bw=136.67*k,hd=58.33*k,rows=[['',T2('有多少（改这里）','How many (edit)'),T2('钉身','Shank'),T2('钉帽','Head')]];
 L.forEach((a,i)=>rows.push([a.querySelector('span').innerText.trim(),V[i],F(`MAX(0,${r4(HH)}*B${i+2}/MAX(0.000001,MAX(B$2:B$${n+1}))-${r4(24*k)})+3`,Math.max(0,HH*V[i]/mx-24*k)+3),r4(hd)]));
 const c=new Chart(s,HOW,b.getAttribute('aria-label'),plot,rows,{pad:48,padB:0,edit:[0,1]}),word=WORDS(c,plot,5),m=2.4,at=q=>[q,2,n+1],img={};
 const cv=(w,h,f)=>{const v=document.createElement('canvas');v.width=Math.round(w*m);v.height=Math.round(h*m);const x=v.getContext('2d');x.imageSmoothingQuality='high';x.scale(v.width/w,v.height/h);f(x);return v};
 for(const r of ['st','rd']){const a=L.find(q=>q.matches('.rd')===(r==='rd'));if(!a)continue;const S=await cssPic(a.querySelector('.sf')),D=await cssPic(a.querySelector('.hd')),wS=54.67*k;img[r]={wS,S:cv(bw,8,x=>x.drawImage(S,(bw-wS)/2,0,wS,8)),R:cv(wS,8,x=>x.drawImage(S,0,0,wS,8)),D:cv(bw,hd,x=>x.drawImage(D,0,0,bw,hd))}}
 const of=a=>img[a.matches('.rd')?'rd':'st'],h=i=>rows[i+1][2].v;
 c.bar(0,{name:[2,1],at:at(2),cats:at(0),pics:await Promise.all(L.map(a=>c.pic(of(a).S)))});c.bar(0,{name:[3,1],at:at(3),cats:at(0),pics:await Promise.all(L.map(a=>c.pic(of(a).D)))});
 L.forEach((a,i)=>{const e=a.querySelector('strong'),o=look(s,e),t=e.innerText.trim(),y=B-o.y;word(o,r4(P*(i+.5)),F(`C${i+2}+D${i+2}+${r4(y-h(i)-hd)}`,y),'c',F(TXT('B'+(i+2),dec),t),1)});
 /* 放映 */
 const end=A.T0+(n-1)*A.STEP+A.D+120;
 for(let i=0;i<n;i++){const a=L[i],q=of(a),x=104+P*(i+.5),t0=A.T0+i*A.STEP,K=[],add=async(v,f,t)=>s.pic(s.rel('image',await s.pack.addCanvas(v,false)),{...f,x:f.x-AWAY},t+(i+1));
  const sh=await add(q.R,{x:x-q.wS/2,y:B-h(i),w:q.wS,h:h(i)},T2('钉身（放映时用的） ','Shank (used in the show) ')),he=await add(q.D,{x:x-bw/2,y:B-h(i)-hd,w:bw,h:hd},T2('钉帽（放映时用的） ','Head (used in the show) '));
  for(let t=0;t<=A.D;t+=t<240?30:60)K.push([t,A.out(t/A.D)]);K.push([A.D+10,1]);s.motion.rod(sh,t0,AWAY,h(i),K);s.motion.path(he,t0,K.map(([t,u])=>[t,AWAY,h(i)*(1-u),0]),{fade:60});s.motion.hide(sh,end+260);s.motion.hide(he,end+260);
  const e=a.querySelector('strong'),o=s.box(e.getBoundingClientRect()),f={x:o.x-10,y:o.y-4,w:o.w+20,h:o.h+8},l=look(s,e),T=await add(cv(f.w,f.h,z=>{z.font=`700 ${l.size}px ${getComputedStyle(e).fontFamily}`;z.fillStyle=l.color;z.textAlign='center';z.fillText(e.innerText.trim(),l.x-f.x,l.y-f.y+.352*l.size)}),f,T2('数字（放映时用的） ','Figure (used in the show) '));
  s.motion.path(T,t0+430,KEYS.map(z=>[z*850,AWAY,22*(1-OUT(z)),0]),{fade:380});s.motion.hide(T,end+260)}
 s.motion.fade(c.put({ax:[{gap:(P/bw-1)*100,max:plot.h},{xr:[0,plot.w],yr:[0,plot.h]}]}),end,220);return 0},
 move(s,el,id){const a=el.closest('.st-nail'),{A}=window.__steelNext.n14,go=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true};return a?go(A.T0+cssN(a,'--i')*A.STEP+120,16):el.closest('.st-nname')?go(240,18):el.closest('.st-naxis')?go(700,18):false}},
/* ---- 车轮：轮子和红辐条是一张图，转进来慢慢停下，红辐条正好指着字 ---- */
'hub-spokes':{drop:'.st-bike>i,.st-bike article u',async draw(s,css){
 const {W}=window.__steelNext.n14,e=s.root.querySelector('.st-bike'),k=cssN(e,'--k'),q=e.getBoundingClientRect(),o=s.box({left:q.left,top:q.top,width:1,height:1,right:q.left+1,bottom:q.top+1}),sq=r=>({x:o.x-r*k,y:o.y-r*k,w:2*r*k,h:2*r*k}),K=[];
 const add=async(L,b,t)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only(L,css,b,2),false)),b,t);
 for(let t=0;t<=W.SPIN;t+=t<600?30:50)K.push([t,0,0,W.TURN*(1-W.out(t/W.SPIN))]);K.push([W.SPIN+10,0,0,0]);
 s.motion.path(await add([e.querySelector('.wh'),...e.querySelectorAll('.ro')],sq(410),T2('车轮和红辐条','Wheel and red spokes')),0,K,{fade:380});s.motion.path(await add([e.querySelector('.hu')],sq(130),T2('红轴盖','Red cap')),0,[[0,0,0,0],[60,0,0,0]],{fade:380});
 for(const [i,a] of all(s,'.st-bike article').entries()){const u=a.querySelector('u'),f=s.box(u.getBoundingClientRect());s.motion.wipe(await add([u],{x:f.x,y:f.y-2,w:f.w,h:f.h+4},T2('红线 ','Red line ')+(i+1)),W.IN+i*W.STEP,260,0,a.matches('.l')?'right':'left')}return 0},
 move(s,el,id){const {W}=window.__steelNext.n14;if(el.closest('.st-bike .ce')){s.motion.path(id,260,[[0,0,0,0],[60,0,0,0]],{fade:420,text:true});return true}const a=el.closest('.st-bike article');if(!a)return false;const j=[...a.querySelectorAll('div>*')].indexOf(el);s.motion.path(id,W.IN+cssN(a,'--i')*W.STEP+120+Math.max(0,j)*80,KEYS.map(z=>[z*850,0,20*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 铝箱：箱子、影子、牌上的字走同一条线，从左边滚进来 ---- */
'case-study':{drop:'.st-trunk i,.st-tale .ln',async draw(s,css){
 const {C}=window.__steelNext.n14,K=this.K=[];for(let t=0;t<=C.D;t+=t<600?30:50)K.push([t,C.FROM*(1-C.out(t/C.D)),0,0]);K.push([C.D+10,0,0,0]);
 for(const [q,t] of [['.sh',T2('箱子的影子','Shadow of the case')],['.bx',T2('铝箱','Aluminium case')]]){const e=s.root.querySelector('.st-trunk '+q);s.motion.path(await s.piece([e],css,t,s.box(e.getBoundingClientRect())),0,K)}
 for(const [i,e] of all(s,'.st-tale .ln').entries()){const f=s.box(e.getBoundingClientRect()),b={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,T2('横线 ','Rule ')+(i+1)),C.D*.52+i*C.STEP,420)}return 0},
 move(s,el,id){const {C}=window.__steelNext.n14;if(el.closest('.st-trunk')){s.motion.path(id,0,this.K,{text:true});return true}
 const go=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true},a=el.closest('.st-tale article');if(a)return go(C.D*.52+cssN(a,'--i')*C.STEP+80+(el.matches('h3')?70:0),22);if(el.closest('.st-tale .rs'))return go(C.D*.52+3*C.STEP+120+(el.matches('p')?110:0),34);return false}}
});

/* ================= 第 72–74 页：温度计、潜水艇、抢答按钮 ================= */
/* 画布：w×h 像素，放大 m 倍，f 里按像素画 */
const CV=(w,h,f,m=2.4)=>{const v=document.createElement('canvas');v.width=Math.max(1,Math.round(w*m));v.height=Math.max(1,Math.round(h*m));const x=v.getContext('2d');x.imageSmoothingQuality='high';x.scale(v.width/w,v.height/h);f(x);return v};
/* 图表里的字要到最后才跟着图表出来，放映时先用一张小图顶着：at 毫秒开始淡入、往上走 y 像素，end 毫秒藏起来 */
const STAND=async(s,e,at,end,y=0,name=T2('字（放映时用的） ','Text (used in the show) '),all=false)=>{const l=look(s,e),o=s.box(e.getBoundingClientRect()),g=document.createRange();g.selectNodeContents(e);const r=s.box(g.getBoundingClientRect()),f={x:r.x-12,y:r.y-6,w:r.w+24,h:r.h+12},t=e.innerText.trim(),cs=getComputedStyle(e);
 const c=CV(f.w,f.h,z=>{z.font=`${cs.fontWeight} ${l.size}px ${cs.fontFamily}`;z.fillStyle=l.color;if(l.ls)z.letterSpacing=l.ls+'px';z.fillText(t,12,l.y-f.y+.352*l.size)}),id=s.pic(s.rel('image',await s.pack.addCanvas(c,false)),{...f,x:f.x-AWAY},name+t);
 s.motion.path(id,at,y?KEYS.map(k=>[k*850,AWAY,y*(1-OUT(k)),0]):[[0,AWAY,0,0],[60,AWAY,0,0]],{fade:y?380:480});s.motion.hide(id,end);return id};
Object.assign(JOBS,{
/* ---- 温度计：柱子是图表里的贴图（和一格一样宽，两边透明），几成和下面的数字由公式算 ---- */
'target-bars':{drop:'.st-thermo .ro,.st-thermo strong,.st-thermo p',skip:'.st-thermo strong,.st-thermo p,.st-thermo p span',async draw(s,css){
 const {T0}=window.__steelNext.n15,b=s.root.querySelector('.st-ward'),k=cssN(b,'--k'),L=all(s,'.st-thermo'),n=L.length,P=1712/n,yb=cssN(b,'--b'),B=yb-44*k,E=Math.min(1080,B+44*k+92*k+130),top=Math.max(0,B-(31+400*1.13)*k-190*k-90),BB=E-B,plot={x:104,y:top,w:1712,h:E-top},rows=[['',T2('现在（改这里）','Now (edit)'),T2('目标（改这里）','Goal (edit)'),T2('几成','Share'),T2('柱子','Column'),T2('圆头','Tip'),T2('垫底','Base')]],r0=17*k,side=!!L[0].querySelector('.sd');
 const num=q=>parseFloat(q.innerText.replace(/[^\d.\-−]/g,'').replace('−','-')),V=L.map(a=>[num(a.querySelector('.va')),num(a.querySelector('.go'))]),HT=i=>(31+400*Math.min(1.13,Math.max(0,V[i][0]/V[i][1])))*k;
 L.forEach((a,i)=>{const r=i+2;rows.push([a.querySelector('h3').innerText.trim().replace(/\n/g,' '),V[i][0],V[i][1],F(`B${r}/MAX(0.000001,C${r})`,V[i][0]/V[i][1]),F(`${r4(31*k-r0)}+${r4(400*k)}*MIN(1.13,MAX(0,D${r}))`,HT(i)-r0),r4(r0),r4(BB)])});
 const c=new Chart(s,HOW,b.getAttribute('aria-label'),plot,rows,{pad:40,padB:0,padT:0,edit:[1,2]}),word=WORDS(c,plot,8),at=q=>[q,2,n+1],H=plot.h,cx=side?s.box(L[0].querySelector('.pl').getBoundingClientRect()):0,dx=side?92*k:P/2,w=33.33*k,im={};
 for(const v of ['bk','rd']){const a=L.find(q=>q.matches('.rd')===(v==='rd'));if(a)im[v]=await cssPic(a.querySelector('.ro'))}
 const rod=(a,x0,W_,h,tip)=>CV(W_,h,z=>{if(tip){z.beginPath();z.arc(x0+w/2,w/2,w/2,Math.PI,0);z.lineTo(x0+w,h);z.lineTo(x0,h);z.clip()}const q=im[a.matches('.rd')?'rd':'bk'];z.drawImage(q,0,Math.floor(q.height*.6),q.width,1,x0,0,w,h)},2);
 c.bar(0,{name:[6,1],at:at(6),cats:at(0)});c.bar(0,{name:[4,1],at:at(4),cats:at(0),pics:await Promise.all(L.map(a=>c.pic(rod(a,dx-w/2,P,8,false))))});c.bar(0,{name:[5,1],at:at(5),cats:at(0),pics:await Promise.all(L.map(a=>c.pic(rod(a,dx-w/2,P,r0,true))))});
 const end=T0.AT+(n-1)*T0.STEP+Math.max(T0.D,1300)+80;
 for(const [i,a] of L.entries()){const r=i+2,t0=T0.AT+i*T0.STEP,st=a.querySelector('strong'),p=a.querySelector('p'),dec=+a.dataset.dec,un=a.dataset.un;for(const [j,e] of [[0,st],[2,p]]){const o=look(s,e),Y=E-o.y;word(o,r4((side?o.l:o.x)-plot.x),r4(Y),side?'r':'c',j?F(`${TXT('B'+r,dec)}&" / "&${TXT('C'+r,dec)}${un?`&"${/^[%％‰°]/.test(un)?'':' '}${un}"`:''}`,e.innerText.trim()):F(`TEXT(ROUND(D${r}*100,0),"0")&"%"`,e.innerText.trim()),1);await STAND(s,e,side?t0+260+j*90:t0+(j?260:500),end+260,side?24:0)}
  const h=HT(i),X=104+P*i+dx,id=s.pic(s.rel('image',await s.pack.addCanvas(rod(a,0,w,h,true),false)),{x:X-w/2-AWAY,y:B-h,w,h},T2('柱子（放映时用的） ','Column (used in the show) ')+(i+1)),K=[];for(let t=0;t<=T0.D;t+=t<300?30:60)K.push([t,T0.out(t/T0.D)]);K.push([T0.D+10,1]);s.motion.rod(id,t0,AWAY,h,K);s.motion.hide(id,end+260)}
 s.motion.fade(c.put({ax:[{gap:0,max:H},{xr:[0,plot.w],yr:[0,H]}]}),end,220);return 0},
 async last(s,css){for(const [i,a] of all(s,'.st-thermo').entries()){/* 圆球压在柱子上面 */const e=a.querySelector('.bu');s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,s.box(e.getBoundingClientRect()),2),false)),s.box(e.getBoundingClientRect()),T2('圆球 ','Bulb ')+(i+1))}},
 move(s,el,id){const a=el.closest('.st-thermo');if(!a)return false;const {T0}=window.__steelNext.n15,at=T0.AT+cssN(a,'--i')*T0.STEP;if(el.closest('.un'))s.motion.path(id,at+190,[[0,0,0,0],[60,0,0,0]],{fade:480,text:true});else s.motion.path(id,at+350,KEYS.map(z=>[z*850,0,24*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 潜水艇：艇从左边开进来，潜望镜藏在指挥塔后面跟着走，停稳了升出水面 ---- */
'above-below':{drop:'.st-sub i',async draw(s,css){
 const {S}=window.__steelNext.n15,e=s.root.querySelector('.st-sub'),k=cssN(e,'--k'),put=async(q,name)=>{const n=e.querySelector(q),b=s.box(n.getBoundingClientRect());return s.pic(s.rel('image',await s.pack.addCanvas(await s.only([n],css,b,2),false)),b,name)},x=t=>S.FROM*(1-S.out(t/S.D)),K=[],J=[];
 for(let t=0;t<=S.D;t+=t<600?30:50)K.push([t,x(t),0,0]);K.push([S.D+10,0,0,0]);for(let t=0;t<=S.UP+S.RISE;t+=t<600||t>=S.UP?30:50)J.push([t,x(t),292*k*(1-S.rise((t-S.UP)/S.RISE)),0]);J.push([S.UP+S.RISE+10,0,0,0]);
 s.motion.path(await put('.sc',T2('红色潜望镜','Red periscope')),0,J);s.motion.path(await put('.bo',T2('潜水艇','Submarine')),0,K);return 0},
 move(s,el,id){const {S}=window.__steelNext.n15,go=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true},u=el.closest('.st-seen'),d=el.closest('.st-unseen');if(u)return go(S.UP+260+[...u.children].indexOf(el)*110,26);if(d)return el.matches('span')?go(S.UP+760,20):go(S.UP+860+cssN(el.closest('article'),'--i')*100,24);return false}},
/* ---- 抢答按钮：带字母一只一张图；对的那只另有一张按下去的红按钮，到点换上 ---- */
'quiz':{drop:'.st-quiz .bz,.st-reason .ln',async draw(s,css){
 const {Q}=window.__steelNext.n15,k=cssN(s.root.querySelector('.st-quiz'),'--k');for(const [i,a] of all(s,'.st-quiz article').entries()){const at=Q.AT+i*Q.STEP,ok=a.matches('.ok'),add=async(q,dx,name)=>{const b=s.box(q.querySelector('i').getBoundingClientRect()),was=q.style.opacity;q.style.opacity=1;const v=await s.only([q],css,b,2);q.style.opacity=was;return s.pic(s.rel('image',await s.pack.addCanvas(v,false)),{...b,x:b.x-dx},name)},L='ABCD'[i],up=a.querySelector('.up'),K=d=>KEYS.map(z=>[z*760,d,56*(1-OUT(z)),0]);
  if(!ok){s.motion.path(await add(up,0,T2('按钮 ','Button ')+L),at,K(0),{fade:320});continue}
  const id=await add(up,AWAY,T2('没按的按钮（放映时用的） ','Button before it is pressed (used in the show) ')+L);s.motion.path(id,at,[...K(AWAY),[Q.PRESS-at,AWAY,0,0],[Q.PRESS-at+Q.DOWN,AWAY,11*k,0]],{fade:320});s.motion.hide(id,Q.PRESS+Q.DOWN+40);s.motion.path(await add(a.querySelector('.dn'),0,T2('按下去的红按钮 ','Red button, pressed ')+L),Q.PRESS+Q.DOWN,[[0,0,0,0],[60,0,0,0]],{fade:40})}
 const ln=s.root.querySelector('.st-reason .ln');if(ln){const f=s.box(ln.getBoundingClientRect()),b={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([ln],css,b,2),false)),b,T2('横线','Rule')),Q.PRESS+400,520)}
 return 0},
 move(s,el,id){const {Q}=window.__steelNext.n15,go=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true},a=el.closest('.st-quiz article');return a?go(Q.AT+cssN(a,'--i')*Q.STEP+240,24):el.closest('.st-reason')?go(Q.PRESS+460,28):false}}
});

/* ================= 第 75–77 页：列车、小票机、路牌 ================= */
Object.assign(JOBS,{
/* ---- 列车：一节一张图，带着车厢上的字一起从左边开进来 ---- */
'quarter-plan':{drop:'.st-car .bo,.st-rail .gw',async draw(s,css){
 const {R}=window.__steelNext.n16,K=this.K=[];for(let t=0;t<=R.D;t+=t<700?30:50)K.push([t,R.FROM*(1-R.out(t/R.D)),0,0]);K.push([R.D+10,0,0,0]);
 for(const [i,e] of all(s,'.st-rail .gw').entries()){const b=s.box(e.getBoundingClientRect());s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,T2('车厢接头 ','Joint ')+(i+1)),0,K)}
 for(const [i,e] of all(s,'.st-car .bo').entries()){const b=s.box(e.getBoundingClientRect());s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,T2('车厢 ','Car ')+(i+1)),0,K)}return 0},
 move(s,el,id){const a=el.closest('.st-car');if(!a)return false;const {R}=window.__steelNext.n16;if(el.matches('b')){s.motion.path(id,0,this.K,{text:true});return true}s.motion.path(id,R.D*.5+cssN(a,'--i')*130+(el.matches('p')?90:0),KEYS.map(z=>[z*850,0,26*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 小票：纸和纸上的字一起，一行一行往上吐；机器最后画，挡在纸前面 ---- */
'bill':{drop:'.st-receipt .bg,.st-receipt .mc,.st-receipt section i,.st-receipt strong',skip:'.st-receipt strong',async draw(s,css){
 const {P}=window.__steelNext.n16,p=s.root.querySelector('.st-receipt .pp'),HP=cssN(p,'--h'),n=all(s,'.st-receipt article').length,K=this.K=[[0,0,HP,0],[P.AT,0,HP,0]];for(let i=0;i<n+2;i++){for(const u of [.2,.45,.62,1])K.push([P.AT+(i+u)*P.LINE,0,HP-P.at((i+u)*P.LINE,HP,n),0])}K.push([P.end(n)+10,0,0,0]);
 const add=async(L,b,t)=>s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only(L,css,b,2),false)),b,t),0,K),bg=p.querySelector('.bg'),q=s.box(bg.getBoundingClientRect());await add([bg],{x:q.x,y:q.y-14,w:q.w,h:q.h+14},T2('小票的纸','Paper'));
 const l=p.querySelector(':scope>section>i'),f=s.box(l.getBoundingClientRect());await add([l],{x:f.x,y:f.y-2,w:f.w,h:f.h+4},T2('合计上面的线','Rule above the total'));return 0},
 move(s,el,id){if(!el.closest('.st-receipt'))return false;s.motion.path(id,0,this.K,{text:true});return true},
 async last(s,css){const t=s.root.querySelector('.st-receipt strong');s.motion.path(s.text(t),0,this.K,{text:true});const m=s.root.querySelector('.st-receipt .mc'),b=s.box(m.getBoundingClientRect());s.pic(s.rel('image',await s.pack.addCanvas(await s.only([m],css,b,2),false)),b,T2('小票机','Receipt printer'))}},
/* ---- 路牌：牌子、杆、底座是一张图，从地下升上来 ---- */
'dos-donts':{drop:'.st-sign i',async draw(s,css){
 const {G}=window.__steelNext.n16;for(const [i,a] of all(s,'.st-sign').entries()){const at=G.AT+i*G.STEP,K=[],sh=a.querySelector('.sh'),o=a.querySelector('.ob'),q=['.fc','.po','.fo'].map(c=>s.box(o.querySelector(c).getBoundingClientRect())),x=Math.min(...q.map(b=>b.x)),y=Math.min(...q.map(b=>b.y)),b={x,y,w:Math.max(...q.map(b=>b.x+b.w))-x,h:Math.max(...q.map(b=>b.y+b.h))-y},c=s.box(sh.getBoundingClientRect()),nm=[T2('该做的路牌','Do sign'),T2('别做的路牌','Don’t sign')][i];
  s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([sh],css,c,2),false)),c,nm+T2('的影子',' shadow')),at+G.D*.5,[[0,0,0,0],[60,0,0,0]],{fade:400});for(let t=0;t<=G.D;t+=t<450?30:50)K.push([t,0,G.FROM*(1-G.out(t/G.D)),0]);K.push([G.D+10,0,0,0]);s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([o],css,b,2),false)),b,nm),at,K)}return 0},
 move(s,el,id){const a=el.closest('.st-sign');if(!a)return false;const {G}=window.__steelNext.n16,at=G.AT+cssN(a,'--i')*G.STEP+G.D*.55,r=el.closest('article');s.motion.path(id,at+(r?120+cssN(r,'--r')*90:0),KEYS.map(z=>[z*850,0,(r?24:28)*(1-OUT(z)),0]),{fade:380,text:true});return true}}
});

/* ================= 第 78–80 页：易拉罐、地铁吊环、问号 ================= */
Object.assign(JOBS,{
/* ---- 占大头的几项：一只罐子 = 罐底、罐身、罐盖三段叠在一根柱子里，压得越扁三段一起变矮；
        放映时先是一排一样高的罐子，一只一只踩扁，停稳换成图表 ---- */
'pareto-chart':{drop:'.st-can .cn,.st-can .sh,.st-shelf .br i,.st-shelf .bt',skip:'.st-can strong,.st-shelf .bt,.st-shelf .bt em',async draw(s,css){
 const {C}=window.__steelNext.n17,b=s.root.querySelector('.st-shelf'),k=cssN(b,'--k'),L=all(s,'.st-can'),n=L.length,m=+b.dataset.m,HH=+b.dataset.h,dec=+b.dataset.dec,V=L.map(a=>+a.dataset.v),mx=Math.max(...V)||1,sum=V.reduce((x,y)=>x+y,0)||1,P=1712/n,E=cssN(b,'--b'),bw=200.9*k,top=E-HH-240,plot={x:104,y:Math.max(0,top),w:1712,h:E-Math.max(0,top)};
 const rows=[['',T2('有多少（改这里）','How many (edit)'),T2('罐子多高','Can height'),T2('罐底','Foot'),T2('罐身','Side'),T2('罐盖','Lid')]],hs=V.map(v=>HH*v/mx),ft=h=>Math.min(45*k,h*.2344),ld=h=>Math.min(96*k,h*.5);
 L.forEach((a,i)=>{const r=i+2,h=hs[i];rows.push([a.querySelector('h3').innerText.trim().replace(/\n/g,' '),V[i],F(`${r4(HH)}*B${r}/MAX(0.000001,MAX(B$2:B$${n+1}))`,h),F(`MIN(${r4(45*k)},C${r}*0.2344)`,ft(h)),F(`MAX(0,C${r}-D${r}-F${r})`,Math.max(0,h-ft(h)-ld(h))),F(`MIN(${r4(96*k)},C${r}*0.5)`,ld(h))])});
 const c=new Chart(s,HOW,b.getAttribute('aria-label'),plot,rows,{pad:48,padB:0,padT:0,edit:[0,1]}),word=WORDS(c,plot,7),at=q=>[q,2,n+1],im={},H0=plot.h;
 for(const r of ['st','rd']){const a=L.find(q=>q.matches('.rd')===(r==='rd'));if(a)im[r]=Object.fromEntries(await Promise.all(['ft','bd','ld'].map(async q=>[q,await cssPic(a.querySelector('.'+q))])))}
 const of=a=>im[a.matches('.rd')?'rd':'st'],part=(a,q,h)=>CV(bw,h,z=>z.drawImage(of(a)[q],0,0,bw,h),2),can=(a,h)=>CV(bw,h,z=>{const f=ft(h),l=ld(h),q=of(a);z.drawImage(q.bd,0,l,bw,h-l-f);z.drawImage(q.ft,0,h-f,bw,f);z.drawImage(q.ld,0,0,bw,l+.5)},2);
 for(const [col,q,h] of [[3,'ft',45*k],[4,'bd',300*k],[5,'ld',96*k]])c.bar(0,{name:[col,1],at:at(col),cats:at(0),pics:await Promise.all(L.map(a=>c.pic(part(a,q,h))))});
 L.forEach((a,i)=>{const e=a.querySelector('strong'),o=look(s,e),t=e.innerText.trim(),y=E-o.y;word(o,r4(P*(i+.5)),F(`C${i+2}+${r4(y-hs[i])}`,y),'c',F(TXT('B'+(i+2),dec),t),1)});
 /* “前几项占几成”：两段字，前一段不动，后一段是公式 */
 const bt=s.root.querySelector('.st-shelf .bt'),em=bt.querySelector('em'),g=document.createRange();g.setStart(bt.firstChild,0);g.setEnd(bt.firstChild,bt.firstChild.data.trimEnd().length);const w1=s.box(g.getBoundingClientRect()),o1={...look(s,bt)},o2=look(s,em);word(o1,r4(w1.x-104),r4(E-o1.y),'r',bt.firstChild.data.trim(),1);word(o2,r4(o2.l-104),r4(E-o2.y),'r',F(`TEXT(ROUND(SUM(B$2:B$${m+1})/MAX(0.000001,SUM(B$2:B$${n+1}))*100,0),"0")&"%"`,em.innerText.trim()),1);
 /* 放映 */
 const T1=C.HIT+(n-1)*C.STEP+C.DOWN+120,end=T1+840,show=async(v,f,t)=>s.pic(s.rel('image',await s.pack.addCanvas(v,false)),{...f,x:f.x-AWAY},t);
 for(let i=0;i<n;i++){const a=L[i],x=104+P*(i+.5)-bw/2,h=hs[i],t0=C.IN+i*50,q=a.querySelector('.sh'),sb=s.box(q.getBoundingClientRect()),nm=(i+1)+'';s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([q],css,sb,2),false)),sb,T2('影子 ','Shadow ')+nm),t0,[[0,0,0,0],[60,0,0,0]],{fade:260});
  if(!i){const id=await show(can(a,h),{x,y:E-h,w:bw,h},T2('罐子（放映时用的） ','Can (used in the show) ')+nm);s.motion.path(id,t0,[[0,AWAY,0,0],[60,AWAY,0,0]],{fade:260});s.motion.hide(id,end+260)}
  else{const hit=C.HIT+(i-1)*C.STEP,tall=await show(can(a,HH),{x,y:E-HH,w:bw,h:HH},T2('没踩的罐子（放映时用的） ','Can before it is crushed (used in the show) ')+nm),flat=await show(can(a,h),{x,y:E-h,w:bw,h},T2('踩扁的罐子（放映时用的） ','Crushed can (used in the show) ')+nm),K=[],J=[];
   s.motion.path(tall,t0,[[0,AWAY,0,0],[60,AWAY,0,0]],{fade:260});for(let t=0;t<=C.DOWN;t+=24)K.push([t,C.at(t+.01,HH,h)/HH]);K.push([C.DOWN,h/HH]);s.motion.rod(tall,hit,AWAY,HH,K);s.motion.hide(tall,hit+C.DOWN+10);for(let t=0;t<=C.BACK;t+=40)J.push([t,C.at(C.DOWN+t+.01,HH,h)/h]);J.push([C.BACK+10,1]);s.motion.rod(flat,hit+C.DOWN-10,AWAY,h,J);s.motion.hide(flat,end+260)}
  await STAND(s,a.querySelector('strong'),i?C.HIT+(i-1)*C.STEP+C.DOWN+60:C.HIT-200,end+260,20)}
 const l=s.root.querySelector('.st-shelf .br i'),f=s.box(l.getBoundingClientRect()),lb={x:f.x-2,y:f.y-2,w:f.w+4,h:f.h+4};s.motion.wipe(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([l],css,lb,2),false)),lb,T2('红括号','Red bracket')),T1,520);
 const bb=s.box(bt.getBoundingClientRect()),tb={x:bb.x-8,y:bb.y-4,w:bb.w+16,h:bb.h+8},tid=await show(CV(tb.w,tb.h,z=>{const cs=getComputedStyle(bt);z.font=`${cs.fontWeight} ${o1.size}px ${cs.fontFamily}`;const Y=o1.y-tb.y+.352*o1.size;z.fillStyle=o1.color;z.fillText(bt.firstChild.data.trim(),w1.x-tb.x,Y);z.fillStyle=o2.color;z.fillText(em.innerText.trim(),o2.l-tb.x,Y)}),tb,T2('占几成（放映时用的）','Share (used in the show)'));s.motion.path(tid,T1+240,[[0,AWAY,0,0],[60,AWAY,0,0]],{fade:480});s.motion.hide(tid,end+260);
 s.motion.fade(c.put({ax:[{gap:(P/bw-1)*100,max:H0},{xr:[0,plot.w],yr:[0,H0]}]}),end,220);return 0},
 move(s,el,id){const a=el.closest('.st-can'),{C}=window.__steelNext.n17,go=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true};return a?go(C.IN+200+cssN(a,'--i')*50,16):el.closest('.st-cname')?go(240,18):false}},
/* ---- 吊环：带子、扣、圆环是一张图，绕着横杆晃几下停住 ---- */
'journey':{drop:'.st-strap .hg',async draw(s,css){
 const {H}=window.__steelNext.n17,ry=s.box(s.root.querySelector('.st-subway').getBoundingClientRect()).y;for(const [i,a] of all(s,'.st-strap').entries()){const g=a.querySelector('.hg'),q=[...g.children].map(e=>s.box(e.getBoundingClientRect())),x=Math.min(...q.map(b=>b.x)),y=Math.min(...q.map(b=>b.y)),b={x,y,w:Math.max(...q.map(b=>b.x+b.w))-x,h:Math.max(...q.map(b=>b.y+b.h))-y},py=b.y+b.h/2-ry,K=[];
  for(let t=0;t<=H.D;t+=40){const r=H.sw(t,i),w=r*Math.PI/180;K.push([t,-py*Math.sin(w),-py*(1-Math.cos(w)),r])}K.push([H.D+10,0,0,0]);s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([g],css,b,2),false)),b,T2('吊环 ','Strap ')+(i+1)),H.AT+i*70,K,{fade:260})}return 0},
 move(s,el,id){const a=el.closest('.st-strap');if(!a)return false;const {H}=window.__steelNext.n17;s.motion.path(id,H.AT+420+cssN(a,'--i')*110+(el.matches('p')?80:0),KEYS.map(z=>[z*850,0,24*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 问号：钢管从上面落下来晃一下，红球从管口掉出来弹两下；问答一格一格出来 ---- */
'faq':{drop:'.st-query i,.st-qa .ln',async draw(s,css){
 const {I}=window.__steelNext.n17,add=async(L,b,nm,q=2)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only([].concat(L),css,b,q),false)),b,nm),hk=s.root.querySelector('.st-query .hk'),bl=s.root.querySelector('.st-query .bl'),b=s.box(bl.getBoundingClientRect()),h=s.box(hk.getBoundingClientRect()),K=[],B=[];
 for(let t=0;t<=I.BD;t+=20)B.push([t,0,I.b(t),0]);B.push([I.BD+10,0,0,0]);s.motion.path(await add(bl,b,T2('红球','Red ball')),I.BL,B,{fade:60});
 for(let t=0;t<=I.HK;t+=30)K.push([t,0,I.y(t),I.a(t)]);K.push([I.HK+10,0,0,0]);s.motion.path(await add(hk,h,T2('钢管问号','Question mark')),60,K);
 for(const [i,l] of all(s,'.st-qa .ln').entries()){const f=s.box(l.getBoundingClientRect()),q={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(await add(l,q,T2('横线 ','Rule ')+(i+1)),I.AT+i*I.STEP,420)}return 0},
 move(s,el,id){const a=el.closest('.st-qa article');if(!a)return false;const {I}=window.__steelNext.n17;s.motion.path(id,I.AT+cssN(a,'--i')*I.STEP+(el.matches('p')?160:60),KEYS.map(z=>[z*850,0,24*(1-OUT(z)),0]),{fade:380,text:true});return true}}
});

/* ================= 第 81–83 页：铆接钢条、一圈钥匙、工作证 ================= */
Object.assign(JOBS,{
/* ---- 构成：横条图，一段钢板 = 左头 + 中间 + 右头三截；百分数是副坐标轴上的标签（太窄的那段不写）；
        放映时钢板一段一段推进来，停稳换成图表 ---- */
'mix-bars':{drop:'.st-plates section,.st-plates .sh',skip:'.st-plates strong',async draw(s,css){
 const {P}=window.__steelNext.n18,box=s.root.querySelector('.st-plates'),k=cssN(box,'--k'),A=all(s,'.st-plates article'),n=A.length,R=A.map(a=>[...a.querySelectorAll('section div')]),m=R[0].length,q0=s.box(A[0].querySelector('section').getBoundingClientRect()),q1=n>1?s.box(A[1].querySelector('section').getBoundingClientRect()):null,h=q0.h,W=q0.w,G=q1?q1.y-q0.y:h*1.4,plot={x:q0.x,y:q0.y-(G-h)/2,w:W,h:G*n},cap=48*k,pt=all(s,'.st-pkey b').map(e=>e.innerText.trim());
 const V=R.map(r=>r.map(d=>+d.dataset.v)),nn=(i,j)=>{const t=R[i][j].querySelector('strong').textContent;return numOf(t)},sum=V.map((_,i)=>R[i].reduce((a,_,j)=>a+nn(i,j),0)||1),bc=j=>1+m+3*j,sc=j=>1+4*m+j,z=R[0][0].querySelector('strong'),tw=t=>{const c=document.createElement('canvas').getContext('2d'),cs=getComputedStyle(z);c.font=`${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;return c.measureText(t).width+14};
 const rows=[['',...pt.map(t=>t+T2('（改这里）',' (edit)')),...pt.flatMap(t=>[t+T2(' 左头',', left end'),t+T2(' 中间',', middle'),t+T2(' 右头',', right end')]),...pt.map(t=>t+T2(' 占比',', share'))]];
 A.forEach((a,i)=>{const r=i+2,q=[a.querySelector('h3').innerText.trim().replace(/\n/g,' ')];R[i].forEach((_,j)=>q.push(nn(i,j)));R[i].forEach((_,j)=>{const w=W*nn(i,j)/sum[i],c=Math.min(cap,w/2),S=COL(sc(j))+r;q.push(F(`MIN(${r4(cap)},${S}*${r4(W/2)})`,c),F(`MAX(0,${S}*${r4(W)}-2*${COL(bc(j))}${r})`,Math.max(0,w-2*c)),F(`${COL(bc(j))}${r}`,c))});R[i].forEach((_,j)=>q.push(F(`${COL(1+j)}${r}/MAX(0.000001,SUM($B${r}:$${COL(m)}${r}))`,nn(i,j)/sum[i])));rows.push(q)});
 const c=new Chart(s,HOW,box.getAttribute('aria-label'),plot,rows,{pad:30,edit:[0,...pt.map((_,j)=>j+1)]}),at=q=>[q,2,n+1],P3=[];
 for(let j=0;j<m;j++){const d=R[0][j],im=await Promise.all(['.l','.m','.r'].map(q=>cssPic(d.querySelector(q))));P3.push(im);const w=[cap,200,cap];for(let t=0;t<3;t++){const p=await c.pic(CV(w[t],h,g=>g.drawImage(im[t],0,0,w[t],h),2));c.bar(0,{name:[bc(j)+t,1],at:at(bc(j)+t),cats:at(0),pics:A.map(()=>p)})}}
 for(let j=0;j<m;j++){const o=look(s,(R.map(r=>r[j].querySelector('strong')).find(e=>!e.hidden)||z));c.bar(1,{name:[sc(j),1],at:at(sc(j)),cats:at(0),label:{size:parseFloat(getComputedStyle(z).fontSize),color:getComputedStyle(R[0][j].querySelector('strong')).color,bold:true,by:'v',pos:'ctr',fmt:`[<${r4(tw('8%')/W)}]"";[<${r4(Math.max(.0951,tw('88%')/W))}]0%;0%`,each:Object.fromEntries(A.map((_,i)=>[i,{dy:.026*o.size}]))}})}
 /* 放映 */
 const end=P.AT+(n-1)*P.ROW+80+(m-1)*P.STEP+P.D+480,E=u=>1-(1-u)**4;
 for(let i=0;i<n;i++){const y=q0.y+G*i,a=A[i],sh=a.querySelector('.sh'),b=s.box(sh.getBoundingClientRect()),f={x:b.x-90,y:b.y-70,w:b.w+190,h:b.h+180};s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([sh],css,f,1.4),false)),f,T2('影子 ','Shadow ')+(i+1)),P.AT+i*P.ROW+m*P.STEP,[[0,0,0,0],[60,0,0,0]],{fade:500});let x=q0.x;
  for(let j=0;j<m;j++){const w=W*V[i][j],cp=Math.min(cap,w/2),t0=P.AT+i*P.ROW+80+j*P.STEP,[l,md,r]=P3[j],K=[];if(w>.5){const id=s.pic(s.rel('image',await s.pack.addCanvas(CV(w,h,g=>{g.drawImage(md,cp-.5,0,Math.max(0,w-2*cp)+1,h);g.drawImage(l,0,0,cp,h);g.drawImage(r,w-cp,0,cp,h)},2),false)),{x:x-AWAY,y,w,h},T2('钢板（放映时用的） ','Plate (used in the show) ')+(i+1)+'-'+(j+1));for(let t=0;t<=P.D;t+=40)K.push([t,AWAY+P.DX*(1-E(t/P.D)),0,0]);K.push([P.D+10,AWAY,0,0]);s.motion.path(id,t0,K,{fade:200});s.motion.hide(id,end+260)}x+=w;const e=R[i][j].querySelector('strong');if(!e.hidden)await STAND(s,e,t0+P.D-60,end+260)}}
 const g=(G-h)/h*100;s.motion.fade(c.put({dir:'bar',ax:[{gap:g,max:W},{gap:g,max:1}]}),end,220);return 0},
 move(s,el,id){const {P}=window.__steelNext.n18,a=el.closest('.st-plates article'),q=el.closest('.st-pkey span'),go=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true};return a?go(P.AT+cssN(a,'--i')*P.ROW,20):q?go(120+[...q.parentNode.children].indexOf(q)*70,16):false}},
/* ---- 钥匙：一把一张图，绕着钥匙孔从一叠展开；钢圈后半圈垫在下面、前半圈压在上面 ---- */
'okr':{drop:'.st-bunch .ks i',async draw(s,css){
 const {K}=window.__steelNext.n18,o=s.box(s.root.querySelector('.st-bunch').getBoundingClientRect()),add=async(e,nm)=>{const b=s.box(e.getBoundingClientRect());return[s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,nm),b]},still=async(q,nm)=>s.motion.path((await add(s.root.querySelector(q),nm))[0],60,[[0,0,0,0],[60,0,0,0]],{fade:320});
 await still('.st-bunch .bk',T2('钢圈（后半圈）','Ring, back half'));const L=all(s,'.st-bunch .ky').sort((a,b)=>a.style.zIndex-b.style.zIndex);
 for(const e of L){const [id,b]=await add(e,T2('钥匙 ','Key ')+(cssN(e,'--i')+1)),a=cssN(e,'--a'),vx=b.x+b.w/2-o.x,vy=b.y+b.h/2-o.y,Q=[],at=t=>{const d=a*(K.open(t)-1),r=d*Math.PI/180;return[vx*Math.cos(r)-vy*Math.sin(r)-vx,vx*Math.sin(r)+vy*Math.cos(r)-vy,d]};Q.push([0,...at(0)],[K.AT-60,...at(0)]);for(let t=30;t<=K.D;t+=t<700?30:60)Q.push([K.AT-60+t,...at(t)]);Q.push([K.AT-50+K.D,0,0,0]);s.motion.path(id,60,Q,{fade:320})}
 await still('.st-bunch .ft',T2('钢圈（前半圈）','Ring, front half'));return 0},
 move(s,el,id){const a=el.closest('.st-bunch article');if(!a)return false;const {K}=window.__steelNext.n18;s.motion.path(id,K.AT+420+cssN(a,'--i')*110+(el.matches('p')?70:el.matches('strong')?140:0),KEYS.map(z=>[z*850,0,22*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 导演椅：椅子从右边滑进来，红椅背落到立柱上，名字再出来；有照片时相框和照片一起滑进来 ---- */
'profile':{drop:'.st-seat i,.st-seat .ph,.st-facts .ln',async draw(s,css){
 const {B}=window.__steelNext.n18,add=async(L,b,nm,q=2)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only([].concat(L),css,b,q),false)),b,nm),g=c=>s.root.querySelector('.st-seat '+c),X=[],Y=[];for(let t=0;t<=B.D;t+=30)X.push([t,B.x(t),0,0]);X.push([B.D+10,0,0,0]);for(let t=0;t<=B.BD;t+=20)Y.push([t,0,B.y(t),0]);Y.push([B.BD+10,0,0,0]);
 for(const [c,nm] of [['.ph',T2('照片','Photo')],['.fm',T2('相框','Frame')],['.bd',T2('椅子','Chair')]]){const e=g(c);if(e)s.motion.path(await add(e,s.box(e.getBoundingClientRect()),nm),B.AT,X)}
 const k=g('.bk');if(k)s.motion.path(await add(k,s.box(k.getBoundingClientRect()),T2('红椅背','Red back')),B.BK,Y);
 for(const [i,l] of all(s,'.st-facts .ln').entries()){const f=s.box(l.getBoundingClientRect()),q={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(await add(l,q,T2('横线 ','Rule ')+(i+1)),420+i*150,460)}return 0},
 move(s,el,id){if(el.closest('.st-seat')){const {B}=window.__steelNext.n18,bk=s.root.querySelector('.st-seat .bk');s.motion.path(id,(bk?B.NM:560)+(el.matches('b')?0:130),[[0,0,0,0],[60,0,0,0]],{fade:380,text:true});return true}const a=el.closest('.st-facts article');if(!a)return false;const g=el.matches('strong');s.motion.path(id,420+cssN(a,'--i')*150+(g?70:170),KEYS.map(z=>[z*850,0,(g?26:22)*(1-OUT(z)),0]),{fade:380,text:true});return true}}
});

/* ================= 第 84–86 页：门插销、闹钟、车牌 ================= */
Object.assign(JOBS,{
/* ---- 甘特图：横条图。前面一段看不见的是“从第几格开始”，后面三截是插销的左头、插杆、右头，都由公式算；
        放映时插杆从左往右插过去，停稳换成图表 ---- */
'gantt':{drop:'.st-gantt .bt i,.st-gantt .vl',async draw(s,css){
 const {D}=window.__steelNext.n19,g=s.root.querySelector('.st-gantt'),k=cssN(g,'--k'),[x0,cw,y0,G]=g.dataset.x.split(' ').map(Number),A=all(s,'.st-gantt article'),n=A.length,V=A.map(a=>[+a.dataset.a,+a.dataset.b]),h=130*k,cl=91.8*k,rw=A.map(a=>(a.matches('.no')?91.8:165)*k),W=1816-x0,p=Math.ceil(20*k)/* 影子比插销宽出来的一点，两头的图里都带着 */,N=Math.round(W/cw),plot={x:x0-p,y:y0,w:W+2*p,h:G*n},off=70*k-h/2/* 插杆的中心线比图的正中高这么多 */;
 for(const [i,l] of all(s,'.st-gantt .vl').entries()){const b=s.box(l.getBoundingClientRect()),q={x:b.x-2,y:b.y,w:b.w+4,h:b.h};s.motion.wipe(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([l],css,q,2),false)),q,T2('格子线 ','Grid line ')+(i+1)),80+i*20,620,0,'up')}
 const rows=[['',T2('从第几格（改这里）','From column (edit)'),T2('到第几格（改这里）','To column (edit)'),T2('前面空着','Offset'),T2('左头','Left end'),T2('插杆','Bar'),T2('右头','Right end')]],P=V.map(([a,b],i)=>{const w=(b-a+1)*cw,l=Math.min(cl,w/2),r=Math.min(rw[i],w-l);return[(a-1)*cw,l,Math.max(0,w-l-r),r,w]});
 /* 影子画在插销的图里，改了数会跟着走：和网页同一个框、同样的虚边，框里面不画 */
 const shade=(c,x,w)=>{const q=c.getTransform().a,R=()=>c.roundRect(x+6*k,70*k,w-4*k,20*k,10);c.save();c.beginPath();c.rect(-9999,-9999,19998,19998);R();c.clip('evenodd');c.shadowColor='rgba(18,24,34,.34)';c.shadowBlur=16*k*q;c.shadowOffsetX=9999*q;c.shadowOffsetY=10*k*q;c.translate(-9999,0);c.beginPath();R();c.fill();c.restore()};
 A.forEach((a,i)=>{const r=i+2,w=`MAX(0,(MIN(C${r},${N})-MAX(B${r},1)+1)*${r4(cw)})`;rows.push([a.querySelector('h3').innerText.trim().replace(/\n/g,' '),V[i][0],V[i][1],F(`MIN(${N},MAX(0,B${r}-1))*${r4(cw)}`,P[i][0]),F(`IF(${w}>0,MIN(${r4(cl)},${w}/2)+${p},0)`,P[i][1]+p),F(`MAX(0,${w}+${2*p}-E${r}-G${r})*(${w}>0)`,P[i][2]),F(`IF(${w}>0,MIN(${r4(rw[i])},${w}-E${r}+${p})+${p},0)`,P[i][3]+p)])});
 const c=new Chart(s,HOW,g.getAttribute('aria-label'),{...plot,y:plot.y-off},rows,{pad:Math.max(6,30-p),edit:[0,1,2]}),at=q=>[q,2,n+1],im={};for(const a of A){const t=(a.matches('.rd')?'rd':'st')+(a.matches('.no')?'n':'');a._t=t;if(!im[t])im[t]=await Promise.all(['.l','.m','.r'].map(q=>cssPic(a.querySelector(q))))}
 c.bar(0,{name:[3,1],at:at(3),cats:at(0)});for(let j=0;j<3;j++)c.bar(0,{name:[4+j,1],at:at(4+j),cats:at(0),pics:await Promise.all(A.map((a,i)=>{const w=[cl,120,rw[i]][j];return c.pic(CV(w+(j===1?0:p),h,z=>{const x=j?0:p;shade(z,j===2?w-900:j?-400:p,900);z.drawImage(im[a._t][j],x,0,w,h)},2))}))});
 /* 放映 */
 let end=0;for(const [i,a] of A.entries()){const [o,l,m,r]=P[i],y=y0+G*(i+.5)-70*k,T=D.AT+i*D.STEP,d=D.dur(m),nm=(i+1)+'',q=im[a._t],x=x0+o,add=async(f,b,t)=>s.pic(s.rel('image',await s.pack.addCanvas(CV(b.w,b.h,f,2),false)),{...b,x:b.x-AWAY},t+nm);end=Math.max(end,T+d);
  const sh=a.querySelector('.sh'),b=s.box(sh.getBoundingClientRect()),f={x:b.x-50,y:b.y-30,w:b.w+100,h:b.h+90};const sd=s.pic(s.rel('image',await s.pack.addCanvas(await s.only([sh],css,f,1.4),false)),{...f,x:f.x-AWAY},T2('影子（放映时用的） ','Shadow (used in the show) ')+nm);s.motion.path(sd,T+d,[[0,AWAY,0,0],[60,AWAY,0,0]],{fade:300});a._p={sd,T,d,y,x,l,m,r,q,add}}
 end+=360;for(const a of A){const {sd,T,d,y,x,l,m,r,q,add}=a._p;s.motion.out(sd,end,220);if(m>1){const id=await add(z=>z.drawImage(q[1],0,0,m+1,h),{x:x+l-.5,y,w:m+1,h},T2('插杆（放映时用的） ','Bar (used in the show) '));s.motion.pathWipe(id,T,AWAY,d,'left');s.motion.hide(id,end+260)}
  const a1=await add(z=>z.drawImage(q[0],0,0,l,h),{x,y,w:l,h},T2('左头（放映时用的） ','Left end (used in the show) ')),a2=await add(z=>z.drawImage(q[2],0,0,r,h),{x:x+l+m,y,w:r,h},T2('右头（放映时用的） ','Right end (used in the show) '));s.motion.path(a1,T,[[0,AWAY,0,0],[60,AWAY,0,0]],{fade:160});s.motion.hide(a1,end+260);s.motion.path(a2,T,m>1?[[0,AWAY-m,0,0],[d,AWAY,0,0],[d+20,AWAY,0,0]]:[[0,AWAY,0,0],[60,AWAY,0,0]],{fade:160});s.motion.hide(a2,end+260)}
 s.motion.fade(c.put({dir:'bar',ax:[{gap:(G-h)/h*100,max:W+2*p}]}),end,220);return 0},
 move(s,el,id){const {D}=window.__steelNext.n19,go=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true},a=el.closest('.st-gantt article');return a?go(D.AT+cssN(a,'--i')*D.STEP-120,20):el.matches('.st-gantt>b')?go(120+[...el.parentNode.querySelectorAll(':scope>b')].indexOf(el)*30,16):false}},
/* ---- 闹钟：钟身一张、三根针各一张；针从 12 点走到那个时间，铃响时整只抖一下 ---- */
'day-schedule':{drop:'.st-clock i,.st-day .ln',async draw(s,css){
 const {A}=window.__steelNext.n19,o=s.box(s.root.querySelector('.st-clock').getBoundingClientRect()),S0=A.AT+A.D-250;for(const [j,c] of ['.bd','.hh','.mm','.ss'].entries()){const e=s.root.querySelector('.st-clock '+c),b=s.box(e.getBoundingClientRect()),a=j?cssN(e,'--a')+(j===2?360:0):0,vx=b.x+b.w/2-o.x,vy=b.y+b.h/2-o.y,K=[],at=t=>{const d=a*(A.u(t-A.AT)-1)*(j?1:0)*(t<A.AT?1:1)+A.shake(t-S0),r=d*Math.PI/180;return[vx*Math.cos(r)-vy*Math.sin(r)-vx,vx*Math.sin(r)+vy*Math.cos(r)-vy,d]};
  const E=S0+A.SH;for(let t=60;t<=E;t+=t<A.AT?A.AT-60:t<S0?(j?40:S0-A.AT):15)K.push([t-60,...at(t)]);K.push([E-50,0,0,0]);s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,j?3:2),false)),b,[T2('闹钟','Alarm clock'),T2('时针','Hour hand'),T2('分针','Minute hand'),T2('红针','Red hand')][j]),60,K,{fade:300})}
 for(const [i,l] of all(s,'.st-day .ln').entries()){if(!i)continue;const f=s.box(l.getBoundingClientRect()),q={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([l],css,q,2),false)),q,T2('横线 ','Rule ')+i),420+i*110,420)}return 0},
 move(s,el,id){const a=el.closest('.st-day article');if(!a)return false;s.motion.path(id,420+cssN(a,'--i')*110+(el.matches('strong')?50:el.matches('p')?190:130),KEYS.map(z=>[z*850,0,22*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 车牌：一块一张图，标志和名字跟着牌子一起落到位 ---- */
'logo-wall':{drop:'.st-wall article>i,.st-wall img',async draw(s,css){
 const {L}=window.__steelNext.n19;for(const [i,a] of all(s,'.st-wall article').entries()){const e=a.querySelector('i'),m=a.querySelector('img'),b=s.box(e.getBoundingClientRect());s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only(m?[e,m]:[e],css,b,2),false)),b,T2('车牌 ','Plate ')+(i+1),m?m.alt:''),L.AT+cssN(a,'--i')*L.STEP,KEYS.map(z=>[z*850,0,-46*(1-OUT(z)),0]),{fade:380})}return 0},
 move(s,el,id){const a=el.closest('.st-wall article');if(!a)return false;const {L}=window.__steelNext.n19;s.motion.path(id,L.AT+cssN(a,'--i')*L.STEP,KEYS.map(z=>[z*850,0,-46*(1-OUT(z)),0]),{fade:380,text:true});return true}}
});
/* ================= 第 87–89 页：飞镖盘、人字梯、酒店钥匙 ================= */
Object.assign(JOBS,{
/* ---- 飞镖：从左上角直着飞进红心，扎住以后抖几下 ---- */
'focus-rings':{drop:'.st-focus .bd,.st-focus .da,.st-focus .ln',async draw(s,css){
 const {F:Q}=window.__steelNext.n20,add=async(e,b,nm)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,nm),bd=s.root.querySelector('.st-focus .bd'),da=s.root.querySelector('.st-focus .da'),b=s.box(bd.getBoundingClientRect()),cx=b.x+b.w/2,cy=b.y+b.h/2;
 s.motion.path(await add(bd,b,T2('飞镖盘','Dartboard')),60,[[0,0,0,0],[60,0,0,0]],{fade:460});
 for(const [i,l] of all(s,'.st-focus .ln').entries()){const p=l.querySelector('polyline:not(.u)').getAttribute('points').split(' ').map(q=>q.split(',').map(Number)),X=p.map(q=>q[0]),Y=p.map(q=>q[1]),f={x:Math.min(...X)-16,y:Math.min(...Y)-16,w:Math.max(...X)-Math.min(...X)+32,h:Math.max(...Y)-Math.min(...Y)+32};s.motion.wipe(await add(l,f,T2('引线 ','Call-out ')+(i+1)),Q.LN+i*170+f.x/1920*900,f.w/1920*900)}
 const e=s.box(da.getBoundingClientRect()),f={x:e.x-30,y:e.y-20,w:e.w+80,h:e.h+90},vx=f.x+f.w/2-cx,vy=f.y+f.h/2-cy,K=[[0,Q.DX,Q.DY,0],[Q.FLY,0,0,0]];for(let t=20;t<=Q.D;t+=20){const d=Q.sh(t),r=d*Math.PI/180;K.push([Q.FLY+t,vx*Math.cos(r)-vy*Math.sin(r)-vx,vx*Math.sin(r)+vy*Math.cos(r)-vy,d]);if(t>=840)break}K.push([Q.FLY+Q.D+10,0,0,0]);s.motion.path(await add(da,f,T2('飞镖','Dart')),Q.AT,K,{fade:60});return 0},
 move(s,el,id){const a=el.closest('.st-focus article');if(!a)return false;const {F:Q}=window.__steelNext.n20;s.motion.path(id,Q.LN+280+cssN(a,'--i')*170+[...a.children].indexOf(el)*70,KEYS.map(z=>[z*850,0,22*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 梯子：架子先立起来，踏板从最低一级开始一块一块落上去 ---- */
'maturity-levels':{drop:'.st-aframe .fr,.st-aframe .sp,.st-aframe .ln',async draw(s,css){
 const {L}=window.__steelNext.n20,add=async(e,b,nm)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,nm),fr=s.root.querySelector('.st-aframe .fr'),k=cssN(s.root.querySelector('.st-aframe'),'--k');
 s.motion.path(await add(fr,s.box(fr.getBoundingClientRect()),T2('梯子','Ladder')),40,KEYS.map(z=>[z*850,0,60*(1-OUT(z)),0]),{fade:620});
 for(const [i,e] of all(s,'.st-aframe .sp').entries()){const b=s.box(e.getBoundingClientRect()),f={x:b.x,y:b.y-40*k,w:b.w,h:80*k},K=[];for(let t=0;t<=L.D;t+=30)K.push([t,0,-90*(1-Math.min(1,t/L.D))**3,0]);K.push([L.D+10,0,0,0]);s.motion.path(await add(e,f,T2('踏板 ','Tread ')+(i+1)),L.AT+260+i*L.STEP,K,{fade:160})}
 for(const [i,l] of all(s,'.st-aframe .ln').entries()){const f=s.box(l.getBoundingClientRect()),q={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(await add(l,q,T2('横线 ','Rule ')+(i+1)),L.AT+420+i*L.STEP,420)}return 0},
 move(s,el,id){const a=el.closest('.st-aframe article');if(!a)return false;const {L}=window.__steelNext.n20,p=el.matches('p');s.motion.path(id,L.AT+420+cssN(a,'--i')*L.STEP+(el.matches('em')?60:p?170:110),KEYS.map(z=>[z*850,0,(p?16:20)*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 酒店钥匙：一串东西一起落下来，牌子晃两下，钥匙从牌子后面荡出来 ---- */
'event-info':{drop:'.st-hotel>i,.st-when .ln',async draw(s,css){
 const {H}=window.__steelNext.n20,box=s.root.querySelector('.st-hotel'),k=cssN(box,'--k'),o=s.box(box.getBoundingClientRect()),py=o.y-78*k,go=async(q,nm,ang,rest)=>{const e=s.root.querySelector(q),b=s.box(e.getBoundingClientRect()),f={x:b.x-4,y:b.y-4,w:b.w+8,h:b.h+8},id=s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,f,2),false)),f,nm),vx=f.x+f.w/2-o.x,vy=f.y+f.h/2-py,K=[];
   for(let t=0;t<=H.D;t+=30){const d=ang?ang(t)-rest:0,r=d*Math.PI/180;K.push([t,vx*Math.cos(r)-vy*Math.sin(r)-vx,H.y(t)+vx*Math.sin(r)+vy*Math.cos(r)-vy,d])}K.push([H.D+10,0,0,0]);s.motion.path(id,H.AT,K)};
 await go('.st-hotel .rg:not(.ft)',T2('钢圈（后面）','Ring, behind'));await go('.st-hotel .ky',T2('钥匙','Key'),H.key,42);await go('.st-hotel .tg',T2('钥匙牌','Key tag'),H.tag,0);await go('.st-hotel .ft',T2('钢圈（前面）','Ring, in front'));
 for(const [i,l] of all(s,'.st-when .ln').entries()){const f=s.box(l.getBoundingClientRect()),q={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([l],css,q,2),false)),q,T2('横线 ','Rule ')+(i+1)),480+i*140,460)}return 0},
 move(s,el,id){const t=el.closest('.st-hotel .tx');if(t){s.motion.path(id,1050+[...t.children].indexOf(el)*120,[[0,0,0,0],[60,0,0,0]],{fade:360,text:true});return true}const a=el.closest('.st-when article');if(!a)return false;const g=el.matches('span');s.motion.path(id,480+cssN(a,'--i')*140+(g?70:130),KEYS.map(z=>[z*850,0,(g?20:22)*(1-OUT(z)),0]),{fade:380,text:true});return true}}
});
/* ================= 第 90–92 页：绞肉机、笔记本电脑、长尾夹 ================= */
Object.assign(JOBS,{
/* ---- 绞肉机：线从上面流进料斗，机器抖一阵，红线从孔里出来 ---- */
'input-output':{drop:'.st-mill .gr,.st-mill svg',async draw(s,css){
 const {G}=window.__steelNext.n21,add=async(e,b,nm)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,nm),g=s.root.querySelector('.st-mill .gr'),b=s.box(g.getBoundingClientRect()),I=all(s,'.st-mill .in'),go=G.IN+I.length*G.STEP+260,to=getComputedStyle(g).transformOrigin.split(' ').map(parseFloat),vx=b.w/2-to[0],vy=b.h/2-to[1],K=[];
 for(let t=0;t<=560;t+=40)K.push([t,0,40*(1-OUT(t/560)),0]);K.push([go-40-1,0,0,0]);for(let t=0;t<=G.D;t+=30){const d=G.sh(t),r=d*Math.PI/180;K.push([go-40+t,vx*Math.cos(r)-vy*Math.sin(r)-vx,vx*Math.sin(r)+vy*Math.cos(r)-vy,d])}K.push([go-40+G.D+10,0,0,0]);
 const lineBox=l=>{const L=[...l.querySelectorAll('path')].map(p=>p.getBBox()),x=Math.min(...L.map(q=>q.x))-6,y=Math.min(...L.map(q=>q.y))-6;return{x,y,w:Math.max(...L.map(q=>q.x+q.width))+6-x,h:Math.max(...L.map(q=>q.y+q.height))+6-y}};
 for(const [i,l] of I.entries()){const f=lineBox(l),D=G.LN*2.2;s.motion.wipe(await add(l,f,T2('放进去的线 ','Line in ')+(i+1)),G.IN+i*G.STEP-120+f.y/1080*D,f.h/1080*D,0,'up')}
 s.motion.path(await add(g,b,T2('绞肉机','Grinder')),40,K,{fade:560});
 for(const [i,l] of all(s,'.st-mill .ot').entries()){const f=lineBox(l);s.motion.wipe(await add(l,f,T2('出来的线 ','Line out ')+(i+1)),go+60+i*110+f.x/1920*900,f.w/1920*900)}return 0},
 move(s,el,id){const {G}=window.__steelNext.n21,R=s.root,go=G.IN+R.querySelectorAll('.st-mill .in').length*G.STEP+260,up=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true};if(el.matches('.st-mill b'))return up(G.IN+[...R.querySelectorAll('.st-mill b')].indexOf(el)*G.STEP-120,-20);if(el.matches('.st-mill>span'))return up(go+300,18);const a=el.closest('.st-mill article');return a?up(go+480+cssN(a,'--i')*110+[...a.children].indexOf(el)*80,22):false}},
/* ---- 电脑：先亮出机器，屏幕再点亮；屏幕里是一整张图，垫在电脑下面，从镂空的屏幕里露出来 ---- */
'screenshot':{drop:'.st-lap .bd,.st-lap .sc,.st-perks .ln',async draw(s,css){
 const {A}=window.__steelNext.n21,add=async(e,b,nm)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,nm),at=async(q,nm,t,d)=>{const e=s.root.querySelector(q);s.motion.path(await add(e,s.box(e.getBoundingClientRect()),nm),t,[[0,0,0,0],[60,0,0,0]],{fade:d})};
 await at('.st-lap .sc',T2('屏幕里的画面','Screen'),A.SC,620);await at('.st-lap .bd',T2('电脑','Laptop'),A.BD,560);
 for(const [i,l] of all(s,'.st-perks .ln').entries()){const f=s.box(l.getBoundingClientRect()),q={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(await add(l,q,T2('横线 ','Rule ')+(i+1)),A.ROW+i*150,460)}return 0},
 move(s,el,id){const a=el.closest('.st-perks article');if(!a)return false;const {A}=window.__steelNext.n21,p=el.matches('p');s.motion.path(id,A.ROW+cssN(a,'--i')*150+(p?160:80),KEYS.map(z=>[z*850,0,(p?18:22)*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 钢夹板：板子一块一块从下面推上来，夹子落到板子上沿，咬一下 ---- */
'action-items':{drop:'.st-clips i',async draw(s,css){
 const {C}=window.__steelNext.n21,add=async(L,b,nm)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only(L,css,b,2),false)),b,nm),K=[];for(let t=0;t<=C.UP;t+=30)K.push([t,0,C.y(t),0]);K.push([C.UP+10,0,0,0]);this.K=K;
 for(const [i,a] of all(s,'.st-clips article').entries()){const f=s.box(a.querySelector('.pp').getBoundingClientRect());s.motion.path(await add([a.querySelector('.pp'),a.querySelector('.rl')],f,T2('夹板 ','Board ')+(i+1)),C.AT+i*C.STEP,K,{fade:260})}
 for(const [i,a] of all(s,'.st-clips article').entries()){const c=a.querySelector('.cp'),b=s.box(c.getBoundingClientRect()),Q=[];for(let t=0;t<190;t+=19)Q.push([t,0,C.cy(t),0]);Q.push([190,0,0,0],[230,0,-7,0],[290,0,3,0],[370,0,0,0]);s.motion.path(await add([c],b,T2('夹子 ','Clip ')+(i+1)),C.AT+i*C.STEP+C.CP,Q,{fade:110})}return 0},
 move(s,el,id){const a=el.closest('.st-clips article');if(!a)return false;const {C}=window.__steelNext.n21;s.motion.path(id,C.AT+cssN(a,'--i')*C.STEP,this.K,{fade:260,text:true});return true}}
});
/* ================= 第 93–95 页：钢台历、钢桥、机器铭牌 ================= */
Object.assign(JOBS,{
/* ---- 台历：整页日子和钢板合成一张图（日子是程序按年月排的）；红磁扣一颗一张，啪地吸上去 ---- */
'calendar':{drop:'.st-month,.st-dates .ln',skip:'.st-month strong,.st-month b,.st-month em',async draw(s,css){
 const {M}=window.__steelNext.n22,R=s.root,add=async(L,b,nm)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only(L,css,b,2),false)),b,nm),b=s.box(R.querySelector('.st-month .bd').getBoundingClientRect());
 s.motion.path(await add([R.querySelector('.st-month .pg')],b,T2('台历','Calendar')),40,KEYS.map(z=>[z*850,0,50*(1-OUT(z)),0]),{fade:620});
 for(const q of all(s,'.st-month .mg')){const i=q.querySelector('i'),f=s.box(i.getBoundingClientRect()),K=[];for(let t=0;t<=M.D;t+=20)K.push([t,0,M.y(t),0]);K.push([M.D+10,0,0,0]);s.motion.path(await add([q],f,T2('磁扣 ','Magnet ')+q.querySelector('em').textContent),M.AT+cssN(q,'--i')*M.STEP,K,{fade:90})}
 for(const [i,l] of all(s,'.st-dates .ln').entries()){const f=s.box(l.getBoundingClientRect()),q={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(await add([l],q,T2('横线 ','Rule ')+(i+1)),M.AT+60+i*M.STEP,420)}return 0},
 move(s,el,id){const a=el.closest('.st-dates article');if(!a)return false;const {M}=window.__steelNext.n22;s.motion.path(id,M.AT+120+cssN(a,'--i')*M.STEP+[...a.querySelectorAll('strong,small,h3,p')].indexOf(el)*55,KEYS.map(z=>[z*850,0,20*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 桥：桥墩先升起来，一段一段推出去，红的那段从上面放下来、停在半空 ---- */
'gap-bridge':{drop:'.st-truss>i',async draw(s,css){
 const {B}=window.__steelNext.n22,add=async(e,nm)=>{const b=s.box(e.getBoundingClientRect()),f={x:b.x,y:b.y,w:b.w,h:Math.min(b.h,1080-b.y)};return s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,f,2),false)),f,nm)},A=all(s,'.st-truss .sp'),k=A.findIndex(q=>q.matches('.rd')),st=A.filter(q=>!q.matches('.rd')),E=u=>1-(1-Math.min(1,u))**3;
 for(const [i,q] of all(s,'.st-truss .pr').entries())s.motion.path(await add(q,T2('桥墩 ','Pier ')+(i+1)),20,KEYS.map(z=>[z*850,0,120*(1-OUT(z)),0]),{fade:620});
 for(const [i,q] of st.entries()){const dx=(A.indexOf(q)<k?-1:1)*180,K=[];for(let t=0;t<=B.D;t+=40)K.push([t,dx*(1-E(t/B.D)),0,0]);K.push([B.D+10,0,0,0]);s.motion.path(await add(q,T2('桥段 ','Span ')+(A.indexOf(q)+1)),B.AT+i*B.STEP,K,{fade:260})}
 const K=[];for(let t=0;t<=B.DR;t+=40)K.push([t,0,B.rd(t),0]);K.push([B.DR+10,0,0,0]);s.motion.path(await add(A[k],T2('还没补上的一段','The missing span')),B.AT+st.length*B.STEP+160,K,{fade:260});return 0},
 move(s,el,id){const {B}=window.__steelNext.n22,A=all(s,'.st-truss .sp'),J=all(s,'.st-truss article'),st=A.filter(q=>!q.matches('.rd')),up=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true},e=el.closest('.st-truss .ed'),a=el.closest('.st-truss article');if(e)return up((cssN(e,'--j')?B.AT+st.length*B.STEP+780:260)+[...e.children].indexOf(el)*70,24);if(!a)return false;const at=a.matches('.rd')?B.AT+st.length*B.STEP+580:B.AT+st.indexOf(A[J.indexOf(a)])*B.STEP+340;return up(at+[...a.children].indexOf(el)*80,20)}},
/* ---- 铭牌：牌子升上来，内容一行一行出来 ---- */
'fact-sheet':{drop:'.st-spec i',async draw(s,css){
 const {P}=window.__steelNext.n22,add=async(e,b,nm)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,nm),p=s.root.querySelector('.st-spec .bd');
 s.motion.path(await add(p,s.box(p.getBoundingClientRect()),T2('铭牌','Plate')),40,KEYS.map(z=>[z*850,0,70*(1-OUT(z)),0]),{fade:640});
 for(const [n,l] of all(s,'.st-spec .ln').entries()){const a=l.closest('article'),r=cssN(a,'--r'),f=s.box(l.getBoundingClientRect()),q={x:f.x,y:f.y-2,w:f.w,h:f.h+4};s.motion.wipe(await add(l,q,T2('横线 ','Rule ')+(n+1)),P.AT+r*P.ROW+(cssN(a,'--i')>r?140:0),420)}return 0},
 move(s,el,id){const {P}=window.__steelNext.n22,h=el.closest('.st-spec header'),a=el.closest('.st-spec article'),up=(at,y)=>{s.motion.path(id,at,KEYS.map(z=>[z*850,0,y*(1-OUT(z)),0]),{fade:380,text:true});return true};if(h)return up(340+[...h.children].indexOf(el)*90,20);if(!a)return false;const r=cssN(a,'--r');return up(P.AT+r*P.ROW+(cssN(a,'--i')>r?140:0)+(el.matches('span')?60:120),18)}}
});
/* ================= 第 96–99 页：对话气泡、两口锅、钢数字、玫瑰 ================= */
Object.assign(JOBS,{
/* ---- 气泡：绕着尖角立起来，字随后显出来 ---- */
'testimonials':{drop:'.st-says i',async draw(s,css){
 const {S}=window.__steelNext.n23;
 for(const [i,a] of all(s,'.st-says article').entries()){const e=a.querySelector('i'),b=s.box(e.getBoundingClientRect()),px=b.x+b.w*.12,py=b.y+b.h,vx=b.x+b.w/2-px,vy=b.y+b.h/2-py,K=[];for(let t=0;t<=S.D;t+=30){const d=S.a(t),r=d*Math.PI/180;K.push([t,vx*Math.cos(r)-vy*Math.sin(r)-vx,S.y(t)+vx*Math.sin(r)+vy*Math.cos(r)-vy,d])}K.push([S.D+10,0,0,0]);
  s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,T2('气泡 ','Bubble ')+(i+1)),S.AT+i*S.STEP,K,{fade:200})}return 0},
 move(s,el,id){const a=el.closest('.st-says article');if(!a)return false;const {S}=window.__steelNext.n23,at=S.AT+cssN(a,'--i')*S.STEP;if(el.matches('h3')){s.motion.path(id,at+300,[[0,0,0,0],[60,0,0,0]],{fade:380,text:true});return true}s.motion.path(id,at+460+(el.matches('span')?70:0),KEYS.map(z=>[z*850,0,14*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 两口锅：大锅砸下来，小锅跟着跳一下 ---- */
'scale-up':{drop:'.st-pots .pt',async draw(s,css){
 const {P}=window.__steelNext.n23,add=async(q,nm)=>{const e=s.root.querySelector(q),b=s.box(e.getBoundingClientRect());return s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,2),false)),b,nm)},E=u=>1-(1-Math.min(1,u))**3,K=[],Q=[],h=P.BIG+400-P.SM;for(let t=0;t<=420;t+=30)K.push([t,0,36*(1-E(t/420)),0]);K.push([h-1,0,0,0]);for(let t=30;t<=330;t+=30)K.push([h+t,0,P.hop(t),0]);K.push([h+350,0,0,0]);
 s.motion.path(await add('.st-pots .pt.st',T2('小锅','Small pot')),P.SM,K,{fade:320});for(let t=0;t<=P.D;t+=30)Q.push([t,0,P.y(t),0]);Q.push([P.D+10,0,0,0]);s.motion.path(await add('.st-pots .pt.rd',T2('大锅','Big pot')),P.BIG,Q);return 0},
 move(s,el,id){const a=el.closest('.st-pots .a'),b=el.closest('.st-pots .b');if(!a&&!b)return false;const {P}=window.__steelNext.n23,j=[...(a||b).children].indexOf(el);s.motion.path(id,a?P.SM+180+j*80:P.BIG+560+j*110,KEYS.map(z=>[z*850,0,(a?20:22)*(1-OUT(z)),0]),{fade:380,text:true});return true}},
/* ---- 章节数字：别的章淡淡地站好；这一章的两个数字落到地上，倒影从下面迎上来 ---- */
'chapter':{drop:'.st-chap i,.st-floor',async draw(s,css){
 const {D}=window.__steelNext.n23,add=async(L,b,nm,q=2)=>s.pic(s.rel('image',await s.pack.addCanvas(await s.only([].concat(L),css,b,q),false)),b,nm),R=s.root,on=R.querySelector('.st-chap.on'),off=all(s,'.st-chap.off'),few=!off.length,at0=few?D.AT:D.ON,still=[[0,0,0,0],[60,0,0,0]],fl=R.querySelector('.st-floor'),uni=L=>{const Q=L.map(e=>s.box(e.getBoundingClientRect())),x=Math.min(...Q.map(q=>q.x)),y=Math.min(...Q.map(q=>q.y));return{x,y,w:Math.max(...Q.map(q=>q.x+q.w))-x,h:Math.max(...Q.map(q=>q.y+q.h))-y}};
 s.motion.path(await add(fl,s.box(fl.getBoundingClientRect()),T2('地面的光','Light on the floor')),at0+360,still,{fade:620});
 for(const [i,c] of off.entries()){const L=[...c.querySelectorAll('i')];s.motion.path(await add(L,uni(L),T2('别的章 ','Other chapter ')+(i+1)),D.AT+i*D.OFF,still,{fade:420})}
 for(const e of on.querySelectorAll('i')){const j=cssN(e,'--j'),rf=e.matches('.rf'),K=[];for(let t=0;t<=D.D;t+=20)K.push([t,0,(rf?1:-1)*D.y(t,few?1000:190),0]);K.push([D.D+10,0,0,0]);s.motion.path(await add(e,s.box(e.getBoundingClientRect()),(rf?T2('倒影 ','Reflection '):T2('数字 ','Digit '))+(j+1)),at0+j*D.STEP,K,few?{}:{fade:150})}return 0},
 move(s,el,id){const {D}=window.__steelNext.n23,few=!s.root.querySelector('.st-chap.off'),at0=few?D.AT:D.ON;if(el.matches('.st-chn')){const i=all(s,'.st-chn').indexOf(el);s.motion.path(id,at0+620+i*80,KEYS.map(z=>[z*850,0,18*(1-OUT(z)),0]),{fade:380,text:true});return true}
 const a=el.closest('.st-sect');if(!a)return false;const j=[...a.children].indexOf(el);s.motion.path(id,(few?560:160)+j*170,KEYS.map(z=>[z*850,0,(j?24:40)*(1-OUT(z)),0]),{fade:480,text:true});return true}},
/* ---- 玫瑰：从下面长上来，左右晃两下停住；图片只留画面里的部分 ---- */
'thanks':{drop:'.st-rose i',async draw(s,css){
 const {R}=window.__steelNext.n23,e=s.root.querySelector('.st-rose i'),b=s.box(e.getBoundingClientRect()),px=b.x+b.w*.40,py=b.y+b.h*.92,vx=b.x+b.w/2-px,vy=b.y+b.h/2-py,K=[];for(let t=0;t<=R.D;t+=40){const d=R.a(t),r=d*Math.PI/180;K.push([t,vx*Math.cos(r)-vy*Math.sin(r)-vx,R.y(t)+vx*Math.sin(r)+vy*Math.cos(r)-vy,d])}K.push([R.D+10,0,0,0]);
 s.motion.path(s.pic(s.rel('image',await s.pack.addCanvas(await s.only([e],css,b,1.6),false)),b,T2('玫瑰','Rose')),R.AT,K);return 0},
 move(s,el,id){const a=el.closest('.st-bow');if(!a)return false;const j=[...a.children].indexOf(el);s.motion.path(id,420+j*220,KEYS.map(z=>[z*850,0,(j?26:60)*(1-OUT(z)),0]),{fade:500,text:true});return true}}
});
function workbook(rows){const ss=[],si=s=>{let i=ss.indexOf(s);if(i<0)i=ss.push(s)-1;return i};
 const one=(v,j,i)=>v==null?'':typeof v==='object'?`<c r="${col(j)}${i+1}"${v.t?` t="${v.t}"`:''}><f>${esc(v.f)}</f><v>${esc(v.v)}</v></c>`:typeof v==='number'?`<c r="${col(j)}${i+1}"><v>${v}</v></c>`:`<c r="${col(j)}${i+1}" t="s"><v>${si(v)}</v></c>`;
 const body=rows.map((r,i)=>`<row r="${i+1}">${r.map((v,j)=>one(v,j,i).replace("<c ",!(rows.edit||[0,1]).includes(j)?'<c s="1" ':"<c ")).join('')}</row>`).join(''),M='http://schemas.openxmlformats.org/spreadsheetml/2006/main',wide=Math.max(...rows.map(r=>r.length))-1;
 return zip([['[Content_Types].xml',HEAD+`<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${CT}spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="${CT}spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="${CT}spreadsheetml.styles+xml"/><Override PartName="/xl/sharedStrings.xml" ContentType="${CT}spreadsheetml.sharedStrings+xml"/></Types>`],
 ['_rels/.rels',HEAD+`<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="${REL}officeDocument" Target="xl/workbook.xml"/></Relationships>`],
 ['xl/workbook.xml',HEAD+`<workbook xmlns="${M}" xmlns:r="${REL.slice(0,-1)}"><sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>`],
 ['xl/_rels/workbook.xml.rels',HEAD+`<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="${REL}worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="${REL}styles" Target="styles.xml"/><Relationship Id="rId3" Type="${REL}sharedStrings" Target="sharedStrings.xml"/></Relationships>`],
 ['xl/worksheets/sheet1.xml',HEAD+`<worksheet xmlns="${M}"><dimension ref="A1:${col(wide)}${rows.length}"/><cols>${Array.from({length:wide+1},(_,j)=>`<col min="${j+1}" max="${j+1}" width="${j?(rows.edit||[0,1]).includes(j)?26:11:14}" customWidth="1"/>`).join('')}</cols><sheetData>${body}</sheetData></worksheet>`],
 ['xl/styles.xml',HEAD+`<styleSheet xmlns="${M}"><fonts count="2"><font><sz val="11"/><name val="微软雅黑"/></font><font><sz val="11"/><color rgb="FFB0B6BD"/><name val="微软雅黑"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/></cellXfs><cellStyles count="1"><cellStyle name="常规" xfId="0" builtinId="0"/></cellStyles></styleSheet>`],
 ['xl/sharedStrings.xml',HEAD+`<sst xmlns="${M}" count="${ss.length}" uniqueCount="${ss.length}">${ss.map(s=>`<si><t>${esc(s)}</t></si>`).join('')}</sst>`]])}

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


const COLORS={dk1:'#12171D',lt1:'#FFFFFF',dk2:'#4C5661',lt2:'#EDF0F4',accent1:'#E82323',accent2:'#8C959F',accent3:'#12171D',accent4:'#C9CED4',accent5:'#B9BFC6',accent6:'#5E6873',hlink:'#E82323',folHlink:'#8C959F'};
/* ---------- 整个文件 ---------- */
/* 不用 canvas.toBlob：浏览器要等空闲了才压图，一张白等半秒，一百页要多等几分钟 */
async function toBlob(c,t,q){const u=c.toDataURL(t,q);if(u.length<20)throw Error('图片太大，浏览器画不出来');return (await fetch(u)).blob()}
class Pack{
 constructor(){this.media=new Map();this.files=[];this.charts=0;this.ext=new Set()}
 /* 同一张图只存一份 */
 async add(blob){const b=new Uint8Array(await blob.arrayBuffer()),key=[...new Uint8Array(await crypto.subtle.digest('SHA-1',b))].join();if(this.media.has(key))return this.media.get(key);const ext=blob.type==='image/png'?'png':'jpeg',name=`image${++this.count||(this.count=1)}.${ext}`;this.ext.add(ext);this.files.push(['ppt/media/'+name,b]);this.media.set(key,'../media/'+name);return '../media/'+name}
 async addCanvas(c,solid,q=.9){return this.add(solid?await toBlob(c,'image/jpeg',q):await toBlob(c,'image/png'))}
 film(key,bytes){const k='film:'+key;if(this.media.has(k))return this.media.get(k);const name=`film${++this.films||(this.films=1)}.mp4`;this.ext.add('mp4');this.files.push(['ppt/media/'+name,bytes]);this.media.set(k,'../media/'+name);return '../media/'+name}
 addChart(x,media,rows){const n=++this.charts;this.files.push([`ppt/charts/chart${n}.xml`,x],[`ppt/charts/_rels/chart${n}.xml.rels`,rels([['rId1','package',`../embeddings/chart${n}.xlsx`],...media.map((m,i)=>['rId'+(i+2),'image',m])])],[`ppt/embeddings/chart${n}.xlsx`,workbook(rows)]);return n}
}
const CUT='<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"><mc:Choice xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" Requires="p14"><p:transition spd="fast" p14:dur="10"><p:fade/></p:transition></mc:Choice><mc:Fallback><p:transition spd="fast"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>';
const rels=l=>HEAD+`<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">${l.map(([id,t,to])=>`<Relationship Id="${id}" Type="${/^http/.test(t)?t:REL+t}" Target="${to}"/>`).join('')}</Relationships>`;
const TREE='<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>';
function theme(t){const c=(k,v)=>`<a:${k}><a:srgbClr val="${v.replace('#','').toUpperCase()}"/></a:${k}>`,f=(l,e)=>`<a:latin typeface="${l}"/><a:ea typeface="${e}"/><a:cs typeface=""/>`,g='<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>',ln=w=>`<a:ln w="${w}">${g}</a:ln>`,ef='<a:effectStyle><a:effectLst/></a:effectStyle>';
 return HEAD+`<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="${esc(t.name)}"><a:themeElements><a:clrScheme name="${esc(t.name)}">${['dk1','lt1','dk2','lt2','accent1','accent2','accent3','accent4','accent5','accent6','hlink','folHlink'].map(k=>c(k,t.colors[k])).join('')}</a:clrScheme><a:fontScheme name="${esc(t.name)}"><a:majorFont>${f(t.fonts.headLatin,t.fonts.head)}</a:majorFont><a:minorFont>${f(t.fonts.bodyLatin,t.fonts.body)}</a:minorFont></a:fontScheme><a:fmtScheme name="Office"><a:fillStyleLst>${g.repeat(3)}</a:fillStyleLst><a:lnStyleLst>${ln(6350)}${ln(12700)}${ln(19050)}</a:lnStyleLst><a:effectStyleLst>${ef.repeat(3)}</a:effectStyleLst><a:bgFillStyleLst>${g.repeat(3)}</a:bgFillStyleLst></a:fmtScheme></a:themeElements></a:theme>`}
window.buildPPTX=async function({slides,meta,progress=()=>{}}){
 await document.fonts.ready;const t={name:'Steel',colors:COLORS,fonts:{head:FONT.heiB,headLatin:FONT.dinB,body:FONT.hei,bodyLatin:FONT.din}};scheme={};
 const M={accent1:'accent1',accent2:'accent2',accent3:'accent3',accent4:'accent4',accent5:'accent5',accent6:'accent6',lt2:'bg2',dk2:'tx2',lt1:'bg1',dk1:'tx1'};for(const k in M)scheme[t.colors[k].replace('#','').toUpperCase()]=M[k];delete scheme.FFFFFF;
 const pack=new Pack(),out=[],host=document.createElement('div');host.id='pptx-export-host';host.setAttribute('aria-hidden','true');host.style.cssText='position:fixed;left:-24000px;top:0;width:1920px;height:1080px;pointer-events:none';document.body.append(host);
 try{for(let i=0;i<slides.length;i++){progress(i+1,slides.length);await new Promise(r=>setTimeout(r,0));
  const copy=slides[i].cloneNode(true);copy.classList.add('active');copy.style.cssText+=';position:relative;inset:auto;width:1920px;height:1080px;visibility:visible;opacity:1;transform:none;translate:none;scale:none';copy.querySelectorAll('.restart,.slide-dots,#tools-toggle').forEach(e=>e.remove());copy.querySelectorAll('[contenteditable]').forEach(e=>e.removeAttribute('contenteditable'));copy.querySelectorAll('*').forEach((e,j)=>e.dataset.zxI=j);host.replaceChildren(copy);await Promise.all([...copy.querySelectorAll('img')].map(im=>im.decode().catch(()=>{})));
  const s=new Slide(pack,copy);await s.page();
  out.push([`ppt/slides/slide${i+1}.xml`,HEAD+`<p:sld ${NS}><p:cSld>${s.bg}<p:spTree>${TREE}${s.xml.join('')}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>${i?CUT:'<p:transition spd="fast"><p:cut/></p:transition>'}${s.timing}</p:sld>`],[`ppt/slides/_rels/slide${i+1}.xml.rels`,rels([['rId1','slideLayout','../slideLayouts/slideLayout1.xml'],...s.rels])]);
 }}finally{host.remove()}
 const ef=await embedded(Object.values(FONT)),em=ef.map(x=>x[0]);
 const n=slides.length,list=k=>Array.from({length:n},(_,i)=>k(i+1)).join(''),title=esc(meta.title||'演示文稿'),lv=(sz,f)=>Array.from({length:9},(_,i)=>`<a:lvl${i+1}pPr marL="0" algn="l"><a:buNone/><a:defRPr sz="${sz}"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill><a:latin typeface="+${f}-lt"/><a:ea typeface="+${f}-ea"/></a:defRPr></a:lvl${i+1}pPr>`).join('');
 const ph=(id,type,name,x,y,w,h,txt)=>`<p:sp><p:nvSpPr><p:cNvPr id="${id}" name="${name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="${type}"/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm><a:off x="${E(x)}" y="${E(y)}"/><a:ext cx="${E(w)}" cy="${E(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0"${type==='title'?' anchor="ctr"':''}><a:normAutofit/></a:bodyPr><a:lstStyle/><a:p><a:r><a:rPr lang="${LG}"/><a:t>${txt}</a:t></a:r></a:p></p:txBody></p:sp>`;
 const T=ph(2,'title','标题',120,84,1680,130,'单击编辑标题'),B=ph(3,'body','正文',120,280,1680,680,'单击编辑正文');
 const f=[['[Content_Types].xml',HEAD+`<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>${em.length?'<Default Extension="fntdata" ContentType="application/x-fontdata"/>':''}<Default Extension="xlsx" ContentType="${CT}spreadsheetml.sheet"/>${[...pack.ext].map(x=>`<Default Extension="${x}" ContentType="${x==='mp4'?'video':'image'}/${x}"/>`).join('')}<Override PartName="/ppt/presentation.xml" ContentType="${CT}presentationml.presentation.main+xml"/><Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="${CT}presentationml.slideMaster+xml"/><Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="${CT}presentationml.slideLayout+xml"/><Override PartName="/ppt/slideLayouts/slideLayout2.xml" ContentType="${CT}presentationml.slideLayout+xml"/><Override PartName="/ppt/theme/theme1.xml" ContentType="${CT}theme+xml"/><Override PartName="/ppt/presProps.xml" ContentType="${CT}presentationml.presProps+xml"/><Override PartName="/ppt/viewProps.xml" ContentType="${CT}presentationml.viewProps+xml"/><Override PartName="/ppt/tableStyles.xml" ContentType="${CT}presentationml.tableStyles+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/><Override PartName="/docProps/app.xml" ContentType="${CT}extended-properties+xml"/>${list(i=>`<Override PartName="/ppt/slides/slide${i}.xml" ContentType="${CT}presentationml.slide+xml"/>`)}${Array.from({length:pack.charts},(_,i)=>`<Override PartName="/ppt/charts/chart${i+1}.xml" ContentType="${CT}drawingml.chart+xml"/>`).join('')}</Types>`],
 ['_rels/.rels',rels([['rId1','officeDocument','ppt/presentation.xml'],['rId2','http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties','docProps/core.xml'],['rId3','extended-properties','docProps/app.xml']])],
 ['docProps/core.xml',HEAD+`<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>${title}</dc:title><dcterms:created xsi:type="dcterms:W3CDTF">${new Date().toISOString().slice(0,19)}Z</dcterms:created></cp:coreProperties>`],
 ['docProps/app.xml',HEAD+`<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Office PowerPoint</Application><Slides>${n}</Slides></Properties>`],
 ['ppt/presentation.xml',HEAD+`<p:presentation ${NS} saveSubsetFonts="1"><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:sldIdLst>${list(i=>`<p:sldId id="${255+i}" r:id="rId${i+5}"/>`)}</p:sldIdLst><p:sldSz cx="12192000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/>${em.length?`<p:embeddedFontLst>${em.map((x,i)=>`<p:embeddedFont><p:font typeface="${esc(x)}"/><p:regular r:id="rId${n+6+i}"/></p:embeddedFont>`).join('')}</p:embeddedFontLst>`:''}</p:presentation>`],
 ['ppt/_rels/presentation.xml.rels',rels([['rId1','slideMaster','slideMasters/slideMaster1.xml'],['rId2','presProps','presProps.xml'],['rId3','viewProps','viewProps.xml'],['rId4','theme','theme/theme1.xml'],['rId5','tableStyles','tableStyles.xml'],...Array.from({length:n},(_,i)=>['rId'+(i+6),'slide',`slides/slide${i+1}.xml`]),...em.map((_,i)=>['rId'+(n+6+i),'font',`fonts/font${i+1}.fntdata`])])],...ef.map(([,z,b],i)=>[`ppt/fonts/font${i+1}.fntdata`,z,b]),
 ['ppt/presProps.xml',HEAD+`<p:presentationPr ${NS}><p:showPr showNarration="1"><p:present/><p:sldAll/><p:penClr><a:srgbClr val="E82323"/></p:penClr><p:extLst><p:ext uri="{2FDB2607-1784-4EEB-B798-7EB5836EED8A}"><p14:showMediaCtrls xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" val="0"/></p:ext></p:extLst></p:showPr></p:presentationPr>`],['ppt/viewProps.xml',HEAD+`<p:viewPr ${NS}/>`],['ppt/tableStyles.xml',HEAD+'<a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"/>'],['ppt/theme/theme1.xml',theme(t)],
 ['ppt/slideMasters/slideMaster1.xml',HEAD+`<p:sldMaster ${NS}><p:cSld><p:bg><p:bgPr><a:solidFill><a:schemeClr val="bg1"/></a:solidFill><a:effectLst/></p:bgPr></p:bg><p:spTree>${TREE}${T}${B}</p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/><p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/><p:sldLayoutId id="2147483650" r:id="rId2"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle>${lv(3200,'mj')}</p:titleStyle><p:bodyStyle>${lv(2000,'mn')}</p:bodyStyle><p:otherStyle>${lv(1800,'mn')}</p:otherStyle></p:txStyles></p:sldMaster>`],
 ['ppt/slideMasters/_rels/slideMaster1.xml.rels',rels([['rId1','slideLayout','../slideLayouts/slideLayout1.xml'],['rId2','slideLayout','../slideLayouts/slideLayout2.xml'],['rId3','theme','../theme/theme1.xml']])],
 ...[['仅标题','titleOnly',T],['标题和正文','obj',T+B]].flatMap(([name,type,body],i)=>[[`ppt/slideLayouts/slideLayout${i+1}.xml`,HEAD+`<p:sldLayout ${NS} type="${type}" preserve="1"><p:cSld name="${name}"><p:spTree>${TREE}${body}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>`],[`ppt/slideLayouts/_rels/slideLayout${i+1}.xml.rels`,rels([['rId1','slideMaster','../slideMasters/slideMaster1.xml']])]]),
 ...out,...pack.files];
 return zip(f)};
window.exportDeckPPTX=async function(opt){const bytes=await buildPPTX(opt),url=URL.createObjectURL(new Blob([bytes],{type:CT+'presentationml.presentation'})),a=document.createElement('a');a.href=url;a.download=(opt.meta.download_name||opt.meta.title||'演示文稿').replace(/\.html?$/i,'')+'.pptx';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),60000)};
})();
