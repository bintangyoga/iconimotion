// Builds the showcase into site/dist: client bundle, one prerendered HTML page
// per route, plus sitemap.xml, llms.txt and llms-full.txt.
import { mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { fileURLToPath, pathToFileURL } from "node:url";
import { build } from "vite";

const site = fileURLToPath(new URL("..", import.meta.url));
const dist = `${site}dist`;
const ssrDir = `${site}.ssr`;
const config = `${site}vite.config.ts`;

await build({ configFile: config, logLevel: "warn" });
await build({ configFile: config, logLevel: "warn", build: { ssr: "src/entry-server.tsx", outDir: ssrDir, emptyOutDir: true } });

const ssr = await import(pathToFileURL(`${ssrDir}/entry-server.js`).href);
const { render, iconNames, icons, CATEGORIES, SITE_URL, VERSION, categoryOf, componentName } = ssr;
const template = readFileSync(`${dist}/index.html`, "utf8");

const page = (path) => {
  const { html, head } = render(path);
  return template.replace("<!--app-head-->", head).replace("<!--app-html-->", html);
};

writeFileSync(`${dist}/index.html`, page("/"));
writeFileSync(`${dist}/404.html`, page("/404"));
mkdirSync(`${dist}/icons`, { recursive: true });
for (const n of iconNames) writeFileSync(`${dist}/icons/${n}.html`, page(`/icons/${n}`));

const today = new Date().toISOString().slice(0, 10);
const urls = ["/", ...iconNames.map((n) => `/icons/${n}`)];
writeFileSync(
  `${dist}/sitemap.xml`,
  `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls
    .map((u) => `  <url><loc>${SITE_URL}${u}</loc><lastmod>${today}</lastmod>${u === "/" ? "<priority>1.0</priority>" : ""}</url>`)
    .join("\n")}\n</urlset>\n`,
);

// GEO: plain-text summaries that answer engines can read and cite.
const cats = CATEGORIES.filter((c) => c.id !== "all");
const summary = `iconimotion is a free, MIT-licensed library of ${iconNames.length} animated SVG icons for React 18 and 19, in outline, duotone and filled variants. The motion is pure CSS and SVG with no animation runtime: strokes draw in on mount and each icon plays one small accent on hover or focus. Colour, size, stroke width and timing are themeable with props, IconiMotionProvider or CSS variables. Install with \`npm install iconimotion\`.`;
const facts = [
  `Current version: ${VERSION}, on npm as "iconimotion"`,
  `Icons: ${iconNames.length} in ${cats.length} categories, on a 24 × 24 grid`,
  "Variants: outline (default), duotone, filled",
  "Size: about 4.5 kB gzipped for one icon; tree-shakeable named exports",
  `Import paths: "iconimotion" (every icon), "iconimotion/<category>" (one category, e.g. "iconimotion/sports"), "iconimotion/core" (provider and helpers, no icons)`,
  "Works with server rendering and React Server Components (bundle is marked \"use client\")",
  "Respects prefers-reduced-motion by default",
  "Author: bintangyoga. License: MIT",
];
const llms = `# iconimotion

> ${summary}

${facts.map((f) => `- ${f}`).join("\n")}

## Docs

- [Showcase and icon browser](${SITE_URL}/): search every icon, change variant, colour and stroke, copy JSX
- [Quick start](${SITE_URL}/#docs): install, import an icon, theme a whole app
- [Full documentation](${SITE_URL}/llms-full.txt): every prop, CSS variable, variant and icon name in one plain-text file
- [README](https://github.com/bintangyoga/iconimotion#readme): source documentation on GitHub

## Icons

${cats.map((c) => `- ${c.id} (${c.count}): ${iconNames.filter((n) => categoryOf(n) === c.id).slice(0, 8).map((n) => `[${n}](${SITE_URL}/icons/${n})`).join(", ")}`).join("\n")}

## Optional

- [npm package](https://www.npmjs.com/package/iconimotion)
- [Source code](https://github.com/bintangyoga/iconimotion)
- [Releases](https://github.com/bintangyoga/iconimotion/releases)
`;
writeFileSync(`${dist}/llms.txt`, llms);

const readme = readFileSync(`${site}../README.md`, "utf8").replace(/^# iconimotion\n+/, "");
const full = `# iconimotion

> ${summary}

Website: ${SITE_URL}
Repository: https://github.com/bintangyoga/iconimotion
npm: https://www.npmjs.com/package/iconimotion

${readme.trim()}

## All ${iconNames.length} icons

Each line gives the icon name (for \`<IconiMotion name="..." />\`), the component to import, its accent, and its page.

${cats
  .map(
    (c) =>
      `### ${c.id} (${c.count})\n\n${iconNames
        .filter((n) => categoryOf(n) === c.id)
        .map((n) => `- ${n}: \`${componentName(n)}\`, accent ${icons[n].accent}, ${SITE_URL}/icons/${n}`)
        .join("\n")}`,
  )
  .join("\n\n")}
`;
writeFileSync(`${dist}/llms-full.txt`, full);

rmSync(ssrDir, { recursive: true, force: true });
console.log(`site/dist: ${urls.length} pages, sitemap, llms.txt (${llms.length} B), llms-full.txt (${full.length} B)`);
