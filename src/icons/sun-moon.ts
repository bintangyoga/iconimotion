import { createIcon } from "../core/createIcon";

export const SunMoonIcon = /* @__PURE__ */ createIcon({
  name: "sun-moon",
  category: "weather",
  accent: "tilt",
  nodes: [
    { d: "M8 5.25a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "solid" },
    { d: "M3.5 8L2.25 8" },
    { d: "M4.82 4.82L3.93 3.93" },
    { d: "M8 3.5L8 2.25" },
    { d: "M11.18 4.82L12.07 3.93" },
    { d: "M4.82 11.18L3.93 12.07" },
    { d: "M19.6 16.57A4.4 4.4 0 1 1 13.82 10.8A3.58 3.58 0 0 0 19.6 16.57Z", accent: true, shape: "solid" },
  ],
});
