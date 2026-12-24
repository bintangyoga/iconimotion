import { createIcon } from "../core/createIcon";

export const OrderUpdateIcon = /* @__PURE__ */ createIcon({
  name: "order-update",
  category: "marketplace",
  accent: "pulse",
  amplitude: 2.4,
  nodes: [
    { d: "M15.5 9V19a2.5 2.5 0 0 1-2.5 2.5H7A2.5 2.5 0 0 1 4.5 19V5A2.5 2.5 0 0 1 7 2.5h6", shape: "solid" },
    { d: "M7.75 9H12.25a1 1 0 0 1 1 1V14a1 1 0 0 1 -1 1H7.75a1 1 0 0 1 -1 -1V10a1 1 0 0 1 1 -1Z", shape: "cut" },
    { d: "M6.75 11L13.25 11", shape: "cut" },
    { d: "M10 9L10 11", shape: "cut" },
    { d: "M8.5 18.5L11.5 18.5", shape: "cut" },
    { d: "M18.5 2.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, filled: true, shape: "solid" },
  ],
});
