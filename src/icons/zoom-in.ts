import { createIcon } from "../core/createIcon";

export const ZoomInIcon = /* @__PURE__ */ createIcon({
  name: "zoom-in",
  category: "dashboard",
  accent: "turn",
  nodes: [
    { d: "M11 4.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", shape: "solid" },
    { d: "M19.5 19.5L15.6 15.6" },
    { d: "M11 8.5L11 13.5", accent: true, shape: "cut" },
    { d: "M8.5 11L13.5 11", accent: true, shape: "cut" },
  ],
});
