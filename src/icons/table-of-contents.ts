import { createIcon } from "../core/createIcon";

export const TableOfContentsIcon = /* @__PURE__ */ createIcon({
  name: "table-of-contents",
  category: "text",
  accent: "redraw",
  nodes: [
    { d: "M4 6L14 6" },
    { d: "M7.5 12L14 12" },
    { d: "M7.5 18L14 18" },
    { d: "M17.5 6L20 6", accent: true },
    { d: "M17.5 12L20 12", accent: true },
    { d: "M17.5 18L20 18", accent: true },
  ],
});
