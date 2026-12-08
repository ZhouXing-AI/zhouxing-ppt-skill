/* WARM chart: reveal the measured bars from a common zero baseline.
   The player owns these animations and settles them on edit/export/motion-off. */
window.animateDeckCharts=slide=>{
 if(slide.matches('.warm-care-flow-page'))return window.animateWarmCareFlow?.(slide)||[];
 if(slide.matches('.warm-reciprocity-page'))return window.animateWarmReciprocity?.(slide)||[];
 if(slide.matches('.warm-keepsakes-page'))return window.animateWarmKeepsakes?.(slide)||[];
 if(slide.matches('.warm-moments-page'))return window.animateWarmMoments?.(slide)||[];
 if(slide.matches('.warm-support-page'))return window.animateWarmSupport?.(slide)||[];
 if(slide.matches('.warm-gathering-page'))return window.animateWarmGathering?.(slide)||[];
 if(slide.matches('.warm-return-page'))return window.animateWarmReturn?.(slide)||[];
 if(slide.matches('.warm-connection-page'))return window.animateWarmConnection?.(slide)||[];
 if(slide.matches('.warm-listening-page'))return window.animateWarmListening?.(slide)||[];
 if(slide.matches('.warm-preference-page'))return window.animateWarmPreference?.(slide)||[];
 if(!slide.matches('.warm-chart-page'))return [];
 const animations=[];
 slide.querySelectorAll('[data-w3-bar]').forEach((bar,i)=>{
  animations.push(bar.animate([{transform:'scaleY(0)',opacity:.25},{transform:'scaleY(1)',opacity:1}],{
   duration:780,delay:170+i*80,easing:'cubic-bezier(.22,.75,.2,1)',fill:'both'
  }));
 });
 slide.querySelectorAll('[data-w3-value]').forEach((label,i)=>{
  animations.push(label.animate([{opacity:0},{opacity:1}],{duration:260,delay:690+i*80,easing:'ease-out',fill:'both'}));
 });
 return animations;
};
