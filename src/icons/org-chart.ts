import { createIcon } from "../core/createIcon";

export const OrgChartIcon = /* @__PURE__ */ createIcon({
  name: "org-chart",
  category: "people",
  accent: "redraw",
  nodes: [
    { d: "M12 3.25a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M5.5 15.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M18.5 15.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M12 8.25L12 11.75", accent: true },
    { d: "M5.5 15.5L5.5 13.25Q5.5 11.75 7 11.75L17 11.75Q18.5 11.75 18.5 13.25L18.5 15.5", accent: true },
  ],
});
