import { createIcon } from "../core/createIcon";

export const FruitBowlIcon = /* @__PURE__ */ createIcon({
  name: "fruit-bowl",
  category: "pregnancy",
  accent: "bounce",
  nodes: [
    { d: "M3.5 13.5h17a7 7 0 0 1-7 7h-3a7 7 0 0 1-7-7Z", shape: "solid" },
    { d: "M7.75 6a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", accent: true, shape: "solid" },
    { d: "M15.25 5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "solid" },
    { d: "M15.25 5c0-1 .4-1.75 1.25-2.25", accent: true },
  ],
});
