// Use the native SVG cursor for the exact hotspot; the ink impressions expire on their own.
function attachPressInk(surface, enabled) {
  const fine = matchMedia('(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)');
  let last = 0, x, y;
  const eligible = e => fine.matches && e.pointerType==='mouse' && enabled(e)
    && !e.target.closest('button,a,input,select,dialog form,.dots');
  function stamp(e, pressed) {
    if (!eligible(e)) return;
    const now = performance.now();
    const dx = x===undefined ? 0 : e.clientX-x, dy = y===undefined ? 0 : e.clientY-y;
    if (!pressed && (now-last<36 || (x!==undefined && Math.hypot(dx,dy)<5))) return;
    last=now;x=e.clientX;y=e.clientY;
    const mark = document.createElement('span');
    mark.setAttribute('aria-hidden','true');mark.dataset.pressInk='';
    const host = surface.closest('dialog') || document.body;
    const dist = Math.max(1,Math.hypot(dx,dy));
    const left = x - (pressed?6:6*dx/dist), top = y - (pressed?6:6*dy/dist);
    mark.style.cssText='pointer-events:none;position:fixed;z-index:4000;left:'+left+'px;top:'+top+'px;'
      +(pressed?'width:12px;height:12px;border-radius:50%;border:1.5px solid #c54139;box-shadow:1px 1px 0 #fff6e8;':'width:3px;height:3px;border-radius:50%;background:#c54139;box-shadow:2px 1px 0 #f1b333;');
    host.append(mark);
    const animation=mark.animate([{opacity:.78,transform:'scale(1)'},{opacity:0,transform:pressed?'scale(2.1)':'scale(.4)'}],{duration:pressed?220:135,easing:'ease-out'});
    animation.onfinish=()=>mark.remove();
  }
  surface.addEventListener('pointermove',e=>stamp(e,false));
  surface.addEventListener('pointerdown',e=>stamp(e,true));
  surface.addEventListener('pointerleave',()=>{x=y=undefined});
}

// Animate data marks without transforming axes, captions, or the slide canvas.
// Cleanup restores exact authored values and geometry before editing or exporting.
let pressMotionId = 0;
function animatePressData(slide) {
  const ns='http://www.w3.org/2000/svg';
  const svg=slide.querySelector('svg');
  const defs=document.createElementNS(ns,'defs');
  const changes=[];
  const counts=[...slide.querySelectorAll('[data-count]')].flatMap(node=>{
    const final=node.textContent;
    const match=final.match(/^([+−¥￥$€-]?)(\d[\d,]*(?:\.\d+)?)(%|\/\d+)?$/);
    if(!match)return [];
    const decimals=(match[2].split('.')[1]||'').length;
    return [{node,final,prefix:match[1],suffix:match[3]||'',value:Number(match[2].replaceAll(',','')),decimals,commas:match[2].includes(',')}];
  });
  function shape(tag,attributes) {
    const node=document.createElementNS(ns,tag);
    Object.entries(attributes).forEach(([key,value])=>node.setAttribute(key,value));
    return node;
  }
  slide.querySelectorAll('[data-chart-motion]').forEach(node=>{
    const box=node.getBBox();
    const mode=node.dataset.chartMotion;
    const clip=shape('clipPath',{id:'overprint-data-'+(++pressMotionId),clipPathUnits:'userSpaceOnUse'});
    const mask=shape(mode==='radial'?'path':'rect',{});
    clip.append(mask);defs.append(clip);
    changes.push({node,box,mode,mask,previous:node.getAttribute('clip-path')});
    node.setAttribute('clip-path','url(#'+clip.id+')');
  });
  svg.prepend(defs);
  let frame,closed=false;
  function update(progress) {
    const ease=1-Math.pow(1-progress,3);
    counts.forEach(({node,prefix,suffix,value,decimals,commas})=>{
      let number=(value*ease).toFixed(decimals);
      if(commas)number=number.replace(/\B(?=(\d{3})+(?!\d))/g,',');
      node.textContent=prefix+number+suffix;
    });
    changes.forEach(({node,box,mode,mask})=>{
      if(mode==='radial') {
        const cx=Number(node.dataset.cx),cy=Number(node.dataset.cy),r=Number(node.dataset.radius);
        const start=Number(node.dataset.start ?? -90)*Math.PI/180;
        const sweep=Number(node.dataset.sweep ?? 360)*progress;
        const x=cx+r*Math.cos(start),y=cy+r*Math.sin(start);
        const end=start+sweep*Math.PI/180;
        let d=`M${cx} ${cy}L${x} ${y}`;
        if(sweep>=359.999) d=`M${cx-r} ${cy}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0Z`;
        else if(sweep>0) d+=`A${r} ${r} 0 ${sweep>180?1:0} 1 ${cx+r*Math.cos(end)} ${cy+r*Math.sin(end)}Z`;
        else d=`M${cx} ${cy}Z`;
        mask.setAttribute('d',d);
      } else {
        // Extra stroke padding is outside the data extent, never on the reveal edge.
        const p=mode==='wipe-x'?progress:ease;
        const attrs=mode==='grow-y'
          ? {x:box.x-5,y:box.y+box.height*(1-p),width:box.width+10,height:box.height*p+5}
          : {x:box.x-5,y:box.y-5,width:(box.width+10)*p,height:box.height+10};
        Object.entries(attrs).forEach(([key,value])=>mask.setAttribute(key,value));
        // No one-pixel sliver before the first frame.
        if(progress===0)mask.setAttribute(mode==='grow-y'?'height':'width','0');
      }
    });
  }
  function stop() {
    if(closed)return;
    closed=true;cancelAnimationFrame(frame);
    counts.forEach(({node,final})=>node.textContent=final);
    changes.forEach(({node,previous})=>previous===null?node.removeAttribute('clip-path'):node.setAttribute('clip-path',previous));
    defs.remove();
  }
  update(0);
  const start=performance.now()+140;
  function tick(now) {
    const progress=Math.max(0,Math.min(1,(now-start)/1050));
    update(progress);
    if(progress===1)stop();else frame=requestAnimationFrame(tick);
  }
  frame=requestAnimationFrame(tick);
  return stop;
}

