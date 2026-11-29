// Rendert film.html Bild für Bild. Aufruf: node render.js <outDir> [fps] [dauer] [workers]
const { chromium } = require('playwright');
const path = require('path');
const out = process.argv[2];
const FPS = +(process.argv[3] || 30), DUR = +(process.argv[4] || 26), W = +(process.argv[5] || 4);
const only = process.argv[6] ? process.argv[6].split(',').map(Number) : null; // einzelne Zeitpunkte
(async () => {
  const browser = await chromium.launch();
  const total = Math.round(FPS * DUR);
  const frames = only ? only.map(s => ({ i: Math.round(s * FPS), t: s })) : [...Array(total).keys()].map(i => ({ i, t: i / FPS }));
  const jobs = Array.from({ length: W }, () => []);
  frames.forEach((f, k) => jobs[k % W].push(f));
  await Promise.all(jobs.map(async list => {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    await page.goto('file://' + path.resolve(__dirname, 'film.html'));
    await page.evaluate(() => document.fonts.ready);
    for (const f of list) {
      await page.evaluate(t => window.update(t), f.t);
      await page.screenshot({ path: `${out}/f${String(f.i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 92 });
    }
  }));
  await browser.close();
})();
