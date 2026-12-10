import { createIcon } from "../core/createIcon";

export const FishingRodIcon = /* @__PURE__ */ createIcon({
  name: "fishing-rod",
  category: "sports",
  accent: "swing",
  nodes: [
    { d: "M4 20.5L16.5 4" },
    { d: "M9.75 14.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "solid" },
    { d: "M16.5 4c1.75 0 3 1.25 3 3v6", accent: true },
    { d: "M19.5 13v1.25a1.75 1.75 0 0 1-3.5 0", accent: true },
  ],
});
