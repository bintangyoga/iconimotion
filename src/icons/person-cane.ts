import { createIcon } from "../core/createIcon";

export const PersonCaneIcon = /* @__PURE__ */ createIcon({
  name: "person-cane",
  category: "people",
  accent: "tilt",
  nodes: [
    { d: "M10 2.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M10 8.5L9.59 13Q9.5 14 9.21 14.96L7.5 20.5" },
    { d: "M9.5 14L11.5 20.5" },
    { d: "M10 9.5L11.38 11.22Q12 12 12.98 12.2L14.5 12.5" },
    { d: "M14.75 20.5V12a1.75 1.75 0 0 1 3.5 0", accent: true },
  ],
});
