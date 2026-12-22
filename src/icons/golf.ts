import { createIcon } from "../core/createIcon";

export const GolfIcon = /* @__PURE__ */ createIcon({
  name: "golf",
  category: "sports",
  accent: "sway",
  pivot: [10, 6.5],
  nodes: [
    { d: "M10 3.5L10 18.5" },
    { d: "M13.5 5L16.08 6.11Q17 6.5 16.08 6.89L10.92 9.11Q10 9.5 10 8.5L10 4.5Q10 3.5 10.92 3.89Z", accent: true, fillable: true, shape: "solid" },
    { d: "M10 17a5.5 1.75 0 1 1 0 3.5a5.5 1.75 0 1 1 0 -3.5" },
    { d: "M18 13.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "solid" },
  ],
});
