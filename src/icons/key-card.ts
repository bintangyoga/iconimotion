import { createIcon } from "../core/createIcon";

export const KeyCardIcon = /* @__PURE__ */ createIcon({
  name: "key-card",
  category: "security",
  accent: "redraw",
  nodes: [
    { d: "M5.5 5.5H18.5a2.5 2.5 0 0 1 2.5 2.5V16a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V8a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M7 8.5H9.5a1 1 0 0 1 1 1V11a1 1 0 0 1 -1 1H7a1 1 0 0 1 -1 -1V9.5a1 1 0 0 1 1 -1Z", shape: "cut" },
    { d: "M6 15.5L9.5 15.5", shape: "cut" },
    { d: "M14.62 9.88A3 3 0 0 1 14.62 14.12", accent: true, shape: "cut" },
    { d: "M16.74 7.76A6 6 0 0 1 16.74 16.24", accent: true, shape: "cut" },
  ],
});
