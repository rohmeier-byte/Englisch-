process.chdir(__dirname);const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/pin.html');await p.waitForTimeout(3500);
for(const id of ['p1','p2','p3']){const el=await p.$('#'+id);await el.screenshot({path:`pin_${id}.png`});}
await b.close();})();
