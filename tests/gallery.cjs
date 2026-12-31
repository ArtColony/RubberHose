// The gallery in a real browser, wide and narrow: node tests/gallery.cjs [url | folder]   (needs playwright-core and Chrome)
const { chromium } = require('playwright-core');
const assert = require('node:assert/strict');
const { items } = require('../gallery/manifest.json');
const http = require('node:http'), fs = require('node:fs'), path = require('node:path');
let url = process.argv[2] || 'https://artcolony.github.io/RubberHose/', server;
const TYPES = {'.html': 'text/html', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.mp4': 'video/mp4', '.wav': 'audio/wav'};
const serve = root => new Promise(ready => {
  server = http.createServer((q, r) => {
    const f = path.join(root, path.normalize(new URL(q.url, 'http://x').pathname).replace(/\/$/, '/index.html'));
    if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
    r.writeHead(200, {'content-type': TYPES[path.extname(f)], 'content-length': fs.statSync(f).size});
    fs.createReadStream(f).pipe(r);
  }).listen(0, '127.0.0.1', () => ready(`http://127.0.0.1:${server.address().port}/`));
});
(async () => {
  if (!/^https?:/.test(url)) url = await serve(url);
  const browser = await chromium.launch(process.env.CHROME ? {executablePath: process.env.CHROME} : {channel: 'chrome'});
  try {
    await Promise.all([1366, 390].map(async width => {
      const page = await browser.newPage({viewport: {width, height: 900}, reducedMotion: width === 390 ? 'reduce' : 'no-preference'});
      const bad = [];
      page.on('response', r => { if (r.status() >= 400) bad.push(r.url()); });
      page.on('pageerror', e => bad.push(String(e)));
      assert.equal((await page.goto(url)).status(), 200);
      assert.equal(await page.locator('article').count(), items.length);
      assert.equal(await page.locator('[autoplay]').count(), 0, 'nothing may start by itself');
      for (const i of items) assert.equal(await page.locator(`#${i.id} h3`).textContent(), i.title);
      assert.equal(await page.locator('img:not([alt]), img[alt=""]').count(), 0, 'a picture without words');
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `scrolls sideways at ${width}`);
      if (width === 390) assert.equal(await page.evaluate(() => getComputedStyle(document.documentElement).scrollBehavior), 'auto');
      for (const img of await page.locator('img').all()) { await img.scrollIntoViewIfNeeded(); await page.waitForFunction(x => x.complete && x.naturalWidth > 0, await img.elementHandle(), {timeout: 8000}); }
      for (const v of await page.locator('video').all()) {
        await v.scrollIntoViewIfNeeded();
        await v.evaluate(async p => { p.muted = true; await p.play(); });
        await page.waitForFunction(p => p.currentTime > .15 && p.videoWidth >= 960, await v.elementHandle(), {timeout: 15000});
        await v.evaluate(p => { p.pause(); p.load(); });
      }
      assert.equal(await page.locator('audio').count(), items.filter(i => i.voice).length, 'a voice is missing');
      for (const a of await page.locator('audio').all()) {
        await a.evaluate(p => { p.muted = true; return p.play(); });
        await page.waitForFunction(p => p.duration > .5 && p.currentTime > .1, await a.elementHandle(), {timeout: 8000});
        await a.evaluate(p => { p.pause(); p.load(); });
      }
      await page.evaluate(() => scrollTo(0, 0));
      await page.screenshot({path: `build/gallery-${width}.png`, fullPage: true});
      assert.deepEqual(bad, []);
      await page.close();
    }));
    console.log('gallery: ok');
  } finally { await browser.close(); if (server) { server.closeAllConnections(); server.close(); } }
})().catch(e => { console.error(e); process.exitCode = 1; });
