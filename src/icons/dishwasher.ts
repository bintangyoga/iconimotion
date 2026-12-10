import { createIcon } from "../core/createIcon";

export const DishwasherIcon = /* @__PURE__ */ createIcon({
  name: "dishwasher",
  category: "household",
  accent: "lift",
  nodes: [
    { d: "M6.5 3H17.5a2.5 2.5 0 0 1 2.5 2.5V18.5a2.5 2.5 0 0 1 -2.5 2.5H6.5a2.5 2.5 0 0 1 -2.5 -2.5V5.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M4 8L20 8", shape: "cut" },
    { d: "M9.5 5.5L14.5 5.5", shape: "cut" },
    { d: "M10 12.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "cut" },
    { d: "M15.25 15.5a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, shape: "cut" },
    { d: "M15 10.75a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", accent: true, shape: "cut" },
  ],
});
