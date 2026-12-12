import { createIcon } from "../core/createIcon";

export const PaymentFailedIcon = /* @__PURE__ */ createIcon({
  name: "payment-failed",
  category: "marketplace",
  accent: "turn",
  nodes: [
    { d: "M12.5 19.5H6A2.5 2.5 0 0 1 3.5 17V5A2.5 2.5 0 0 1 6 2.5h5A2.5 2.5 0 0 1 13.5 5v8.5", shape: "solid" },
    { d: "M8.5 5.67L8.5 12.99", shape: "cut" },
    { d: "M10.3 7.95C10.3 7.27 9.5 6.75 8.5 6.75C7.5 6.75 6.7 7.27 6.7 7.95C6.7 9.75 10.3 8.95 10.3 10.75C10.3 11.43 9.5 11.95 8.5 11.95C7.5 11.95 6.7 11.43 6.7 10.75", shape: "cut" },
    { d: "M7 16L10 16", shape: "cut" },
    { d: "M14.25 14.25L20.25 20.25", accent: true },
    { d: "M20.25 14.25L14.25 20.25", accent: true },
  ],
});
