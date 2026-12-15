// Render an animated SVG to PNG frames, then to MP4 with ffmpeg.
//
//   node render.mjs <scene.svg> <out dir> <duration s> [fps=30] [scale=0.5]
//
// The SVG's animations are CSS animations. Headless Chrome's --virtual-time-budget does not
// advance compositor-driven properties (opacity, transform), so this pauses every animation on
// the page and seeks each one to the frame's time before taking the screenshot. The viewport
// is the SVG's own width and height (3840 x 2160 wide, 1080 x 1920 tall); for a wide scene
// scale 0.5 renders 1080p and scale 1 renders 4K; a tall scene renders at scale 1.
//
// Needs: `npm install` in this directory (puppeteer-core), Google Chrome, ffmpeg on PATH.

import puppeteer from 'puppeteer-core';
import { mkdirSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { spawnSync } from 'node:child_process';

const [svgPath, outDir, durationArg, fpsArg = '30', scaleArg = '0.5'] = process.argv.slice(2);
if (!svgPath || !outDir || !durationArg) {
  console.error('usage: node render.mjs <scene.svg> <out dir> <duration s> [fps] [scale]');
  process.exit(2);
}
const duration = Number(durationArg);
const fps = Number(fpsArg);
const scale = Number(scaleArg);
const frames = Math.round(duration * fps);
const chrome =
  process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

mkdirSync(outDir, { recursive: true });

const size = readFileSync(svgPath, 'utf8').match(/<svg[^>]*\swidth="(\d+)"\s+height="(\d+)"/);
if (!size) {
  console.error('the <svg> element must carry width and height');
  process.exit(2);
}
const [width, height] = [Number(size[1]), Number(size[2])];

const browser = await puppeteer.launch({ executablePath: chrome, headless: true });
const page = await browser.newPage();
await page.setViewport({ width, height, deviceScaleFactor: scale });
await page.goto('file://' + resolve(svgPath), { waitUntil: 'networkidle0' });
await page.evaluate(() => document.fonts.ready);
await page.evaluate(() => document.getAnimations().forEach((a) => a.pause()));

for (let i = 0; i < frames; i++) {
  const t = (i / fps) * 1000;
  await page.evaluate((ms) => document.getAnimations().forEach((a) => (a.currentTime = ms)), t);
  await page.screenshot({ path: `${outDir}/f${String(i).padStart(4, '0')}.png` });
  if (i % fps === 0) console.error(`frame ${i}/${frames}`);
}
await browser.close();

const name = svgPath.replace(/^.*\//, '').replace(/\.svg$/, '');
const mp4 = resolve(outDir, `${name}.mp4`);
const ff = spawnSync(
  'ffmpeg',
  ['-loglevel', 'error', '-y', '-framerate', String(fps), '-i', `${outDir}/f%04d.png`,
   '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', mp4],
  { stdio: 'inherit' }
);
if (ff.status !== 0) process.exit(ff.status ?? 1);
console.error(`wrote ${mp4}`);
