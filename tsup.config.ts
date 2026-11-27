import { defineConfig } from "tsup";

export default defineConfig({
  entry: { index: "src/index.ts" },
  format: ["esm", "cjs"],
  dts: true,
  sourcemap: true,
  clean: true,
  target: "es2020",
  external: ["react"],
  // Icons use hooks (context, IntersectionObserver), so the bundle is a
  // client module for React Server Components frameworks like Next.js.
  banner: { js: '"use client";' },
});
