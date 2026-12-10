import { createIcon } from "../core/createIcon";

export const TextSelectIcon = /* @__PURE__ */ createIcon({
  name: "text-select",
  category: "text",
  accent: "redraw",
  nodes: [
    { d: "M4 5.5L20 5.5" },
    { d: "M5 9.5H14.5a1.5 1.5 0 0 1 1.5 1.5V13a1.5 1.5 0 0 1 -1.5 1.5H5a1.5 1.5 0 0 1 -1.5 -1.5V11a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M6.5 12L13 12", accent: true, shape: "cut" },
    { d: "M19 8.5L19 15.5" },
    { d: "M4 18.5L12 18.5" },
  ],
});
