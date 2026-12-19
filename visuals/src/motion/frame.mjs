// One frame of an animated SVG, as a PNG: for checking a scene's layout without rendering it.
//
//   node frame.mjs <scene.svg> <out.png> <seconds> [scale=0.5]

import puppeteer from 'puppeteer-core';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

const [svgPath, out, at, scaleArg = '0.5'] = process.argv.slice(2);
if (!svgPath || !out || !at) {
  console.error('usage: node frame.mjs <scene.svg> <out.png> <seconds> [scale]');
  process.exit(2);
}
const chrome = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const size = readFileSync(svgPath, 'utf8').match(/<svg[^>]*\swidth="(\d+)"\s+height="(\d+)"/);
const browser = await puppeteer.launch({ executablePath: chrome, headless: true });
const page = await browser.newPage();
await page.setViewport({ width: Number(size[1]), height: Number(size[2]), deviceScaleFactor: Number(scaleArg) });
await page.goto('file://' + resolve(svgPath), { waitUntil: 'networkidle0' });
await page.evaluate(() => document.fonts.ready);
await page.evaluate((ms) => document.getAnimations().forEach((a) => { a.pause(); a.currentTime = ms; }), Number(at) * 1000);
await page.screenshot({ path: out });
await browser.close();
