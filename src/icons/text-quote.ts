import { createIcon } from "../core/createIcon";

export const TextQuoteIcon = /* @__PURE__ */ createIcon({
  name: "text-quote",
  category: "text",
  accent: "redraw",
  nodes: [
    { d: "M4.5 5L4.5 19" },
    { d: "M9 6L20 6", accent: true },
    { d: "M9 12L20 12", accent: true },
    { d: "M9 18L16 18", accent: true },
  ],
});
