import { createIcon } from "../core/createIcon";

export const VoucherIcon = /* @__PURE__ */ createIcon({
  name: "voucher",
  category: "marketplace",
  accent: "tilt",
  nodes: [
    { d: "M5.5 5.5H7.5a1.5 1.5 0 0 0 3 0H18.5a2 2 0 0 1 2 2V16.5a2 2 0 0 1-2 2H10.5a1.5 1.5 0 0 0-3 0H5.5a2 2 0 0 1-2-2V7.5a2 2 0 0 1 2-2Z", shape: "solid" },
    { d: "M9 9.5h.01", shape: "cut" },
    { d: "M9 12h.01", shape: "cut" },
    { d: "M9 14.5h.01", shape: "cut" },
    { d: "M17 9.5L13 14.5", accent: true, shape: "cut" },
    { d: "M13.25 9.75h.01", accent: true, shape: "cut" },
    { d: "M16.75 14.25h.01", accent: true, shape: "cut" },
  ],
});
