import { createIcon } from "../core/createIcon";

export const TopUpIcon = /* @__PURE__ */ createIcon({
  name: "top-up",
  category: "marketplace",
  accent: "nudge-down",
  nodes: [
    { d: "M6 10H18a2.5 2.5 0 0 1 2.5 2.5V18.5a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V12.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M20.5 13.5h-3a2 2 0 0 0 0 4h3", shape: "cut" },
    { d: "M10 2.5L10 7.5", accent: true },
    { d: "M7.5 5L12.5 5", accent: true },
  ],
});
