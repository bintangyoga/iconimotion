import { fileURLToPath } from "node:url";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  root: fileURLToPath(new URL(".", import.meta.url)),
  base: "./",
  plugins: [react()],
  resolve: { alias: { iconimotion: fileURLToPath(new URL("../src/index.ts", import.meta.url)) } },
  build: { outDir: "../playground-dist", emptyOutDir: true },
});
