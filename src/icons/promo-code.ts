import { createIcon } from "../core/createIcon";

export const PromoCodeIcon = /* @__PURE__ */ createIcon({
  name: "promo-code",
  category: "marketplace",
  accent: "pulse",
  nodes: [
    { d: "M5.5 6.5H18.5a3 3 0 0 1 3 3V14.5a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V9.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M10 9.5L6 14.5", accent: true, shape: "cut" },
    { d: "M6.25 9.75h.01", accent: true, shape: "cut" },
    { d: "M9.75 14.25h.01", accent: true, shape: "cut" },
    { d: "M13 14.5L14 14.5", shape: "cut" },
    { d: "M16 14.5L17 14.5", shape: "cut" },
    { d: "M19 9.25L19 14.75", accent: true, shape: "cut" },
  ],
});
