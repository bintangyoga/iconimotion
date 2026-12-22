import { createIcon } from "../core/createIcon";

export const ZoomOutIcon = /* @__PURE__ */ createIcon({
  name: "zoom-out",
  category: "dashboard",
  accent: "pulse",
  amplitude: 2.4,
  nodes: [
    { d: "M11 4.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", shape: "solid" },
    { d: "M19.5 19.5L15.6 15.6" },
    { d: "M8.5 11L13.5 11", accent: true, shape: "cut" },
  ],
});
