import { createIcon } from "../core/createIcon";

export const TrackingTimelineIcon = /* @__PURE__ */ createIcon({
  name: "tracking-timeline",
  category: "marketplace",
  accent: "redraw",
  nodes: [
    { d: "M6 3.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", filled: true, shape: "solid" },
    { d: "M6 10a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M6 16.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M6 7.5L6 10" },
    { d: "M6 14L6 16.5" },
    { d: "M11 5.5L20 5.5", accent: true },
    { d: "M11 12L17.5 12", accent: true },
    { d: "M11 18.5L18.5 18.5", accent: true },
  ],
});
