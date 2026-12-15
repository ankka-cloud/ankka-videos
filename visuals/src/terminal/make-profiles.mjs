// Generate the recording terminal profiles from tokens.json.
//
//   node make-profiles.mjs
//
// Writes, beside this file:
//   ankka-video.itermcolors   an iTerm2 colour preset (Preferences > Profiles > Colors > Import)
//   ankka-video.iterm2.json   an iTerm2 dynamic profile: copy to
//                             ~/Library/Application Support/iTerm2/DynamicProfiles/ and it appears
//                             as the profile "ankka-video" with the font, size, window and colours set
//   ankka-video.ghostty       the same as a Ghostty config (`ghostty --config-file=...`), should the
//                             terminal change
//
// The eight ANSI colours come from tokens.json's `terminal` block, which maps them onto the
// palette: only green, amber, red and the greys exist there, so blue, magenta and cyan are the
// ink tints and the peach wash. Change them in tokens.json, not here.

import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const tokens = JSON.parse(readFileSync(join(here, '..', 'tokens.json'), 'utf8'));
const t = tokens.themes.dark;
const term = tokens.terminal;

const hex = (h) => {
  const m = h.replace('#', '');
  return [0, 2, 4].map((i) => parseInt(m.slice(i, i + 2), 16) / 255);
};
const itermColor = (h) => {
  const [r, g, b] = hex(h);
  return {
    'Red Component': r, 'Green Component': g, 'Blue Component': b,
    'Alpha Component': 1, 'Color Space': 'sRGB',
  };
};

const colors = {
  'Background Color': t.base,
  'Foreground Color': t.ink,
  'Bold Color': t.ink,
  'Cursor Color': t.amber,
  'Cursor Text Color': t.amberInk,
  'Cursor Guide Color': t.slate,
  'Selection Color': t.slate,
  'Selected Text Color': t.ink,
  'Link Color': t.ink2,
  'Badge Color': t.amber,
  'Tab Color': t.base,
  'Underline Color': t.amber,
};
term.ansi.forEach((c, i) => { colors[`Ansi ${i} Color`] = c; });

// .itermcolors is a plist of the colour dicts
const plistColor = (c) =>
  `\t<dict>\n${Object.entries(itermColor(c)).map(([k, v]) =>
    typeof v === 'number'
      ? `\t\t<key>${k}</key>\n\t\t<real>${v}</real>`
      : `\t\t<key>${k}</key>\n\t\t<string>${v}</string>`).join('\n')}\n\t</dict>`;
const plist = `<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
${Object.entries(colors).map(([k, c]) => `\t<key>${k}</key>\n${plistColor(c)}`).join('\n')}
</dict>
</plist>
`;
writeFileSync(join(here, 'ankka-video.itermcolors'), plist);

// the dynamic profile carries the same colours plus the font, size and window
const profile = {
  Profiles: [{
    Name: 'ankka-video',
    Guid: 'ankka-video-2026-10-24',
    'Dynamic Profile Parent Name': 'Default',
    'Normal Font': `${term.fontPostScriptName} ${tokens.type.terminalPt}`,
    'Use Non-ASCII Font': false,
    'ASCII Anti Aliased': true,
    'Use Bold Font': true,
    'Use Italic Font': false,
    'Draw Powerline Glyphs': false,
    'Vertical Spacing': 1.15,
    'Horizontal Spacing': 1,
    Transparency: 0,
    Blur: false,
    'Blinking Cursor': false,
    'Cursor Type': 2,
    Columns: term.columns,
    Rows: term.rows,
    'Window Type': 0,
    'Scrollback Lines': 10000,
    'Unlimited Scrollback': false,
    'Silence Bell': true,
    'Visual Bell': false,
    'Flashing Bell': false,
    'BM Growl': false,
    'Show Mark Indicators': false,
    'Custom Command': 'No',
    'Initial Text': `source ${join(here, 'ankka-video.zsh')}; clear`,
    'Terminal Type': 'xterm-256color',
    'Minimum Contrast': 0,
    ...Object.fromEntries(Object.entries(colors).map(([k, c]) => [k, itermColor(c)])),
  }],
};
writeFileSync(join(here, 'ankka-video.iterm2.json'), JSON.stringify(profile, null, 2) + '\n');

// Ghostty config
const ghostty = `# ankka-video: the recording profile, generated from tokens.json by make-profiles.mjs
font-family = ${term.fontFamily}
font-size = ${tokens.type.terminalPt}
adjust-cell-height = 15%
background = ${t.base}
foreground = ${t.ink}
cursor-color = ${t.amber}
cursor-text = ${t.amberInk}
cursor-style = block
cursor-style-blink = false
selection-background = ${t.slate}
selection-foreground = ${t.ink}
${term.ansi.map((c, i) => `palette = ${i}=${c}`).join('\n')}
background-opacity = 1
window-padding-x = 24
window-padding-y = 16
window-width = ${term.columns}
window-height = ${term.rows}
window-decoration = false
macos-titlebar-style = hidden
shell-integration-features = no-cursor
command = zsh -c 'source ${join(here, 'ankka-video.zsh')}; clear; exec zsh'
`;
writeFileSync(join(here, 'ankka-video.ghostty'), ghostty);
console.error('wrote ankka-video.itermcolors, ankka-video.iterm2.json, ankka-video.ghostty');
