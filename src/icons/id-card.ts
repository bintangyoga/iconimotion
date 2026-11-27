import { createIcon } from "../core/createIcon";

export const IdCardIcon = /* @__PURE__ */ createIcon({
  name: "id-card",
  category: "security",
  accent: "redraw",
  nodes: [
    { d: "M5.5 5H18.5a3 3 0 0 1 3 3V16a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M8.5 8.75a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "cut" },
    { d: "M5.5 16a3 3 0 0 1 6 0", shape: "cut" },
    { d: "M14 10L18.5 10", accent: true, shape: "cut" },
    { d: "M14 13.5L17 13.5", accent: true, shape: "cut" },
  ],
});
