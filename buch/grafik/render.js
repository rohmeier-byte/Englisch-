// Rendert lebensrad_bluete.svg als PNG (3-fach) mit Playwright
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:920,height:720},deviceScaleFactor:3});
await p.goto('file://' + __dirname + '/lebensrad_bluete.svg'); await p.screenshot({path: __dirname + '/lebensrad_bluete.png'}); await b.close(); })();
