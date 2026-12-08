/* PINBOARD: chart marks draw in semantic order; labels follow data, never the whole canvas. */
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
  if(!slide)return[];window.preparePinboardSlide?.(slide);running.get(slide)?.finish();
  if(options.instant||matchMedia('(prefers-reduced-motion: reduce)').matches)return[];
  const tracks=[],numbers=[...slide.querySelectorAll('[data-count]')].map(countInfo).filter(Boolean),containers=new Map(),entrances=[],entryNodes=new Set(),modeIndexes={},boxes=new WeakMap();
  const bounds=node=>{if(!boxes.has(node))boxes.set(node,boxOf(node));return boxes.get(node)};
  for(const node of slide.querySelectorAll('[data-motion]')){
   const mode=node.dataset.motion;if(!['bar-y','bar-down','bar-x','bar-left','line','radial','stroke'].includes(mode)||!(node instanceof SVGGraphicsElement))continue;
   const svg=node.ownerSVGElement,box=bounds(node);if(!svg||!box||!Number.isFinite(box.width+box.height))continue;
   const index=modeIndexes[mode]||0;modeIndexes[mode]=index+1;
   const delay=value(node,'delay',170+Math.min(index*(mode==='line'||mode==='radial'?55:35),245));
   const duration=value(node,'duration',mode==='line'?1000:mode==='radial'?1080:850);
   if(mode==='stroke'&&typeof node.getTotalLength==='function'){
    const originalDash=node.style.strokeDasharray,originalOffset=node.style.strokeDashoffset;
    const length=node.getTotalLength();node.style.strokeDasharray=String(length);node.style.strokeDashoffset=String(length);
    tracks.push({node,mode,box,length,originalDash,originalOffset,delay,duration,svg});continue;
   }
   let defs=containers.get(svg);if(!defs){defs=svgNode('defs',{'data-pinboard-motion-defs':''});svg.prepend(defs);containers.set(svg,defs)}
   const clip=svgNode('clipPath',{id:'pinboard-entry-'+(++serial),clipPathUnits:'userSpaceOnUse'}),mask=svgNode(mode==='radial'?'path':'rect'),original=node.getAttribute('clip-path');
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
   const box=bounds(node);if(!box)return null;const p=center(box),svg=node.ownerSVGElement;
   let best=null,score=Infinity;
   for(const track of tracks){
    if(track.svg!==svg||(onlyLine&&track.mode!=='line'))continue;
    const b=track.box;let distance=Infinity;
    if((track.mode==='bar-y'||track.mode==='bar-down')&&Math.abs(p.x-(b.x+b.width/2))<b.width/2+50&&p.y<b.y+b.height+20)distance=Math.abs(p.x-(b.x+b.width/2))*3+Math.min(100,Math.abs(p.y-b.y));
    if((track.mode==='bar-x'||track.mode==='bar-left')&&Math.abs(p.y-(b.y+b.height/2))<Math.max(45,b.height*.7))distance=Math.abs(p.y-(b.y+b.height/2))*4+Math.min(160,Math.abs(p.x-(b.x+b.width/2))*.1);
    if(track.mode==='line'&&p.x>=b.x-20&&p.x<=b.x+b.width+100){
     distance=50+Math.abs(p.y-(b.y+b.height/2));
     const path=track.node.matches('path,polyline,line')?track.node:track.node.querySelector('path,polyline,line');
     if(path?.getPointAtLength){if(!track.samples){const length=path.getTotalLength();track.samples=Array.from({length:25},(_,j)=>path.getPointAtLength(length*j/24))}distance=Math.min(...track.samples.map(q=>Math.abs(q.x-p.x)*2+Math.abs(q.y-p.y)))}
    }
    if(distance<score){score=distance;best=track}
   }
   return best;
  }
  function followTime(node,track){
   const owner=followOwner(node),b=bounds(owner||node);const ratio=value(node,'at',owner?value(owner,'at',b?clamp((center(b).x-track.box.x)/Math.max(1,track.box.width)):1):(b?clamp((center(b).x-track.box.x)/Math.max(1,track.box.width)):1));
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
   const frames=kind==='fade'?[{opacity:0},{opacity:1}]:kind==='point'?[{opacity:0,scale:'.65'},{opacity:1,scale:'1'}]:kind==='cell'?[{opacity:0,scale:'.96'},{opacity:1,scale:'1'}]:kind==='label'?[{opacity:0,translate:'0 4px'},{opacity:1,translate:'0 0'}]:[{opacity:0,translate:'0 17px'},{opacity:1,translate:'0 0'}];
   const animation=node.animate(frames,{duration,delay,easing:'cubic-bezier(.2,.75,.25,1)',fill:'both'});animation.id='pinboard-'+kind+'-entry';entrances.push({node,stored,animation});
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
   for(const track of tracks){
    const{node,mode,box,mask,length,delay,duration}=track;
    const p=clamp((elapsed-delay)/duration);if(p<1)done=false;
    if(p===track.lastProgress)continue;track.lastProgress=p;
    if(mode==='stroke'){node.style.strokeDashoffset=String(length*(1-p));continue}
    if(mode==='radial'){
     const cx=value(node,'cx',value(node,'centerX',box.x+box.width/2)),cy=value(node,'cy',value(node,'centerY',box.y+box.height/2)),r=value(node,'r',Math.hypot(box.width,box.height)/2+12);
     mask.setAttribute('d',radialPath(cx,cy,r,p,value(node,'startAngle',-90)));
    }else{
     const padding=value(node,'padding',10),q=mode==='line'?p:ease(p),props=mode==='bar-y'?{x:box.x-padding,y:box.y+box.height+padding-(box.height+2*padding)*q,width:box.width+2*padding,height:(box.height+2*padding)*q}:mode==='bar-down'?{x:box.x-padding,y:box.y-padding,width:box.width+2*padding,height:(box.height+2*padding)*q}:mode==='bar-left'?{x:box.x+box.width+padding-(box.width+2*padding)*q,y:box.y-padding,width:(box.width+2*padding)*q,height:box.height+2*padding}:{x:box.x-padding,y:box.y-padding,width:(box.width+2*padding)*q,height:box.height+2*padding};
     for(const[key,v]of Object.entries(props)){const next=String(v);if(mask.getAttribute(key)!==next)mask.setAttribute(key,next)}
    }
   }
   for(const n of numbers){const time=n.clock?(Number(n.clock.currentTime)||0):elapsed;const p=clamp((time-n.delay)/n.duration);if(p<1)done=false;const v=n.target*ease(p);let next=p===1?n.finalText:(n.grouping?v.toLocaleString('en-US',{minimumFractionDigits:n.decimals,maximumFractionDigits:n.decimals}):v.toFixed(n.decimals)).replace('-',n.finalText.includes('−')?'−':'-');if(/^\s*\+/.test(n.finalText)&&!next.startsWith('+'))next='+'+next;if(next!==n.node.textContent)n.node.textContent=next}
   if(entrances.some(e=>e.animation.playState!=='finished'&&e.animation.playState!=='idle'))done=false;
   return done;
  }
  function tick(now){if(stopped)return;if(draw(now-start))restore();else frame=requestAnimationFrame(tick)}
  const control={finish:restore,cancel:restore};running.set(slide,control);draw(0);frame=requestAnimationFrame(tick);return[control];
 };
})();

