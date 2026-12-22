import { createIcon } from "../core/createIcon";

export const GitPullRequestDraftIcon = /* @__PURE__ */ createIcon({
  name: "git-pull-request-draft",
  category: "developer",
  accent: "pulse",
  amplitude: 2.4,
  nodes: [
    { d: "M6 3.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M6 8.25L6 15.75" },
    { d: "M6 15.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 15.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 6h.01", accent: true },
    { d: "M18 11h.01", accent: true },
  ],
});
