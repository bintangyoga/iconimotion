import { createIcon } from "../core/createIcon";

export const FlagIcon = /* @__PURE__ */ createIcon({
  name: "flag",
  category: "general",
  accent: "sway",
  pivot: [5, 10],
  nodes: [
    { d: "M5 21L5 4" },
    { d: "M5 15c2.5-1.5 4.5-1.5 7 0s4.5 1.5 7 0V4.5c-2.5 1.5-4.5 1.5-7 0s-4.5-1.5-7 0", accent: true, fillable: true, shape: "solid" },
  ],
});