/* PINBOARD: semantic marks enter independently; paper geometry never moves as a page. */
(()=>{
 'use strict';const NS='http://www.w3.org/2000/svg';let uid=0;
 const live=node=>!node.closest('defs,pattern,clipPath,mask,[data-artwork-slot]');
 const set=(node,attrs)=>{for(const[k,v]of Object.entries(attrs))if(!node.hasAttribute('data-'+k))node.setAttribute('data-'+k,v);return node};
 const mark=(slide,selector,mode,extra={})=>[...slide.querySelectorAll(selector)].filter(live).forEach(node=>{
  if(!node.id)node.id='pinboard-mark-'+(++uid);set(node,{motion:mode,...extra});
 });
 const enter=(slide,selector,kind='group',base=180,step=65)=>[...slide.querySelectorAll(selector)].filter(live).forEach((n,i)=>set(n,{enter:kind,delay:base+Math.min(i*step,400)}));
 const sweep=(nodes,className)=>{
  if(!nodes.length)return;
  const g=document.createElementNS(NS,'g');g.setAttribute('class',className);g.id='pinboard-mark-'+(++uid);
  nodes[0].before(g);nodes.forEach(n=>g.append(n));set(g,{motion:'line',delay:120,duration:760,padding:55});return g;
 };
 function counter(node){
  if(node.closest('defs,[data-artwork-slot]')||node.querySelector('[data-count]')||node.hasAttribute('data-count'))return;
  const font=parseFloat(getComputedStyle(node).fontSize);if(font<38)return;
  const run=[...node.childNodes].find(n=>n.nodeType===Node.TEXT_NODE&&/^\s*[+−-]?\d[\d,.]*(?:\s*[%％])?\s*$/.test(n.textContent));if(!run)return;
  const match=run.textContent.match(/^(\s*[+−-]?)([\d,.]+)(.*)$/);if(!match)return;
  const value=Number((match[1].trim()+match[2]).replace('−','-').replace(/,/g,''));if(!Number.isFinite(value))return;
  const count=document.createElementNS(node instanceof SVGElement?NS:'http://www.w3.org/1999/xhtml',node instanceof SVGElement?'tspan':'span');
  count.dataset.count=String(value);count.dataset.decimals=String((match[2].split('.')[1]||'').length);count.textContent=match[1]+match[2];
  if(!(node instanceof SVGElement))count.style.cssText='font:inherit;letter-spacing:inherit;font-style:inherit;display:inline;margin:0;padding:0;width:auto;height:auto;border:0;background:none;color:inherit;vertical-align:baseline';
  run.replaceWith(count,document.createTextNode(match[3]));
 }
 window.preparePinboardSlide=slide=>{
  if(!slide||slide.dataset.pinboardMotionReady)return;slide.dataset.pinboardMotionReady='true';
  slide.querySelectorAll('title').forEach(n=>n.remove());slide.querySelectorAll('[title]').forEach(n=>n.removeAttribute('title'));
  const n=Number(slide.dataset.page)||Number([...slide.classList].find(c=>/^s\d\d$/.test(c))?.slice(1));
  if(n===2){enter(slide,'.sheet','group',120,100);enter(slide,'.conclusion','label',600);mark(slide,'.links path','stroke',{delay:420,duration:650})}
  if(n===3){mark(slide,'.data-bar','bar-y');enter(slide,'.metric','group')}
  if(n===4){enter(slide,'.chart circle','point');enter(slide,'.axis-x,.axis-y','label')}
  if(n===5)mark(slide,'.task-paper','bar-x');
  if(n===6){
   const arcs=[...slide.querySelectorAll('.share')];if(arcs.length){
    const group=document.createElementNS(NS,'g');arcs[0].before(group);arcs.forEach(a=>group.append(a));
    set(group,{motion:'radial',cx:800,cy:548,r:270,'start-angle':90,delay:150,duration:1150});
   }
   enter(slide,'.share-note','group',260,120);enter(slide,'.total','label',250);
  }
  if(n===7)mark(slide,'.trend','line',{delay:180,duration:1100});
  if(n===8){mark(slide,'.waterfall-bar','bar-y');slide.querySelectorAll('.waterfall-bar').forEach((r,i)=>{r.dataset.delay=170+i*90;if(+r.dataset.to<+r.dataset.from)r.dataset.motion='bar-down'});enter(slide,'.result','group')}
  if(n===9)enter(slide,'.score-cell','cell',170,18);
  if(n===10){mark(slide,'.ranking-bar','bar-x');enter(slide,'.total','group')}
  if(n===11){mark(slide,'.funnel-band','bar-x');enter(slide,'.stage-conversion','label',400,110);enter(slide,'.result','group')}
  if(n===12){enter(slide,'.treemap-tile','cell',170,70);enter(slide,'.total','group')}
  if(n===13){mark(slide,'.radar-series','radial',{cx:800,cy:556,r:320,delay:180,duration:1000});enter(slide,'.radar-point','point',400,24)}
  if(n===14){mark(slide,'.decision-edge','stroke',{duration:800});enter(slide,'.decision-node','cell',180,95)}
  if(n===15){enter(slide,'.boxplot-group','fade',100,65);slide.querySelectorAll('.boxplot-group').forEach(g=>g.dataset.duration=360);enter(slide,'.highlight','group',160)}
  if(n===16){
   sweep([...slide.querySelectorAll('.sankey-link')],'sankey-flow-entry');
   slide.querySelectorAll('.sankey-node').forEach(node=>{
    const left=+node.getAttribute('x')<800,delay=left?70:740;
    set(node,{enter:'fade',delay,duration:220});
    let label=node.nextElementSibling;
    while(label?.tagName.toLowerCase()==='text'){set(label,{enter:'fade',delay,duration:220});label=label.nextElementSibling}
   });
   enter(slide,'.total','group',100);
  }
  if(n===17)enter(slide,'.action','group',220,100);
  if(n===18)enter(slide,'.bubble-point','point',200,90);
  if(n===19){mark(slide,'.stacked-segment','bar-x',{duration:680});slide.querySelectorAll('.stacked-segment').forEach(r=>r.dataset.delay=160+(+r.dataset.start)*5);enter(slide,'.fact','group')}
  if(n===20){mark(slide,'.combo-bar','bar-y',{duration:850});mark(slide,'.combo-line,.combo-line-ink','line',{delay:250,duration:1100})}
  if(n===21){mark(slide,'.ledger-trend','line',{duration:950});enter(slide,'.ledger-row','group',160,70)}
  if(n===22){mark(slide,'.histogram-bin','bar-y');enter(slide,'.takeaway','group')}
  if(n===23){mark(slide,'.dumbbell-link','line',{duration:800});enter(slide,'.dumbbell-reduction','label',500,70)}
  if(n===24){mark(slide,'.cycle-link','stroke',{duration:680});enter(slide,'.cycle-node','group',170,110)}
  if(n===25){
   const layers=[...slide.querySelectorAll('.area-layer,.area-total-outline')],nodes=[];
   layers.forEach(node=>{nodes.push(node);const border=node.nextElementSibling;if(node.matches('.area-layer')&&border?.tagName.toLowerCase()==='path')nodes.push(border)});
   const g=sweep(nodes,'area-sweep-entry');if(g)g.dataset.padding=4;
  }
  if(n===26){
   // Preserve the SVG's paint order while making each set and its paper grain enter together.
   const group=(nodes,className,delay,duration)=>{
    if(!nodes.length)return null;
    const g=document.createElementNS(NS,'g');g.setAttribute('class',className);
    nodes[0].before(g);nodes.forEach(node=>g.append(node));
    set(g,{enter:'fade',delay,duration});return g;
   };
   ['value','capability','sustainability'].forEach((name,i)=>{
    const circle=slide.querySelector('.venn-set[data-set="'+name+'"]');
    const label=slide.querySelector('.venn-label[data-set="'+name+'"]');
    const delay=100+i*260;
    if(circle){
     const texture=circle.nextElementSibling;
     const matchingTexture=texture?.tagName.toLowerCase()==='circle'&&!texture.classList.contains('venn-set')&&['cx','cy','r'].every(attr=>texture.getAttribute(attr)===circle.getAttribute(attr));
     const g=group(matchingTexture?[circle,texture]:[circle],'venn-circle-entry',delay,260);g.dataset.set=name;
    }
    if(label){
     const description=label.nextElementSibling;
     const matchingDescription=description?.tagName.toLowerCase()==='text'&&!description.classList.contains('venn-label')&&!description.classList.contains('venn-intersection-label');
     const g=group(matchingDescription?[label,description]:[label],'venn-label-entry',delay,260);g.dataset.set=name;
    }
   });
   const overlap=slide.querySelector('.venn-intersection');
   if(overlap)set(overlap,{enter:'fade',delay:880,duration:100});
   group([...slide.querySelectorAll('.venn-intersection-label')],'venn-conclusion-entry',1000,240);
  }
  if(n===27){mark(slide,'.timeline-axis','line',{duration:900});mark(slide,'.milestone-connector','stroke',{duration:650});enter(slide,'.milestone-note','group',230,120)}
  if(n===28){mark(slide,'.sensitivity-negative','bar-left');mark(slide,'.sensitivity-positive','bar-x');enter(slide,'.sensitivity-value','label',570,30)}
  if(n===29)enter(slide,'.field-label,.field-value','label',180,75);
  if(n>2&&n<29)slide.querySelectorAll('svg text,strong,.amount,.total b,.total strong,.value,.fact,.takeaway').forEach(counter);
 };
 document.querySelectorAll('.slide').forEach(window.preparePinboardSlide);
})();
