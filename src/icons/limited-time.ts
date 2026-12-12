import { createIcon } from "../core/createIcon";

export const LimitedTimeIcon = /* @__PURE__ */ createIcon({
  name: "limited-time",
  category: "marketplace",
  accent: "flip",
  nodes: [
    { d: "M5.5 3.5L15.5 3.5" },
    { d: "M5.5 20.5L15.5 20.5" },
    { d: "M7 3.5v2.2a4 4 0 0 0 1.6 3.2L10.5 10.5l1.9-1.6A4 4 0 0 0 14 5.7V3.5", shape: "solid" },
    { d: "M7 20.5v-2.2a4 4 0 0 1 1.6-3.2l1.9-1.6 1.9 1.6a4 4 0 0 1 1.6 3.2v2.2", shape: "solid" },
    { d: "M21 8.5L17 15.5", accent: true },
    { d: "M17.25 9h.01", accent: true },
    { d: "M20.75 15h.01", accent: true },
  ],
});
