import { createIcon } from "../core/createIcon";

export const WeightScaleIcon = /* @__PURE__ */ createIcon({
  name: "weight-scale",
  category: "health",
  accent: "needle",
  nodes: [
    { d: "M7.5 3.5H16.5a4 4 0 0 1 4 4V16.5a4 4 0 0 1 -4 4H7.5a4 4 0 0 1 -4 -4V7.5a4 4 0 0 1 4 -4Z", shape: "solid" },
    { d: "M8 10.5a4 4 0 0 1 8 0Z", shape: "cut" },
    { d: "M12 10.5L13.75 8.25", accent: true, shape: "cut" },
  ],
});
