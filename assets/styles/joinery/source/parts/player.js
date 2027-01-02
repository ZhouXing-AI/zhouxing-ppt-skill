/* === PRESENTATION STATE === */
(()=>{const $=s=>document.querySelector(s),slides=[...document.querySelectorAll('.slide')],stage=$('#stage'),controls=$('.controls');const meta=JSON.parse($('#deck-meta').textContent);let current=0,enabled=!matchMedia('(prefers-reduced-motion: reduce)').matches,animations=[],editing=false,timer,pdfBusy=false,textInput;
const embedded=window.parent!==window&&new URLSearchParams(location.search).get('preview')==='1';
 document.body.classList.toggle('gallery-embed',embedded);
const dictionaries=JSON.parse($('#deck-ui').textContent),ui=dictionaries[(meta.ui_lang||meta.lang||'en').startsWith('zh')?'zh':'en'];
const label=(key,values={})=>ui[key].replace(/\{(\w+)\}/g,(_,k)=>values[k]??'');
[['#prev','prev'],['#next','next'],['#count','count'],['.controls','tools'],['.slide-dots','navigation']].forEach(([q,k])=>$(q).setAttribute('aria-label',label(k)));
$('#tools-toggle').setAttribute('aria-label',label('tools')+' (T)');$('#tools-toggle').title=label('tools_short');
[['#download-pdf','pdf'],['#download-pptx','pptx'],['#edit','edit'],['#save','save'],['#close-overview','close']].forEach(([q,k])=>$(q).textContent=label(k));

function fit(){const full=embedded||!!document.fullscreenElement,w=document.documentElement.clientWidth,h=document.documentElement.clientHeight,reserve=full?0:78,scale=Math.min((w-(full?0:24))/1920,(h-reserve-(full?0:24))/1080);document.documentElement.style.setProperty('--scale',scale);document.documentElement.style.setProperty('--ui-scale',Math.min(1/scale,2));document.documentElement.style.setProperty('--touch-ui-scale',1/scale);stage.style.top=(h-reserve)/2+'px'}

function finish(){textInput?.blur();animations.forEach(a=>{try{a.finish();a.cancel()}catch{a.cancel()}});animations=[]}
const tiltOrigins=new Map([...document.querySelectorAll('[data-tilt]')].map(e=>[e,e.style.transform]));
function resetTilts(){tiltOrigins.forEach((initial,e)=>e.style.transform=initial)}
/* JOINERY: hierarchy enters in layers. Decorative motion stays inside each image. */
function play(){
 finish();const s=slides[current];
 if(!enabled||editing){window.animateDeckCharts?.(s,meta.style,{instant:true});return}
 const ease='cubic-bezier(.18,.75,.22,1)',used=new Set();
 const enter=(node,delay=0,duration=650,distance=16)=>{
  if(!node||used.has(node))return;used.add(node);
  const a=node.animate([{opacity:0,translate:`0 ${distance}px`},{opacity:1,translate:'0 0'}],{duration,delay,easing:ease,fill:'both'});a.id='joinery-element-entry';animations.push(a);
 };
 // A title and its lead are separate beats rather than one moving header rectangle.
 const headings=[...s.querySelectorAll('h1,h2')].filter(n=>!n.closest('.s05-note')); 
 headings.forEach((node,i)=>enter(node,Math.min(i*35,80),700,22));
 const leads=[...s.querySelectorAll('p')].filter(n=>/subtitle|intro|(?:^|-)sub(?: |$)/.test(n.className));
 leads.forEach((node,i)=>enter(node,85+Math.min(i*25,60),660,14));
 s.querySelectorAll('.reveal,.s05-note,.s05-center,.s30-copy>p,.s28-note,[class$="-insight"],[class$="-conclusion"]').forEach((node,i)=>{
  if(used.has(node)||node.matches('header')||node.querySelector('h1,h2')||node.closest('[data-enter]'))return;
  enter(node,110+Math.min(i,6)*42,680,18);
 });
 // Static chart scaffolding arrives first. Only data marks grow or draw afterward.
 s.querySelectorAll('.chart').forEach((svg,i)=>{
  const a=svg.animate([{opacity:0},{opacity:1}],{duration:330,delay:65+Math.min(i,3)*25,easing:'ease-out',fill:'both'});a.id='joinery-chart-scaffold';animations.push(a);
 });
 s.querySelectorAll('.draw-line').forEach((node,i)=>{
  const a=node.animate([{scale:'0 1'},{scale:'1 1'}],{duration:650,delay:140+Math.min(i,5)*45,easing:ease,fill:'both'});a.id='joinery-rule-entry';animations.push(a);
 });
 // Animate the inner image so outer slot rotations, positions and sizes remain authored.
 s.querySelectorAll('.art-entrance>img,.art-entrance>svg,.s01 .art>svg,.s30-art>svg').forEach((img,i)=>{
  let stopped=false,idle=null;
  const direction=i%2?1:-1;
  const entry=img.animate([
   {opacity:0,translate:'0 24px',rotate:`${direction*1.7}deg`,scale:'.975'},
   {opacity:1,translate:'0 -2px',rotate:`${-direction*.25}deg`,scale:'1.003',offset:.8},
   {opacity:1,translate:'0 0',rotate:'0deg',scale:'1'}
  ],{duration:930,delay:100+Math.min(i,3)*60,easing:'cubic-bezier(.2,.7,.25,1)',fill:'both'});
  entry.id='joinery-art-entry';
  entry.finished.then(()=>{
   if(stopped)return;entry.cancel();
   idle=img.animate([
    {translate:'0 0',rotate:'0deg'},
    {translate:'0 -3px',rotate:`${direction*.35}deg`,offset:.5},
    {translate:'0 0',rotate:'0deg'}
   ],{duration:6400+i*350,iterations:Infinity,easing:'ease-in-out'});idle.id='joinery-art-idle';
  }).catch(()=>{});
  const stop=()=>{if(stopped)return;stopped=true;entry.cancel();idle?.cancel()};
  animations.push({finish:stop,cancel:stop});
 });
 animations.push(...(window.animateDeckCharts?.(s,meta.style)||[]));
}
function go(n){if(pdfBusy)return;finish();current=Math.max(0,Math.min(slides.length-1,n));slides.forEach((s,i)=>{s.classList.toggle('active',i===current);s.setAttribute('aria-hidden',String(i!==current))});$('#count').textContent=String(current+1).padStart(2,'0')+' / '+String(slides.length).padStart(2,'0');[...$('.slide-dots').children].forEach((b,i)=>{b.dataset.passed=String(i<current);if(i===current)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current')});$('#prev').disabled=current===0;$('#next').disabled=current===slides.length-1;stage.dataset.navTone=slides[current].dataset.tone==='dark'?'dark':(slides[current].dataset.navTone||(slides[current].dataset.tone==='orange'?'warm':'light'));document.body.dataset.pointerTone=stage.dataset.navTone;document.title=slides[current].dataset.title+' · '+meta.title;if(location.hash!=='#'+(current+1))history.replaceState(null,'','#'+(current+1));play()}
function overview(open){finish();hidePointer();setTools(false);$('.overview').classList.toggle('open',open);$('.overview').setAttribute('aria-hidden',String(!open));if(open)$('#close-overview').focus();else $('#tools-toggle').focus()}
function toast(text){$('.toast').textContent=text;$('.toast').classList.add('show');setTimeout(()=>$('.toast').classList.remove('show'),2600)}
$('.overview header span').textContent=meta.title+' / '+label('contents');$('.slide-dots').replaceChildren();slides.forEach((s,i)=>{const dot=document.createElement('button');dot.type='button';const tip=document.createElement('span');tip.className='nav-tip';tip.textContent=String(i+1).padStart(2,'0')+' / '+slides.length+' · '+s.dataset.title;dot.append(tip);dot.setAttribute('aria-label',label('slide_label',{n:i+1,total:slides.length,title:s.dataset.title}));dot.onclick=()=>go(i);$('.slide-dots').append(dot);const button=document.createElement('button');const number=document.createElement('b'),titleNode=document.createElement('span');number.textContent=String(i+1).padStart(2,'0');titleNode.textContent=s.dataset.title;button.append(number,titleNode);button.onclick=()=>{overview(false);go(i)};$('.overview-grid').append(button)});
$('#prev').onclick=()=>go(current-1);$('#next').onclick=()=>go(current+1);$('#count').onclick=()=>overview(true);$('#close-overview').onclick=()=>overview(false);$('#motion').onclick=()=>{enabled=!enabled;$('#motion').textContent=label(enabled?'motion_on':'motion_off');$('#motion').setAttribute('aria-pressed',String(enabled));enabled?play():finish();if(!enabled){hidePointer();resetTilts()}};$('#motion').textContent=label(enabled?'motion_on':'motion_off');$('#motion').setAttribute('aria-pressed',String(enabled));
async function fullscreen(){try{if(document.fullscreenElement)await document.exitFullscreen();else if(document.documentElement.requestFullscreen)await document.documentElement.requestFullscreen();else toast(label('fullscreen_hint'))}catch{toast(label('fullscreen_hint'))}}
$('#full').onclick=fullscreen;
let toolsTimer=null;
function cancelToolsHide(){clearTimeout(toolsTimer);toolsTimer=null}
function setTools(open){const visible=!document.fullscreenElement||editing||matchMedia('(hover:none)').matches||open;document.body.classList.toggle('tools-open',visible);$('#tools-toggle').setAttribute('aria-expanded',String(visible));controls.setAttribute('aria-hidden',String(!visible));controls.inert=!visible}
function hideToolsLater(){if(!document.fullscreenElement||toolsTimer!==null)return;toolsTimer=setTimeout(()=>{toolsTimer=null;if(!controls.matches(':hover')&&!controls.querySelector(':focus-visible'))setTools(false)},120)}
function fullLabel(root=document,full=!!document.fullscreenElement){const button=root.querySelector('#full');button.querySelector('.full-label').textContent=label(full?'exit_full':'full');button.setAttribute('aria-label',label(full?'exit_full':'full'));button.title=label(full?'exit_full':'full')+' (F)';button.querySelector('path').setAttribute('d',full?'M3 8h5V3M16 3v5h5M21 16h-5v5M8 21v-5H3':'M8 3H3v5M16 3h5v5M21 16v5h-5M8 21H3v-5')}
fullLabel();
$('#tools-toggle').onclick=()=>{setTools(!document.body.classList.contains('tools-open'));hideToolsLater()};
controls.addEventListener('pointerenter',cancelToolsHide);controls.addEventListener('pointerleave',hideToolsLater);
document.addEventListener('pointermove',e=>{if(!document.fullscreenElement)return;if(e.clientY>document.documentElement.clientHeight-88||controls.contains(e.target)){cancelToolsHide();setTools(true)}else if(document.body.classList.contains('tools-open'))hideToolsLater()});
document.documentElement.addEventListener('pointerleave',hideToolsLater);
document.addEventListener('fullscreenchange',()=>{cancelToolsHide();document.body.classList.toggle('presenting',!!document.fullscreenElement);if(document.activeElement===$('#full'))document.activeElement.blur();setTools(false);fullLabel();fit()});
/* === LOCAL EDITING AND DOWNLOAD === */
document.querySelectorAll('.slide h1,.slide h2,.slide h3,.slide p,.slide .eyebrow,.slide [data-edit]').forEach(e=>e.dataset.edit='true');
/* Unified text-only editor: blank clicks finish; selection and IME stay local. */
let editComposing=false,editExitPending=false,editPointer=null;
const editSVGInputs=true;
const editGraphics='[data-artwork-slot],svg,img,picture,canvas,video,audio,iframe,object';
function editableText(target){
  if(!(target instanceof Element))return null;
  // JOINERY/PINBOARD edit real SVG labels through native text inputs. Their
  // original SVG-to-input bridge remains responsible for caret and typography.
  if(editSVGInputs){
    const input=target.closest('.joinery-text-input,.pinboard-text-input');
    if(input)return input;
    const text=target.closest('.slide svg text');
    if(text)return text;
  }
  const element=target.closest('.slide [data-edit]');
  return element instanceof HTMLElement&&!element.closest(editGraphics)&&!element.querySelector(editGraphics)?element:null;
}
function setEditing(next){
  next=Boolean(next);
  if(!next&&editComposing){editExitPending=true;return false}
  editExitPending=false;
  if(editing===next)return true;
  editing=next;finish();hidePointer();
  document.body.classList.toggle('editing',editing);
  document.querySelectorAll('.slide [data-edit]').forEach(element=>element.setAttribute('contenteditable',String(editing&&element instanceof HTMLElement&&editableText(element)===element)));
  // Graphics must never inherit editability from a surrounding text container.
  stage.querySelectorAll(editGraphics).forEach(element=>element.setAttribute('contenteditable','false'));
  if(!editing){
    const active=document.activeElement;
    if(editableText(active))active.blur();
    window.liftRefreshGlassMetrics?.();
  }
  $('#edit').textContent=label(editing?'done':'edit');
  $('#edit').setAttribute('aria-pressed',String(editing));
  setTools(false);
  if(editing)toast(label('edit_hint'));
  return true;
}
function edit(){setEditing(!editing)}
$('#edit').onclick=edit;
$('#edit').setAttribute('aria-pressed','false');
document.addEventListener('compositionstart',event=>{
  if(editing&&editableText(event.target)){editComposing=true;editExitPending=false}
},true);
document.addEventListener('compositionend',event=>{
  if(!editableText(event.target))return;
  editComposing=false;
  // The final input event follows compositionend; refresh after it commits.
  setTimeout(()=>{if(editExitPending&&!editComposing)setEditing(false)},0);
},true);
document.addEventListener('pointerdown',event=>{
  editPointer=editing&&event.isPrimary&&event.button===0?{
    id:event.pointerId,x:event.clientX,y:event.clientY,
    text:Boolean(editableText(event.target)),moved:false
  }:null;
},true);
document.addEventListener('pointermove',event=>{
  if(editPointer?.id===event.pointerId&&Math.hypot(event.clientX-editPointer.x,event.clientY-editPointer.y)>6)editPointer.moved=true;
},true);
document.addEventListener('pointercancel',()=>{editPointer=null},true);
document.addEventListener('pointerup',()=>{
  const ended=editPointer;
  setTimeout(()=>{if(editPointer===ended)editPointer=null},0);
},true);
document.addEventListener('click',event=>{
  if(!editing||pdfBusy||window.artworkEditor?.isOpen)return;
  const target=event.target instanceof Element?event.target:null;
  if(!target)return;
  if(editableText(target)){editExitPending=false;return}
  // Controls retain their actions, especially Edit's toggle and Save/PDF.
  if(target.closest('.overview,#artwork-editor-root,button,input,textarea,select,a,[role="button"]'))return;
  // A selection drag may finish on the background; it is still text selection.
  if(editPointer?.text||editPointer?.moved)return;
  setEditing(false);
},true);
/* Unified text-only editor end */

/* A native transparent input preserves SVG typography, IME and precise click-to-caret. */
stage.addEventListener('pointerdown',event=>{
 const hit=event.target.closest('text');if(!editing||!hit||event.button!==0)return;
 event.preventDefault();textInput?.blur();
 // A positioned tspan is its own editable line; unpositioned number/unit spans stay together.
 const positioned=event.target.closest('tspan[x][y],tspan[x][dy]');
 const text=positioned||hit,input=document.createElement('input');
 input.type='text';input.className='joinery-text-input';input.value=text.textContent;input.spellcheck=false;
 input.setAttribute('aria-label',(meta.lang||'').startsWith('zh')?'幻灯片文字':'Slide text');
 const styles=getComputedStyle(text),oldHTML=text.innerHTML;
 for(const name of ['fontFamily','fontSize','fontWeight','fontStyle','fontVariationSettings','fontFeatureSettings','fontKerning','fontStretch','letterSpacing','direction'])input.style[name]=styles[name];
 input.style.caretColor=styles.fill;
 const anchor=text.getAttribute('text-anchor')||styles.textAnchor,box=text.getBBox();
 const firstWidth=text.getComputedTextLength(),firstX=text.getNumberOfChars()?text.getStartPositionOfChar(0).x:box.x;
 function caretAt(x,y){
  const matrix=text.getScreenCTM(),count=text.getNumberOfChars();if(!matrix||!count)return 0;
  const point=new DOMPoint(x,y).matrixTransform(matrix.inverse());
  const bounds=[...new Intl.Segmenter(document.documentElement.lang,{granularity:'grapheme'}).segment(input.value)].map(p=>p.index);bounds.push(input.value.length);
  let nearest=0,distance=Infinity;
  for(const offset of bounds){const pos=offset<count?text.getStartPositionOfChar(offset):text.getEndPositionOfChar(count-1),d=Math.abs(point.x-pos.x);if(d<distance){distance=d;nearest=offset}}
  return nearest;
 }
 function align(){const matrix=text.getScreenCTM();if(!matrix)return;const width=text.getComputedTextLength(),left=firstX+(firstWidth-width)*(anchor==='middle'?.5:anchor==='end'?1:0),{a,b,c,d,e,f}=matrix;input.style.width=Math.max(22,width+10)+'px';input.style.height=box.height+'px';input.style.transform='matrix('+[a,b,c,d,a*left+c*box.y+e,b*left+d*box.y+f].join(',')+')'}
 input.addEventListener('input',()=>{text.textContent=input.value;align()});
 input.addEventListener('keydown',e=>{if(editComposing||e.isComposing||e.keyCode===229)return;if(e.key==='Enter')input.blur();if(e.key==='Escape'){e.preventDefault();e.stopPropagation();setEditing(false)}});
 const anchorOffset=caretAt(event.clientX,event.clientY);
 function drag(e){if(e.pointerId!==event.pointerId)return;const end=caretAt(e.clientX,e.clientY);input.setSelectionRange(Math.min(anchorOffset,end),Math.max(anchorOffset,end),end<anchorOffset?'backward':'forward');e.preventDefault()}
 function release(e){if(e&&e.pointerId!==event.pointerId)return;document.removeEventListener('pointermove',drag);document.removeEventListener('pointerup',release);document.removeEventListener('pointercancel',release)}
 function disposeTextInput(){release();input.remove();if(textInput===input)textInput=undefined}
 input.onblur=()=>{release();if(editComposing){input.addEventListener('compositionend',()=>setTimeout(disposeTextInput,0),{once:true});return}disposeTextInput()};document.body.append(input);textInput=input;align();input.focus({preventScroll:true});input.setSelectionRange(anchorOffset,anchorOffset);
 document.addEventListener('pointermove',drag,{passive:false});document.addEventListener('pointerup',release);document.addEventListener('pointercancel',release);
});
window.addEventListener('resize',()=>textInput?.blur());
document.addEventListener('paste',event=>{if(!editing||!event.target.closest('[contenteditable="true"]'))return;event.preventDefault();const text=event.clipboardData?.getData('text/plain');if(text!==undefined)document.execCommand('insertText',false,text)});

$('#save').onclick=()=>{finish();const clone=document.documentElement.cloneNode(true);clone.querySelectorAll('.joinery-text-input').forEach(n=>n.remove());window.artworkEditor?.prepareClone(clone);clone.querySelectorAll('[data-tilt]').forEach(e=>e.style.transform='');clone.querySelector('body').classList.remove('editing','presenting','controls-on','tools-open','gallery-embed');clone.querySelectorAll('[contenteditable]').forEach(e=>e.removeAttribute('contenteditable'));clone.querySelector('.overview').classList.remove('open');clone.querySelector('.overview-grid').innerHTML='';clone.querySelector('.slide-dots').replaceChildren();themeCursor?.prepareClone(clone);clone.querySelector('.toast').classList.remove('show');clone.querySelector('.toast').textContent='';clone.querySelector('#tools-toggle').setAttribute('aria-expanded','false');clone.querySelector('.controls').setAttribute('aria-hidden','true');clone.querySelector('#edit').textContent=label('edit');fullLabel(clone,false);const blob=new Blob(['<!doctype html>\n'+clone.outerHTML],{type:'text/html'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=(meta.download_name||'presentation.html');a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};
$('#download-pdf').onclick=async()=>{if(pdfBusy)return;window.artworkEditor?.close();pdfBusy=true;hidePointer();finish();const buttons=[...controls.querySelectorAll('button')],states=buttons.map(b=>b.disabled);buttons.forEach(b=>b.disabled=true);try{await window.joineryReady?.();await exportDeckPDF({slides,meta,progress:(n,total)=>$('#download-pdf').textContent=label('pdf_progress',{n,total})});toast(label('pdf_done'))}catch(error){console.error(error);toast(label('pdf_error'))}finally{pdfBusy=false;buttons.forEach((b,i)=>b.disabled=states[i]);$('#download-pdf').textContent=label('pdf')}};
$('#download-pptx').onclick=async()=>{if(pdfBusy)return;window.artworkEditor?.close();pdfBusy=true;hidePointer();finish();const buttons=[...controls.querySelectorAll('button')],states=buttons.map(b=>b.disabled);buttons.forEach(b=>b.disabled=true);try{await exportDeckPPTX({slides,meta,progress:(n,total)=>$('#download-pptx').textContent=label('pptx_progress',{n,total})});toast(label('pptx_done'))}catch(error){console.error(error);toast(label('pptx_error'))}finally{pdfBusy=false;buttons.forEach((b,i)=>b.disabled=states[i]);$('#download-pptx').textContent=label('pptx')}};
/* === KEYBOARD / TOUCH / POINTER === */
document.addEventListener('keydown',e=>{if(window.artworkEditor?.isOpen||pdfBusy||editComposing||e.isComposing||e.keyCode===229)return;if(editing&&e.key!=='Escape')return;if(e.ctrlKey||e.metaKey||e.altKey)return;if(['ArrowRight','ArrowDown','PageDown',' '].includes(e.key)){if(e.key===' '&&e.target.closest('button'))return;e.preventDefault();go(current+1)}else if(['ArrowLeft','ArrowUp','PageUp'].includes(e.key)){e.preventDefault();go(current-1)}else if(e.key==='Home')go(0);else if(e.key==='End')go(slides.length-1);else if(e.key.toLowerCase()==='t'){setTools(!document.body.classList.contains('tools-open'));if(document.body.classList.contains('tools-open'))$('#count').focus()}else if(e.key.toLowerCase()==='f')fullscreen();else if(e.key.toLowerCase()==='o')overview(!$('.overview').classList.contains('open'));else if(e.key.toLowerCase()==='e')edit();else if(e.key==='Escape'){if(editing)edit();setTools(false);overview(false)}});
/* One slide per vertical wheel gesture; ignore inertia, editing, zoom and scrollable UI. */
let wheelLast=0,wheelTotal=0,wheelUsed=false,wheelFlip=-Infinity;
document.addEventListener('wheel',e=>{
 if(window.artworkEditor?.isOpen||pdfBusy||editing||$('.overview').classList.contains('open')||e.ctrlKey||e.metaKey||e.altKey||e.target.closest('input,textarea,select,[contenteditable="true"],.controls,.overview'))return;
 if(Math.abs(e.deltaY)<=Math.abs(e.deltaX)||!e.deltaY)return;
 e.preventDefault();const now=performance.now();
 if(now-wheelLast>120){wheelTotal=0;wheelUsed=false}wheelLast=now;
 if(wheelUsed||now-wheelFlip<300)return;
 const delta=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?innerHeight:1);
 if(wheelTotal&&Math.sign(delta)!==Math.sign(wheelTotal))wheelTotal=0;
 wheelTotal+=delta;if(Math.abs(wheelTotal)<2)return;
 wheelUsed=true;wheelFlip=now;go(current+(wheelTotal>0?1:-1));
},{passive:false});
let touch;stage.addEventListener('touchstart',e=>touch=e.touches[0].clientX,{passive:true});stage.addEventListener('touchend',e=>{if(editing||window.artworkEditor?.isOpen)return;const dx=e.changedTouches[0].clientX-touch;if(Math.abs(dx)>50)go(current+(dx<0?1:-1))},{passive:true});
document.querySelectorAll('[data-tilt]').forEach(el=>{const initial=el.style.transform;el.addEventListener('pointermove',e=>{if(!enabled||editing||window.artworkEditor?.isOpen)return;const r=el.getBoundingClientRect();el.style.transform=`perspective(1300px) rotateX(${(e.clientY-r.top-r.height/2)/r.height*-2.4}deg) rotateY(${(e.clientX-r.left-r.width/2)/r.width*3.2}deg)`});el.addEventListener('pointerleave',()=>el.style.transform=initial)});

/* Approved compact theme cursor. Editing and controls keep native affordances. */
const themeCursor=window.createThemeCursor?.({stage,theme:meta.style,canUse:()=>enabled&&!editing&&!pdfBusy&&!window.artworkEditor?.isOpen&&!$('.overview').classList.contains('open')});
function hidePointer(){themeCursor?.hide()}


document.querySelectorAll('[data-restart]').forEach(b=>b.onclick=()=>go(0));matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',e=>{if(e.matches){enabled=false;finish();resetTilts();$('#motion').textContent=label('motion_off');$('#motion').setAttribute('aria-pressed','false')}});window.addEventListener('resize',fit);window.deck={go,finish,finishEditing:()=>setEditing(false),get editing(){return editing},get current(){return current},get motion(){return enabled},get busy(){return pdfBusy}};setTools(false);fit();go(Math.max(0,(parseInt(location.hash.slice(1))||1)-1));document.fonts.ready.then(()=>{fit();if(embedded)window.parent.postMessage({type:'blend-preview-ready'},'*')});
 if(embedded)window.addEventListener('message',e=>{if(e.source!==window.parent)return;if(e.data?.type==='blend-preview-go'&&Number.isInteger(e.data.page))go(e.data.page);else if(e.data?.type==='blend-preview-stop')finish()});
})();
