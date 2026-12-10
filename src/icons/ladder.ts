import { createIcon } from "../core/createIcon";

export const LadderIcon = /* @__PURE__ */ createIcon({
  name: "ladder",
  category: "construction",
  accent: "redraw",
  nodes: [
    { d: "M7 3L7 21" },
    { d: "M17 3L17 21" },
    { d: "M7 7L17 7", accent: true },
    { d: "M7 12L17 12", accent: true },
    { d: "M7 17L17 17", accent: true },
  ],
});
