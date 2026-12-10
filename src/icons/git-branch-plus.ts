import { createIcon } from "../core/createIcon";

export const GitBranchPlusIcon = /* @__PURE__ */ createIcon({
  name: "git-branch-plus",
  category: "developer",
  accent: "turn",
  nodes: [
    { d: "M6 3.5L6 15.75" },
    { d: "M6 15.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 3.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 8.25C18 13.5 6 10.5 6 15.75" },
    { d: "M18 14.5L18 21", accent: true },
    { d: "M14.75 17.75L21.25 17.75", accent: true },
  ],
});
