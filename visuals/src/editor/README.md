# The editor profile

The editor appears in every quickstart and most explainers. On screen it is code and nothing else:
no file tree unless the beat is "open the file", no minimap, breadcrumbs, status bar or activity
bar, one tab, 18 pt JetBrains Mono, the console palette. Syntax colour is deliberately quiet, three
tones: ink for names, amber for literals, ink-3 for keywords and punctuation, so the one thing the
voice names (a wire name, a persisted event) is what the eye lands on.

## VS Code

`vscode/settings.json` holds the whole profile as workspace settings. Two ways to use it:

- **Per project:** copy it to `<project>/.vscode/settings.json` before the clean take. The demo
  reset scripts for Q2 onwards do this for `~/demo/orders`.
- **As a profile:** `code --profile ankka-video`, then Settings (JSON) and paste the file; the
  profile keeps its own extensions list, so leave it empty apart from Scala (Metals) or the
  language's extension. One-time, by hand.

Window size: the recording display, 1280 × 720 logical in its HiDPI mode (see `../../style.md`,
Screen captures). Set it with the Chrome launcher's sibling, `../browser/window.sh code`.

Zen mode (`⌘K Z`) with these settings is the full-frame code shot; `zenMode.fullScreen` is off so
the window keeps its size.

## IntelliJ IDEA

IntelliJ's colour schemes are XML exports and the token names differ, so no file here yet. For a
take in IntelliJ: Preferences → Appearance, "Darcula"; Editor → Font, JetBrains Mono 18, line
spacing 1.3; View → Appearance, untick Tool Window Bars, Status Bar, Navigation Bar, Toolbar;
Distraction Free Mode (`View → Appearance → Enter Distraction Free Mode`) for the code shot. The
background will be Darcula's grey, not the console's base: Screen Studio's window framing on the
standard background hides the difference at the edges but not in the editor itself. If IntelliJ
becomes the recording editor, export a scheme once and keep it here as `intellij/ankka-video.icls`.

## What never appears

Autocomplete popups, inline suggestions and hover cards are off in the settings; Copilot and any
AI extension are off in the profile. A take that shows one is retaken.
