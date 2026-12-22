import { createIcon } from "../core/createIcon";

export const GitCompareIcon = /* @__PURE__ */ createIcon({
  name: "git-compare",
  category: "developer",
  accent: "redraw",
  nodes: [
    { d: "M6 3.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 15.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 15.75V9a3 3 0 0 0-3-3h-4", accent: true },
    { d: "M13.5 3.5L12.06 4.94Q11 6 12.06 7.06L13.5 8.5", accent: true },
    { d: "M6 8.25V15a3 3 0 0 0 3 3h4", accent: true },
    { d: "M10.5 15.5L11.94 16.94Q13 18 11.94 19.06L10.5 20.5", accent: true },
  ],
});
