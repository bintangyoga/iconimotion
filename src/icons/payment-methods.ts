import { createIcon } from "../core/createIcon";

export const PaymentMethodsIcon = /* @__PURE__ */ createIcon({
  name: "payment-methods",
  category: "marketplace",
  accent: "flip-x",
  nodes: [
    { d: "M10.5 14.5H5A2.5 2.5 0 0 1 2.5 12V7A2.5 2.5 0 0 1 5 4.5h9A2.5 2.5 0 0 1 16.5 7v2.5" },
    { d: "M2.5 8.25L16.5 8.25" },
    { d: "M16.5 11.5a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0 -9", accent: true, shape: "solid" },
    { d: "M16.5 14a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "cut" },
  ],
});
