import { createIcon } from "../core/createIcon";

export const PickupPointIcon = /* @__PURE__ */ createIcon({
  name: "pickup-point",
  category: "marketplace",
  accent: "bounce",
  nodes: [
    { d: "M12 21s-6.5-5.4-6.5-11a6.5 6.5 0 0 1 13 0c0 5.6-6.5 11-6.5 11Z", shape: "solid" },
    { d: "M10 7H14a1 1 0 0 1 1 1V11.5a1 1 0 0 1 -1 1H10a1 1 0 0 1 -1 -1V8a1 1 0 0 1 1 -1Z", accent: true, shape: "cut" },
    { d: "M9 8.75L15 8.75", accent: true, shape: "cut" },
  ],
});
