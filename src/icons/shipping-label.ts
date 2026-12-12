import { createIcon } from "../core/createIcon";

export const ShippingLabelIcon = /* @__PURE__ */ createIcon({
  name: "shipping-label",
  category: "marketplace",
  accent: "lift",
  nodes: [
    { d: "M5.5 4.5H18.5a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V7a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M3 8.5L21 8.5", shape: "cut" },
    { d: "M12 4.5L12 8.5", shape: "cut" },
    { d: "M12 11.5H17a1 1 0 0 1 1 1V16a1 1 0 0 1 -1 1H12a1 1 0 0 1 -1 -1V12.5a1 1 0 0 1 1 -1Z", accent: true, shape: "cut" },
    { d: "M6.5 12.5L8 12.5", shape: "cut" },
    { d: "M6.5 15.75L8 15.75", shape: "cut" },
  ],
});
