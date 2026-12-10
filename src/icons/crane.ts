import { createIcon } from "../core/createIcon";

export const CraneIcon = /* @__PURE__ */ createIcon({
  name: "crane",
  category: "construction",
  accent: "swing",
  nodes: [
    { d: "M3 7L7.22 3.62Q8 3 8.95 3.3L20.5 7" },
    { d: "M3 7L21 7" },
    { d: "M5.75 7L5.75 20.5" },
    { d: "M10.25 7L10.25 20.5" },
    { d: "M5.75 7L9.97 13.33Q10.25 13.75 9.97 14.17L5.75 20.5" },
    { d: "M3.5 20.5L12.5 20.5" },
    { d: "M17 7L17 12", accent: true },
    { d: "M17 12v2.5a1.75 1.75 0 1 1-1.75 1.75", accent: true },
  ],
});
