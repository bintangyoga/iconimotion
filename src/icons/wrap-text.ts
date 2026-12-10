import { createIcon } from "../core/createIcon";

export const WrapTextIcon = /* @__PURE__ */ createIcon({
  name: "wrap-text",
  category: "text",
  accent: "nudge-left",
  nodes: [
    { d: "M4 6L20 6" },
    { d: "M4 18L9 18" },
    { d: "M4 12h13a3 3 0 0 1 0 6h-4", accent: true },
    { d: "M15 16L14 17Q13 18 14 19L15 20", accent: true },
  ],
});
