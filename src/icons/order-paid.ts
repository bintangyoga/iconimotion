import { createIcon } from "../core/createIcon";

export const OrderPaidIcon = /* @__PURE__ */ createIcon({
  name: "order-paid",
  category: "marketplace",
  accent: "flip-x",
  nodes: [
    { d: "M12.5 19.5H6A2.5 2.5 0 0 1 3.5 17V5A2.5 2.5 0 0 1 6 2.5h7A2.5 2.5 0 0 1 15.5 5v7.25", shape: "solid" },
    { d: "M9.5 7.25L11.45 7.25Q12.25 7.25 12.16 8.05L11.84 10.95Q11.75 11.75 10.95 11.75L8.05 11.75Q7.25 11.75 7.16 10.95L6.84 8.05Q6.75 7.25 7.55 7.25Z", shape: "cut" },
    { d: "M8.25 7.25v-.5a1.25 1.25 0 0 1 2.5 0v.5", shape: "cut" },
    { d: "M6.75 15L10.75 15", shape: "cut" },
    { d: "M17.75 12.76L17.75 21", accent: true },
    { d: "M19.77 15.33C19.77 14.56 18.88 13.98 17.75 13.98C16.62 13.98 15.72 14.56 15.72 15.33C15.72 17.35 19.77 16.45 19.77 18.48C19.77 19.24 18.88 19.83 17.75 19.83C16.62 19.83 15.72 19.24 15.72 18.48", accent: true },
  ],
});
