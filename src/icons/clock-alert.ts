import { createIcon } from "../core/createIcon";

export const ClockAlertIcon = /* @__PURE__ */ createIcon({
  name: "clock-alert",
  category: "status",
  accent: "wiggle",
  nodes: [
    { d: "M17.7 17.23A8.5 8.5 0 1 1 17.7 6.77" },
    { d: "M11 7.5L11 11Q11 12 11.86 12.51L13.5 13.5" },
    { d: "M20.5 8L20.5 12.5", accent: true },
    { d: "M20.5 16h.01", accent: true },
  ],
});
