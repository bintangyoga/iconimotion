import { createIcon } from "../core/createIcon";

export const ListIcon = /* @__PURE__ */ createIcon({
  name: "list",
  category: "navigation",
  accent: "redraw",
  nodes: [
    { d: "M4.5 6.5h.01" },
    { d: "M4.5 12h.01" },
    { d: "M4.5 17.5h.01" },
    { d: "M9 6.5L20 6.5", accent: true },
    { d: "M9 12L20 12", accent: true },
    { d: "M9 17.5L20 17.5", accent: true },
  ],
});
