const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 612, height: 925 }, deviceScaleFactor: 2 });
  for (const n of ['A_klassisch','B_speichen','C_bluete','D_sonne']) {
    await pg.goto('file://' + __dirname + '/' + n + '.html');
    await pg.screenshot({ path: __dirname + '/lebensrad_' + n + '.png' });
  }
  await b.close();
})();
