import { createIcon } from "../core/createIcon";

export const GitCommitVerticalIcon = /* @__PURE__ */ createIcon({
  name: "git-commit-vertical",
  category: "developer",
  accent: "pop",
  nodes: [
    { d: "M12 2.5L12 8.5" },
    { d: "M12 15.5L12 21.5" },
    { d: "M12 8.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "solid" },
  ],
});
