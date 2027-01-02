const {chromium}=require('playwright');
(async()=>{process.chdir(__dirname);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/foto.html');await p.waitForTimeout(3000);
for(const id of ['f1','f2']){const el=await p.$('#'+id);await el.screenshot({path:`foto_${id}.png`});}
await b.close();})();
