# Changelog

Changes to the `iconimotion` npm package, newest first. The numbers follow [semantic versioning](https://semver.org). Changes to the website only are left out.

## [2.5.0]

Smoother motion for all 2,521 icons, seven cleaner drawings and a smaller download.

### Changed behaviour

- `duration` now only sets how long entrances take. Accents no longer follow it: each one has its own length, from 460 ms (`blink`) to 1300 ms (`sway`). To force one length again, set `accentDuration` or `--im-accent-duration`.
- `easing` now only shapes entrances. Accents have their own curves.
- `stagger` now only spaces the strokes of an entrance. The `redraw` accent has its own fixed spacing.
- An accent plays to its end when the pointer or focus leaves, instead of snapping back.
- Accents also play on tap on touch screens.

If you set `duration` to slow down or speed up hover motion, add `accentDuration` with the same value:

```diff
- <BellIcon duration={600} />
+ <BellIcon duration={600} accentDuration={600} />
```

### Added

- Seven accents: `sway`, `shake`, `press`, `open`, `fall`, `rise` and `glow`.
- For your own icons in `createIcon`: `pivot` (the point an accent turns around), `amplitude` (how far it moves), and numbered accents (`accent: 1`, `accent: 2`) for pieces that move separately.

### Changed

- Accents slow down at each turn instead of restarting one curve at every step, so they no longer look choppy.
- More than 720 icons have an accent, moving part or pivot that fits the drawing better.
- Redrawn: `anemometer`, `deposit-bag`, `glue-stick`, `hurricane`, `pillow`, `sandal` and `umbilical-cord`.
- `redraw` starts from the full stroke instead of an empty icon, and also moves solid shapes in `filled`.
- One icon costs about 5.7 kB gzipped (was 4.5 kB). All icons together are still about 270 kB.

### Removed

- Source maps are no longer in the npm package, which cuts the unpacked size by more than half. The readable source is on GitHub.

No icons, props or CSS variables were renamed or removed.

## [2.4.0] - 2026-12-20

1,152 new icons: 2,521 in 31 categories.

### Added

- Four categories, each with its own import path: `marketplace` (211 icons), `clothing` (210), `pregnancy` (209) and `women` (204).
- `commerce` grew from 50 to 208 icons and `baby` from 50 to 210.

## [2.3.0] - 2026-12-10

899 new icons: 1,369 in 27 categories.

### Added

- Every category now has at least 50 icons.

## [2.2.0] - 2026-12-10

60 new icons: 470 in 27 categories.

### Added

- Five categories with 12 icons each: `music`, `developer`, `household`, `construction` and `baby`.

## [2.1.0] - 2026-12-05

Imports per category and 65 new icons: 410 in 22 categories.

### Added

- An import path for every category, such as `iconimotion/sports`, with that category's icons and the lists `sportsIcons` and `sportsIconNames`.
- `iconimotion/core`, with the provider, `createIcon` and the styles but no icons.
- Four categories: `food`, `health`, `education` and `nature`.
- `Icon.accent`, the name of an icon's built-in accent.

### Changed

- The `theme` category was split up: its icons are now in `text`, `design` and `weather`. `leaf`, `sprout` and `mountain` moved to `nature`, and `coffee` moved to `food`. Imports from `iconimotion` are not affected; `Icon.category` is.

## [2.0.0] - 2026-11-28

A full rewrite of the library. The [README](README.md#upgrading-from-00x) has the notes for upgrading from 0.0.x.

### Added

- 345 animated icons in 17 categories, each in `outline`, `duotone` and `filled`.
- Theming with props, `IconiMotionProvider` or CSS variables.
- Motion on hover, focus, mount, in view or in a loop, with support for reduced motion.
- `createIcon` for your own icons.
- React 18 and 19, ESM and CJS, with TypeScript types.

[2.5.0]: https://github.com/bintangyoga/iconimotion/compare/v2.4.0...v2.5.0
[2.4.0]: https://github.com/bintangyoga/iconimotion/compare/v2.3.0...v2.4.0
[2.3.0]: https://github.com/bintangyoga/iconimotion/compare/v2.2.0...v2.3.0
[2.2.0]: https://github.com/bintangyoga/iconimotion/compare/v2.1.0...v2.2.0
[2.1.0]: https://github.com/bintangyoga/iconimotion/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/bintangyoga/iconimotion/releases/tag/v2.0.0
