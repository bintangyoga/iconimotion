import { createIcon } from "../core/createIcon";

export const BellyMeasureIcon = /* @__PURE__ */ createIcon({
  name: "belly-measure",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M8.5 2.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M5.5 21.5V12a3 3 0 0 1 6 0v.25c4.25.5 7.5 3 7.5 6 0 1.25-.4 2.4-1.1 3.25", shape: "solid" },
    { d: "M9.5 16L21.5 16", accent: true, shape: "cut" },
    { d: "M16.5 16L16.5 14.25", accent: true, shape: "cut" },
    { d: "M19.25 16L19.25 14.75", accent: true },
    { d: "M21.5 16L21.5 14.25", accent: true },
  ],
});
