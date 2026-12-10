import { createIcon } from "../core/createIcon";

export const ArrowLeftToLineIcon = /* @__PURE__ */ createIcon({
  name: "arrow-left-to-line",
  category: "navigation",
  accent: "nudge-left",
  nodes: [
    { d: "M4 5L4 19" },
    { d: "M20 12L8.5 12", accent: true },
    { d: "M13 7.5L9.56 10.94Q8.5 12 9.56 13.06L13 16.5", accent: true },
  ],
});
