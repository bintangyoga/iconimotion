import { createIcon } from "../core/createIcon";

export const TreemapIcon = /* @__PURE__ */ createIcon({
  name: "treemap",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M11.5 3.5L11.5 20.5", shape: "cut" },
    { d: "M3.5 14L11.5 14", shape: "cut" },
    { d: "M11.5 10.5L20.5 10.5", accent: true, shape: "cut" },
    { d: "M16 10.5L16 20.5", accent: true, shape: "cut" },
  ],
});
