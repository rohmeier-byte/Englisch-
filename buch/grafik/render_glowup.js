// Rendert glowup_010.svg bis glowup_100.svg als PNG (3-fach) mit Playwright
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:900,height:150},deviceScaleFactor:3});
for (let n = 10; n <= 100; n += 10) { const s = String(n).padStart(3, '0');
  await p.goto('file://' + __dirname + '/glowup_' + s + '.svg'); await p.waitForTimeout(150);
  await p.screenshot({path: __dirname + '/glowup_' + s + '.png'}); }
await b.close(); })();
