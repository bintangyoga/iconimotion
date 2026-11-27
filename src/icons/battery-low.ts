import { createIcon } from "../core/createIcon";

export const BatteryLowIcon = /* @__PURE__ */ createIcon({
  name: "battery-low",
  category: "devices",
  accent: "pulse",
  nodes: [
    { d: "M5 7H16.5a2.5 2.5 0 0 1 2.5 2.5V14.5a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V9.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M21.5 10.5L21.5 13.5" },
    { d: "M6 10.5L6 13.5", accent: true, shape: "cut" },
  ],
});
