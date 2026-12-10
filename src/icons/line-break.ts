import { createIcon } from "../core/createIcon";

export const LineBreakIcon = /* @__PURE__ */ createIcon({
  name: "line-break",
  category: "text",
  accent: "nudge-left",
  nodes: [
    { d: "M4 6L14 6" },
    { d: "M19.5 4.5v7a3.5 3.5 0 0 1-3.5 3.5H5", accent: true },
    { d: "M8.5 11.5L6.06 13.94Q5 15 6.06 16.06L8.5 18.5", accent: true },
  ],
});
