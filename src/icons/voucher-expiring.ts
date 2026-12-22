import { createIcon } from "../core/createIcon";

export const VoucherExpiringIcon = /* @__PURE__ */ createIcon({
  name: "voucher-expiring",
  category: "marketplace",
  accent: "hand",
  pivot: [15, 12],
  nodes: [
    { d: "M5.5 5.5H7.5a1.5 1.5 0 0 0 3 0H18.5a2 2 0 0 1 2 2V16.5a2 2 0 0 1-2 2H10.5a1.5 1.5 0 0 0-3 0H5.5a2 2 0 0 1-2-2V7.5a2 2 0 0 1 2-2Z", shape: "solid" },
    { d: "M9 9.5h.01", shape: "cut" },
    { d: "M9 12h.01", shape: "cut" },
    { d: "M9 14.5h.01", shape: "cut" },
    { d: "M15 9a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "cut" },
    { d: "M15 10.5L15 11.5Q15 12 15.43 12.26L16.25 12.75", accent: true, shape: "cut" },
  ],
});
