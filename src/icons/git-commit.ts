import { createIcon } from "../core/createIcon";

export const GitCommitIcon = /* @__PURE__ */ createIcon({
  name: "git-commit",
  category: "developer",
  accent: "pop",
  nodes: [
    { d: "M2.5 12L8.5 12" },
    { d: "M15.5 12L21.5 12" },
    { d: "M12 8.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "solid" },
  ],
});
