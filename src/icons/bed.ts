import { createIcon } from "../core/createIcon";

export const BedIcon = /* @__PURE__ */ createIcon({
  name: "bed",
  category: "travel",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M3.5 5L3.5 19.5" },
    { d: "M3.5 15.5h17v4" },
    { d: "M10 15.5V12a1.5 1.5 0 0 1 1.5-1.5h6.5a2.5 2.5 0 0 1 2.5 2.5v2.5", shape: "solid" },
    { d: "M7 10.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", accent: true, shape: "solid" },
  ],
});
