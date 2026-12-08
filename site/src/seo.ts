import { type IconName, iconNames, icons } from "iconimotion";
import { aliasesOf } from "./aliases";
import { ALTERNATIVES_PATH, categoryCopy, categoryPath } from "./content";
import { CATEGORIES, FAQ, NPM_URL, REPO_URL, SITE_URL, VERSION, categoryOf, componentName } from "./data";

export type Route =
  | { kind: "home" }
  | { kind: "icon"; name: IconName }
  | { kind: "category"; id: string }
  | { kind: "alternatives" }
  | { kind: "404" };

export function parseRoute(path: string): Route {
  const p = path.replace(/\.html$/, "").replace(/\/+$/, "") || "/";
  if (p === "/" || p === "/index") return { kind: "home" };
  const m = /^\/icons\/([a-z0-9-]+)$/.exec(p);
  if (m && (iconNames as string[]).includes(m[1] ?? "")) return { kind: "icon", name: m[1] as IconName };
  const c = /^\/categories\/([a-z0-9-]+)$/.exec(p);
  if (c && CATEGORIES.some((x) => x.id !== "all" && x.id === c[1])) return { kind: "category", id: c[1] as string };
  if (p === ALTERNATIVES_PATH) return { kind: "alternatives" };
  return { kind: "404" };
}

export const iconPath = (n: string) => `/icons/${n}`;

const human = (n: string) => n.replace(/-/g, " ");
const cap = (s: string) => `${s[0]?.toUpperCase() ?? ""}${s.slice(1)}`;

const crumbs = (items: [string, string][]) => ({
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  itemListElement: items.map(([name, path], i) => ({ "@type": "ListItem", position: i + 1, name, item: `${SITE_URL}${path}` })),
});

export interface Meta {
  title: string;
  description: string;
  path: string;
  jsonLd: object[];
  noindex?: boolean;
}

const OG_IMAGE = `${SITE_URL}/og.png`;

const AUTHOR = { "@type": "Person", name: "bintangyoga", url: "https://github.com/bintangyoga" };

/** Named in full on every page, since the WebSite node itself is only on the home page. */
const WEBSITE_REF = { "@type": "WebSite", "@id": `${SITE_URL}/#website`, name: "iconimotion", url: `${SITE_URL}/` };

const SOURCE_CODE = {
  "@type": "SoftwareSourceCode",
  "@id": `${SITE_URL}/#software`,
  name: "iconimotion",
  description: `Open-source library of ${iconNames.length} animated SVG icons for React, in outline, duotone and filled variants, themeable with props, a provider or CSS variables.`,
  url: SITE_URL,
  codeRepository: REPO_URL,
  programmingLanguage: ["TypeScript", "React"],
  runtimePlatform: "React 18, React 19",
  license: "https://opensource.org/licenses/MIT",
  version: VERSION,
  image: OG_IMAGE,
  isAccessibleForFree: true,
  keywords: "react icons, animated icons, animated svg icons, react icon library, svg icons, duotone icons, css animation, lucide alternative, heroicons alternative",
  author: AUTHOR,
  sameAs: [REPO_URL, NPM_URL],
};

