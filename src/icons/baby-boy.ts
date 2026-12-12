import { createIcon } from "../core/createIcon";

export const BabyBoyIcon = /* @__PURE__ */ createIcon({
  name: "baby-boy",
  category: "baby",
  accent: "nudge-right",
  nodes: [
    { d: "M5.46 11A7 7 0 0 1 18.54 11H21.25Z", accent: true, shape: "solid" },
    { d: "M5.46 11A7 7 0 1 0 18.54 11Z", shape: "solid" },
    { d: "M5.46 11L18.54 11", shape: "cut" },
    { d: "M9.5 14h.01", shape: "cut" },
    { d: "M14.5 14h.01", shape: "cut" },
    { d: "M10 16.75a2.5 2.5 0 0 0 4 0", shape: "cut" },
  ],
});
