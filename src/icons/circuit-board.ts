import { createIcon } from "../core/createIcon";

export const CircuitBoardIcon = /* @__PURE__ */ createIcon({
  name: "circuit-board",
  category: "devices",
  accent: "redraw",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M9 7a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "hole" },
    { d: "M15 13a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "hole" },
    { d: "M11 9h3.5a2 2 0 0 0 2-2V3.5", accent: true, shape: "cut" },
    { d: "M7.5 20.5V17a2 2 0 0 1 2-2H13", accent: true, shape: "cut" },
  ],
});
