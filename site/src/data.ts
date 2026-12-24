import { type EasingPreset, type IconName, type Trigger, type Variant, iconNames, icons } from "iconimotion";
import { version } from "../../package.json";

export const VERSION = version;
export const SITE_URL = "https://iconimotion.bintangyoga.dev";
export const REPO_URL = "https://github.com/bintangyoga/iconimotion";
export const NPM_URL = "https://www.npmjs.com/package/iconimotion";

export const VARIANTS: Variant[] = ["outline", "duotone", "filled"];
export const EASINGS: EasingPreset[] = ["elegant", "smooth", "snappy", "linear"];
export const TRIGGERS: Trigger[] = ["hover", "focus", "mount", "loop"];
export const SWATCHES = ["#0b0b10", "#00a862", "#2563eb", "#e11d48", "#d97706", "#7c3aed"];

export const categoryOf = (n: IconName) => icons[n].category ?? "general";

export const CATEGORIES: { id: string; count: number }[] = [
  { id: "all", count: iconNames.length },
  ...Array.from(new Set(iconNames.map(categoryOf)))
    .map((id) => ({ id, count: iconNames.filter((n) => categoryOf(n) === id).length }))
    .sort((a, b) => b.count - a.count),
];

/** Icons that lead the showcase band. */
export const SPOTLIGHT: IconName[] = [
  "bell",
  "heart",
  "wallet",
  "rocket",
  "camera",
  "cloud-sun",
  "shopping-cart",
  "fingerprint",
  "plane",
  "trophy",
  "mail",
  "line-chart",
  "settings",
  "coffee",
  "gamepad",
  "sparkles",
];

export const pascal = (n: string) =>
  n
    .split("-")
    .map((p) => (p[0]?.toUpperCase() ?? "") + p.slice(1))
    .join("");

export const componentName = (n: string) => `${pascal(n)}Icon`;

export interface Settings {
  variant: Variant;
  size: number;
  strokeWidth: number;
  color: string | null;
  easing: EasingPreset;
  duration: number;
  trigger: Trigger[];
}

export const DEFAULT_SETTINGS: Settings = {
  variant: "outline",
  size: 28,
  strokeWidth: 1.75,
  color: null,
  easing: "elegant",
  duration: 450,
  trigger: ["hover", "focus"],
};

/** Props that differ from the library defaults, as JSX attribute strings. */
export function propList(s: Settings): string[] {
  const p: string[] = [];
  if (s.variant !== "outline") p.push(`variant="${s.variant}"`);
  if (s.size !== 24) p.push(`size={${s.size}}`);
  if (s.color) p.push(`color="${s.color}"`);
  if (s.strokeWidth !== 1.75) p.push(`strokeWidth={${s.strokeWidth}}`);
  if (s.easing !== "elegant") p.push(`easing="${s.easing}"`);
  if (s.duration !== 450) p.push(`duration={${s.duration}}`);
  const t = s.trigger;
  if (t.join() !== "hover,focus")
    p.push(t.length === 0 ? `trigger="none"` : t.length === 1 ? `trigger="${t[0]}"` : `trigger={[${t.map((x) => `"${x}"`).join(", ")}]}`);
  return p;
}

export function jsxSnippet(name: IconName, s: Settings): string {
  const tag = componentName(name);
  const props = propList(s);
  const open = props.length > 2 ? `<${tag}\n  ${props.join("\n  ")}\n/>` : `<${tag}${props.length ? ` ${props.join(" ")}` : ""} />`;
  return `import { ${tag} } from "iconimotion/${categoryOf(name)}";\n\n${open}`;
}

export const byNameSnippet = (name: IconName, s: Settings) => {
  const props = propList(s);
  return `import { IconiMotion } from "iconimotion";\n\n<IconiMotion name="${name}"${props.length ? ` ${props.join(" ")}` : ""} />`;
};

export const PACKAGE_MANAGERS = [
  { id: "npm", cmd: "npm install iconimotion" },
  { id: "pnpm", cmd: "pnpm add iconimotion" },
  { id: "yarn", cmd: "yarn add iconimotion" },
  { id: "bun", cmd: "bun add iconimotion" },
] as const;

