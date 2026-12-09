import { createIcon } from "../core/createIcon";

export const BrickWallIcon = /* @__PURE__ */ createIcon({
  name: "brick-wall",
  category: "construction",
  accent: "redraw",
  nodes: [
    { d: "M5 4H19a2 2 0 0 1 2 2V18a2 2 0 0 1 -2 2H5a2 2 0 0 1 -2 -2V6a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M3 8L21 8", shape: "cut" },
    { d: "M3 12L21 12", shape: "cut" },
    { d: "M3 16L21 16", shape: "cut" },
    { d: "M12 4L12 8", accent: true, shape: "cut" },
    { d: "M7.5 8L7.5 12", accent: true, shape: "cut" },
    { d: "M16.5 8L16.5 12", accent: true, shape: "cut" },
    { d: "M12 12L12 16", accent: true, shape: "cut" },
    { d: "M7.5 16L7.5 20", accent: true, shape: "cut" },
    { d: "M16.5 16L16.5 20", accent: true, shape: "cut" },
  ],
});
