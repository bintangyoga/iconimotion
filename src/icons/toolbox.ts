import { createIcon } from "../core/createIcon";

export const ToolboxIcon = /* @__PURE__ */ createIcon({
  name: "toolbox",
  category: "construction",
  accent: "lift",
  nodes: [
    { d: "M5.5 8.5H18.5a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V11a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M9 8.5V6a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 6v2.5" },
    { d: "M3 13L21 13", shape: "cut" },
    { d: "M11.3 11.5H12.7a0.8 0.8 0 0 1 0.8 0.8V13.7a0.8 0.8 0 0 1 -0.8 0.8H11.3a0.8 0.8 0 0 1 -0.8 -0.8V12.3a0.8 0.8 0 0 1 0.8 -0.8Z", accent: true, shape: "inset" },
  ],
});
