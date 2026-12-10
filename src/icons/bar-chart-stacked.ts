import { createIcon } from "../core/createIcon";

export const BarChartStackedIcon = /* @__PURE__ */ createIcon({
  name: "bar-chart-stacked",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M3.5 3.5L3.5 18.5Q3.5 20.5 5.5 20.5L20.5 20.5" },
    { d: "M8 17L8 14.5" },
    { d: "M12.5 17L12.5 12" },
    { d: "M17 17L17 15" },
    { d: "M8 11.5L8 9", accent: true },
    { d: "M12.5 9L12.5 5.5", accent: true },
    { d: "M17 12L17 10", accent: true },
  ],
});
