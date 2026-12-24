import { createIcon } from "../core/createIcon";

export const OrderPackedIcon = /* @__PURE__ */ createIcon({
  name: "order-packed",
  category: "marketplace",
  accent: "redraw",
  nodes: [
    { d: "M6 5H18a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V7.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M3.5 9.5L20.5 9.5", shape: "cut" },
    { d: "M12 5L12 9.5", shape: "cut" },
    { d: "M9 13.75L10.68 15.43Q11.25 16 11.8 15.42L15.25 11.75", accent: true, shape: "cut" },
  ],
});
