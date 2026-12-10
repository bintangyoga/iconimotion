import { createIcon } from "../core/createIcon";

export const ProgressBarIcon = /* @__PURE__ */ createIcon({
  name: "progress-bar",
  category: "status",
  accent: "redraw",
  nodes: [
    { d: "M6 8.5H18a3.5 3.5 0 0 1 3.5 3.5V12a3.5 3.5 0 0 1 -3.5 3.5H6a3.5 3.5 0 0 1 -3.5 -3.5V12a3.5 3.5 0 0 1 3.5 -3.5Z", shape: "solid" },
    { d: "M6 12L13 12", accent: true, shape: "cut" },
  ],
});
