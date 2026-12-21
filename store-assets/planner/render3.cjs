const {chromium}=require('playwright');const path=require('path');
(async()=>{const dir=__dirname;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:560,height:794},deviceScaleFactor:2});
await p.goto('file://'+path.join(dir,'planner3.html'));await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:path.join(dir,'planner3.pdf'),width:'148mm',height:'210mm',printBackground:true,preferCSSPageSize:true});
const pgs=await p.$$('.pg');for(let i=0;i<pgs.length;i++){await pgs[i].screenshot({path:path.join(dir,`r${i+1}.png`)});}
await b.close();console.log('pages',pgs.length);})();
