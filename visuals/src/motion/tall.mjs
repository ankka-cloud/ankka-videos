// Derive the 9:16 variant of a wide (3840 x 2160) diagram or animation SVG.
//
//   node tall.mjs <wide.svg> <out.svg>
//
// Every wide source keeps its content inside the core square x 1020..2820, y 180..1980, with
// only the title block (three <text> at x="160") outside it. This maps that square to the
// 1080-wide tall frame (scale 0.6), drops the wide background rects, lays the tall background
// under it, and re-sets the title block above the core in the title band. CSS animations and
// defs come through untouched, so an AN-*.svg renders tall with render.mjs as it is.

import { readFileSync, writeFileSync } from 'node:fs';

const [src, out] = process.argv.slice(2);
if (!src || !out) {
  console.error('usage: node tall.mjs <wide.svg> <out.svg>');
  process.exit(2);
}
let s = readFileSync(src, 'utf8');

// the four background rects of the wide frame
s = s.replace(/\s*<!-- background -->/g, '');
s = s.replace(/\s*<rect width="3840" height="2160" fill="(#111f26|url\(#mesh\)|url\(#glow\)|url\(#peach\))"\/>/g, '');

// the title block: three texts at x="160"; keep them aside
const titleRe = /\s*<text class="sans (title|subtitle)" x="160" y="(\d+)"[^>]*>([^<]*)<\/text>/g;
const titles = [];
s = s.replace(titleRe, (_m, cls, _y, text) => { titles.push({ cls, text }); return ''; });

// the frame
s = s.replace(/viewBox="0 0 3840 2160" width="3840" height="2160"/, 'viewBox="0 0 1080 1920" width="1080" height="1920"');

// split head (up to and including </defs>) from body
const cut = s.indexOf('</defs>') + '</defs>'.length;
const head = s.slice(0, cut);
let body = s.slice(cut).replace(/<\/svg>\s*$/, '');

const tallBackground = `
  <defs>
    <pattern id="mesh-tall" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="0.75" cy="0.75" r="0.75" fill="rgba(255,255,255,0.08)"/></pattern>
    <radialGradient id="glow-tall" cx="0.5" cy="0.08" r="0.55"><stop offset="0" stop-color="#d48058" stop-opacity="0.09"/><stop offset="1" stop-color="#d48058" stop-opacity="0"/></radialGradient>
    <radialGradient id="peach-tall" cx="0.9" cy="0.92" r="0.5"><stop offset="0" stop-color="#deaa84" stop-opacity="0.05"/><stop offset="1" stop-color="#deaa84" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="1080" height="1920" fill="#111f26"/>
  <rect width="1080" height="1920" fill="url(#mesh-tall)"/>
  <rect width="1080" height="1920" fill="url(#glow-tall)"/>
  <rect width="1080" height="1920" fill="url(#peach-tall)"/>`;

// title band: title at 64 * 0.75 = 48 px, subtitles at 33 px, left-aligned at the core's edge
const titleBlock = titles.map((t, i) => {
  const size = t.cls === 'title' ? 48 : 33;
  const y = t.cls === 'title' ? 190 : 190 + 60 + (i - 1) * 44;
  return `  <text class="sans ${t.cls}" style="font-size:${size}px" x="48" y="${y}" dominant-baseline="auto">${t.text}</text>`;
}).join('\n');

// core square 1800 -> 1008: scale 0.56; x 1020 -> 36; y 180 -> 420, the core square CD-05 marks. The
// core then ends at y 1428; CD-05's caption band is y 1540..1760.
const scale = 0.56;  // 1800 -> 1008, a 36 px margin each side
const tx = 36 - 1020 * scale;
const ty = 420 - 180 * scale;

writeFileSync(out, `${head}${tallBackground}
${titleBlock}
  <g transform="translate(${tx} ${ty}) scale(${scale})">${body}
  </g>
</svg>
`);
console.error(`wrote ${out}`);
