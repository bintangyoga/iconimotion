import { createIcon } from "../core/createIcon";

export const CrosshairIcon = /* @__PURE__ */ createIcon({
  name: "crosshair",
  category: "design",
  accent: "pulse",
  nodes: [
    { d: "M12 4.5a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M12 2.5L12 7", accent: true },
    { d: "M12 17L12 21.5", accent: true },
    { d: "M2.5 12L7 12", accent: true },
    { d: "M17 12L21.5 12", accent: true },
  ],
});
