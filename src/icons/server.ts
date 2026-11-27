import { createIcon } from "../core/createIcon";

export const ServerIcon = /* @__PURE__ */ createIcon({
  name: "server",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M6 4H18a2.5 2.5 0 0 1 2.5 2.5V8.5a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V6.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M6 13H18a2.5 2.5 0 0 1 2.5 2.5V17.5a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V15.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M7.5 7.5h.01", shape: "cut" },
    { d: "M7.5 16.5h.01", shape: "cut" },
    { d: "M11.5 7.5L16.5 7.5", accent: true, shape: "cut" },
    { d: "M11.5 16.5L16.5 16.5", accent: true, shape: "cut" },
  ],
});
