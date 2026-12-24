import { createIcon } from "../core/createIcon";

export const BatteryWarningIcon = /* @__PURE__ */ createIcon({
  name: "battery-warning",
  category: "devices",
  accent: "pulse",
  amplitude: 2.4,
  nodes: [
    { d: "M5 7H16.5a2.5 2.5 0 0 1 2.5 2.5V14.5a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V9.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M21.5 10.5L21.5 13.5" },
    { d: "M10.75 9.5L10.75 11.75", accent: true, shape: "cut" },
    { d: "M10.75 14.5h.01", accent: true, shape: "cut" },
  ],
});
