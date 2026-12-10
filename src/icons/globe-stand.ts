import { createIcon } from "../core/createIcon";

export const GlobeStandIcon = /* @__PURE__ */ createIcon({
  name: "globe-stand",
  category: "education",
  accent: "wiggle",
  nodes: [
    { d: "M15 3.07A8 8 0 0 1 11 18" },
    { d: "M11 18L11 20.5" },
    { d: "M7 20.5L15 20.5" },
    { d: "M11 4.5a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0 -11", accent: true, shape: "solid" },
    { d: "M11 4.5a2.25 5.5 0 1 1 0 11a2.25 5.5 0 1 1 0 -11", accent: true, shape: "cut" },
    { d: "M5.5 10L16.5 10", accent: true, shape: "cut" },
  ],
});
