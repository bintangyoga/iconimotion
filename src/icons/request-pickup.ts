import { createIcon } from "../core/createIcon";

export const RequestPickupIcon = /* @__PURE__ */ createIcon({
  name: "request-pickup",
  category: "marketplace",
  accent: "nudge-up",
  nodes: [
    { d: "M6 11.5H18a2 2 0 0 1 2 2V19a2 2 0 0 1 -2 2H6a2 2 0 0 1 -2 -2V13.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M4 14.5L20 14.5", shape: "cut" },
    { d: "M12 11.5L12 14.5", shape: "cut" },
    { d: "M12 9L12 2.5", accent: true },
    { d: "M9.5 5L10.94 3.56Q12 2.5 13.06 3.56L14.5 5", accent: true },
  ],
});