export function metaFor(route: Route): Meta {
  if (route.kind === "icon") {
    const n = route.name;
    const Icon = icons[n];
    const comp = componentName(n);
    const cat = categoryOf(n);
    const copy = categoryCopy(cat);
    const aka = aliasesOf(n);
    const svgUrl = `${SITE_URL}${iconPath(n)}.svg`;
    return {
      title: `${cap(human(n))} animated icon for React (${comp}) · iconimotion`,
      description: `${comp} is a free animated ${human(n)} icon for React${aka.length ? ` (${aka.slice(0, 3).join(", ")})` : ""}. It draws in on mount and plays a ${Icon.accent} accent on hover, in outline, duotone and filled. MIT licensed, with a free SVG download.`,
      path: iconPath(n),
      jsonLd: [
        crumbs([
          ["iconimotion", "/"],
          [`${cap(copy.label)} icons`, categoryPath(cat)],
          [comp, iconPath(n)],
        ]),
        {
          "@context": "https://schema.org",
          "@type": "WebPage",
          name: `${comp}: animated ${human(n)} icon for React`,
          url: `${SITE_URL}${iconPath(n)}`,
          about: { "@id": `${SITE_URL}/#software` },
          isPartOf: WEBSITE_REF,
          inLanguage: "en",
          primaryImageOfPage: { "@id": `${svgUrl}#image` },
          ...(aka.length ? { keywords: aka.join(", ") } : {}),
        },
        {
          "@context": "https://schema.org",
          "@type": "ImageObject",
          "@id": `${svgUrl}#image`,
          name: `${human(n)} icon (${comp})`,
          description: `${cap(human(n))} icon from iconimotion, outline variant, 24 × 24 SVG.`,
          contentUrl: svgUrl,
          encodingFormat: "image/svg+xml",
          width: 24,
          height: 24,
          license: "https://opensource.org/licenses/MIT",
          acquireLicensePage: `${REPO_URL}/blob/main/LICENSE`,
          creditText: "iconimotion",
          copyrightNotice: "iconimotion, MIT License",
          creator: AUTHOR,
        },
      ],
    };
  }
  if (route.kind === "category") {
    const copy = categoryCopy(route.id);
    const names = iconNames.filter((n) => categoryOf(n) === route.id);
    const path = categoryPath(route.id);
    return {
      title: `${names.length} animated ${copy.label} icons for React · iconimotion`,
      description: `Free animated ${copy.label} icons for React. ${copy.blurb} Outline, duotone and filled, pure CSS motion, MIT licensed. For ${copy.uses}.`,
      path,
      jsonLd: [
        crumbs([
          ["iconimotion", "/"],
          [`${cap(copy.label)} icons`, path],
        ]),
        {
          "@context": "https://schema.org",
          "@type": "CollectionPage",
          name: `Animated ${copy.label} icons for React`,
          url: `${SITE_URL}${path}`,
          about: { "@id": `${SITE_URL}/#software` },
          isPartOf: WEBSITE_REF,
          inLanguage: "en",
          mainEntity: {
            "@type": "ItemList",
            numberOfItems: names.length,
            itemListElement: names.map((n, i) => ({ "@type": "ListItem", position: i + 1, name: componentName(n), url: `${SITE_URL}${iconPath(n)}` })),
          },
        },
      ],
    };
  }
  if (route.kind === "alternatives") {
    return {
      title: "iconimotion vs Lucide, Heroicons and lucide-animated",
      description: `How iconimotion compares with Lucide, Heroicons and lucide-animated: animation, runtime, install, styles and license. iconimotion has ${iconNames.length} animated React icons with no animation library.`,
      path: ALTERNATIVES_PATH,
      jsonLd: [
        crumbs([
          ["iconimotion", "/"],
          ["Alternatives", ALTERNATIVES_PATH],
        ]),
        {
          "@context": "https://schema.org",
          "@type": "WebPage",
          name: "iconimotion vs Lucide, Heroicons and lucide-animated",
          url: `${SITE_URL}${ALTERNATIVES_PATH}`,
          about: { "@id": `${SITE_URL}/#software` },
          isPartOf: WEBSITE_REF,
          inLanguage: "en",
        },
      ],
    };
  }
  if (route.kind === "404") {
    return { title: "Page not found · iconimotion", description: "This page does not exist.", path: "/404", jsonLd: [], noindex: true };
  }
  return {
    title: `iconimotion: ${iconNames.length} animated icons for React`,
    description: `Free, open-source animated SVG icons for React: ${iconNames.length} icons in ${CATEGORIES.length - 1} categories, in outline, duotone and filled. Pure CSS motion, no runtime, themeable with props, a provider or CSS variables.`,
    path: "/",
    jsonLd: [
      {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": `${SITE_URL}/#website`,
        name: "iconimotion",
        url: `${SITE_URL}/`,
        description: `Animated icons for React by bintangyoga.`,
        inLanguage: "en",
      },
      { "@context": "https://schema.org", ...SOURCE_CODE },
      {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })),
      },
    ],
  };
}

const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const json = (o: object) => JSON.stringify(o).replace(/</g, "\\u003c");

export function headTags(m: Meta): string {
  const url = `${SITE_URL}${m.path === "/" ? "/" : m.path}`;
  return [
    `<title>${esc(m.title)}</title>`,
    `<meta name="description" content="${esc(m.description)}" />`,
    m.noindex ? `<meta name="robots" content="noindex" />` : `<link rel="canonical" href="${url}" />`,
    `<meta property="og:type" content="website" />`,
    `<meta property="og:site_name" content="iconimotion" />`,
    `<meta property="og:title" content="${esc(m.title)}" />`,
    `<meta property="og:description" content="${esc(m.description)}" />`,
    `<meta property="og:url" content="${url}" />`,
    `<meta property="og:image" content="${OG_IMAGE}" />`,
    `<meta property="og:image:width" content="1200" />`,
    `<meta property="og:image:height" content="630" />`,
    `<meta property="og:image:alt" content="iconimotion: animated icons for React" />`,
    `<meta name="twitter:card" content="summary_large_image" />`,
    `<meta name="twitter:title" content="${esc(m.title)}" />`,
    `<meta name="twitter:description" content="${esc(m.description)}" />`,
    `<meta name="twitter:image" content="${OG_IMAGE}" />`,
    ...m.jsonLd.map((o) => `<script type="application/ld+json">${json(o)}</script>`),
  ].join("\n    ");
}
