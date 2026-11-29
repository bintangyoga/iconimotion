// Draws the social preview (public/og.png) and app icons from the real icon paths.
// Run once after design changes: node site/scripts/og.mjs. Needs Inter installed locally.
import { rmSync, writeFileSync } from "node:fs";
import { fileURLToPath, pathToFileURL } from "node:url";
import { Resvg } from "@resvg/resvg-js";
import { build } from "vite";

const site = fileURLToPath(new URL("..", import.meta.url));
const out = `${site}.og`;
await build({ configFile: `${site}vite.config.ts`, logLevel: "warn", build: { ssr: "src/entry-server.tsx", outDir: out, emptyOutDir: true } });
const { iconSvg, iconNames } = await import(pathToFileURL(`${out}/entry-server.js`).href);

const GREEN = "#00a862";
const INK = "#0b0b10";
const MUTED = "#5a6168";
const inner = (svg) => svg.replace(/^<svg[^>]*>/, "").replace(/<\/svg>$/, "").replace(/currentColor/g, "#fff");
const place = (name, x, y, size, sw = 1.5) =>
  `<g transform="translate(${x} ${y}) scale(${size / 24})" fill="none" stroke="#fff" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round">${inner(iconSvg(name))}</g>`;

const grid = ["bell", "heart", "wallet", "rocket", "camera", "cloud-sun", "shopping-cart", "fingerprint", "plane", "trophy", "mail", "line-chart", "settings", "coffee", "gamepad", "sparkles"];
let tiles = "";
grid.forEach((n, i) => {
  const cx = 760 + (i % 4) * 110;
  const cy = 104 + Math.floor(i / 4) * 110;
  tiles += `<rect x="${cx}" y="${cy}" width="92" height="92" rx="20" fill="#fff" fill-opacity="0.09"/>${place(n, cx + 22, cy + 22, 48)}`;
});

const logo = (x, y, s) =>
  `<rect x="${x}" y="${y}" width="${s}" height="${s}" rx="${s * 0.25}" fill="${GREEN}"/>${place("sparkles", x + s * 0.18, y + s * 0.18, s * 0.64, 1.5)}`;

const og = `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="#fff"/>
<rect x="720" width="480" height="630" fill="${GREEN}"/>
${tiles}
${logo(72, 72, 52)}
<text x="140" y="110" font-family="Inter Display" font-weight="500" font-size="34" fill="${INK}">iconimotion</text>
<text x="72" y="282" font-family="Inter Display" font-weight="500" font-size="80" letter-spacing="-2" fill="${INK}">${iconNames.length} animated</text>
<text x="72" y="370" font-family="Inter Display" font-weight="500" font-size="80" letter-spacing="-2" fill="${INK}">icons for React</text>
<text x="72" y="432" font-family="Inter" font-size="28" fill="${MUTED}">Outline, duotone and filled. Pure CSS motion.</text>
<rect x="72" y="494" width="392" height="64" rx="16" fill="#eafaf2"/>
<text x="98" y="536" font-family="DejaVu Sans Mono" font-size="24" fill="${INK}"><tspan fill="#007a47">$</tspan> npm i iconimotion</text>
</svg>`;

const png = (svg, w) => new Resvg(svg, { fitTo: { mode: "width", value: w }, font: { loadSystemFonts: true } }).render().asPng();
writeFileSync(`${site}public/og.png`, png(og, 1200));

const appIcon = `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><rect width="512" height="512" fill="${GREEN}"/>${place("sparkles", 96, 96, 320, 1.4)}</svg>`;
writeFileSync(`${site}public/apple-touch-icon.png`, png(appIcon, 180));
writeFileSync(`${site}public/icon-192.png`, png(appIcon, 192));
writeFileSync(`${site}public/icon-512.png`, png(appIcon, 512));
rmSync(out, { recursive: true, force: true });
console.log("wrote og.png, apple-touch-icon.png, icon-192.png, icon-512.png");
