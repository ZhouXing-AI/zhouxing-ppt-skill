/* ASSEMBLY: chart marks draw in semantic order; labels follow data, never the whole canvas. */
(() => {
 'use strict';
 const NS='http://www.w3.org/2000/svg',running=new WeakMap();let serial=0;
 const clamp=p=>Math.max(0,Math.min(1,p)),ease=p=>1-Math.pow(1-p,3);
 const value=(node,key,fallback)=>Number.isFinite(+node.dataset[key])&&node.dataset[key]!==undefined?+node.dataset[key]:fallback;
 const svgNode=(tag,attrs={})=>{const node=document.createElementNS(NS,tag);for(const[k,v]of Object.entries(attrs))node.setAttribute(k,v);return node};
 const boxOf=node=>{try{return node instanceof SVGGraphicsElement?node.getBBox():null}catch{return null}};
 const center=b=>({x:b.x+b.width/2,y:b.y+b.height/2});
 function countInfo(node){
  if(node instanceof SVGElement&&!node.matches('text,tspan'))return null;
  const finalText=node.textContent,numeric=Number(finalText.replace(/[ ,，\u00a0]/g,'').replace('−','-'));
  const target=finalText.trim()&&Number.isFinite(numeric)?numeric:NaN;if(!Number.isFinite(target))return null;
  const inferred=(finalText.split('.')[1]||'').length;
  return{node,target,decimals:Math.max(0,Math.min(6,value(node,'decimals',inferred))),finalText,grouping:node.dataset.grouping==='true'||/[，,]/.test(finalText),delay:220,duration:1000};
 }
 function radialPath(cx,cy,r,p,start){
  if(p<=0)return`M${cx} ${cy}Z`;
  if(p>=1)return`M${cx-r} ${cy}a${r} ${r} 0 1 0 ${r*2} 0a${r} ${r} 0 1 0 ${-r*2} 0Z`;
  const a=start*Math.PI/180,b=a+p*Math.PI*2;
  return`M${cx} ${cy}L${cx+r*Math.cos(a)} ${cy+r*Math.sin(a)}A${r} ${r} 0 ${p>.5?1:0} 1 ${cx+r*Math.cos(b)} ${cy+r*Math.sin(b)}Z`;
 }
 window.animateDeckCharts=(slide,_theme,options={})=>{
  if(!slide)return[];window.prepareAssemblySlide?.(slide);running.get(slide)?.finish();
  if(options.instant||matchMedia('(prefers-reduced-motion: reduce)').matches)return[];
  const tracks=[],numbers=[...slide.querySelectorAll('[data-count]')].map(countInfo).filter(Boolean),containers=new Map(),entrances=[],entryNodes=new Set(),modeIndexes={};
  for(const node of slide.querySelectorAll('[data-motion]')){
   const mode=node.dataset.motion;if(!['bar-y','bar-x','bar-left','line','radial','stroke'].includes(mode)||!(node instanceof SVGGraphicsElement))continue;
   const svg=node.ownerSVGElement,box=boxOf(node);if(!svg||!box||!Number.isFinite(box.width+box.height))continue;
   const index=modeIndexes[mode]||0;modeIndexes[mode]=index+1;
   const delay=value(node,'delay',170+Math.min(index*(mode==='line'||mode==='radial'?55:35),245));
   const duration=value(node,'duration',mode==='line'?1000:mode==='radial'?1080:850);
   if(mode==='stroke'&&typeof node.getTotalLength==='function'){
    const originalDash=node.style.strokeDasharray,originalOffset=node.style.strokeDashoffset;
    const length=node.getTotalLength();node.style.strokeDasharray=String(length);node.style.strokeDashoffset=String(length);
    tracks.push({node,mode,box,length,originalDash,originalOffset,delay,duration,svg});continue;
   }
   let defs=containers.get(svg);if(!defs){defs=svgNode('defs',{'data-assembly-motion-defs':''});svg.prepend(defs);containers.set(svg,defs)}
   const clip=svgNode('clipPath',{id:'assembly-entry-'+(++serial),clipPathUnits:'userSpaceOnUse'}),mask=svgNode(mode==='radial'?'path':'rect'),original=node.getAttribute('clip-path');
   if(original)mask.setAttribute('clip-path',original);clip.append(mask);defs.append(clip);
   tracks.push({node,mode,box,mask,original,delay,duration,svg});node.setAttribute('clip-path','url(#'+clip.id+')');
  }
  const followOwner=node=>node.closest('[data-sync],[data-follow]');
  const reference=node=>{
   const owner=followOwner(node),id=owner?.dataset.sync||owner?.dataset.follow;if(!id||id==='line')return null;
   return tracks.find(track=>track.node.id===id.replace(/^#/,''))||null;
  };
  function closestTrack(node,onlyLine=false){
   const explicit=reference(node);if(explicit)return explicit;
   const box=boxOf(node);if(!box)return null;const p=center(box),svg=node.ownerSVGElement;
   let best=null,score=Infinity;
   for(const track of tracks){
    if(track.svg!==svg||(onlyLine&&track.mode!=='line'))continue;
    const b=track.box;let distance=Infinity;
    if(track.mode==='bar-y'&&Math.abs(p.x-(b.x+b.width/2))<b.width/2+50&&p.y<b.y+b.height+20)distance=Math.abs(p.x-(b.x+b.width/2))*3+Math.min(100,Math.abs(p.y-b.y));
    if((track.mode==='bar-x'||track.mode==='bar-left')&&Math.abs(p.y-(b.y+b.height/2))<Math.max(45,b.height*.7))distance=Math.abs(p.y-(b.y+b.height/2))*4+Math.min(160,Math.abs(p.x-(b.x+b.width/2))*.1);
    if(track.mode==='line'&&p.x>=b.x-20&&p.x<=b.x+b.width+100){
     distance=50+Math.abs(p.y-(b.y+b.height/2));
     const path=track.node.matches('path,polyline,line')?track.node:track.node.querySelector('path,polyline,line');
     if(path?.getPointAtLength){const length=path.getTotalLength();let match=Infinity;for(let j=0;j<=24;j++){const q=path.getPointAtLength(length*j/24),d=Math.abs(q.x-p.x)*2+Math.abs(q.y-p.y);match=Math.min(match,d)}distance=match}
    }
    if(distance<score){score=distance;best=track}
   }
   return best;
  }
  function followTime(node,track){
   const owner=followOwner(node),b=boxOf(owner||node);const ratio=value(node,'at',owner?value(owner,'at',b?clamp((center(b).x-track.box.x)/Math.max(1,track.box.width)):1):(b?clamp((center(b).x-track.box.x)/Math.max(1,track.box.width)):1));
   return track.delay+ratio*track.duration;
  }
  function entry(node,kind,index=0,customDelay){
   if(entryNodes.has(node)||node.closest('defs')||node.closest('[data-motion]')||node.closest('.art-entrance'))return;
   const parent=node.parentElement?.closest('[data-enter]');if(parent&&parent!==node)return;
   entryNodes.add(node);
   let delay=customDelay??(kind==='cell'?200+Math.min(index*13,350):185+Math.min(index*45,360));
   delay=value(node,'delay',delay);const duration=value(node,'duration',kind==='label'?220:kind==='point'?(customDelay===undefined?420:230):560);
   const stored={origin:node.style.transformOrigin,box:node.style.transformBox};
   if(kind==='point'||kind==='cell'){node.style.transformBox='fill-box';node.style.transformOrigin='center'}
   const frames=kind==='point'?[{opacity:0,scale:'.65'},{opacity:1,scale:'1'}]:kind==='cell'?[{opacity:0,scale:'.96'},{opacity:1,scale:'1'}]:kind==='label'?[{opacity:0,translate:'0 4px'},{opacity:1,translate:'0 0'}]:[{opacity:0,translate:'0 17px'},{opacity:1,translate:'0 0'}];
   const animation=node.animate(frames,{duration,delay,easing:'cubic-bezier(.2,.75,.25,1)',fill:'both'});animation.id='assembly-'+kind+'-entry';entrances.push({node,stored,animation});
  }
  // Explicit batches cover diagram nodes, table rows, treemap tiles and waffle cells.
  slide.querySelectorAll('[data-enter]').forEach((node,i)=>entry(node,node.dataset.enter||'group',i));
  // On a trend chart, point marks and endpoint labels arrive when the sweep reaches them.
  slide.querySelectorAll('.chart circle,[data-follow]').forEach((node,i)=>{
   if(node.closest('[data-motion]'))return;
   const track=closestTrack(node,true);
   if(track){entry(node,node.matches('circle')?'point':'label',i,followTime(node,track)-35)}
   else if(node.matches('circle')&&+node.getAttribute('r')<=65)entry(node,'point',i);
  });
  // Existing numerical labels above columns or beside bars follow the associated marks.
  slide.querySelectorAll('.chart text').forEach((node,i)=>{
   if(node.querySelector('[data-count]')||node.hasAttribute('data-count')||node.hasAttribute('data-enter')||node.hasAttribute('data-follow'))return;
   if(!/^[+−-]?\d+(?:\.\d+)?%?$/.test(node.textContent.trim()))return;
   const track=closestTrack(node);if(track)entry(node,'label',i,track.mode==='line'?followTime(node,track)-60:track.delay+track.duration*.6);
  });
  for(const number of numbers){
   const track=closestTrack(number.node),owner=followOwner(number.node);
   const label=number.node.matches('tspan')?number.node.parentElement:number.node;
   if(track){
    if(track.mode==='line'&&owner){
     // Explicit labels are attached to the endpoint/leader, even outside the plot.
     // Start their count when the enclosing text actually becomes visible.
     const existing=entrances.find(e=>e.node===label);
     number.delay=existing?existing.animation.effect.getTiming().delay:Math.max(0,followTime(number.node,track)-35);
     number.duration=260;number.clock=existing?.animation;
    }else{
     number.delay=track.mode==='line'?Math.max(track.delay,followTime(number.node,track)-240):track.delay+40;
     number.duration=track.mode==='line'?360:Math.min(950,track.duration);
    }
    if(label instanceof SVGGraphicsElement)entry(label,'label',0,number.delay);
   }
   number.delay=value(number.node,'delay',number.delay);number.duration=value(number.node,'duration',number.duration);
   if(number.clock)number.clock.effect.updateTiming({delay:number.delay,duration:number.duration});
  }
  if(!tracks.length&&!numbers.length&&!entrances.length)return[];
  let stopped=false,frame;const start=performance.now();
  function restore(){
   if(stopped)return;stopped=true;cancelAnimationFrame(frame);
   tracks.forEach(({node,mode,original,originalDash,originalOffset})=>{if(mode==='stroke'){node.style.strokeDasharray=originalDash;node.style.strokeDashoffset=originalOffset;return}if(original===null)node.removeAttribute('clip-path');else node.setAttribute('clip-path',original)});
   numbers.forEach(({node,finalText})=>node.textContent=finalText);
   entrances.forEach(({node,stored,animation})=>{animation.cancel();node.style.transformOrigin=stored.origin;node.style.transformBox=stored.box;if(!node.getAttribute('style'))node.removeAttribute('style')});
   containers.forEach(defs=>defs.remove());if(running.get(slide)===control)running.delete(slide);
  }
  function draw(elapsed){
   let done=true;
   for(const{node,mode,box,mask,length,delay,duration}of tracks){
    const p=clamp((elapsed-delay)/duration);if(p<1)done=false;
    if(mode==='stroke'){node.style.strokeDashoffset=String(length*(1-p));continue}
    if(mode==='radial'){
     const cx=value(node,'cx',value(node,'centerX',box.x+box.width/2)),cy=value(node,'cy',value(node,'centerY',box.y+box.height/2)),r=value(node,'r',Math.hypot(box.width,box.height)/2+12);
     mask.setAttribute('d',radialPath(cx,cy,r,p,value(node,'startAngle',-90)));
    }else{
     const padding=value(node,'padding',10),q=mode==='line'?p:ease(p),props=mode==='bar-y'?{x:box.x-padding,y:box.y+box.height+padding-(box.height+2*padding)*q,width:box.width+2*padding,height:(box.height+2*padding)*q}:mode==='bar-left'?{x:box.x+box.width+padding-(box.width+2*padding)*q,y:box.y-padding,width:(box.width+2*padding)*q,height:box.height+2*padding}:{x:box.x-padding,y:box.y-padding,width:(box.width+2*padding)*q,height:box.height+2*padding};
     for(const[key,v]of Object.entries(props))mask.setAttribute(key,String(v));
    }
   }
   for(const n of numbers){const time=n.clock?(Number(n.clock.currentTime)||0):elapsed;const p=clamp((time-n.delay)/n.duration);if(p<1)done=false;if(p===1){n.node.textContent=n.finalText;continue}const v=n.target*ease(p);n.node.textContent=(n.grouping?v.toLocaleString('en-US',{minimumFractionDigits:n.decimals,maximumFractionDigits:n.decimals}):v.toFixed(n.decimals)).replace('-',n.finalText.includes('−')?'−':'-')}
   if(entrances.some(e=>e.animation.playState!=='finished'&&e.animation.playState!=='idle'))done=false;
   return done;
  }
  function tick(now){if(stopped)return;if(draw(now-start))restore();else frame=requestAnimationFrame(tick)}
  const control={finish:restore,cancel:restore};running.set(slide,control);draw(0);frame=requestAnimationFrame(tick);return[control];
 };
})();

/* ASSEMBLY: attach semantic motion to the approved drawings without changing geometry. */
(()=>{
 'use strict';const NS='http://www.w3.org/2000/svg';let uid=0;
 const live=node=>!node.closest('defs,pattern,clipPath,mask');
 const set=(node,attrs)=>{for(const[k,v]of Object.entries(attrs))if(!node.hasAttribute('data-'+k))node.setAttribute('data-'+k,v);return node};
 function pair(node,mode,extra={}){
  if(node.closest('[data-motion]'))return node.closest('[data-motion]');
  const twin=node.nextElementSibling,keys=node.matches('rect')?['x','y','width','height']:node.matches('polygon')?['points']:['d'];
  const same=twin&&node.tagName===twin.tagName&&keys.every(k=>node.getAttribute(k)===twin.getAttribute(k))&&/^url\(/.test(twin.getAttribute('fill')||'');
  let target=node;
  if(same){target=document.createElementNS(NS,'g');node.before(target);target.append(node,twin)}
  if(!target.id)target.id='assembly-mark-'+(++uid);return set(target,{'motion':mode,...extra});
 }
 function markAll(slide,selector,mode,filter=()=>true,extra={}){[...slide.querySelectorAll(selector)].filter(live).filter(filter).forEach(n=>pair(n,mode,extra))}
 const filledBar=n=>+n.getAttribute('width')>55&&+n.getAttribute('height')>12&&+n.getAttribute('height')<650&&!/^(?:none|url\()/i.test(n.getAttribute('fill')||'');
 const groupEntries=(slide,selector,kind='group')=>slide.querySelectorAll(selector).forEach((n,i)=>{if(live(n))set(n,{enter:kind,delay:185+Math.min(i*55,340)})});
 function number(node){
  if(node.closest('defs,[data-artwork-slot]')||node.querySelector('[data-count]')||node.hasAttribute('data-count'))return;
  const font=parseFloat(getComputedStyle(node).fontSize);if(font<38)return;
  // Only an actual numeric text run is counted. Axis labels and data-count metadata on shapes are ignored.
  const run=[...node.childNodes].find(n=>n.nodeType===Node.TEXT_NODE&&/^\s*[+−-]?\d[\d,.]*(?:\s*[%％])?\s*$/.test(n.textContent));if(!run)return;
  const match=run.textContent.match(/^(\s*[+−-]?)([\d,.]+)(.*)$/);if(!match)return;
  const value=Number((match[1].trim()+match[2]).replace('−','-').replace(/,/g,''));if(!Number.isFinite(value))return;
  const counter=document.createElementNS(node instanceof SVGElement?NS:'http://www.w3.org/1999/xhtml',node instanceof SVGElement?'tspan':'i');
  counter.dataset.count=String(value);counter.dataset.decimals=String((match[2].split('.')[1]||'').length);counter.textContent=match[1]+match[2];
  if(!(node instanceof SVGElement))counter.style.cssText='font:inherit;letter-spacing:inherit;font-style:inherit';
  run.replaceWith(counter,document.createTextNode(match[3]));
 }
 window.prepareAssemblySlide=slide=>{
  if(!slide||slide.dataset.assemblyMotionReady)return;
  slide.dataset.assemblyMotionReady='true';
  slide.querySelectorAll('title').forEach(n=>n.remove());slide.querySelectorAll('[title]').forEach(n=>n.removeAttribute('title'));
  const n=Number(slide.dataset.page)||Number([...slide.classList].find(c=>/^s\d\d$/.test(c))?.slice(1));
  const svg=slide.querySelector('svg');
  if(svg&&n>2&&n<28)svg.classList.add('chart');
  if(n===3)markAll(slide,'rect[data-series]','bar-x');
  if(n===4){markAll(slide,'svg path','line',p=>(p.getAttribute('d')?.match(/L/g)||[]).length>=5&&!/[Zz]/.test(p.getAttribute('d')));}
  if(n===5){
   const marks=[...slide.querySelectorAll('.s05-sector')];
   if(marks.length){const g=document.createElementNS(NS,'g');marks[0].before(g);for(const mark of marks){const next=mark.nextElementSibling;g.append(mark);if(next?.getAttribute('d')===mark.getAttribute('d'))g.append(next)}set(g,{motion:'radial',cx:960,cy:602,r:325,delay:180,duration:1080})}
  }
  if(n===6)groupEntries(slide,'.s06-point,.s06-priority-point,.s06-defer-point','point');
  if(n===7)markAll(slide,'rect','bar-x',filledBar);
  if(n===8)markAll(slide,'rect','bar-y',filledBar);
  if(n===9){markAll(slide,'polygon.s09-old,polygon.s09-new','radial',()=>true,{cx:960,cy:615,r:400});groupEntries(slide,'.s09-value','label')}
  if(n===10)groupEntries(slide,'.s10-cell','cell');
  if(n===11){markAll(slide,'.s11-link','line');groupEntries(slide,'.s11-node','cell')}
  if(n===12)groupEntries(slide,'.s12-distribution','group');
  if(n===13){groupEntries(slide,'.s13-metric','group')}
  if(n===14){markAll(slide,'.s14-bar','bar-y');markAll(slide,'.s14-cumulative','line')}
  if(n===15){slide.querySelectorAll('svg>g').forEach(g=>{if(g.querySelector('rect[width="220"]'))set(g,{motion:'bar-y'})})}
  if(n===16)groupEntries(slide,'.s16-bubble','point');
  if(n===17)markAll(slide,'.s17-stage','bar-x');
  if(n===18){slide.querySelectorAll('svg>g').forEach((g,i)=>{if(g.querySelector('rect')&&!g.classList.contains('s18-boundary'))set(g,{enter:'cell',delay:180+i*60})})}
  if(n===19)markAll(slide,'.s19-row rect','bar-x',filledBar);
  if(n===20)markAll(slide,'.s20-bin','bar-y');
  if(n===21)markAll(slide,'.s21-connector','line');
  if(n===22){markAll(slide,'svg>path[fill="none"]','stroke');groupEntries(slide,'svg>g','group')}
  if(n===23)markAll(slide,'.s23-area','line',()=>true,{delay:170,duration:1000});
  if(n===24)markAll(slide,'svg>path','line',p=>(p.getAttribute('d')?.match(/C/g)||[]).length>=2, {duration:1080});
  if(n===25){slide.querySelectorAll('svg>text').forEach(t=>set(t,{enter:'label',delay:150+Math.min(500,Math.max(0,(+t.getAttribute('y')-350)*.6))}))}
  if(n===26){markAll(slide,'.s26-root-connection,.s26-branch,.s26-leaf-connection','stroke');groupEntries(slide,'svg>g','group')}
  if(n===27){markAll(slide,'svg>path','stroke',p=>p.getAttribute('fill')==='none');groupEntries(slide,'svg>g','group')}
  if(n===28){groupEntries(slide,'.s28-statement,.s28-note','group');groupEntries(slide,'svg','group')}
  if(n===29)groupEntries(slide,'svg>g','group');
  // Negative bars grow from their shared zero line rather than their left end.
  if(n===19)slide.querySelectorAll('[data-motion]').forEach(g=>{const r=g.matches('rect')?g:g.querySelector('rect');if(r&&+r.getAttribute('x')<1080)g.dataset.motion='bar-left'});
  // Numbers in illustration artwork are labels, not analytical measures.
  if(n>2&&n<28)slide.querySelectorAll('svg text,strong,[class$="-number"],[class$="-kpi"],[class$="-metric-number"],[class$="-retention"] b,[class$="-total"] b').forEach(number);
 };
 document.querySelectorAll('.slide').forEach(window.prepareAssemblySlide);
})();
