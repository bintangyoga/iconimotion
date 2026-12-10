import { createIcon } from "../core/createIcon";

export const CookingPotIcon = /* @__PURE__ */ createIcon({
  name: "cooking-pot",
  category: "food",
  accent: "lid",
  nodes: [
    { d: "M5 11L5 15.5Q5 18 7.5 18L16.5 18Q19 18 19 15.5L19 11", shape: "solid" },
    { d: "M5 11L19 11", shape: "cut" },
    { d: "M2.5 13L5 13" },
    { d: "M19 13L21.5 13" },
    { d: "M3.5 8.5L20.5 8.5", accent: true },
    { d: "M12 8.5L12 6", accent: true },
    { d: "M10.5 6L13.5 6", accent: true },
  ],
});
