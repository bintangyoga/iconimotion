import { createIcon } from "../core/createIcon";

export const LineHeightIcon = /* @__PURE__ */ createIcon({
  name: "line-height",
  category: "text",
  accent: "pulse",
  nodes: [
    { d: "M11.5 6L20.5 6" },
    { d: "M11.5 12L20.5 12" },
    { d: "M11.5 18L20.5 18" },
    { d: "M5.5 4.5L5.5 19.5", accent: true },
    { d: "M3 7L4.44 5.56Q5.5 4.5 6.56 5.56L8 7", accent: true },
    { d: "M3 17L4.44 18.44Q5.5 19.5 6.56 18.44L8 17", accent: true },
  ],
});
