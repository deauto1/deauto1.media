// node render.js  -> out/: A4 PDF, 8 carousel slides (1080x1350), 1 store gallery image
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  fs.mkdirSync(`${__dirname}/out`, { recursive: true });
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  const go = async q => {
    await p.goto(`file://${__dirname}/compass.html?${q}`);
    await p.waitForFunction(() => document.title === 'ready');
    await p.waitForTimeout(200);
    // report any box whose content is taller or wider than the box itself
    const bad = await p.evaluate(() => [...document.querySelectorAll('.slide,.a4,.mid,.rows,.row')]
      .filter(e => e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2).map(e => e.className));
    console.log(q, bad.length ? 'OVERFLOW ' + bad.join(',') : 'fits');
  };
  for (let i = 0; i < 8; i++) {
    await go(`m=slide&i=${i}`);
    await p.screenshot({ path: `${__dirname}/out/slide_${i + 1}.jpg`, type: 'jpeg', quality: 92 });
  }
  await go('m=store');
  await p.screenshot({ path: `${__dirname}/out/store_which_part.jpg`, type: 'jpeg', quality: 92 });
  await p.setViewportSize({ width: 794, height: 1123 });
  await go('m=sheet');
  await p.pdf({ path: `${__dirname}/out/winter_compass.pdf`, preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
