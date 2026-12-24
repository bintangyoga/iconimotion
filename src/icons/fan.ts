import { createIcon } from "../core/createIcon";

export const FanIcon = /* @__PURE__ */ createIcon({
  name: "fan",
  category: "household",
  accent: "spin",
  pivot: [12, 9],
  nodes: [
    { d: "M12 2.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", shape: "solid" },
    { d: "M15.18 5.82A1.25 2.1 45 1 1 12.21 8.79A1.25 2.1 45 1 1 15.18 5.82", accent: true, shape: "cut" },
    { d: "M15.18 12.18A1.25 2.1 135 1 1 12.21 9.21A1.25 2.1 135 1 1 15.18 12.18", accent: true, shape: "cut" },
    { d: "M8.82 12.18A1.25 2.1 225 1 1 11.79 9.21A1.25 2.1 225 1 1 8.82 12.18", accent: true, shape: "cut" },
    { d: "M8.82 5.82A1.25 2.1 315 1 1 11.79 8.79A1.25 2.1 315 1 1 8.82 5.82", accent: true, shape: "cut" },
    { d: "M12 15.5L12 20.5" },
    { d: "M8 20.5L16 20.5" },
  ],
});
