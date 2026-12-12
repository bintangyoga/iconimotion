import { createIcon } from "../core/createIcon";

export const PaymentDueIcon = /* @__PURE__ */ createIcon({
  name: "payment-due",
  category: "marketplace",
  accent: "lift",
  nodes: [
    { d: "M6.5 5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M3.5 9.5L20.5 9.5", shape: "cut" },
    { d: "M8 3L8 7" },
    { d: "M16 3L16 7" },
    { d: "M12 11.22L12 18.9", accent: true, shape: "cut" },
    { d: "M13.89 13.61C13.89 12.9 13.05 12.35 12 12.35C10.95 12.35 10.11 12.9 10.11 13.61C10.11 15.5 13.89 14.66 13.89 16.55C13.89 17.26 13.05 17.81 12 17.81C10.95 17.81 10.11 17.26 10.11 16.55", accent: true, shape: "cut" },
  ],
});
