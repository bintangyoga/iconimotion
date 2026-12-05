import { fileURLToPath } from "node:url";
import { defineConfig } from "vitest/config";

export default defineConfig({
  // The showcase imports "iconimotion"; point it at the source so tests don't need a build first.
  resolve: { alias: { iconimotion: fileURLToPath(new URL("./src/index.ts", import.meta.url)) } },
  test: { environment: "jsdom", globals: true, include: ["test/**/*.test.tsx"] },
});
