import { createIcon } from "../core/createIcon";

export const TabletsIcon = /* @__PURE__ */ createIcon({
  name: "tablets",
  category: "health",
  accent: "tilt",
  nodes: [
    { d: "M8.5 4a5 5 0 1 1 0 10a5 5 0 1 1 0 -10", shape: "solid" },
    { d: "M6.25 11.25L10.75 6.75", shape: "cut" },
    { d: "M16.5 13a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "solid" },
    { d: "M14.75 16.5L18.25 16.5", accent: true, shape: "cut" },
  ],
});
