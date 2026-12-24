// Checks the built package the way users load it: every "exports" path
// resolves in ESM and CJS, each category exports exactly its own icons, and
// every entry shares one runtime (so a provider from "iconimotion" or
// "iconimotion/core" reaches icons imported from "iconimotion/<category>").
// Also makes sure no source maps end up in the package.
// Run after `npm run build`.
import { readFileSync, readdirSync } from "node:fs";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const pkg = JSON.parse(readFileSync(new URL("../package.json", import.meta.url), "utf8"));
const counts = JSON.parse(readFileSync(new URL("../src/categories/list.json", import.meta.url), "utf8"));
const camel = (s) => s.replace(/-(\w)/g, (_, c) => c.toUpperCase());

const fail = (msg) => {
  console.error(`check-exports: ${msg}`);
  process.exit(1);
};

const dist = new URL("../dist/", import.meta.url);
for (const file of readdirSync(dist)) {
  if (file.endsWith(".map")) fail(`dist/${file} is a source map; the package ships without them`);
  if (/[#@] sourceMappingURL=/.test(readFileSync(new URL(file, dist), "utf8"))) fail(`dist/${file} points to a source map`);
}

for (const mode of ["esm", "cjs"]) {
  const load = (spec) => (mode === "esm" ? import(spec) : Promise.resolve(require(spec)));
  const root = await load("iconimotion");
  const core = await load("iconimotion/core");
  if (core.IconiMotionProvider !== root.IconiMotionProvider) fail(`${mode}: core and root have different providers`);
  if (core.createIcon !== root.createIcon) fail(`${mode}: core and root have different runtimes`);
  if ("icons" in core) fail(`${mode}: iconimotion/core must not include icons`);

  let total = 0;
  for (const cat of Object.keys(counts)) {
    if (!pkg.exports[`./${cat}`]) fail(`package.json has no export for ./${cat}`);
    const mod = await load(`iconimotion/${cat}`);
    const map = mod[`${camel(cat)}Icons`];
    const names = mod[`${camel(cat)}IconNames`];
    if (!map || !Array.isArray(names)) fail(`${mode}: iconimotion/${cat} is missing ${camel(cat)}Icons or ${camel(cat)}IconNames`);
    if (names.length !== counts[cat]) fail(`${mode}: iconimotion/${cat} has ${names.length} icons, expected ${counts[cat]}`);
    for (const name of names) {
      const Icon = map[name];
      if (Icon.category !== cat) fail(`${mode}: ${name} is in iconimotion/${cat} but its category is ${Icon.category}`);
      if (Icon !== root.icons[name]) fail(`${mode}: iconimotion/${cat} and iconimotion export different ${name} components`);
    }
    total += names.length;
  }
  if (total !== root.iconNames.length) fail(`${mode}: categories hold ${total} icons, the root has ${root.iconNames.length}`);
  console.log(`check-exports: ${mode} ok (${Object.keys(counts).length} categories, ${total} icons, one shared runtime)`);
}
