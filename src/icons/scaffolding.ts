import { createIcon } from "../core/createIcon";

export const ScaffoldingIcon = /* @__PURE__ */ createIcon({
  name: "scaffolding",
  category: "construction",
  accent: "redraw",
  nodes: [
    { d: "M5 3.5L5 21" },
    { d: "M19 3.5L19 21" },
    { d: "M3.5 4.5L20.5 4.5" },
    { d: "M3.5 11.5L20.5 11.5" },
    { d: "M3.5 18L20.5 18" },
    { d: "M5 11.5L19 4.5", accent: true },
    { d: "M5 18L19 11.5", accent: true },
  ],
});
