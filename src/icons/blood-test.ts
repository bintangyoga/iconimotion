import { createIcon } from "../core/createIcon";

export const BloodTestIcon = /* @__PURE__ */ createIcon({
  name: "blood-test",
  category: "health",
  accent: "nudge-down",
  nodes: [
    { d: "M4.5 3.5L11.5 3.5" },
    { d: "M6 3.5V16a2 2 0 0 0 4 0V3.5", shape: "solid" },
    { d: "M6 10.5L10 10.5", shape: "cut" },
    { d: "M16.5 8.5c2 2.3 3.5 4.3 3.5 6.25a3.5 3.5 0 0 1-7 0c0-1.95 1.5-3.95 3.5-6.25Z", accent: true, shape: "solid" },
  ],
});
