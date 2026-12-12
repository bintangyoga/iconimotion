import { createIcon } from "../core/createIcon";

export const BabySleepingIcon = /* @__PURE__ */ createIcon({
  name: "baby-sleeping",
  category: "baby",
  accent: "nudge-up-right",
  nodes: [
    { d: "M10.5 6.5a7 7 0 1 1 0 14a7 7 0 1 1 0 -14", shape: "solid" },
    { d: "M10.5 6.5c0-2 2-3 3.5-2" },
    { d: "M9.25 13A1.25 1.25 0 0 1 6.75 13", shape: "cut" },
    { d: "M14.25 13A1.25 1.25 0 0 1 11.75 13", shape: "cut" },
    { d: "M10.5 16.25a0.75 0.75 0 1 1 0 1.5a0.75 0.75 0 1 1 0 -1.5", shape: "cut" },
    { d: "M16.75 3.5L20.1 3.5Q20.5 3.5 20.23 3.79L17.02 7.21Q16.75 7.5 17.15 7.5L20.5 7.5", accent: true },
  ],
});
