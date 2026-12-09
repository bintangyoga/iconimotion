import { createIcon } from "../core/createIcon";

export const GitMergeIcon = /* @__PURE__ */ createIcon({
  name: "git-merge",
  category: "developer",
  accent: "redraw",
  nodes: [
    { d: "M6 3.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M6 8.25L6 20.5" },
    { d: "M6 8.25c0 4 4.5 6.75 9.75 6.75", accent: true },
    { d: "M18 12.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "solid" },
  ],
});
