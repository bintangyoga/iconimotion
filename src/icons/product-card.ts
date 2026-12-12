import { createIcon } from "../core/createIcon";

export const ProductCardIcon = /* @__PURE__ */ createIcon({
  name: "product-card",
  category: "marketplace",
  accent: "lift",
  nodes: [
    { d: "M7 2.5H17a3 3 0 0 1 3 3V18.5a3 3 0 0 1 -3 3H7a3 3 0 0 1 -3 -3V5.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M8.25 5.25H15.75a1.5 1.5 0 0 1 1.5 1.5V11.25a1.5 1.5 0 0 1 -1.5 1.5H8.25a1.5 1.5 0 0 1 -1.5 -1.5V6.75a1.5 1.5 0 0 1 1.5 -1.5Z", accent: true, shape: "cut" },
    { d: "M7 16L17 16", shape: "cut" },
    { d: "M7 19L11.5 19", shape: "cut" },
  ],
});
