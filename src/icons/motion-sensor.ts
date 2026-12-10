import { createIcon } from "../core/createIcon";

export const MotionSensorIcon = /* @__PURE__ */ createIcon({
  name: "motion-sensor",
  category: "security",
  accent: "redraw",
  nodes: [
    { d: "M8.25 20.5a3.75 3.75 0 0 1 7.5 0Z", shape: "solid" },
    { d: "M4 20.5L20 20.5" },
    { d: "M6.27 16.48A7 7 0 0 1 17.73 16.48", accent: true },
    { d: "M3.4 14.48A10.5 10.5 0 0 1 20.6 14.48", accent: true },
  ],
});
