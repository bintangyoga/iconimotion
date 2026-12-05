import { createIcon } from "../core/createIcon";

export const TestTubeIcon = /* @__PURE__ */ createIcon({
  name: "test-tube",
  category: "health",
  accent: "tilt",
  nodes: [
    { d: "M7.5 3.5L16.5 3.5" },
    { d: "M9.5 3.5V17a2.5 2.5 0 0 0 5 0V3.5", shape: "solid" },
    { d: "M9.5 11L14.5 11", shape: "cut" },
    { d: "M12 14.5h.01", accent: true, shape: "cut" },
    { d: "M11 17.5h.01", accent: true, shape: "cut" },
  ],
});
