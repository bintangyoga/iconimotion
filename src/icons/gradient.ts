import { createIcon } from "../core/createIcon";

export const GradientIcon = /* @__PURE__ */ createIcon({
  name: "gradient",
  category: "design",
  accent: "nudge-up-right",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M9.6 14.4L14.4 9.6", accent: true, shape: "cut" },
    { d: "M8.25 13.85a1.9 1.9 0 1 1 0 3.8a1.9 1.9 0 1 1 0 -3.8", accent: true, shape: "cut" },
    { d: "M15.75 6.35a1.9 1.9 0 1 1 0 3.8a1.9 1.9 0 1 1 0 -3.8", accent: true, shape: "cut" },
  ],
});
