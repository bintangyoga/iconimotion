import { createIcon } from "../core/createIcon";

export const DresserIcon = /* @__PURE__ */ createIcon({
  name: "dresser",
  category: "household",
  accent: "nudge-down",
  nodes: [
    { d: "M6 3.5H18a2 2 0 0 1 2 2V17a2 2 0 0 1 -2 2H6a2 2 0 0 1 -2 -2V5.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M4 8.75L20 8.75", shape: "cut" },
    { d: "M4 13.75L20 13.75", shape: "cut" },
    { d: "M6 19L6 20.5" },
    { d: "M18 19L18 20.5" },
    { d: "M10.5 6.25L13.5 6.25", accent: true, shape: "cut" },
    { d: "M10.5 11.25L13.5 11.25", accent: true, shape: "cut" },
    { d: "M10.5 16.25L13.5 16.25", accent: true, shape: "cut" },
  ],
});
