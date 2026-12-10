import { createIcon } from "../core/createIcon";

export const BubbleChartIcon = /* @__PURE__ */ createIcon({
  name: "bubble-chart",
  category: "dashboard",
  accent: "pulse",
  nodes: [
    { d: "M3.5 3.5L3.5 18.5Q3.5 20.5 5.5 20.5L20.5 20.5" },
    { d: "M8.5 12.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "solid" },
    { d: "M14.5 4.75a3.25 3.25 0 1 1 0 6.5a3.25 3.25 0 1 1 0 -6.5", accent: true, shape: "solid" },
    { d: "M17.75 14a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "solid" },
  ],
});
