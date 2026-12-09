import { createIcon } from "../core/createIcon";

export const TapeMeasureIcon = /* @__PURE__ */ createIcon({
  name: "tape-measure",
  category: "construction",
  accent: "nudge-right",
  nodes: [
    { d: "M6.5 5.5H12.5a3.5 3.5 0 0 1 3.5 3.5V15a3.5 3.5 0 0 1 -3.5 3.5H6.5a3.5 3.5 0 0 1 -3.5 -3.5V9a3.5 3.5 0 0 1 3.5 -3.5Z", shape: "solid" },
    { d: "M9.5 9.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "cut" },
    { d: "M16 15.5h5.5v3", accent: true },
  ],
});
