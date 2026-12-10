import { createIcon } from "../core/createIcon";

export const RadarIcon = /* @__PURE__ */ createIcon({
  name: "radar",
  category: "status",
  accent: "spin",
  nodes: [
    { d: "M19.79 7.5A9 9 0 1 1 16.5 4.21" },
    { d: "M16.76 9.78A5.25 5.25 0 1 1 14.22 7.24" },
    { d: "M12 10.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", filled: true, shape: "solid" },
    { d: "M12 12L18.4 5.6", accent: true },
  ],
});
