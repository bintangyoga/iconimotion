import { createIcon } from "../core/createIcon";

export const GaugeIcon = /* @__PURE__ */ createIcon({
  name: "gauge",
  category: "dashboard",
  accent: "needle",
  nodes: [
    { d: "M3.5 15.5A8.5 8.5 0 0 1 20.5 15.5", shape: "solid" },
    { d: "M12 15.5L15.5 10", accent: true, shape: "cut" },
    { d: "M12 14a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "solid" },
    { d: "M3.5 15.5L20.5 15.5" },
  ],
});
