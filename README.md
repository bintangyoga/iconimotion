# iconimotion: animated SVG icons for React

[![npm](https://img.shields.io/npm/v/iconimotion)](https://www.npmjs.com/package/iconimotion) [![license](https://img.shields.io/npm/l/iconimotion)](LICENSE) · [Browse all icons and try them live](https://iconimotion.bintangyoga.dev) · [Compare with Lucide and Heroicons](https://iconimotion.bintangyoga.dev/alternatives)

iconimotion is a free, MIT-licensed animated icon library for React 18 and 19, in outline, duotone and filled. The motion is quiet on purpose: strokes draw in with a long, soft ease-out, and each icon has one small accent (an arrow nudges, a bell swings, a heart beats) that plays on hover, tap, focus or when you say so. Every visual detail is themeable from props, a provider or plain CSS variables.

- 2,521 icons in 31 categories on one 24 × 24 grid with softly rounded corners, plus `createIcon` for your own
- Three variants for every icon: `outline` (default), `duotone` (outline over a soft tint) and `filled` (solid shapes with cut-out details)
- Colour, size, stroke width, line cap / join, fill, timing and easing are all configurable
- Pure CSS and SVG animation, no animation runtime. About 270 kB gzipped for all 2,521 icons; one icon costs about 5.7 kB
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

### Import per category

Every category has its own entry point, so you can load just one group:

```tsx
import { BadmintonIcon, sportsIcons, sportsIconNames } from "iconimotion/sports";
import { IconiMotionProvider } from "iconimotion/core";
```

- `iconimotion/<category>` exports that category's icons, plus a name map (`sportsIcons`) and a name list (`sportsIconNames`) for pickers and galleries.
- `iconimotion/core` has the provider, `createIcon` and the styles, without any icons.
- `iconimotion` still exports everything, so existing imports keep working.

All entry points share one runtime, so a provider imported from `iconimotion` or `iconimotion/core` themes icons imported from any category. Production bundlers already tree-shake the main entry down to the icons you use; category paths help most in dev servers, CommonJS and bundlers without tree-shaking (one sports icon without tree-shaking: about 9 kB gzipped from `iconimotion/sports`, about 250 kB from `iconimotion`).

Icons inside a `button`, `a`, `label`, `summary`, `[role=button]` or any element with `data-im-group` play their accent when that parent is hovered or focused, so you get the motion without extra wiring.

Need an icon by name (from data or a CMS)? `<IconiMotion name="bell" />` renders any built-in icon. It includes the full set, so prefer named imports when bundle size matters.

## Icons

| Category (import path `iconimotion/<category>`) | Count | Examples |
|---|---|---|
| marketplace | 211 | online-store, add-listing, voucher, flash-sale-timer, live-shopping, star-seller, order-tracking, waybill, courier-motorbike, cash-on-delivery, pay-later, refund, return-request, buyer-protection |
| clothing | 210 | t-shirt, button-shirt, dress, long-pants, jeans, skirt, hoodie, blazer, kebaya, batik-shirt, sarung, running-shoe, peci, sewing-machine, care-wash, size-m |
| baby | 210 | baby-bottle, pacifier, stroller, crib, breastfeeding, breast-pump, bath-time, diaper-change, baby-vaccine, growth-chart, nap-time, first-steps, toy-train, playpen |
| pregnancy | 209 | test-positive, ultrasound-screen, fetus-in-womb, due-date, kick-counter, pregnant-woman, pregnant-hijab, morning-sickness, no-alcohol, size-avocado, prenatal-vitamin, hospital-bag, labor, postpartum-recovery |
| commerce | 208 | storefront, shopping-cart, shopping-bag, basket-check, tag-percent, receipt-check, cash-drawer, cashier, deli-scale, stock-low, pallet, gift-wrap, vending-machine, warehouse |
| women | 204 | woman, woman-hijab, female-symbol, sanitary-pad, menstrual-cup, period-tracker, lipstick, eyeshadow-palette, hair-dryer, necklace, diamond-ring, handbag, high-heel, perfume |
| devices | 52 | monitor, smartphone, laptop, wifi, bluetooth, battery, printer, keyboard, cpu, router, earbuds, usb-drive, drone |
| files | 52 | file, file-plus, folder-open, cloud-upload, cloud-download, save, file-spreadsheet, file-lock, folder-search, sticky-note |
| household | 52 | sofa, lamp, fan, bathtub, shower, washing-machine, fridge, oven, faucet, door, window, potted-plant, armchair, toilet, microwave, kettle |
| navigation | 52 | arrow-right, chevron-down, menu, external-link, log-in, corner-down-left, circle-arrow-right, chevrons-up-down |
| security | 52 | lock, key, fingerprint, shield-alert, scan-face, id-card, lock-keyhole, two-factor, cctv, passkey |
| actions | 51 | plus, edit, copy, trash, filter, share, settings, toggle-left, check-square, mouse-pointer-click, clipboard-paste |
| communication | 51 | mail, inbox, message-typing, phone-call, bell-ring, megaphone, mail-check, phone-incoming, voicemail, rss |
| construction | 51 | screwdriver, saw, drill, tape-measure, paint-roller, spirit-level, nut, toolbox, hard-hat, brick-wall, shovel, traffic-cone, pliers, ladder, excavator, crane |
| education | 51 | graduation-cap, book-open, notebook, school, microscope, flask, atom, chalkboard, certificate, ruler, pencil-ruler, books, exam, school-bus |
| general | 51 | heart, star, thumbs-up, crown, gem, rocket, wrench, flame, lightbulb, party-popper, ghost, hexagon |
| health | 51 | stethoscope, pill, syringe, heart-pulse, first-aid-kit, hospital, tooth, dna, virus, ambulance, brain, lungs, iv-drip, hospital-bed |
| music | 51 | guitar, piano, drum, trumpet, mic-vocal, vinyl, cassette, metronome, audio-waveform, radio, music-note, playlist, violin, saxophone, turntable, clef-treble |
| text | 51 | bold, italic, underline, type, align-left, align-center, heading-1, strikethrough, list-ordered, pilcrow |
| travel | 51 | plane, car, bus, train, map, compass, luggage, bed, fuel, plane-takeoff, passport, hotel, sailboat |
| dashboard | 50 | bar-chart, line-chart, pie-chart, donut-chart, candlestick, gauge, kanban, table, database, kpi-card, funnel-chart, radar-chart, heatmap |
| design | 50 | palette, paintbrush, pipette, crop, eraser, contrast, blend, wand, sparkles, pen-tool, paint-bucket, artboard, boolean-union |
| developer | 50 | git-branch, git-commit, git-merge, git-pull-request, git-fork, braces, variable, regex, function-square, binary, workflow, cloud-code, git-compare, webhook, container, bot |
| finance | 50 | wallet, banknote, coins, credit-card, bank, piggy-bank, receipt, transfer, rupiah, bitcoin, invoice, atm, money-bag, hand-coins |
| food | 50 | apple, pizza, burger, coffee, cake, ice-cream, cookie, donut, soup, utensils, wine, chef-hat, banana, sushi, noodles, tea |
| media | 50 | play, pause, video-off, mic-off, film, shuffle, rewind, fast-forward, cast, clapperboard |
| nature | 50 | tree, tree-pine, flower, leaf, sprout, mountain, cactus, mushroom, waves, paw-print, bird, fish, sunflower, butterfly, bee, cat |
| people | 50 | user, users, user-check, user-x, user-circle, user-cog, family, handshake |
| sports | 50 | football, basketball, tennis-ball, volleyball, badminton, golf, dumbbell, bicycle, trophy, medal, podium, gamepad, ski, surfboard, kayak |
| status | 50 | check-circle, alert-triangle, loader, timer, hourglass, badge-check, alert-octagon, ban, progress-half, alarm-clock |
| weather | 50 | sun, moon, sunrise, sunset, cloud, cloud-rain, cloud-snow, wind, thermometer, umbrella, rainbow, cloud-drizzle, tornado, droplets, moon-half |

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
| `trigger` | `["hover", "focus"]` | `hover` (and tap on touch screens), `focus`, `mount`, `inView`, `loop`, `none`, or an array |
| `active` | | Plays the accent while `true` (e.g. "liked", "copied") |
| `entrance` | `draw` | `draw`, `fade` or `none`, for `mount` / `inView`. Filled icons fade in where outline draws |
| `accent` | per icon | Override: `nudge-right`, `swing`, `wiggle`, `beat`, `pop`, `turn`, `cog`, `spin`, `bounce`, `needle`, `flip`, `sway`, `shake`, `press`, `open`, `fall`, `rise`, `glow`, `redraw`, `none`, ... (see `ACCENT_NAMES`) |
| `duration` | `450` | Entrance, ms or CSS time |
| `accentDuration` | per accent | From 460 ms (`blink`) to 1300 ms (`sway`), tuned so each motion stays smooth |
| `delay` | `0` | Before the entrance |
| `stagger` | `70` | Between strokes while drawing |
| `easing` | `elegant` | Entrance: `elegant`, `smooth`, `snappy`, `linear` or any CSS easing. Accents have their own curves |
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

### How accents play

An accent starts when the pointer enters the icon or an interactive parent (`a`, `button`, `label`, `[data-im-group]`, ...), and always plays to its end, also when the pointer has already left. On touch screens it plays on tap. A few listeners on the document take care of this; before JavaScript has loaded, plain `:hover` and `:focus-visible` still work.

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
  --im-accent-duration: 700ms;    /* unset: tuned per accent */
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

Draw on a 24 × 24 grid with `<path>` strokes only, so every stroke can be drawn in. Mark the strokes that should move with `accent: true` (keep them next to each other); with none marked, the whole icon moves. Give neighbours different numbers (`accent: 1`, `accent: 2`) to move them as separate pieces.

Two optional fields tune the motion to the drawing:

- `pivot: [x, y]` is the point on the grid the accent turns or scales around, such as the centre of a small clock in a corner. By default it comes from the box around the moving strokes.
- `amplitude` multiplies the travel, angle or scale. Raise it when the moving part is small.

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

## Changes between versions

See the [changelog](https://github.com/bintangyoga/iconimotion/blob/main/CHANGELOG.md). In 2.5.0, `duration` and `easing` only affect entrances; use `accentDuration` for the hover motion.

## Upgrading from 0.0.x

- `size` now defaults to 24 (was 20) and accepts CSS lengths.
- Unknown names render nothing and log a warning instead of rendering text.
- `react` is a peer dependency (no more bundled React), and styled-components is gone.
- Named icon components (`ChevronLeftIcon`, ...) are new and tree-shakeable.

## License

MIT
