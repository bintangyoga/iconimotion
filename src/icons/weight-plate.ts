import { createIcon } from "../core/createIcon";

export const WeightPlateIcon = /* @__PURE__ */ createIcon({
  name: "weight-plate",
  category: "sports",
  accent: "spin",
  pivot: [12, 12],
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 9.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "hole" },
    { d: "M7.93 7.93A5.75 5.75 0 0 1 16.07 7.93", accent: true, shape: "cut" },
    { d: "M16.07 16.07A5.75 5.75 0 0 1 7.93 16.07", accent: true, shape: "cut" },
  ],
});
