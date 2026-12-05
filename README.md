# iconimotion: animated SVG icons for React

[![npm](https://img.shields.io/npm/v/iconimotion)](https://www.npmjs.com/package/iconimotion) [![license](https://img.shields.io/npm/l/iconimotion)](LICENSE) · [Browse all icons and try them live](https://iconimotion.bintangyoga.dev) · [Compare with Lucide and Heroicons](https://iconimotion.bintangyoga.dev/alternatives)

iconimotion is a free, MIT-licensed animated icon library for React 18 and 19, in outline, duotone and filled. The motion is quiet on purpose: strokes draw in with a long, soft ease-out, and each icon has one small accent (an arrow nudges, a bell swings, a heart beats) that plays on hover, focus or when you say so. Every visual detail is themeable from props, a provider or plain CSS variables.

- 345 icons in 17 categories on one 24 × 24 grid with softly rounded corners, plus `createIcon` for your own
- Three variants for every icon: `outline` (default), `duotone` (outline over a soft tint) and `filled` (solid shapes with cut-out details)
- Colour, size, stroke width, line cap / join, fill, timing and easing are all configurable
- Pure CSS and SVG animation, no animation runtime. About 31 kB gzipped for all 345 icons; one icon costs about 4.5 kB
- Respects `prefers-reduced-motion`, works with server rendering, React 18 and 19

## Install

```bash
npm install iconimotion
```

## Use

```tsx
import { ArrowRightIcon, BellIcon } from "iconimotion";

<button>
  Continue <ArrowRightIcon size={18} />
</button>;
```

Icons inside a `button`, `a`, `label`, `summary`, `[role=button]` or any element with `data-im-group` play their accent when that parent is hovered or focused, so you get the motion without extra wiring.

Need an icon by name (from data or a CMS)? `<IconiMotion name="bell" />` renders any built-in icon. It includes the full set, so prefer named imports when bundle size matters.

## Icons

| Category | Count | Examples |
|---|---|---|
| dashboard | 39 | bar-chart, line-chart, pie-chart, donut-chart, candlestick, gauge, kanban, table, database, kpi-card |
| finance | 26 | wallet, banknote, coins, credit-card, bank, piggy-bank, receipt, transfer, rupiah, bitcoin, invoice |
| commerce | 26 | shopping-cart, package, package-check, truck, store, ticket, qr-code, barcode, warehouse |
| actions | 26 | plus, edit, copy, trash, filter, share, settings, toggle-left |
| theme | 24 | sun, moon, moon-star, contrast, palette, paintbrush, pipette, type, align-left, wand, sparkles |
| sports | 33 | football, basketball, tennis-ball, volleyball, badminton, golf, dumbbell, bicycle, trophy, medal, podium, gamepad |
| general | 30 | heart, star, thumbs-up, crown, gem, rocket, leaf, coffee, wrench, flame |
| navigation | 19 | arrow-right, chevron-down, menu, external-link, log-in |
| devices | 18 | monitor, smartphone, laptop, wifi, bluetooth, battery, printer, keyboard, cpu |
| files | 18 | file, file-plus, folder-open, cloud-upload, cloud-download, save |
| communication | 17 | mail, inbox, message-typing, phone-call, bell-ring, megaphone |
| media | 16 | play, pause, video-off, mic-off, film, shuffle |
| travel | 15 | plane, car, bus, train, map, compass, luggage, bed, mountain, fuel |
| status | 13 | check-circle, alert-triangle, loader, timer, hourglass, badge-check |
| weather | 10 | cloud, cloud-rain, cloud-snow, wind, thermometer, umbrella, rainbow |
| security | 9 | lock, key, fingerprint, shield-alert, scan-face, id-card |
| people | 6 | user, users, user-check, user-x |

`iconNames` lists them all and `Icon.category` tells you where each belongs.

## Customise

### Props

| Prop | Default | |
|---|---|---|
| `variant` | `outline` | `outline`, `duotone` or `filled` |
| `secondaryColor` | `color` | Duotone tint colour |
| `secondaryOpacity` | `0.2` | Duotone tint opacity |
| `size` | `24` | Number (px) or any CSS length (`"1em"`) |
| `color` | `currentColor` | Stroke colour |
| `strokeWidth` | `1.75` | In the 24-unit grid |
| `absoluteStrokeWidth` | `false` | Same on-screen thickness at any size |
| `strokeLinecap` / `strokeLinejoin` | `round` | |
| `fill` | `none` | For fillable shapes: heart, star, sparkle |
| `trigger` | `["hover", "focus"]` | `hover`, `focus`, `mount`, `inView`, `loop`, `none`, or an array |
| `active` | | Plays the accent while `true` (e.g. "liked", "copied") |
| `entrance` | `draw` | `draw`, `fade` or `none`, for `mount` / `inView`. Filled icons fade in where outline draws |
| `accent` | per icon | Override: `nudge-right`, `swing`, `wiggle`, `beat`, `pop`, `turn`, `cog`, `spin`, `bounce`, `needle`, `flip`, `redraw`, `none`, ... (see `ACCENT_NAMES`) |
| `duration` | `450` | Entrance, ms or CSS time |
| `accentDuration` | `duration` | |
| `delay` | `0` | Before the entrance |
| `stagger` | `70` | Between strokes while drawing |
| `easing` | `elegant` | `elegant`, `smooth`, `snappy`, `linear` or any CSS easing |
| `reducedMotion` | `user` | `user`, `always`, `never` |
| `once` | `true` | For `inView`: play only the first time |
| `title` | | Accessible name. Without it the icon is `aria-hidden` |

Every other SVG prop (`className`, `style`, `onClick`, `ref`, ...) passes through.

### Variants

```tsx
<WalletIcon />                                   {/* outline */}
<WalletIcon variant="duotone" secondaryColor="#2563eb" secondaryOpacity={0.25} />
<WalletIcon variant="filled" color="#0d9488" />

<IconiMotionProvider variant="duotone">{/* the whole tree */}</IconiMotionProvider>
```

All three keep the same accents. In `filled`, details such as a card's stripe or a chart's bars are cut out with an SVG mask that moves with the accent, so they stay see-through on any background. Letters, arrows and thin lines stay as strokes in every variant.

### Provider

Set defaults for a whole tree. Nested providers merge, and props on an icon win.

```tsx
import { IconiMotionProvider } from "iconimotion";

<IconiMotionProvider size={20} strokeWidth={1.5} easing="smooth" trigger={["mount", "hover"]}>
  <App />
</IconiMotionProvider>;
```

### CSS variables

Theme without JavaScript, per page, per section or per state. Props set the same variables inline, so they win over your CSS.

```css
:root {
  --im-size: 20px;
  --im-color: #18181b;
  --im-stroke-width: 1.5;
  --im-linecap: round;
  --im-linejoin: round;
  --im-fill: none;
  --im-secondary: currentColor;   /* duotone tint */
  --im-secondary-opacity: 0.2;
  --im-duration: 450ms;
  --im-accent-duration: 450ms;
  --im-delay: 0ms;
  --im-stagger: 70ms;
  --im-easing: cubic-bezier(0.16, 1, 0.3, 1);
}

.sidebar { --im-size: 18px; }
.danger  { --im-color: #e11d48; }
```

Base styles use zero specificity, so utility classes such as Tailwind's `size-5 stroke-rose-500 text-zinc-500` always win too.

### Your own icons

```tsx
import { createIcon } from "iconimotion";

export const RocketIcon = createIcon({
  name: "rocket",
  accent: "lift",
  nodes: [
    { d: "M12 3c3 2 4.5 5 4.5 9L12 16.5 7.5 12C7.5 8 9 5 12 3Z", fillable: true },
    { d: "M9.5 18.5 12 21l2.5-2.5", accent: true },
  ],
});
```

Draw on a 24 × 24 grid with `<path>` strokes only, so every stroke can be drawn in. Mark the strokes that should move with `accent: true` (keep them next to each other); with none marked, the whole icon moves.

To support `duotone` and `filled`, give nodes a `shape`:

| `shape` | duotone | filled |
|---|---|---|
| `"solid"` | stroke over a tint | solid shape |
| `"cut"` | stroke | cut out of the solid under it |
| `"hole"` | stroke | cut out, inside filled too (a donut's middle) |
| `"inset"` | stroke over a tint | solid, outlined by a cut so it reads apart from the shape behind |
| unset | stroke | stroke |

`filled: true` keeps a node filled with the icon colour in every variant (a dot, a play triangle).

## Server rendering and CSP

The stylesheet is added to the page the first time an icon renders. For server rendering, import it up front so the first paint is already styled, and turn injection off:

```tsx
import "iconimotion/styles.css";

<IconiMotionProvider injectStyles={false}>...</IconiMotionProvider>;
```

With a strict Content Security Policy, either do the same or pass `nonce` to the provider.

The bundle is marked `"use client"` for frameworks with React Server Components.

## Develop

```bash
bun install            # or npm install
npm run dev            # playground at http://localhost:5173
npm run check          # typecheck, tests, build
npm run new-icon -- rocket lift   # scaffold src/icons/rocket.ts
npm run site:dev       # showcase site at http://localhost:5173
npm run site:build     # prerender the showcase into site/dist
```

The showcase at iconimotion.bintangyoga.dev deploys from `main` through `.github/workflows/deploy-site.yml`.

## Upgrading from 0.0.x

- `size` now defaults to 24 (was 20) and accepts CSS lengths.
- Unknown names render nothing and log a warning instead of rendering text.
- `react` is a peer dependency (no more bundled React), and styled-components is gone.
- Named icon components (`ChevronLeftIcon`, ...) are new and tree-shakeable.

## License

MIT
