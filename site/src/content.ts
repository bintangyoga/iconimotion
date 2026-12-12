// Copy for the category and comparison pages. Kept apart from data.ts so new
// categories only need an entry here (and fall back to generic copy without one).
import { iconNames } from "iconimotion";

export interface CategoryCopy {
  /** Plain-language name used in titles, e.g. "dashboard and chart". */
  label: string;
  /** What the set covers, one sentence. */
  blurb: string;
  /** Where people use it, a short phrase list. */
  uses: string;
}

const COPY: Record<string, CategoryCopy> = {
  dashboard: { label: "dashboard and chart", blurb: "Charts, gauges, tables and KPI cards that draw in as data loads.", uses: "admin panels, analytics dashboards and reports" },
  finance: { label: "finance and payment", blurb: "Wallets, cards, coins, banks, invoices and currency signs.", uses: "fintech apps, checkout flows, billing pages and banking dashboards" },
  commerce: { label: "shopping and retail", blurb: "Stores, carts, bags, price tags, discounts, receipts, cash drawers, scales, stock, crates and gifts.", uses: "online stores, point-of-sale and retail screens, inventory and order tracking" },
  actions: { label: "action and UI control", blurb: "Add, edit, copy, delete, filter, share and settings controls.", uses: "toolbars, buttons, menus and table actions" },
  text: { label: "text and editor", blurb: "Text formatting, alignment and typography controls.", uses: "rich text editors, CMS screens and writing apps" },
  design: { label: "design tool", blurb: "Palettes, brushes, pipettes, crop and other design controls.", uses: "design tools, theme settings and image editors" },
  sports: { label: "sports and fitness", blurb: "Balls, rackets, gym gear, trophies, medals and games.", uses: "sports apps, fitness trackers, scoreboards and gaming UIs" },
  general: { label: "general", blurb: "Everyday symbols such as heart, star, thumbs up, crown and rocket.", uses: "likes, ratings, badges and empty states" },
  navigation: { label: "navigation and arrow", blurb: "Arrows, chevrons, menus, external links and sign-in arrows.", uses: "navbars, pagination, dropdowns and call-to-action buttons" },
  devices: { label: "device and hardware", blurb: "Monitors, phones, laptops, Wi-Fi, Bluetooth, batteries and chips.", uses: "device settings, IoT dashboards and connectivity status" },
  files: { label: "file and folder", blurb: "Files, folders, uploads, downloads and save actions.", uses: "file managers, upload forms and document apps" },
  communication: { label: "communication and notification", blurb: "Mail, inbox, chat, calls, bells and megaphones.", uses: "notification centres, chat apps and contact forms" },
  media: { label: "media player", blurb: "Play, pause, video, microphone, film and shuffle controls.", uses: "audio and video players, calls and streaming apps" },
  travel: { label: "travel and transport", blurb: "Planes, cars, buses, trains, maps, compasses and luggage.", uses: "booking flows, maps, ride and delivery apps" },
  status: { label: "status and feedback", blurb: "Success, warning, loading, timers and verified badges.", uses: "form validation, toasts, progress and empty states" },
  weather: { label: "weather", blurb: "Sun, clouds, rain, snow, wind, thermometers and umbrellas.", uses: "weather widgets, forecasts and smart home apps" },
  security: { label: "security and privacy", blurb: "Locks, keys, fingerprints, face scans, shields and ID cards.", uses: "sign-in screens, two-factor flows and privacy settings" },
  people: { label: "user and people", blurb: "Single users, groups and user status.", uses: "profiles, team pages and member lists" },
  food: { label: "food and drink", blurb: "Fruit, pizza, burgers, cakes, drinks, soup and cutlery.", uses: "restaurant, recipe and food delivery apps" },
  health: { label: "health and medical", blurb: "Stethoscopes, pills, syringes, first aid, hospitals, teeth and DNA.", uses: "health apps, clinics and fitness tracking" },
  education: { label: "education and school", blurb: "Graduation caps, books, notebooks, labs, atoms, rulers and chalkboards.", uses: "learning platforms, school apps and course pages" },
  nature: { label: "nature and outdoors", blurb: "Trees, flowers, leaves, mountains, waves, animals and bugs.", uses: "sustainability pages, gardening and outdoor apps" },
  music: { label: "music and instrument", blurb: "Guitars, pianos, drums, trumpets, microphones, vinyl, cassettes, waveforms and playlists.", uses: "music players, streaming apps, music lessons and event pages" },
  developer: { label: "developer and git", blurb: "Branches, commits, merges, pull requests, forks, braces, regex, functions and workflows.", uses: "developer tools, docs, CI dashboards and code review apps" },
  household: { label: "home and household", blurb: "Sofas, lamps, fans, bathtubs, showers, washing machines, fridges, ovens, doors and windows.", uses: "smart home apps, property listings, home services and furniture stores" },
  construction: { label: "tools and construction", blurb: "Screwdrivers, saws, drills, tape measures, paint rollers, levels, toolboxes, hard hats and traffic cones.", uses: "repair and renovation apps, contractor tools and under-construction pages" },
  baby: { label: "baby and parenting", blurb: "Bottles, feeding, bath time, diapers, health checks, sleep, milestones, baby clothes, strollers, nursery gear and toys.", uses: "parenting apps, baby stores, daycare and childcare services" },
  marketplace: { label: "online marketplace", blurb: "Online stores, listings, vouchers, flash sales, live shopping, reviews, order statuses, couriers, waybills, payment methods, refunds and returns.", uses: "marketplace apps, seller centres, checkout pages and order tracking" },
  clothing: { label: "clothing and fashion", blurb: "Shirts, dresses, long pants, jeans, skirts, jackets, kebaya, batik, shoes, hats, sewing tools, laundry care labels and sizes.", uses: "fashion stores, laundry apps, tailors and wardrobe apps" },
  women: { label: "women and beauty", blurb: "Women figures and roles, periods and women's health, makeup, skincare, hair tools, jewelry, handbags and heels.", uses: "women's health apps, beauty stores, salons and community pages" },
  pregnancy: { label: "pregnancy and maternity", blurb: "Pregnancy tests, ultrasounds, the fetus by trimester, checkups, pregnant figures, symptoms, foods to avoid, baby size by week, labor and postpartum.", uses: "pregnancy trackers, clinics, midwife apps and maternity stores" },
};

