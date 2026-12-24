import { createIcon } from "../core/createIcon";

export const GraphicsCardIcon = /* @__PURE__ */ createIcon({
  name: "graphics-card",
  category: "devices",
  accent: "pulse",
  amplitude: 2,
  nodes: [
    { d: "M3 3.5L3 20.5" },
    { d: "M3 6h16a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H3", shape: "solid" },
    { d: "M7 16L7 17.7Q7 18.5 7.8 18.5L14.2 18.5Q15 18.5 15 17.7L15 16" },
    { d: "M17.5 9L17.5 13", shape: "cut" },
    { d: "M11 8a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", accent: true, shape: "cut" },
  ],
});
