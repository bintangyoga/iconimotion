import { createIcon } from "../core/createIcon";

export const CraneIcon = /* @__PURE__ */ createIcon({
  name: "crane",
  category: "construction",
  accent: "swing",
  nodes: [
    { d: "M3 7L7.69 3.59Q8.5 3 9.45 3.3L21 7" },
    { d: "M3 7L21 7" },
    { d: "M7 7L7 20.5" },
    { d: "M10 7L10 20.5" },
    { d: "M7 9.5L9.65 12.15Q10 12.5 9.65 12.85L7.35 15.15Q7 15.5 7.35 15.85L10 18.5" },
    { d: "M4.5 20.5L12.5 20.5" },
    { d: "M17 7L17 12", accent: true },
    { d: "M17 12v2.5a1.75 1.75 0 1 1-1.75 1.75", accent: true },
  ],
});
