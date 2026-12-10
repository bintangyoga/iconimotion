import { createIcon } from "../core/createIcon";

export const BridgeIcon = /* @__PURE__ */ createIcon({
  name: "bridge",
  category: "travel",
  accent: "redraw",
  nodes: [
    { d: "M2.5 15.5L21.5 15.5" },
    { d: "M7 6L7 20" },
    { d: "M17 6L17 20" },
    { d: "M7 6Q12 14 17 6", accent: true },
    { d: "M3 12L7 6", accent: true },
    { d: "M17 6L21 12", accent: true },
    { d: "M10 9.4L10 15.5" },
    { d: "M14 9.4L14 15.5" },
  ],
});
