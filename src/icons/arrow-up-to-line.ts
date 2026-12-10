import { createIcon } from "../core/createIcon";

export const ArrowUpToLineIcon = /* @__PURE__ */ createIcon({
  name: "arrow-up-to-line",
  category: "navigation",
  accent: "nudge-up",
  nodes: [
    { d: "M5 4L19 4" },
    { d: "M12 20L12 8.5", accent: true },
    { d: "M7.5 13L10.94 9.56Q12 8.5 13.06 9.56L16.5 13", accent: true },
  ],
});
