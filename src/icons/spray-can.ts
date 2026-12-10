import { createIcon } from "../core/createIcon";

export const SprayCanIcon = /* @__PURE__ */ createIcon({
  name: "spray-can",
  category: "design",
  accent: "pulse",
  nodes: [
    { d: "M8 5.5H11a1 1 0 0 1 1 1V9a1 1 0 0 1 -1 1H8a1 1 0 0 1 -1 -1V6.5a1 1 0 0 1 1 -1Z", shape: "solid" },
    { d: "M7.5 10H11.5a2.5 2.5 0 0 1 2.5 2.5V18.5a2.5 2.5 0 0 1 -2.5 2.5H7.5a2.5 2.5 0 0 1 -2.5 -2.5V12.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M5 14L14 14", shape: "cut" },
    { d: "M17 5.5h.01", accent: true },
    { d: "M19.75 7.75h.01", accent: true },
    { d: "M17 10h.01", accent: true },
    { d: "M19.75 12.25h.01", accent: true },
  ],
});
