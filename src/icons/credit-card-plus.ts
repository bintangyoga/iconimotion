import { createIcon } from "../core/createIcon";

export const CreditCardPlusIcon = /* @__PURE__ */ createIcon({
  name: "credit-card-plus",
  category: "finance",
  accent: "turn",
  nodes: [
    { d: "M13.5 17.5L5 17.5Q2.5 17.5 2.5 15L2.5 8Q2.5 5.5 5 5.5L18 5.5Q20.5 5.5 20.5 8L20.5 12.5", shape: "solid" },
    { d: "M2.5 10L20.5 10", shape: "cut" },
    { d: "M18 14.25L18 20.75", accent: true },
    { d: "M14.75 17.5L21.25 17.5", accent: true },
  ],
});
