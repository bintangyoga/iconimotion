import { createIcon } from "../core/createIcon";

export const TurntableIcon = /* @__PURE__ */ createIcon({
  name: "turntable",
  category: "music",
  accent: "tilt",
  pivot: [17.75, 7.5],
  amplitude: -1.4,
  nodes: [
    { d: "M5 4.5H19a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V7a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M10 7a5 5 0 1 1 0 10a5 5 0 1 1 0 -10", shape: "cut" },
    { d: "M7.75 10.7A2.6 2.6 0 0 1 11.3 9.75" },
    { d: "M17.75 7.5L17.75 13Q17.75 14 16.93 14.57L14.5 16.25", accent: true, shape: "cut" },
  ],
});
