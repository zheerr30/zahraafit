const {chromium} = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 560, height: 794}, deviceScaleFactor: 1});
  await p.goto('file://' + path.join(dir, 'full.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({path: path.join(dir, 'full.pdf'), width: '148mm', height: '210mm', printBackground: true, preferCSSPageSize: true});
  const over = await p.evaluate(() => [...document.querySelectorAll('.pg')].map((s, i) => {
    const ft = s.querySelector('.ft'); if (!ft) return null;
    const fb = ft.getBoundingClientRect().top; let m = 0;
    s.querySelectorAll('*').forEach(e => {
      if (e.closest('.ft') || e.closest('svg') || e.closest('.nav')) return;
      const r = e.getBoundingClientRect(); if (r.height > 0) m = Math.max(m, r.bottom);
    });
    return m > fb - 2 ? [i + 1, s.id, Math.round(m - fb)] : null;
  }).filter(Boolean));
  console.log('overflow', JSON.stringify(over));
  const pgs = await p.$$('.pg'); const n = pgs.length;
  const pick = [1, 2, 3, 4, 5, 6, 7, 8, 13, 14, 15, n - 8, n - 7, n - 6, n - 5, n - 4, n - 3, n - 2, n - 1, n];
  for (const i of pick) await pgs[i - 1].screenshot({path: path.join(dir, 'shots', `f${String(i).padStart(3, '0')}.png`)});
  await b.close(); console.log('pages', n);
})();
