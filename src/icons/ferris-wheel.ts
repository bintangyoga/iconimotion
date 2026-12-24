import { createIcon } from "../core/createIcon";

export const FerrisWheelIcon = /* @__PURE__ */ createIcon({
  name: "ferris-wheel",
  category: "travel",
  accent: "spin",
  pivot: [12, 10],
  nodes: [
    { d: "M12 3.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", accent: true, shape: "solid" },
    { d: "M12 3.5L12 16.5", accent: true, shape: "cut" },
    { d: "M5.5 10L18.5 10", accent: true, shape: "cut" },
    { d: "M7.4 5.4L16.6 14.6", accent: true, shape: "cut" },
    { d: "M16.6 5.4L7.4 14.6", accent: true, shape: "cut" },
    { d: "M12 10L8 20.5" },
    { d: "M12 10L16 20.5" },
    { d: "M5.5 20.5L18.5 20.5" },
  ],
});
