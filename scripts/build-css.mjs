// Writes dist/styles.css from the same source the runtime injects.
import { writeFileSync } from "node:fs";
import { iconimotionCss } from "../dist/index.js";

writeFileSync(new URL("../dist/styles.css", import.meta.url), `${iconimotionCss}\n`);
console.log(`dist/styles.css: ${iconimotionCss.length} bytes`);
