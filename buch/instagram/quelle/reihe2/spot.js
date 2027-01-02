const {chromium}=require('playwright');
(async()=>{process.chdir(__dirname);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/spot.html');await p.waitForTimeout(3000);
for(const id of ['s1','s2']){const el=await p.$('#'+id);await el.screenshot({path:`spot_${id}.png`});}
await b.close();})();
