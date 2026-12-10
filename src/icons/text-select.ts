import { createIcon } from "../core/createIcon";

export const TextSelectIcon = /* @__PURE__ */ createIcon({
  name: "text-select",
  category: "text",
  accent: "redraw",
  nodes: [
    { d: "M4 5L20 5" },
    { d: "M5 9H19a1.5 1.5 0 0 1 1.5 1.5V13.5a1.5 1.5 0 0 1 -1.5 1.5H5a1.5 1.5 0 0 1 -1.5 -1.5V10.5a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M7 12L17 12", accent: true, shape: "cut" },
    { d: "M4 19L13 19" },
  ],
});
