import { createIcon } from "../core/createIcon";

export const ConciergeBellIcon = /* @__PURE__ */ createIcon({
  name: "concierge-bell",
  category: "travel",
  accent: "nudge-down",
  amplitude: 0.6,
  nodes: [
    { d: "M4.5 17a7.5 7.5 0 0 1 15 0Z", shape: "solid" },
    { d: "M3 20L21 20" },
    { d: "M12 9.5L12 7", accent: true },
    { d: "M10 6L14 6", accent: true },
  ],
});
