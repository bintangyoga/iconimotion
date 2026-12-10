import { createIcon } from "../core/createIcon";

export const CrosshairIcon = /* @__PURE__ */ createIcon({
  name: "crosshair",
  category: "design",
  accent: "pulse",
  nodes: [
    { d: "M12 4.5a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15" },
    { d: "M12 11a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", accent: true, filled: true, shape: "solid" },
    { d: "M12 2.5L12 7.5", accent: true },
    { d: "M12 16.5L12 21.5", accent: true },
    { d: "M2.5 12L7.5 12", accent: true },
    { d: "M16.5 12L21.5 12", accent: true },
  ],
});
