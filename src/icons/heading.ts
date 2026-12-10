import { createIcon } from "../core/createIcon";

export const HeadingIcon = /* @__PURE__ */ createIcon({
  name: "heading",
  category: "text",
  accent: "redraw",
  nodes: [
    { d: "M7 4.5L7 19.5" },
    { d: "M17 4.5L17 19.5" },
    { d: "M7 12L17 12", accent: true },
  ],
});
