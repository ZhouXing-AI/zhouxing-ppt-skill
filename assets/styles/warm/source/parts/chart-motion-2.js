/* Follow the relationship from the five sources through the shared centre to
   six outcomes. Only clip rectangles are swept; the ribbons keep their shape.
   The player owns every WAAPI handle and settles it on edit/export/motion-off.
   Cancelling a handle restores the full, visible static SVG and HTML. */
window.animateWarmCareFlow=slide=>{
 if(!slide.matches('.warm-care-flow-page'))return [];
 const animations=[];
 const animate=(node,frames,duration,delay,easing='ease-out')=>{
  animations.push(node.animate(frames,{duration,delay,easing,fill:'both'}));
 };
 const fade=(node,duration,delay)=>animate(node,[{opacity:0},{opacity:1}],duration,delay);

 slide.querySelectorAll('[data-w12-source]').forEach(node=>{
  const i=Number(node.getAttribute('data-w12-source'));
  fade(node,300,160+i*70);
 });

 slide.querySelectorAll('[data-w12-reveal="incoming"]').forEach(node=>{
  const i=Number(node.getAttribute('data-w12-index'));
  animate(node,[
   {transform:'scaleX(0)',transformOrigin:'436px 0px'},
   {transform:'scaleX(1)',transformOrigin:'436px 0px'}
  ],850,340+i*70,'cubic-bezier(.36,0,.24,1)');
 });

 slide.querySelectorAll('[data-w12-pivot]').forEach(node=>fade(node,210,1280));

 // The last incoming ribbon reaches the centre at 1470 ms; the outward
 // sweep starts at 1490 ms, so the visual connection is continuous.
 slide.querySelectorAll('[data-w12-reveal="outgoing"]').forEach(node=>{
  const i=Number(node.getAttribute('data-w12-index'));
  animate(node,[
   {transform:'scaleX(0)',transformOrigin:'980px 0px'},
   {transform:'scaleX(1)',transformOrigin:'980px 0px'}
  ],900,1490+i*60,'cubic-bezier(.36,0,.24,1)');
 });

 // Reveal each outcome once its ribbon has reached the destination.
 slide.querySelectorAll('[data-w12-result]').forEach(node=>{
  const i=Number(node.getAttribute('data-w12-result'));
  fade(node,260,2390+i*60);
 });
 slide.querySelectorAll('[data-w12-progress]').forEach(node=>fade(node,260,2720));
 return animations;
};
