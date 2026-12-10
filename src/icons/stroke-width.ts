import { createIcon } from "../core/createIcon";

export const StrokeWidthIcon = /* @__PURE__ */ createIcon({
  name: "stroke-width",
  category: "design",
  accent: "redraw",
  nodes: [
    { d: "M4 5.5L20 5.5", accent: true },
    { d: "M5 10H19a1 1 0 0 1 1 1V11a1 1 0 0 1 -1 1H5a1 1 0 0 1 -1 -1V11a1 1 0 0 1 1 -1Z", accent: true, filled: true, shape: "solid" },
    { d: "M6 15.5H18a2 2 0 0 1 2 2V17.5a2 2 0 0 1 -2 2H6a2 2 0 0 1 -2 -2V17.5a2 2 0 0 1 2 -2Z", accent: true, filled: true, shape: "solid" },
  ],
});
