import { createIcon } from "../core/createIcon";

export const VialIcon = /* @__PURE__ */ createIcon({
  name: "vial",
  category: "health",
  accent: "tilt",
  nodes: [
    { d: "M10 3H14a1 1 0 0 1 1 1V5.5a1 1 0 0 1 -1 1H10a1 1 0 0 1 -1 -1V4a1 1 0 0 1 1 -1Z", shape: "inset" },
    { d: "M9.5 8H14.5a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H9.5a2.5 2.5 0 0 1 -2.5 -2.5V10.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M7 12L17 12", shape: "cut" },
    { d: "M10.5 15.5h.01", accent: true, shape: "cut" },
    { d: "M13.5 17h.01", accent: true, shape: "cut" },
  ],
});