export const FAQ: { q: string; a: string }[] = [
  {
    q: "What is iconimotion?",
    a: "iconimotion is an open-source library of 2,521 animated SVG icons for React. Each icon draws its strokes in on mount and plays one small accent, such as a nudge, swing or beat, on hover, tap or focus. It comes in outline, duotone and filled variants.",
  },
  {
    q: "Can I import only one category?",
    a: "Yes. Every category has its own entry point, such as iconimotion/sports or iconimotion/food, so import { BadmintonIcon } from \"iconimotion/sports\" loads only the sports icons. Production bundlers already tree-shake the main entry, so this helps most in dev servers, CommonJS and bundlers without tree-shaking. iconimotion/core has the provider and helpers without any icons.",
  },
  {
    q: "Is iconimotion free to use?",
    a: "Yes. iconimotion is MIT licensed, so you can use it in personal and commercial projects without attribution.",
  },
  {
    q: "Does it need Framer Motion or another animation library?",
    a: "No. The motion is plain CSS and SVG, so there is no animation runtime. All 2,521 icons are about 270 kB gzipped, and a single icon costs about 5.7 kB.",
  },
  {
    q: "Does it work with Next.js and server rendering?",
    a: "Yes. Icons render on the server and the bundle is marked \"use client\" for React Server Components. Import iconimotion/styles.css and set injectStyles={false} on the provider for a styled first paint.",
  },
  {
    q: "How do I change colour, size and stroke width?",
    a: "Use props such as color, size and strokeWidth on one icon, IconiMotionProvider for a whole tree, or CSS variables like --im-color, --im-size and --im-stroke-width. Utility classes from Tailwind also win, because the base styles have zero specificity.",
  },
  {
    q: "Does it respect reduced motion?",
    a: "Yes. By default icons follow the visitor's prefers-reduced-motion setting and fall back to opacity only, with no movement.",
  },
  {
    q: "Which React versions are supported?",
    a: "React 18 and React 19. React is a peer dependency, so iconimotion adds no copy of its own.",
  },
  {
    q: "Can I download an icon as an SVG file?",
    a: "Yes. Every icon has a static SVG at iconimotion.bintangyoga.dev/icons/<name>.svg, such as /icons/bell.svg, and a Copy SVG button on its page that uses the colour, size and stroke you picked. The static file has no motion, so it works in Figma, HTML and design tools.",
  },
  {
    q: "Is there an animated alternative to Lucide or Heroicons?",
    a: "iconimotion is one: its icons use a similar 24 × 24 stroke style, and each one animates with plain CSS, so you can use them next to Lucide or Heroicons. lucide-animated is another option; it animates Lucide icons with Motion and copies each icon into your project with the shadcn CLI.",
  },
  {
    q: "Can I add my own icons?",
    a: "Yes. createIcon takes a name, an accent and a list of SVG paths on a 24 × 24 grid, and returns a component with the same props, variants and motion as the built-in icons.",
  },
];

export const PROPS_TABLE: [string, string, string][] = [
  ["variant", "outline", "outline, duotone or filled"],
  ["size", "24", "Pixels, or any CSS length such as 1em"],
  ["color", "currentColor", "Stroke colour"],
  ["strokeWidth", "1.75", "On the 24-unit grid"],
  ["absoluteStrokeWidth", "false", "Same thickness at any size"],
  ["trigger", "hover, focus", "hover (tap on touch screens), focus, mount, inView, loop or none"],
  ["active", "", "Plays the accent while true"],
  ["entrance", "draw", "draw, fade or none"],
  ["accent", "per icon", "nudge-right, swing, sway, beat, fall, glow and more"],
  ["duration", "450", "Entrance in ms or any CSS time"],
  ["accentDuration", "per accent", "Accent in ms or any CSS time"],
  ["easing", "elegant", "Entrance: elegant, smooth, snappy, linear or any CSS easing"],
  ["secondaryColor", "color", "Duotone tint"],
  ["reducedMotion", "user", "user, always or never"],
];

export const CSS_VARS = `:root {
  --im-size: 20px;
  --im-color: #0b0b10;
  --im-stroke-width: 1.5;
  --im-secondary-opacity: 0.2;
  --im-duration: 450ms;
  --im-easing: cubic-bezier(0.16, 1, 0.3, 1);
}

.danger { --im-color: #e11d48; }`;