export function categoryCopy(id: string): CategoryCopy {
  return COPY[id] ?? { label: id.replace(/-/g, " "), blurb: `Animated ${id.replace(/-/g, " ")} icons.`, uses: "any React interface" };
}

export const categoryPath = (id: string) => `/categories/${id}`;
export const ALTERNATIVES_PATH = "/alternatives";

/** A plain comparison. Only facts each project states about itself; no counts for other sets. */
export const COMPARE_COLUMNS = ["iconimotion", "Lucide", "Heroicons", "lucide-animated"] as const;

export const COMPARE_ROWS: { label: string; cells: [string, string, string, string] }[] = [
  {
    label: "Animated",
    cells: ["Yes: strokes draw in, one accent on hover or focus", "No, static icons", "No, static icons", "Yes, animated icons"],
  },
  {
    label: "Animation runtime",
    cells: ["None, plain CSS and SVG", "Not needed", "Not needed", "Motion (motion.dev)"],
  },
  {
    label: "How you add it",
    cells: ["npm package (iconimotion)", "npm package (lucide-react)", "npm package (@heroicons/react)", "Copy each icon into your project with the shadcn CLI"],
  },
  {
    label: "Styles",
    cells: ["Outline, duotone and filled for every icon", "One stroke style", "Outline, solid, mini and micro", "Stroke style, based on Lucide"],
  },
  {
    label: "Theming",
    cells: ["Props, a provider or CSS variables", "Props and CSS", "className and CSS", "Edit the copied file"],
  },
  { label: "License", cells: ["MIT", "ISC", "MIT", "MIT"] },
];

export const ALTERNATIVES_INTRO = `Most React icon sets are static. Lucide and Heroicons give you clean SVG icons, and you add motion yourself. iconimotion ships ${iconNames.length} icons that already move: strokes draw in on mount and each icon plays one small accent, such as a bell swing or an arrow nudge, on hover or focus, with no animation library.`;

export const PICK_ICONIMOTION = [
  "You want icons that animate out of the box, inside buttons, links and menus, without wiring up an animation library.",
  "You care about bundle size: the motion is CSS, so there is no runtime to load, and named imports are tree-shakeable.",
  "You want outline, duotone and filled versions of the same icon, themed from one provider or CSS variables.",
  "You need reduced motion handled for you: icons follow prefers-reduced-motion by default.",
];

export const PICK_OTHER = [
  "You need a very large catalogue. Lucide has many more icons, so it covers rare symbols that iconimotion does not have yet.",
  "You want icons that match Tailwind UI exactly. Heroicons is made by the Tailwind CSS team.",
  "You want to edit every icon's animation code by hand in your repo. lucide-animated copies each icon into your project as a file.",
];
