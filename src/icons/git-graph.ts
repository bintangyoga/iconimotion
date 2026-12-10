import { createIcon } from "../core/createIcon";

export const GitGraphIcon = /* @__PURE__ */ createIcon({
  name: "git-graph",
  category: "developer",
  accent: "redraw",
  nodes: [
    { d: "M6 3.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M6 7.75L6 16.25" },
    { d: "M6 16.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 3.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "solid" },
    { d: "M18 7.75V9a4.5 4.5 0 0 1-4.5 4.5H6", accent: true },
  ],
});
