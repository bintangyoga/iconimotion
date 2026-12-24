import { createIcon } from "../core/createIcon";

export const DisputeIcon = /* @__PURE__ */ createIcon({
  name: "dispute",
  category: "marketplace",
  accent: "wiggle",
  amplitude: 2.6,
  nodes: [
    { d: "M14.5 7.5V5.5A2.5 2.5 0 0 0 12 3H5.5A2.5 2.5 0 0 0 3 5.5v4A2.5 2.5 0 0 0 5 12v2.5L7.5 12" },
    { d: "M11.5 9h7A2.5 2.5 0 0 1 21 11.5v4a2.5 2.5 0 0 1-2.5 2.5H18v2.5L15 18h-3.5A2.5 2.5 0 0 1 9 15.5v-4A2.5 2.5 0 0 1 11.5 9Z", shape: "solid" },
    { d: "M15 11L15 13.5", accent: true, shape: "cut" },
    { d: "M15 15.75h.01", accent: true, shape: "cut" },
  ],
});
