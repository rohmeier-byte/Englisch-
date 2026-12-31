const {chromium}=require('playwright');
(async()=>{const W=parseFloat(require('fs').readFileSync('dims.txt','utf8'));const b=await chromium.launch();
for(const [h,png,pdf] of [['umschlag.html','umschlag.png','umschlag.pdf'],['umschlag_hilfslinien.html','umschlag_hilfslinien.png',null]]){
const p=await b.newPage({viewport:{width:Math.ceil(W*96),height:888},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/'+h);await p.waitForTimeout(3000);await p.screenshot({path:png});
if(pdf){await p.pdf({path:pdf,width:W+'in',height:'9.25in',printBackground:true,pageRanges:'1'});
const p2=await b.newPage({viewport:{width:Math.ceil(W*96),height:888},deviceScaleFactor:300/96});await p2.goto('file://'+process.cwd()+'/'+h);await p2.waitForTimeout(3000);await p2.screenshot({path:'umschlag_300dpi.png'});}
}await b.close();})();
