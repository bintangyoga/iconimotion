import { createIcon } from "../core/createIcon";

export const WireframeIcon = /* @__PURE__ */ createIcon({
  name: "wireframe",
  category: "design",
  accent: "redraw",
  nodes: [
    { d: "M5.5 4H18.5a2.5 2.5 0 0 1 2.5 2.5V17.5a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V6.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M3 8L21 8", shape: "cut" },
    { d: "M7 11H9.5a1 1 0 0 1 1 1V16a1 1 0 0 1 -1 1H7a1 1 0 0 1 -1 -1V12a1 1 0 0 1 1 -1Z", shape: "cut" },
    { d: "M13.5 11.5L18 11.5", accent: true, shape: "cut" },
    { d: "M13.5 14.25L18 14.25", accent: true, shape: "cut" },
    { d: "M13.5 17L16 17", accent: true, shape: "cut" },
  ],
});
