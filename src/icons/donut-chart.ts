import { createIcon } from "../core/createIcon";

export const DonutChartIcon = /* @__PURE__ */ createIcon({
  name: "donut-chart",
  category: "dashboard",
  accent: "spin",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M12 8a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", shape: "hole" },
    { d: "M12 3.5L12 8", shape: "cut" },
    { d: "M15.5 14L19.4 16.3", shape: "cut" },
  ],
});
