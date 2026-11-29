// reports, per page, how much column content spills past the frame (in px @96dpi)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);
console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.content')].map((c,i)=>{
 const cr=c.getBoundingClientRect(); let maxR=0,maxB=0;
 c.querySelectorAll('.cols > *').forEach(e=>{const r=e.getBoundingClientRect(); maxR=Math.max(maxR,r.right-cr.right); maxB=Math.max(maxB,r.bottom-cr.bottom);});
 const cols=c.querySelector('.cols'); let free=null;
 if(cols){ // free space at bottom of 2nd column
   const kids=[...cols.children]; const cc=cols.getBoundingClientRect(); const mid=cc.left+cc.width/2;
   const right=kids.filter(k=>k.getBoundingClientRect().left>mid); const left=kids.filter(k=>k.getBoundingClientRect().left<=mid);
   const lb=Math.max(...left.map(k=>k.getBoundingClientRect().bottom)); const rb=right.length?Math.max(...right.map(k=>k.getBoundingClientRect().bottom)):cc.top;
   free={leftFree:Math.round(cc.bottom-lb), rightFree:Math.round(cc.bottom-rb)}; }
 return {page:i+1, spillRight:Math.round(maxR), contentOver:c.scrollHeight-c.clientHeight, free};}))));
await b.close();})();
