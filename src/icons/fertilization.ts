import { createIcon } from "../core/createIcon";

export const FertilizationIcon = /* @__PURE__ */ createIcon({
  name: "fertilization",
  category: "pregnancy",
  accent: "wiggle",
  nodes: [
    { d: "M10.5 6.5a7 7 0 1 1 0 14a7 7 0 1 1 0 -14", shape: "solid" },
    { d: "M8.5 13.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "cut" },
    { d: "M14.44 11.05A1.5 1.05 135 1 1 12.95 9.56A1.5 1.05 135 1 1 14.44 11.05", accent: true, shape: "cut" },
    { d: "M19.42 4.58C19.47 5.72 19 6.19 17.86 6.14C16.72 6.09 16.26 6.55 16.31 7.69C16.36 8.83 15.89 9.3 14.75 9.25", accent: true },
  ],
});
