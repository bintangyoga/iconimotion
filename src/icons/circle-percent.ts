import { createIcon } from "../core/createIcon";

export const CirclePercentIcon = /* @__PURE__ */ createIcon({
  name: "circle-percent",
  category: "finance",
  accent: "tilt",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M15 9L9 15", accent: true, shape: "cut" },
    { d: "M9.25 9.25h.01", accent: true, shape: "cut" },
    { d: "M14.75 14.75h.01", accent: true, shape: "cut" },
  ],
});