function setPressArtwork(slot, asset) {
  const original = slot.querySelector('[data-original-art]');
  const previous = slot.querySelector('image');
  previous?.remove();
  if (asset.id === slot.dataset.artworkDefault) {
    original.removeAttribute('display');
    return;
  }
  const image = document.createElementNS(slot.namespaceURI,'image');
  const attrs = {x:-124,y:-144,width:248,height:288,href:asset.data_url};
  Object.entries(attrs).forEach(([key,value])=>image.setAttribute(key,value));
  original.setAttribute('display','none');
  slot.append(image);
}

(() => {
  const $ = selector => document.querySelector(selector);
  const params = new URLSearchParams(location.search);
  const lang = document.documentElement.dataset.defaultLang==='en'?'en':'zh';
  const embedded = params.get('preview')==='1' && parent!==window;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const touch = matchMedia('(hover:none)');
  const stage = $('#stage'), tools = $('#tools-menu'), directory = $('.overview');
  const ui = JSON.parse($('#deck-ui').textContent)[lang];
  const meta = JSON.parse($('#deck-meta').textContent);
  meta.lang=lang;
  $('#deck-meta').textContent=JSON.stringify(meta);

  const slides = [...stage.querySelectorAll('[data-slide]')];
  const list = slides.filter(s=>(s.dataset.lang||lang)===lang);
  const slotLabels={fan:['扇纹','Fan'],lens:['透镜','Lens'],rosette:['花结','Rosette']};
  list.forEach(slide=>{
    slide.classList.add('slide');
    slide.dataset.title=slide.querySelector('desc').textContent;
    slide.setAttribute('data-print','');
    slide.querySelectorAll('[data-artwork-slot]').forEach(slot=>{
      slot.dataset.artworkLabel=slide.dataset.title+' · '+slotLabels[slot.dataset.artworkSlot][lang==='en'?1:0];
    });
  });
  slides.filter(s=>(s.dataset.lang||lang)!==lang).forEach(s=>{
    s.hidden=true;s.classList.remove('slide','active');s.removeAttribute('data-print');
  });
  document.documentElement.lang=lang==='en'?'en':'zh-CN';

  let current, toastTimer, textInput, hideTimer;
  let animations = [], stopData;
  let motion = !reduced.matches, editing = false, exporting = false;
  const tr = (zh, en) => lang==='en'?en:zh;
  const clamp = n => Math.max(1,Math.min(list.length,n));
  const page = () => clamp(parseInt(location.hash.slice(1),10)||1);
  const full = () => !!document.fullscreenElement;
  const label = (node,value) => {node.setAttribute('aria-label',value);node.removeAttribute('title')};
  const overlayOpen = () => directory.classList.contains('open') || window.artworkEditor?.isOpen;
  function setTools(open) {
    const visible = !embedded && (!full() || editing || touch.matches || open);
    document.body.classList.toggle('tools-open',visible);
    tools.inert=!visible;
    tools.setAttribute('aria-hidden',String(!visible));
    $('#tools-toggle').setAttribute('aria-expanded',String(visible));
  }
  function toast(message) {
    const node=$('.toast');
    clearTimeout(toastTimer);
    node.textContent=message;
    node.classList.add('show');
    toastTimer=setTimeout(()=>node.classList.remove('show'),2600);
  }
  function finish() {
    stopData?.();stopData=undefined;
    animations.forEach(animation=>animation.cancel());
    animations=[];
  }
  function play() {
    finish();
    if(!motion || reduced.matches || editing || exporting)return;
    let textIndex=0, graphicIndex=0;
    current.querySelectorAll('[data-entrance]').forEach(element=>{
      if(element.querySelector('[data-chart-motion],[data-count]'))return;
      const graphic=element.dataset.entrance==='graphic';
      const order=graphic?graphicIndex++:textIndex++;
      const delay=(graphic?100:35)+Math.min(order,7)*40;
      animations.push(element.animate(
        [{opacity:0,translate:'0 9px'},{opacity:1,translate:'0 0'}],
        {duration:graphic?440:420,delay,easing:'cubic-bezier(.2,.8,.2,1)',fill:'both'}
      ));
    });
    stopData=animatePressData(current);
  }
  function fitNavigation() {
    // The shared player is authored at 1920×1080; Overprint's drawing is 1600×900.
    // Match the shared player's final dot size and canvas-relative bottom inset.
    stage.style.setProperty('--ui-scale',Math.min(stage.clientWidth/960,1));
    stage.style.setProperty('--touch-ui-scale',1);
  }
  function show() {
    const n = page(), next = list[n-1];
    if (next!==current) {
      textInput?.blur();
      finish();
      current=next;
      list.forEach(slide=>{
        const active=slide===next;
        slide.classList.toggle('active',active);
        slide.setAttribute('aria-hidden',String(!active));
        slide.hidden=!active;
      });
      play();
    }
    document.title=current.dataset.title+' · '+meta.title;
    $('#prev').disabled=n===1;$('#next').disabled=n===list.length;
    $('#count').textContent=String(n).padStart(2,'0')+' / '+list.length;
    $('#edit').textContent=editing?ui.done:ui.edit;
    $('#edit').setAttribute('aria-pressed',String(editing));
    $('#motion').textContent=motion?ui.motion_on:ui.motion_off;
    $('#motion').setAttribute('aria-pressed',String(motion));
    $('#download-pdf').textContent=ui.pdf;
    const fullLabel=full()?ui.exit_full:ui.full;
    $('#full .full-label').textContent=fullLabel;label($('#full'),fullLabel+' (F)');
    $('#full path').setAttribute('d',full()?'M3 8h5V3M16 3v5h5M21 16h-5v5M8 21v-5H3':'M8 3H3v5M16 3h5v5M21 16v5h-5M8 21H3v-5');
    document.body.classList.toggle('still',!motion || reduced.matches);
    document.body.classList.toggle('editing',editing);
    document.body.classList.toggle('presenting',full());
    [...$('.slide-dots').children].forEach((dot,i)=>{
      dot.dataset.passed=String(i<n-1);
      if(i===n-1)dot.setAttribute('aria-current','step');else dot.removeAttribute('aria-current');
    });
    const ground=current.querySelector('svg > rect');
    const color=ground?.getAttribute('fill') || '#fff6e8';
    const rgb=/^#[0-9a-f]{6}$/i.test(color)?[1,3,5].map(i=>parseInt(color.slice(i,i+2),16)):[255,246,232];
    const dark=(rgb[0]*.2126+rgb[1]*.7152+rgb[2]*.0722)<135;
    stage.dataset.navTone=dark?'dark':'light';
    fitNavigation();
  }
  function go(n) {
    if(exporting)return;
    const index=clamp(n);
    try {history.replaceState(null,'','#'+index)}
    catch {location.hash=index}
    show();
  }

  function overview(open) {
    finish();directory.classList.toggle('open',open);
    directory.setAttribute('aria-hidden',String(!open));setTools(false);
    if(open)$('#close-overview').focus();else $('#count').focus();
  }
  label($('#count'),ui.count);label($('#prev'),ui.prev);label($('#next'),ui.next);
  label(tools,ui.tools);label($('#tools-toggle'),ui.tools_short);label($('.slide-dots'),ui.navigation);
  $('#save').textContent=ui.save;$('#close-overview').textContent=ui.close;
  $('.overview header span').textContent=meta.title+' / '+ui.contents;
  if(!embedded)list.forEach((slide,i)=>{
    const title=slide.dataset.title;
    const dot=document.createElement('button');
    label(dot,ui.slide_label.replace('{n}',i+1).replace('{total}',list.length).replace('{title}',title));
    dot.onclick=()=>go(i+1);$('.slide-dots').append(dot);
    const button=document.createElement('button'),number=document.createElement('b');
    number.textContent=String(i+1).padStart(2,'0');
    button.append(number,title);button.onclick=()=>{overview(false);go(i+1)};
    $('.overview-grid').append(button);
  });

  /* Overprint unified text-only editing: 20261126 */
  let editComposing=false, editExitPending=false, editPointer=null;
  function editableText(target) {
    if(!(target instanceof Element))return null;
    if(target.closest('.overprint-text-input'))return target.closest('.overprint-text-input');
    const text=target.closest('.slide text');
    return text&&!text.closest('[data-artwork-slot],defs')?text:null;
  }
  function setEditing(next) {
    next=Boolean(next);
    if(!next&&editComposing){editExitPending=true;return false}
    editExitPending=false;
    if(editing===next)return true;
    textInput?.blur();finish();editing=next;setTools(false);show();
    if(editing)toast(ui.edit_hint);
    return true;
  }
  function editMode(){setEditing(!editing)}
  document.addEventListener('compositionstart',event=>{
    if(editing&&event.target.matches('.overprint-text-input')){editComposing=true;editExitPending=false}
  },true);
  document.addEventListener('compositionend',event=>{
    if(!event.target.matches('.overprint-text-input'))return;
    editComposing=false;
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
    const ended=editPointer;setTimeout(()=>{if(editPointer===ended)editPointer=null},0);
  },true);
  document.addEventListener('click',event=>{
    if(!editing||exporting||overlayOpen())return;
    const target=event.target instanceof Element?event.target:null;
    if(!target)return;
    if(editableText(target)){editExitPending=false;return}
    if(target.closest('.overview,#artwork-editor-root,button,input,textarea,select,a,[role="button"]'))return;
    if(editPointer?.text||editPointer?.moved)return;
    setEditing(false);
  },true);
  /* Overprint unified text-only editing end */
  // A native text field supplies selection, IME, caret, and undo. The SVG stays visible
  // and follows each input so its original typography and transforms also reach exports.
  stage.addEventListener('pointerdown',event=>{
    const text=editableText(event.target);
    if(!editing || !text || text.localName!=='text' || event.button!==0)return;
    event.preventDefault();
    textInput?.blur();
    const input=document.createElement('input');
    input.type='text';input.className='overprint-text-input';input.value=text.textContent;input.spellcheck=false;
    label(input,tr('幻灯片文字','Slide text'));
    const styles=getComputedStyle(text);
    for(const name of ['fontFamily','fontSize','fontWeight','fontStyle','fontVariationSettings','fontFeatureSettings','fontKerning','fontStretch','letterSpacing','direction']){
      input.style[name]=styles[name];
    }
    input.style.caretColor=styles.fill;

    const anchor=text.getAttribute('text-anchor');
    const box=text.getBBox();
    const firstWidth=text.getComputedTextLength();
    const firstX=text.getNumberOfChars()?text.getStartPositionOfChar(0).x:box.x;
    // Find the nearest insertion boundary in the SVG's own coordinates. This
    // respects the actual font, kerning, text anchor, stage scale, and rotation.
    function caretAt(clientX,clientY) {
      const matrix=text.getScreenCTM();
      const count=text.getNumberOfChars();
      if(!matrix || !count)return 0;
      const point=new DOMPoint(clientX,clientY).matrixTransform(matrix.inverse());
      const boundaries=[...new Intl.Segmenter(document.documentElement.lang,{granularity:'grapheme'}).segment(input.value)].map(part=>part.index);
      boundaries.push(input.value.length);
      let nearest=0,distance=Infinity;
      for(const offset of boundaries) {
        const pos=offset<count?text.getStartPositionOfChar(offset):text.getEndPositionOfChar(count-1);
        const delta=Math.abs(point.x-pos.x);
        if(delta<distance){distance=delta;nearest=offset}
      }
      return nearest;
    }
    function align() {
      const matrix=text.getScreenCTM();
      if(!matrix)return;
      const width=text.getComputedTextLength();
      const left=firstX+(firstWidth-width)*(anchor==='middle'?.5:anchor==='end'?1:0);
      const {a,b,c,d,e,f}=matrix;
      const x=a*left+c*box.y+e,y=b*left+d*box.y+f;
      input.style.width=Math.max(22,width+10)+'px';
      input.style.height=box.height+'px';
      input.style.transform='matrix('+[a,b,c,d,x,y].join(',')+')';
    }
    input.addEventListener('input',()=>{text.textContent=input.value;align()});
    input.addEventListener('keydown',e=>{
      if(editComposing||e.isComposing||e.keyCode===229)return;
      if(e.key==='Enter')input.blur();
      if(e.key==='Escape'){e.preventDefault();e.stopPropagation();setEditing(false)}
    });
    // The first press lands on SVG text; carry that press into a normal drag
    // selection. Later clicks, double clicks, keyboard selection and IME are native.
    const anchorOffset=caretAt(event.clientX,event.clientY);
    function drag(move) {
      if(move.pointerId!==event.pointerId)return;
      const end=caretAt(move.clientX,move.clientY);
      input.setSelectionRange(Math.min(anchorOffset,end),Math.max(anchorOffset,end),end<anchorOffset?'backward':'forward');
      move.preventDefault();
    }
    function release(up) {
      if(up && up.pointerId!==event.pointerId)return;
      document.removeEventListener('pointermove',drag);
      document.removeEventListener('pointerup',release);
      document.removeEventListener('pointercancel',release);
    }
    function disposeInput(){release();input.remove();if(textInput===input)textInput=undefined}
    input.onblur=()=>{
      if(editComposing){release();input.addEventListener('compositionend',()=>setTimeout(disposeInput,0),{once:true});return}
      disposeInput();
    };
    document.body.append(input);
    textInput=input;align();input.focus({preventScroll:true});
    input.setSelectionRange(anchorOffset,anchorOffset);
    document.addEventListener('pointermove',drag,{passive:false});
    document.addEventListener('pointerup',release);
    document.addEventListener('pointercancel',release);
  });
  window.addEventListener('resize',()=>{textInput?.blur();fitNavigation()});
  function download(blob,name) { const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),3000) }
  function save() {
    finish();
    const copy=document.documentElement.cloneNode(true);
    copy.querySelectorAll('[data-overprint-ink]').forEach(mark=>mark.remove());
    copy.dataset.defaultLang=lang;copy.classList.remove('gallery-frame');copy.querySelector('body').className='';
    window.artworkEditor?.prepareClone(copy);
    copy.querySelectorAll('.overprint-text-input').forEach(node=>node.remove());
    copy.querySelector('.overview').classList.remove('open');
    copy.querySelector('.overview-grid').replaceChildren();
    copy.querySelector('.slide-dots').replaceChildren();
    copy.querySelector('.toast').classList.remove('show');
    download(new Blob(['<!doctype html>\n',copy.outerHTML],{type:'text/html'}),meta.download_name||'presentation.html');
  }
  async function pdf() {
    if(exporting)return;
    finish();exporting=true;tools.querySelectorAll('button').forEach(b=>b.disabled=true);
    try {
      await document.fonts.ready;
      const doc=await PDFLib.PDFDocument.create();doc.setTitle('Overprint');
      const canvas=document.createElement('canvas');canvas.width=1600;canvas.height=900;
      for (const [i,s] of list.entries()) {
        $('#download-pdf').textContent=ui.pdf_progress.replace('{n}',i+1).replace('{total}',list.length);
        const svg=s.querySelector('svg').cloneNode(true);svg.setAttribute('width','1600');svg.setAttribute('height','900');
        canvas.getContext('2d').clearRect(0,0,1600,900);
        const css=document.createElementNS(svg.namespaceURI,'style');css.textContent=$('#type').textContent;svg.prepend(css);
        const url=URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml;charset=utf-8'}));
        try {const img=new Image();img.src=url;await img.decode();canvas.getContext('2d').drawImage(img,0,0)} finally {URL.revokeObjectURL(url)}
        const blob=await new Promise(resolve=>canvas.toBlob(resolve,'image/jpeg',.96));
        const image=await doc.embedJpg(await blob.arrayBuffer());doc.addPage([960,540]).drawImage(image,{width:960,height:540});
      }
      download(new Blob([await doc.save()],{type:'application/pdf'}),(meta.download_name||'presentation').replace(/\.html?$/i,'')+'.pdf');
      toast(ui.pdf_done);
    } catch(error) {console.error(error);toast(ui.pdf_error)}
    finally {exporting=false;tools.querySelectorAll('button').forEach(b=>b.disabled=false);show()}
  }
  async function toggleFull() {
    try {if(full())await document.exitFullscreen();else await document.documentElement.requestFullscreen()}
    catch {toast(ui.fullscreen_hint)}
  }
  function toggleTools(){clearTimeout(hideTimer);setTools(!document.body.classList.contains('tools-open'))}
  $('#tools-toggle').onclick=toggleTools;
  $('#full').onclick=toggleFull;
  $('#count').onclick=()=>overview(true);
  $('#close-overview').onclick=()=>overview(false);
  $('#prev').onclick=()=>go(page()-1);$('#next').onclick=()=>go(page()+1);
  $('#save').onclick=save;$('#download-pdf').onclick=pdf;$('#edit').onclick=editMode;
  $('#motion').onclick=()=>{motion=!motion;show();play()};
  document.addEventListener('fullscreenchange',()=>{
    clearTimeout(hideTimer);
    if(document.activeElement===$('#full'))$('#full').blur();
    setTools(false);show();
  });
  document.addEventListener('pointermove',e=>{
    if(!full()||exporting)return;
    clearTimeout(hideTimer);
    if(e.clientY>innerHeight-88||tools.contains(e.target)){setTools(true);return}
    if(!tools.querySelector(':focus-visible'))hideTimer=setTimeout(()=>setTools(false),120);
  });
  if (!embedded) {
    attachPressInk(stage,e=>motion&&!editing&&!exporting&&!overlayOpen()&&!!e.target.closest('section'));
    document.addEventListener('keydown',e=>{
      if(overlayOpen()||exporting||editComposing||e.ctrlKey||e.altKey||e.metaKey||e.isComposing||e.keyCode===229)return;
      if(editing){if(e.key==='Escape')setEditing(false);return}
      const k=e.key.toLowerCase();
      if(directory.classList.contains('open')){if(k==='escape'||k==='o')overview(false);return}
      if(['arrowright','arrowdown','pagedown',' '].includes(k)){if(k===' '&&e.target.closest('button'))return;e.preventDefault();go(page()+1)}
      else if(['arrowleft','arrowup','pageup'].includes(k)){e.preventDefault();go(page()-1)}
      else if(k==='home')go(1);else if(k==='end')go(list.length);
      else if(k==='f')toggleFull();else if(k==='o')overview(!directory.classList.contains('open'));else if(k==='t'){toggleTools();if(!tools.inert)$('#count').focus()}else if(k==='e')editMode();
    });
    let lastWheel=-Infinity,lastFlip=-Infinity;
    $('main').addEventListener('wheel',e=>{
      if(editing||overlayOpen()||exporting||e.ctrlKey||Math.abs(e.deltaY)<=Math.abs(e.deltaX))return;
      e.preventDefault();const now=performance.now(),fresh=now-lastWheel>120;lastWheel=now;
      if(fresh&&now-lastFlip>300){go(page()+Math.sign(e.deltaY));lastFlip=now}
    },{passive:false});
    let start;stage.addEventListener('touchstart',e=>{start=e.changedTouches[0].clientX},{passive:true});
    stage.addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-start;if(!editing&&!overlayOpen()&&Math.abs(dx)>50)go(page()+(dx<0?1:-1))},{passive:true});
  } else {
    document.documentElement.classList.add('gallery-frame');
    document.body.classList.add('gallery-frame');
    window.addEventListener('message',e=>{if(e.source!==parent)return;
      if(e.data?.type==='deck-preview-go'&&Number.isInteger(e.data.page))go(e.data.page+1);
      if(e.data?.type==='deck-preview-stop')finish()});
    window.addEventListener('load',()=>parent.postMessage({type:'deck-preview-ready'},'*'));
  }
  reduced.addEventListener('change',e=>{if(e.matches){motion=false;finish();show()}});
  window.addEventListener('hashchange',show);
  window.deck={go:i=>go(i+1),finish,finishEditing:()=>setEditing(false),get editing(){return editing},get current(){return page()-1},get busy(){return exporting}};
  setTools(false);show();
})();
