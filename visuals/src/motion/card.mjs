// Render a card template to a 4K PNG with its text replaced.
//
//   node card.mjs <template.svg> <out.png> [id=text ...] [text:N=text ...] [hide-g:N ...]
//
// `id=text` sets the text of the element with that id (CD-01: series, number, title, version;
// CD-02: section). `text:N=text` sets the Nth <text> element, counting from 0, for templates whose
// texts carry no id (CD-04's two tiles). `hide-g:N` hides the Nth top-level <g>.
// Needs what render.mjs needs: puppeteer-core, Google Chrome.

import puppeteer from 'puppeteer-core';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

const [svgPath, outPath, ...edits] = process.argv.slice(2);
if (!svgPath || !outPath) {
  console.error('usage: node card.mjs <template.svg> <out.png> [id=text ...]');
  process.exit(2);
}
const chrome = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const size = readFileSync(svgPath, 'utf8').match(/<svg[^>]*\swidth="(\d+)"\s+height="(\d+)"/);
const [width, height] = [Number(size[1]), Number(size[2])];

const browser = await puppeteer.launch({ executablePath: chrome, headless: true });
const page = await browser.newPage();
await page.setViewport({ width, height, deviceScaleFactor: 1 });
await page.goto('file://' + resolve(svgPath), { waitUntil: 'networkidle0' });
const missing = await page.evaluate((edits) => {
  const missing = [];
  const root = document.documentElement;
  for (const edit of edits) {
    const eq = edit.indexOf('=');
    const key = eq < 0 ? edit : edit.slice(0, eq);
    const value = eq < 0 ? '' : edit.slice(eq + 1);
    let el;
    if (key.startsWith('text:')) el = root.querySelectorAll('text')[Number(key.slice(5))];
    else if (key.startsWith('hide-g:')) el = root.querySelectorAll(':scope > g')[Number(key.slice(7))];
    else el = document.getElementById(key);
    if (!el) { missing.push(key); continue; }
    if (key.startsWith('hide-g:')) el.setAttribute('visibility', 'hidden');
    else el.textContent = value;
  }
  return missing;
}, edits);
await page.evaluate(() => document.fonts.ready);
// A title wider than the frame is scaled down to fit, from its own anchor.
await page.evaluate((width) => {
  for (const el of document.querySelectorAll('text')) {
    const box = el.getBBox();
    const tile = el.parentElement.tagName === 'g' ? el.parentElement.querySelector('rect') : null;
    const edge = tile ? tile.getBBox().x + tile.getBBox().width - (box.x - tile.getBBox().x) : width - 160;
    const room = edge - box.x;
    if (box.width > room && room > 0) {
      const size = Number(el.getAttribute('font-size'));
      el.setAttribute('font-size', String(Math.floor((size * room) / box.width)));
    }
  }
}, width);
await page.screenshot({ path: outPath, omitBackground: true });
await browser.close();
if (missing.length) {
  console.error(`card.mjs: no element for ${missing.join(', ')} in ${svgPath}`);
  process.exit(1);
}
