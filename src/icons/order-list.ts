import { createIcon } from "../core/createIcon";

export const OrderListIcon = /* @__PURE__ */ createIcon({
  name: "order-list",
  category: "marketplace",
  accent: "redraw",
  nodes: [
    { d: "M12 8L16.5 8Q18.5 8 18.34 9.99L17.66 18.51Q17.5 20.5 15.5 20.5L8.5 20.5Q6.5 20.5 6.34 18.51L5.66 9.99Q5.5 8 7.5 8Z", shape: "solid" },
    { d: "M9 8V7a3 3 0 0 1 6 0v1" },
    { d: "M9 11.25L15 11.25", accent: true, shape: "cut" },
    { d: "M9 14.25L15 14.25", accent: true, shape: "cut" },
    { d: "M9 17.25L13 17.25", accent: true, shape: "cut" },
  ],
});
