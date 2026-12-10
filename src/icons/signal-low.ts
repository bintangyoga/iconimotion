import { createIcon } from "../core/createIcon";

export const SignalLowIcon = /* @__PURE__ */ createIcon({
  name: "signal-low",
  category: "status",
  accent: "redraw",
  nodes: [
    { d: "M5 20L5 16.5", accent: true },
    { d: "M9.67 20L9.67 12.5", accent: true },
    { d: "M14.33 20h.01" },
    { d: "M19 20h.01" },
  ],
});
