import { createIcon } from "../core/createIcon";

export const SunsetIcon = /* @__PURE__ */ createIcon({
  name: "sunset",
  category: "weather",
  accent: "nudge-down",
  nodes: [
    { d: "M7.5 17.5A4.5 4.5 0 0 1 16.5 17.5", shape: "solid" },
    { d: "M5.42 15.11L3.54 14.42" },
    { d: "M7.98 11.77L6.84 10.13" },
    { d: "M16.02 11.77L17.16 10.13" },
    { d: "M18.58 15.11L20.46 14.42" },
    { d: "M2.5 17.5L21.5 17.5" },
    { d: "M7 21L17 21" },
    { d: "M12 4L12 10", accent: true },
    { d: "M9.5 7.5L10.94 8.94Q12 10 13.06 8.94L14.5 7.5", accent: true },
  ],
});
