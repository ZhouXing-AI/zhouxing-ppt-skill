/* WARM: warm ink brush pointer; no continuous loop or content mutations. */
window.createThemeCursor=({stage,canUse})=>{
 const cursor=document.createElement('div');cursor.className='warm-cursor';cursor.setAttribute('aria-hidden','true');
 cursor.innerHTML='<svg xmlns="http://www.w3.org/2000/svg" width="25" height="29" viewBox="0 0 25 29"><path d="M2 1C7 3 15 7 22 12L13 15 10 27C7 18 4 9 2 1Z" fill="#9f694f" stroke="#fff0d9" stroke-width="1.1"/><path d="M3 2 13 15 22 12Z" fill="#c28c6b"/><path d="M3 2 10 25 12 15Z" fill="#81543d"/></svg>';
 const trails=Array.from({length:2},()=>{const e=document.createElement('div');e.className='warm-trail';e.setAttribute('aria-hidden','true');document.body.append(e);return e});document.body.append(cursor);
 let prior=null,timeout;
 const hide=()=>{cursor.style.opacity=0;trails.forEach(e=>e.style.opacity=0);document.body.classList.remove('warm-pointer');prior=null;clearTimeout(timeout)};
 stage.addEventListener('pointermove',e=>{
  if(e.pointerType==='touch'||!canUse()||matchMedia('(prefers-reduced-motion: reduce)').matches||e.target.closest('button,a,input,textarea,[contenteditable="true"]')){hide();return}
  document.body.classList.add('warm-pointer');cursor.style.opacity=1;cursor.style.transform=`translate(${e.clientX-1}px,${e.clientY-1}px)`;
  if(prior){const dx=e.clientX-prior.x,dy=e.clientY-prior.y,m=Math.hypot(dx,dy);if(m>1)trails.forEach((t,i)=>{const d=(i+1)*7;t.style.left=e.clientX-dx/m*d+'px';t.style.top=e.clientY-dy/m*d+'px';t.style.opacity=String(.35-i*.13)})}
  prior={x:e.clientX,y:e.clientY};clearTimeout(timeout);timeout=setTimeout(()=>trails.forEach(t=>t.style.opacity=0),110);
 },{passive:true});
 stage.addEventListener('pointerleave',hide);window.addEventListener('blur',hide);document.addEventListener('visibilitychange',()=>{if(document.hidden)hide()});
 return {hide,prepareClone(root){root.querySelectorAll('.warm-cursor,.warm-trail').forEach(e=>e.remove());root.querySelector('body').classList.remove('warm-pointer')}};
};
