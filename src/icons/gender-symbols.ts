import { createIcon } from "../core/createIcon";

export const GenderSymbolsIcon = /* @__PURE__ */ createIcon({
  name: "gender-symbols",
  category: "women",
  accent: "wiggle",
  nodes: [
    { d: "M7.5 4.75a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", shape: "solid" },
    { d: "M7.5 12.75L7.5 20.5" },
    { d: "M5 17.25L10 17.25" },
    { d: "M15.25 10a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", accent: true, shape: "solid" },
    { d: "M18.1 11.15L21 8.25", accent: true },
    { d: "M17.25 8.25L20.4 8.25Q21 8.25 21 8.85L21 12", accent: true },
  ],
});
