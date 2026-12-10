import { createIcon } from "../core/createIcon";

export const CircuitBoardIcon = /* @__PURE__ */ createIcon({
  name: "circuit-board",
  category: "devices",
  accent: "redraw",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M8.5 7a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "cut" },
    { d: "M15.5 14a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "cut" },
    { d: "M8.5 10L8.5 11Q8.5 12 9.21 12.71L11.29 14.79Q12 15.5 13 15.5L14 15.5", accent: true, shape: "cut" },
    { d: "M15.5 14L15.5 3.5", accent: true, shape: "cut" },
  ],
});
