import { createIcon } from "../core/createIcon";

export const RaceFlagIcon = /* @__PURE__ */ createIcon({
  name: "race-flag",
  category: "sports",
  accent: "sway",
  pivot: [5, 9.5],
  nodes: [
    { d: "M5 21L5 3.5" },
    { d: "M5 14.5c2.5-1.5 4.5-1.5 7 0s4.5 1.5 7 0V4.5c-2.5 1.5-4.5 1.5-7 0s-4.5-1.5-7 0", accent: true, shape: "solid" },
    { d: "M12 4.5L12 14.5", accent: true, shape: "cut" },
    { d: "M5 9.5c2.5-1.5 4.5-1.5 7 0s4.5 1.5 7 0", accent: true, shape: "cut" },
  ],
});
