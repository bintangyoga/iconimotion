import { createIcon } from "../core/createIcon";

export const OutOfStockIcon = /* @__PURE__ */ createIcon({
  name: "out-of-stock",
  category: "commerce",
  accent: "pulse",
  nodes: [
    { d: "M4.5 3H11.5a2 2 0 0 1 2 2V12a2 2 0 0 1 -2 2H4.5a2 2 0 0 1 -2 -2V5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M2.5 6.25L13.5 6.25", shape: "cut" },
    { d: "M8 3L8 6.25", shape: "cut" },
    { d: "M17.5 13a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", accent: true, shape: "solid" },
    { d: "M14.75 14.25L20.25 19.75", accent: true, shape: "cut" },
  ],
});
