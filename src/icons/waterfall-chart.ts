import { createIcon } from "../core/createIcon";

export const WaterfallChartIcon = /* @__PURE__ */ createIcon({
  name: "waterfall-chart",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M3.5 3.5L3.5 18.5Q3.5 20.5 5.5 20.5L20.5 20.5" },
    { d: "M7.5 17L7.5 13", accent: true },
    { d: "M11.5 13L11.5 8", accent: true },
    { d: "M15.5 8L15.5 11.5", accent: true },
    { d: "M19.5 17L19.5 11.5", accent: true },
  ],
});
