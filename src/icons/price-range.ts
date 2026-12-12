import { createIcon } from "../core/createIcon";

export const PriceRangeIcon = /* @__PURE__ */ createIcon({
  name: "price-range",
  category: "marketplace",
  accent: "nudge-right",
  nodes: [
    { d: "M5 11.5L5 9.5" },
    { d: "M8.5 11.5L8.5 6.5" },
    { d: "M12 11.5L12 4.25" },
    { d: "M15.5 11.5L15.5 6" },
    { d: "M19 11.5L19 9" },
    { d: "M3 17L6 17" },
    { d: "M10 17L14 17" },
    { d: "M18 17L21 17" },
    { d: "M8 15a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "solid" },
    { d: "M16 15a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "solid" },
  ],
});
