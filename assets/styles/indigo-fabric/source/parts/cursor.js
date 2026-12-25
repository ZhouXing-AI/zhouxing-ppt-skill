/* 深蓝布纹的鼠标指针：一根钢针，针眼里穿着红线。
   针尖在画框的 (4,4)，就是点下去的那个点。播放器用 window.createThemeCursor({stage,theme,canUse}) 接上，和别的主题一样。
   鼠标走到哪红线拖到哪，停下来线就躺在走过的地方；点一下针尖扎一下，留一个很快消失的小红叉。
   移到按钮、链接、输入框上，或者正在改字、换素材、看总览时，自动让回系统鼠标。 */
window.createThemeCursor=function({stage,theme,canUse}){
 if(!stage)return null;
 const NS='http://www.w3.org/2000/svg',INK='#0A2148',RED='#F0391D',HOT=4,EYE=41.8/Math.SQRT2;      /* EYE：针眼离针尖多远（横竖一样） */
 const fine=matchMedia('(hover:hover) and (pointer:fine)'),reduced=matchMedia('(prefers-reduced-motion: reduce)');
 const el=(tag,at,par)=>{const n=document.createElementNS(NS,tag);for(const k in at)n.setAttribute(k,at[k]);par&&par.append(n);return n};
 /* 钢针：针尖在左上，针眼在右下，针眼里一小截红线。深色描边是给浅色页看的，深色页靠钢的亮面 */
 const ART=`<svg xmlns="${NS}" width="64" height="64" viewBox="0 0 64 64"><defs><linearGradient id="weave-cursor-steel" x1="0" y1="-2.9" x2="0" y2="2.9" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/><stop offset=".34" stop-color="#E9EEF6"/><stop offset=".6" stop-color="#AEBBD0"/><stop offset="1" stop-color="#5A6A88"/></linearGradient></defs><g data-part="body"><g transform="translate(4 4) rotate(45)"><path d="M0 0C6-.6 11-2.2 16-2.3L35.5-2.3C38-2.95 44.5-3.1 46.3-2.7A2.75 2.75 0 0 1 46.3 2.7C44.5 3.1 38 2.95 35.5 2.3L16 2.3C11 2.2 6 .6 0 0Z" fill="url(#weave-cursor-steel)" stroke="${INK}" stroke-width="1.5" stroke-linejoin="round" paint-order="stroke"/><path d="M5-.35L35-1.25" stroke="#fff" stroke-width=".75" stroke-linecap="round" opacity=".95"/><rect x="38" y="-1.05" width="7.6" height="2.1" rx="1.05" fill="${INK}"/><rect x="40.2" y="-1.05" width="3.2" height="2.1" fill="${RED}"/></g></g></svg>`;
 if(!document.getElementById('weave-cursor-css')){const st=document.createElement('style');st.id='weave-cursor-css';st.textContent='@media(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){body.weave-pointer #stage,body.weave-pointer #stage *{cursor:none!important}}.weave-cursor,.weave-thread{position:fixed;left:0;top:0;pointer-events:none!important}.weave-cursor{z-index:3000;width:64px;height:64px;visibility:hidden;will-change:transform;filter:drop-shadow(0 1.3px 1.3px #04123066)}.weave-thread{z-index:2999;width:100vw;height:100vh;overflow:visible;visibility:hidden}.weave-cursor.on,.weave-thread.on{visibility:visible}.weave-cursor svg{display:block;overflow:visible}@media(hover:none),(pointer:coarse),(prefers-reduced-motion:reduce){.weave-cursor,.weave-thread{display:none!important}}@media print{.weave-cursor,.weave-thread{display:none!important}}';document.head.append(st)}
 const c=document.createElement('div');c.className='weave-cursor';c.setAttribute('aria-hidden','true');c.innerHTML=ART;
 const body=c.querySelector('[data-part="body"]');body.style.transformOrigin=HOT+'px '+HOT+'px';
 const lay=el('svg',{'class':'weave-thread','aria-hidden':'true'}),gT=el('g',{},lay),gM=el('g',{},lay);document.body.append(lay,c);
 /* 红线：一条影子 + 线本身 + 一道细高光 */
 const tp=[el('path',{fill:'none',stroke:'#06163A','stroke-opacity':.3,'stroke-width':2.7,'stroke-linecap':'round','stroke-linejoin':'round',transform:'translate(.7 1.3)'},gT),el('path',{fill:'none',stroke:RED,'stroke-width':2.15,'stroke-linecap':'round','stroke-linejoin':'round'},gT),el('path',{fill:'none',stroke:'#FFB09E','stroke-opacity':.75,'stroke-width':.6,'stroke-linecap':'round','stroke-linejoin':'round',transform:'translate(-.35 -.45)'},gT)];
 const N=15,SEG=4;let on=false,x=0,y=0,nodes=[],clicks=[];      /* 线分 15 节、每节 4 像素，总长 56 */
 /* 线一开始怎么摆：从针眼往右下垂一个缓缓的 S 弯 */
 const preset=(ex,ey)=>{const p=[{x:ex,y:ey}];for(let i=1;i<N;i++){const a=(78+26*Math.sin(i/(N-1)*4.6))*Math.PI/180,q=p[i-1];p.push({x:q.x+Math.cos(a)*SEG,y:q.y+Math.sin(a)*SEG})}return p};
 /* 线不是一根直棍：画的时候给它加一点天生的小弯，越靠线尾弯得越明显（弯是固定的，不会自己抖） */
 const wavy=p=>p.map((q,i)=>{if(!i)return q;const a=p[i-1],b=p[Math.min(p.length-1,i+1)],l=Math.hypot(b.x-a.x,b.y-a.y)||1,k=3.4*Math.pow(i/(p.length-1),.8)*Math.sin(i*.78+.6);return{x:q.x-(b.y-a.y)/l*k,y:q.y+(b.x-a.x)/l*k}});
 const curve=p0=>{const p=wavy(p0);let d=`M${p[0].x.toFixed(1)} ${p[0].y.toFixed(1)}`;for(let i=1;i<p.length-1;i++)d+=`Q${p[i].x.toFixed(1)} ${p[i].y.toFixed(1)} ${((p[i].x+p[i+1].x)/2).toFixed(1)} ${((p[i].y+p[i+1].y)/2).toFixed(1)}`;const l=p[p.length-1];return d+`L${l.x.toFixed(1)} ${l.y.toFixed(1)}`};
 /* 针拖着线走：每一节只会被前一节拉着走，不会被推，所以停下来线就躺在走过的地方。只在鼠标动的时候算，不动就不占电脑 */
 const drag=()=>{nodes[0]={x:x+EYE,y:y+EYE};for(let i=1;i<N;i++){const a=nodes[i-1],b=nodes[i],d=Math.hypot(b.x-a.x,b.y-a.y);if(d>SEG){b.x=a.x+(b.x-a.x)/d*SEG;b.y=a.y+(b.y-a.y)/d*SEG}}const d=curve(nodes);tp.forEach(p=>p.setAttribute('d',d))};
 function hide(){if(!on)return;on=false;c.classList.remove('on');lay.classList.remove('on');document.body.classList.remove('weave-pointer');gM.replaceChildren();clicks.forEach(a=>a.cancel());clicks=[];nodes=[]}
 const ok=t=>fine.matches&&!reduced.matches&&canUse()&&t instanceof Element&&stage.contains(t)&&!t.closest('button,a,input,textarea,select,[contenteditable="true"],[role="button"],.slide-dots,#tools-toggle');
 function sync(e){
  if(e.pointerType&&e.pointerType!=='mouse'){hide();return false}
  if(!ok(e.target)){hide();return false}
  x=e.clientX;y=e.clientY;c.style.transform=`translate3d(${x-HOT}px,${y-HOT}px,0)`;
  if(!on){on=true;c.classList.add('on');lay.classList.add('on');document.body.classList.add('weave-pointer')}
  if(!nodes.length)nodes=preset(x+EYE,y+EYE);drag();return true;
 }
 const play=(node,frames,ms)=>{if(!node.animate)return;const a=node.animate(frames,{duration:ms,easing:'cubic-bezier(.2,.7,.3,1)'});clicks.push(a);a.onfinish=()=>{a.cancel();clicks=clicks.filter(v=>v!==a)};return a};
 /* 点一下：针往针尖方向扎一下，针尖那里留一个小红叉，半秒多淡掉 */
 function click(){
  play(body,[{transform:'translate(0,0)'},{transform:'translate(-2.4px,-2.4px)',offset:.3},{transform:'translate(0,0)'}],230);
  const o=el('g',{transform:`translate(${x} ${y})`},gM),g=el('g',{},o),X='M-4.2-4.2 4.2 4.2M4.2-4.2-4.2 4.2';      /* 外层管位置，里层管放大缩小（以针尖那个点为中心） */
  el('path',{d:X,fill:'none',stroke:'#06163A','stroke-opacity':.3,'stroke-width':2.6,'stroke-linecap':'round',transform:'translate(.6 1.1)'},g);el('path',{d:X,fill:'none',stroke:RED,'stroke-width':2.1,'stroke-linecap':'round'},g);
  const a=play(g,[{opacity:0,transform:'scale(.5)'},{opacity:1,transform:'scale(1)',offset:.18},{opacity:1,transform:'scale(1)',offset:.6},{opacity:0,transform:'scale(1)'}],620);
  if(a)a.addEventListener('finish',()=>o.remove());else o.remove();
 }
 document.addEventListener('pointermove',sync,{passive:true});document.addEventListener('pointerover',sync);
 document.addEventListener('pointerdown',e=>{if(sync(e))click()});
 document.addEventListener('pointercancel',hide);document.documentElement.addEventListener('pointerleave',hide);
 addEventListener('blur',hide);document.addEventListener('visibilitychange',()=>{if(document.hidden)hide()});document.addEventListener('focusin',hide);document.addEventListener('fullscreenchange',hide);addEventListener('resize',hide);
 fine.addEventListener('change',hide);reduced.addEventListener('change',hide);
 const watch=new MutationObserver(()=>{if(on&&!canUse())hide()});watch.observe(document.body,{attributes:true,attributeFilter:['class']});
 const overview=document.querySelector('.overview');if(overview)watch.observe(overview,{attributes:true,attributeFilter:['class']});
 /* 存成文件、导出时：把指针、红线和这里加的样式从副本里拿掉，文件里不留痕迹 */
 return{hide,prepareClone(root){root.querySelectorAll('.weave-cursor,.weave-thread,#weave-cursor-css').forEach(n=>n.remove());root.querySelector('body')?.classList.remove('weave-pointer')}};
};
