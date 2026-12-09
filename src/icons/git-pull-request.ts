import { createIcon } from "../core/createIcon";

export const GitPullRequestIcon = /* @__PURE__ */ createIcon({
  name: "git-pull-request",
  category: "developer",
  accent: "nudge-left",
  nodes: [
    { d: "M6 3.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M6 8.25L6 15.75" },
    { d: "M6 15.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 15.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 15.75V9a3 3 0 0 0-3-3h-4.5", accent: true },
    { d: "M13 3.5L11.56 4.94Q10.5 6 11.56 7.06L13 8.5", accent: true },
  ],
});
