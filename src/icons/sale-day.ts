import { createIcon } from "../core/createIcon";

export const SaleDayIcon = /* @__PURE__ */ createIcon({
  name: "sale-day",
  category: "marketplace",
  accent: "tilt",
  nodes: [
    { d: "M6.5 5H17.5a3 3 0 0 1 3 3V18a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M3.5 9.5L20.5 9.5", shape: "cut" },
    { d: "M8 3L8 7" },
    { d: "M16 3L16 7" },
    { d: "M15 12.5L9 18.75", accent: true, shape: "cut" },
    { d: "M9.5 12.5a0.75 0.75 0 1 1 0 1.5a0.75 0.75 0 1 1 0 -1.5", accent: true, shape: "cut" },
    { d: "M14.5 17.25a0.75 0.75 0 1 1 0 1.5a0.75 0.75 0 1 1 0 -1.5", accent: true, shape: "cut" },
  ],
});
