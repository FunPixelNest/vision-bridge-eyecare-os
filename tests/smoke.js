// Smoke test: open every module for every role and fail on any JavaScript error.
// Usage: node tests/smoke.js index.html
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const file = path.resolve(process.argv[2] || 'index.html');
  const browser = await chromium.launch();
  const errors = [];
  for (const viewport of [{ width: 1366, height: 860 }, { width: 412, height: 915 }]) {
    const page = await (await browser.newContext({ viewport })).newPage();
    page.on('pageerror', e => errors.push(`${viewport.width}px: ${e.message}`));
    await page.goto('file://' + file);
    const roles = await page.evaluate(() => Object.keys(access));
    for (const role of roles) {
      await page.evaluate(r => { const s = $('role'); s.value = r; s.dispatchEvent(new Event('change')); }, role);
      const mods = await page.evaluate(() => modules.map(m => m[0]).filter(m => allowed(m)));
      for (const m of mods) await page.evaluate(m => handlers.go(m), m);
    }
    console.log(`${viewport.width}px: ${roles.length} roles checked`);
  }
  await browser.close();
  if (errors.length) { console.error('FAILED\n' + errors.join('\n')); process.exit(1); }
  console.log('PASSED');
})();
