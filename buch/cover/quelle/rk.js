const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1920},deviceScaleFactor:4/3});
await p.goto('file://'+process.cwd()+'/kindle.html');await p.waitForTimeout(3000);await p.screenshot({path:'kindle.png'});await b.close();})();
