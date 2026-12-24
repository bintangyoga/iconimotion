import { createIcon } from "../core/createIcon";

export const PaymentPendingIcon = /* @__PURE__ */ createIcon({
  name: "payment-pending",
  category: "marketplace",
  accent: "wiggle",
  amplitude: 1.8,
  nodes: [
    { d: "M12.5 19.5H6A2.5 2.5 0 0 1 3.5 17V5A2.5 2.5 0 0 1 6 2.5h5A2.5 2.5 0 0 1 13.5 5v8.5", shape: "solid" },
    { d: "M8.5 5.67L8.5 12.99", shape: "cut" },
    { d: "M10.3 7.95C10.3 7.27 9.5 6.75 8.5 6.75C7.5 6.75 6.7 7.27 6.7 7.95C6.7 9.75 10.3 8.95 10.3 10.75C10.3 11.43 9.5 11.95 8.5 11.95C7.5 11.95 6.7 11.43 6.7 10.75", shape: "cut" },
    { d: "M7 16L10 16", shape: "cut" },
    { d: "M15 13.5L20 13.5", accent: true },
    { d: "M15 21L20 21", accent: true },
    { d: "M15.75 13.5v.9a2.4 2.4 0 0 0 1 1.95l.75.6.75-.6a2.4 2.4 0 0 0 1-1.95v-.9", accent: true },
    { d: "M15.75 21v-.9a2.4 2.4 0 0 1 1-1.95l.75-.6.75.6a2.4 2.4 0 0 1 1 1.95v.9", accent: true },
  ],
});
