import { createIcon } from "../core/createIcon";

export const ColorWheelIcon = /* @__PURE__ */ createIcon({
  name: "color-wheel",
  category: "design",
  accent: "spin",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 9a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "hole" },
    { d: "M12 9L12 3", accent: true, shape: "cut" },
    { d: "M14.6 10.5L19.79 7.5", accent: true, shape: "cut" },
    { d: "M14.6 13.5L19.79 16.5", accent: true, shape: "cut" },
    { d: "M12 15L12 21", accent: true, shape: "cut" },
    { d: "M9.4 13.5L4.21 16.5", accent: true, shape: "cut" },
    { d: "M9.4 10.5L4.21 7.5", accent: true, shape: "cut" },
  ],
});
