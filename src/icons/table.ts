import { createIcon } from "../core/createIcon";

export const TableIcon = /* @__PURE__ */ createIcon({
  name: "table",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M6.5 4H17.5a3 3 0 0 1 3 3V17a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V7a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M3.5 9.5L20.5 9.5", accent: true, shape: "cut" },
    { d: "M3.5 14.75L20.5 14.75", accent: true, shape: "cut" },
    { d: "M9.5 9.5L9.5 20", accent: true, shape: "cut" },
  ],
});
