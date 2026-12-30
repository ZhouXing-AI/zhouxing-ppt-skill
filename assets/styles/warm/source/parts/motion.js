/* Entry motion: an element says data-m="<move> <delay in ms>". Everything plays once and then leaves the page in its still state. */
(()=>{const old=window.animateDeckCharts,E='cubic-bezier(.2,.8,.2,1)';
const K={up:[[{clipPath:'inset(100% 0 0 0)'},{clipPath:'inset(0% 0 0 0)'}],1500],inl:[[{translate:'-150px 0'},{translate:'0 0'}],900],inr:[[{translate:'150px 0'},{translate:'0 0'}],900],swim:[[{opacity:0,translate:'-150px 0'},{opacity:1,translate:'8px 0',offset:.8},{opacity:1,translate:'0 0'}],1200],swell:[[{opacity:0,scale:'.35'},{opacity:1,scale:'1.02',offset:.8},{opacity:1,scale:'1'}],1500],tip:[[{rotate:'-34deg'},{rotate:'2.5deg',offset:.78},{rotate:'0deg'}],760],drive:[[{translate:'-420px 0'},{translate:'0 0'}],1700],open:[[{scale:'2.2 1'},{scale:'1 1'}],1500],fade:[[{opacity:0},{opacity:1}],620],rise:[[{opacity:0,translate:'0 22px'},{opacity:1,translate:'0 0'}],820],down:[[{opacity:0,clipPath:'inset(0 0 100% 0)'},{opacity:1,clipPath:'inset(0 0 0% 0)'}],1100],
wipe:[[{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)'}],1300],pull:[[{opacity:0,translate:'0 60px'},{opacity:1,translate:'0 -8px',offset:.7},{opacity:1,translate:'0 0'}],760],
land:[[{opacity:0,scale:'1.13'},{opacity:1,scale:'.99',offset:.72},{opacity:1,scale:'1'}],620],light:[[{opacity:0,filter:'brightness(.92)'},{opacity:1,filter:'brightness(1)'}],760],
spin:[[{translate:'-190px 0',rotate:'-75deg'},{translate:'0 0',rotate:'0deg'}],1500],grow:[[{opacity:0,translate:'0 26px',scale:'.9'},{opacity:1,translate:'0 -4px',scale:'1.02',offset:.7},{opacity:1,translate:'0 0',scale:'1'}],720],
sway:[[{opacity:0,rotate:'-3deg'},{opacity:1,rotate:'1deg',offset:.55},{opacity:1,rotate:'0deg'}],1300],
swing:[[{opacity:0,rotate:'9deg'},{opacity:1,rotate:'-5deg',offset:.34},{rotate:'2.4deg',offset:.62},{rotate:'-.9deg',offset:.84},{rotate:'0deg'}],1500]};
window.deckMoves=K;      /* 下载 PPTX 时照着换成 PPT 动画 */
window.animateDeckCharts=(slide,style)=>{const list=[...slide.querySelectorAll('[data-m]')];if(!list.length)return old?.(slide,style)||[];
return list.map(e=>{const [k,d]=e.dataset.m.split(' '),[frames,ms]=K[k]||K.fade;return e.animate(frames,{duration:ms,delay:+d||0,easing:k==='swing'?'ease-in-out':E,fill:'both'})})};
})();
