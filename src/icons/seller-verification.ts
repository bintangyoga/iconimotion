import { createIcon } from "../core/createIcon";

export const SellerVerificationIcon = /* @__PURE__ */ createIcon({
  name: "seller-verification",
  category: "marketplace",
  accent: "redraw",
  nodes: [
    { d: "M5.5 5H18.5a3 3 0 0 1 3 3V16a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M8.5 8.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "cut" },
    { d: "M5.5 15.75a3 3 0 0 1 6 0", shape: "cut" },
    { d: "M14 12L15.33 13.33Q15.75 13.75 16.16 13.31L19 10.25", accent: true, shape: "cut" },
  ],
});
