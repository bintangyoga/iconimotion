import { createIcon } from "../core/createIcon";

export const RoadBarrierIcon = /* @__PURE__ */ createIcon({
  name: "road-barrier",
  category: "construction",
  accent: "wiggle",
  nodes: [
    { d: "M4.5 6H19.5a1.5 1.5 0 0 1 1.5 1.5V10.5a1.5 1.5 0 0 1 -1.5 1.5H4.5a1.5 1.5 0 0 1 -1.5 -1.5V7.5a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M8.5 6L6 12", accent: true, shape: "cut" },
    { d: "M13.25 6L10.75 12", accent: true, shape: "cut" },
    { d: "M18 6L15.5 12", accent: true, shape: "cut" },
    { d: "M6 12L6 20.5" },
    { d: "M18 12L18 20.5" },
    { d: "M4 20.5L8 20.5" },
    { d: "M16 20.5L20 20.5" },
  ],
});
