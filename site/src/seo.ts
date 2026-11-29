import { type IconName, iconNames, icons } from "iconimotion";
import { CATEGORIES, FAQ, NPM_URL, REPO_URL, SITE_URL, VERSION, componentName } from "./data";

export type Route = { kind: "home" } | { kind: "icon"; name: IconName } | { kind: "404" };

export function parseRoute(path: string): Route {
  const p = path.replace(/\.html$/, "").replace(/\/+$/, "") || "/";
  if (p === "/" || p === "/index") return { kind: "home" };
  const m = /^\/icons\/([a-z0-9-]+)$/.exec(p);
  if (m && (iconNames as string[]).includes(m[1] ?? "")) return { kind: "icon", name: m[1] as IconName };
  return { kind: "404" };
}

export const iconPath = (n: string) => `/icons/${n}`;

const human = (n: string) => n.replace(/-/g, " ");

export interface Meta {
  title: string;
  description: string;
  path: string;
  jsonLd: object[];
  noindex?: boolean;
}

const OG_IMAGE = `${SITE_URL}/og.png`;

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
  keywords: "react icons, animated icons, svg icons, icon library, duotone icons, motion",
  author: { "@type": "Person", name: "bintangyoga", url: "https://github.com/bintangyoga" },
  sameAs: [REPO_URL, NPM_URL],
};

export function metaFor(route: Route): Meta {
  if (route.kind === "icon") {
    const n = route.name;
    const Icon = icons[n];
    const comp = componentName(n);
    return {
      title: `${human(n)[0]?.toUpperCase()}${human(n).slice(1)} animated icon for React (${comp}) · iconimotion`,
      description: `${comp} is a free animated ${human(n)} icon for React from iconimotion. It draws in on mount and plays a ${Icon.accent} accent on hover, in outline, duotone and filled.`,
      path: iconPath(n),
      jsonLd: [
        {
          "@context": "https://schema.org",
          "@type": "BreadcrumbList",
          itemListElement: [
            { "@type": "ListItem", position: 1, name: "iconimotion", item: `${SITE_URL}/` },
            { "@type": "ListItem", position: 2, name: "Icons", item: `${SITE_URL}/#icons` },
            { "@type": "ListItem", position: 3, name: comp, item: `${SITE_URL}${iconPath(n)}` },
          ],
        },
        {
          "@context": "https://schema.org",
          "@type": "WebPage",
          name: `${comp} animated icon`,
          url: `${SITE_URL}${iconPath(n)}`,
          about: { "@id": `${SITE_URL}/#software` },
          isPartOf: { "@id": `${SITE_URL}/#website` },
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
