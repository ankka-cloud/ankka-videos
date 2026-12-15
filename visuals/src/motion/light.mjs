// Derive the light-theme variant of a diagram SVG, for the docs rather than the videos.
//
//   node light.mjs <dark.svg> <out.svg>
//
// Every colour in a source is a token value from tokens.json's dark theme, so the light variant
// is the same file with each dark value swapped for the light theme's. The swap goes through
// placeholders because one light value (ink, #13343b) is also a dark value (amber-ink). The
// background glow and wash are the light theme's glow and peach; the dots take the light dot.
// Videos never use this: the standard background is the dark one (style.md, The background).

import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const [src, out] = process.argv.slice(2);
if (!src || !out) {
  console.error('usage: node light.mjs <dark.svg> <out.svg>');
  process.exit(2);
}
const here = dirname(fileURLToPath(import.meta.url));
const { themes } = JSON.parse(readFileSync(join(here, '..', 'tokens.json'), 'utf8'));
const dark = themes.dark, light = themes.light;

const rgba = (s) => s.replace(/\s+/g, '');
const pairs = [
  ['base', dark.base, light.base], ['slate', dark.slate, light.slate],
  ['ink', dark.ink, light.ink], ['ink2', dark.ink2, light.ink2], ['ink3', dark.ink3, light.ink3],
  ['amber', dark.amber, light.amber], ['amberInk', dark.amberInk, light.amberInk],
  ['green', dark.green, light.green], ['red', dark.red, light.red],
  ['glass', rgba(dark.glass), rgba(light.glass)], ['glassLine', rgba(dark.glassLine), rgba(light.glassLine)],
  ['dot', rgba(dark.dot), rgba(light.dot)],
  // the background's glow and wash: colour and opacity are separate attributes in the SVG
  ['glowColor', '#d48058', '#e0a526'], ['washColor', '#deaa84', '#f1d5c2'],
];

let s = readFileSync(src, 'utf8');
for (const [name, from] of pairs) s = s.split(from).join(`@@${name}@@`);
for (const [name, , to] of pairs) s = s.split(`@@${name}@@`).join(to);
// glow and wash opacities
s = s.replace(/(stop-color="#e0a526" stop-opacity=")0\.09"/g, '$10.14"');
s = s.replace(/(stop-color="#f1d5c2" stop-opacity=")0\.05"/g, '$10.50"');

writeFileSync(out, s);
console.error(`wrote ${out}`);
