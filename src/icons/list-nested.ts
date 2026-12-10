import { createIcon } from "../core/createIcon";

export const ListNestedIcon = /* @__PURE__ */ createIcon({
  name: "list-nested",
  category: "text",
  accent: "redraw",
  nodes: [
    { d: "M4.5 6h.01" },
    { d: "M9.5 12h.01" },
    { d: "M9.5 18h.01" },
    { d: "M8.5 6L20 6", accent: true },
    { d: "M13.5 12L20 12", accent: true },
    { d: "M13.5 18L20 18", accent: true },
  ],
});
