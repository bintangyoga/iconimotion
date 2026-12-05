import { createIcon } from "../core/createIcon";

export const SnailIcon = /* @__PURE__ */ createIcon({
  name: "snail",
  category: "nature",
  accent: "nudge-right",
  nodes: [
    { d: "M14 6a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0 -11", shape: "solid" },
    { d: "M14 11.5a1.5 1.5 0 0 1 3 0 3 3 0 0 1-6 0", shape: "cut" },
    { d: "M21 17.5H6a1.5 1.5 0 0 1-1.5-1.5v-4.5" },
    { d: "M4.5 11.5L3 8.5" },
    { d: "M4.5 11.5L6.5 8.5" },
  ],
});
