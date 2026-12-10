import { createIcon } from "../core/createIcon";

export const MicrowaveIcon = /* @__PURE__ */ createIcon({
  name: "microwave",
  category: "household",
  accent: "pulse",
  nodes: [
    { d: "M5 5H19a2.5 2.5 0 0 1 2.5 2.5V16a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V7.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M7 8H13.5a1.5 1.5 0 0 1 1.5 1.5V14a1.5 1.5 0 0 1 -1.5 1.5H7a1.5 1.5 0 0 1 -1.5 -1.5V9.5a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "cut" },
    { d: "M6 18.5L6 20" },
    { d: "M18 18.5L18 20" },
    { d: "M18 9h.01", accent: true, shape: "cut" },
    { d: "M18 12h.01", accent: true, shape: "cut" },
    { d: "M17.25 15L18.75 15", accent: true, shape: "cut" },
  ],
});
