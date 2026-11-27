import { createIcon } from "../core/createIcon";

export const KpiCardIcon = /* @__PURE__ */ createIcon({
  name: "kpi-card",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M6 5H18a3 3 0 0 1 3 3V16a3 3 0 0 1 -3 3H6a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M6.5 8.75L10.5 8.75", shape: "cut" },
    { d: "M6.5 15.5L8.79 13.21Q9.5 12.5 10.36 13.01L11.14 13.49Q12 14 12.77 13.37L17.5 9.5", accent: true, shape: "cut" },
  ],
});
