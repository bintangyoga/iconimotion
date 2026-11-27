// Scaffolds a new icon: `npm run new-icon -- rocket [accent]`
// Draw on a 24 × 24 grid, stroke only, keep strokes inside 3–21, and use
// <path> elements only so every stroke can be drawn in.
import { existsSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";

const [name, accent = "pulse"] = process.argv.slice(2);
if (!name || !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name)) {
  console.error("Usage: npm run new-icon -- <kebab-case-name> [accent]");
  process.exit(1);
}
const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const file = join(root, "src", "icons", `${name}.ts`);
if (existsSync(file)) {
  console.error(`${name} already exists`);
  process.exit(1);
}
const pascal = name.split("-").map((p) => p[0].toUpperCase() + p.slice(1)).join("");

writeFileSync(
  file,
  `import { createIcon } from "../core/createIcon";

export const ${pascal}Icon = /* @__PURE__ */ createIcon({
  name: "${name}",
  category: "general",
  accent: "${accent}",
  nodes: [
    // One entry per stroke, in drawing order. Paste the \`d\` of each <path>.
    // accent: true  -> only these strokes move on hover (keep them adjacent)
    // fillable: true -> this shape takes the \`fill\` option
    { d: "M12 4v16" },
  ],
});
`,
);
execFileSync(process.execPath, [join(root, "scripts", "gen-index.mjs")], { stdio: "inherit" });
console.log(`Created src/icons/${name}.ts. Replace the placeholder path, then run npm test.`);
