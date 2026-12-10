import { createIcon } from "../core/createIcon";

export const MonitorOffIcon = /* @__PURE__ */ createIcon({
  name: "monitor-off",
  category: "devices",
  accent: "redraw",
  nodes: [
    { d: "M6 4H18a3 3 0 0 1 3 3V13.5a3 3 0 0 1 -3 3H6a3 3 0 0 1 -3 -3V7a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 16.5L12 20" },
    { d: "M8 20L16 20" },
    { d: "M3.5 3L20.5 19", accent: true, shape: "cut" },
  ],
});
