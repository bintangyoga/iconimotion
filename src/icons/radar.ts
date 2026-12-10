import { createIcon } from "../core/createIcon";

export const RadarIcon = /* @__PURE__ */ createIcon({
  name: "radar",
  category: "status",
  accent: "spin",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 7.25a4.75 4.75 0 1 1 0 9.5a4.75 4.75 0 1 1 0 -9.5", shape: "cut" },
    { d: "M12 12L17.4 6.6", accent: true, shape: "cut" },
    { d: "M9.4 14.1h.01", shape: "cut" },
  ],
});
