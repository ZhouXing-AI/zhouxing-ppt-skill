/* Steel: compact red cut shard; no continuous loop or content mutations. */
window.createThemeCursor=({stage,canUse})=>{
 const cursor=document.createElement('div');cursor.className='steel-cursor';cursor.setAttribute('aria-hidden','true');
 cursor.innerHTML='<svg xmlns="http://www.w3.org/2000/svg" width="25" height="29" viewBox="0 0 25 29"><path d="M1 1 22 10 13 15 9 26Z" fill="#E82323" stroke="#FFF" stroke-width="1.2"/><path d="M1 1 13 15 22 10Z" fill="#FF6C5C"/><path d="M1 1 13 15 9 26Z" fill="#CC1717"/><path d="M1 1 13 15" stroke="#FFF" stroke-opacity=".55" stroke-width=".7"/></svg>';
 const trails=Array.from({length:2},()=>{const e=document.createElement('div');e.className='steel-trail';e.setAttribute('aria-hidden','true');document.body.append(e);return e});document.body.append(cursor);
 let prior=null,timeout;
 const hide=()=>{cursor.style.opacity=0;trails.forEach(e=>e.style.opacity=0);document.body.classList.remove('steel-pointer');prior=null;clearTimeout(timeout)};
 stage.addEventListener('pointermove',e=>{
  if(e.pointerType==='touch'||!canUse()||matchMedia('(prefers-reduced-motion: reduce)').matches||e.target.closest('button,a,input,textarea,[contenteditable="true"]')){hide();return}
  document.body.classList.add('steel-pointer');cursor.style.opacity=1;cursor.style.transform=`translate(${e.clientX-1}px,${e.clientY-1}px)`;
  if(prior){const dx=e.clientX-prior.x,dy=e.clientY-prior.y,m=Math.hypot(dx,dy);if(m>1)trails.forEach((t,i)=>{const d=(i+1)*7;t.style.left=e.clientX-dx/m*d+'px';t.style.top=e.clientY-dy/m*d+'px';t.style.opacity=String(.35-i*.13)})}
  prior={x:e.clientX,y:e.clientY};clearTimeout(timeout);timeout=setTimeout(()=>trails.forEach(t=>t.style.opacity=0),110);
 },{passive:true});
 stage.addEventListener('pointerleave',hide);window.addEventListener('blur',hide);document.addEventListener('visibilitychange',()=>{if(document.hidden)hide()});
 return {hide,prepareClone(root){root.querySelectorAll('.steel-cursor,.steel-trail').forEach(e=>e.remove());root.querySelector('body').classList.remove('steel-pointer')}};
};
