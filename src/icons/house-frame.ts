import { createIcon } from "../core/createIcon";

export const HouseFrameIcon = /* @__PURE__ */ createIcon({
  name: "house-frame",
  category: "construction",
  accent: "redraw",
  nodes: [
    { d: "M3 11L10.85 4.46Q12 3.5 13.15 4.46L21 11" },
    { d: "M5 9.5L5 19.5Q5 20.5 6 20.5L18 20.5Q19 20.5 19 19.5L19 9.5" },
    { d: "M9.5 6.5L9.5 20.5", accent: true },
    { d: "M14.5 6.5L14.5 20.5", accent: true },
    { d: "M5 14L19 14", accent: true },
  ],
});
