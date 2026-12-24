import { createIcon } from "../core/createIcon";

export const OrderHistoryIcon = /* @__PURE__ */ createIcon({
  name: "order-history",
  category: "marketplace",
  accent: "hand",
  pivot: [17.25, 17.25],
  nodes: [
    { d: "M12.5 19.5H6A2.5 2.5 0 0 1 3.5 17V5A2.5 2.5 0 0 1 6 2.5h7A2.5 2.5 0 0 1 15.5 5v7.25", shape: "solid" },
    { d: "M9.5 7.25L11.45 7.25Q12.25 7.25 12.16 8.05L11.84 10.95Q11.75 11.75 10.95 11.75L8.05 11.75Q7.25 11.75 7.16 10.95L6.84 8.05Q6.75 7.25 7.55 7.25Z", shape: "cut" },
    { d: "M8.25 7.25v-.5a1.25 1.25 0 0 1 2.5 0v.5", shape: "cut" },
    { d: "M6.75 15L10.75 15", shape: "cut" },
    { d: "M17.25 13.5a3.75 3.75 0 1 1 0 7.5a3.75 3.75 0 1 1 0 -7.5", shape: "solid" },
    { d: "M17.25 15.5L17.25 16.75Q17.25 17.25 17.68 17.51L18.5 18", accent: true, shape: "cut" },
  ],
});
