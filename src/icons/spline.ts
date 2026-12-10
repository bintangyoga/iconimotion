import { createIcon } from "../core/createIcon";

export const SplineIcon = /* @__PURE__ */ createIcon({
  name: "spline",
  category: "design",
  accent: "redraw",
  nodes: [
    { d: "M5 16.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M12 10a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M19 3.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M5 16.5c0-2.8 1.8-4.5 5-4.5", accent: true },
    { d: "M14 12c3.2 0 5-1.7 5-4.5", accent: true },
  ],
});
