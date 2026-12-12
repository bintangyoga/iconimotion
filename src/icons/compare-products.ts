import { createIcon } from "../core/createIcon";

export const CompareProductsIcon = /* @__PURE__ */ createIcon({
  name: "compare-products",
  category: "marketplace",
  accent: "nudge-right",
  nodes: [
    { d: "M4.5 3H8.5a2 2 0 0 1 2 2V11.5a2 2 0 0 1 -2 2H4.5a2 2 0 0 1 -2 -2V5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M5 10.5L8 10.5", shape: "cut" },
    { d: "M15.5 10.5H19.5a2 2 0 0 1 2 2V19a2 2 0 0 1 -2 2H15.5a2 2 0 0 1 -2 -2V12.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M16 18L19 18", shape: "cut" },
    { d: "M13.5 6L20 6", accent: true },
    { d: "M17.5 3.5L18.94 4.94Q20 6 18.94 7.06L17.5 8.5", accent: true },
    { d: "M10.5 18L4 18", accent: true },
    { d: "M6.5 15.5L5.06 16.94Q4 18 5.06 19.06L6.5 20.5", accent: true },
  ],
});
