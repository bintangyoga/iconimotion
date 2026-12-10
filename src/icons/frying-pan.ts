import { createIcon } from "../core/createIcon";

export const FryingPanIcon = /* @__PURE__ */ createIcon({
  name: "frying-pan",
  category: "food",
  accent: "tilt",
  nodes: [
    { d: "M10 6a7 7 0 1 1 0 14a7 7 0 1 1 0 -14", shape: "solid" },
    { d: "M10 8.5a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0 -9", shape: "cut" },
    { d: "M15 8L20 3.5", accent: true },
  ],
});
