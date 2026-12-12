import { createIcon } from "../core/createIcon";

export const DeliveredIcon = /* @__PURE__ */ createIcon({
  name: "delivered",
  category: "marketplace",
  accent: "bounce",
  nodes: [
    { d: "M3.5 20.5V5A1.5 1.5 0 0 1 5 3.5h6.5A1.5 1.5 0 0 1 13 5v15.5", shape: "solid" },
    { d: "M10.75 12.5h.01", shape: "cut" },
    { d: "M2.5 20.5L21.5 20.5" },
    { d: "M16 13.5H19.5a1.5 1.5 0 0 1 1.5 1.5V19a1.5 1.5 0 0 1 -1.5 1.5H16a1.5 1.5 0 0 1 -1.5 -1.5V15a1.5 1.5 0 0 1 1.5 -1.5Z", accent: true, shape: "solid" },
    { d: "M17.75 13.5L17.75 16", accent: true, shape: "cut" },
  ],
});
