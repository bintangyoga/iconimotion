import { createIcon } from "../core/createIcon";

export const ArrowDownToLineIcon = /* @__PURE__ */ createIcon({
  name: "arrow-down-to-line",
  category: "navigation",
  accent: "nudge-down",
  nodes: [
    { d: "M5 20L19 20" },
    { d: "M12 4L12 15.5", accent: true },
    { d: "M7.5 11L10.94 14.44Q12 15.5 13.06 14.44L16.5 11", accent: true },
  ],
});
