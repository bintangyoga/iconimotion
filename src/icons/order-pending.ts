import { createIcon } from "../core/createIcon";

export const OrderPendingIcon = /* @__PURE__ */ createIcon({
  name: "order-pending",
  category: "marketplace",
  accent: "wiggle",
  amplitude: 1.8,
  nodes: [
    { d: "M12.5 19.5H6A2.5 2.5 0 0 1 3.5 17V5A2.5 2.5 0 0 1 6 2.5h7A2.5 2.5 0 0 1 15.5 5v7.25", shape: "solid" },
    { d: "M9.5 7.25L11.45 7.25Q12.25 7.25 12.16 8.05L11.84 10.95Q11.75 11.75 10.95 11.75L8.05 11.75Q7.25 11.75 7.16 10.95L6.84 8.05Q6.75 7.25 7.55 7.25Z", shape: "cut" },
    { d: "M8.25 7.25v-.5a1.25 1.25 0 0 1 2.5 0v.5", shape: "cut" },
    { d: "M6.75 15L10.75 15", shape: "cut" },
    { d: "M15 13.5L20 13.5", accent: true },
    { d: "M15 21L20 21", accent: true },
    { d: "M15.75 13.5v.9a2.4 2.4 0 0 0 1 1.95l.75.6.75-.6a2.4 2.4 0 0 0 1-1.95v-.9", accent: true },
    { d: "M15.75 21v-.9a2.4 2.4 0 0 1 1-1.95l.75-.6.75.6a2.4 2.4 0 0 1 1 1.95v.9", accent: true },
  ],
});
