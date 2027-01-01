process.chdir(__dirname);const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/pin2.html');await p.waitForTimeout(3500);
for(const id of ['p4','p5','p6']){const el=await p.$('#'+id);await el.screenshot({path:`pin_${id}.png`});}
await b.close();})();
