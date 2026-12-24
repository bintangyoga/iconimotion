import { createIcon } from "../core/createIcon";

export const YarnBallIcon = /* @__PURE__ */ createIcon({
  name: "yarn-ball",
  category: "clothing",
  accent: "redraw",
  nodes: [
    { d: "M11 3a8 8 0 1 1 0 16a8 8 0 1 1 0 -16", shape: "solid" },
    { d: "M5 6.5c4.5 1 8.5 4.5 10.5 10.5", shape: "cut" },
    { d: "M8.5 3.5c4.5 2.5 7.5 7 8 13", shape: "cut" },
    { d: "M3.5 10c3.5.5 7 3.5 8.5 8.5", shape: "cut" },
    { d: "M16 17c2 2 3.5 2.5 5.5 1.5", accent: true },
  ],
});
