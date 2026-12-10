import { createIcon } from "../core/createIcon";

export const GanttChartIcon = /* @__PURE__ */ createIcon({
  name: "gantt-chart",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M3.5 3.5L3.5 20.5" },
    { d: "M7 6.5L13 6.5", accent: true },
    { d: "M10 12L17.5 12", accent: true },
    { d: "M14 17.5L20.5 17.5", accent: true },
  ],
});
