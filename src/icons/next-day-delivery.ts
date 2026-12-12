import { createIcon } from "../core/createIcon";

export const NextDayDeliveryIcon = /* @__PURE__ */ createIcon({
  name: "next-day-delivery",
  category: "marketplace",
  accent: "nudge-right",
  nodes: [
    { d: "M6.5 5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M3.5 9.5L20.5 9.5", shape: "cut" },
    { d: "M8 3L8 7" },
    { d: "M16 3L16 7" },
    { d: "M9.5 12.25L9.5 17.25", accent: true, shape: "cut" },
    { d: "M7 14.75L12 14.75", accent: true, shape: "cut" },
    { d: "M14.25 13.5L15.59 12.54Q16 12.25 16 12.75L16 17.75", accent: true, shape: "cut" },
  ],
});
