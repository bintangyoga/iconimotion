import { createIcon } from "../core/createIcon";

export const ArrowRightToLineIcon = /* @__PURE__ */ createIcon({
  name: "arrow-right-to-line",
  category: "navigation",
  accent: "nudge-right",
  nodes: [
    { d: "M20 5L20 19" },
    { d: "M4 12L15.5 12", accent: true },
    { d: "M11 7.5L14.44 10.94Q15.5 12 14.44 13.06L11 16.5", accent: true },
  ],
});
