import { createIcon } from "../core/createIcon";

export const GitForkIcon = /* @__PURE__ */ createIcon({
  name: "git-fork",
  category: "developer",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M6 3.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M18 3.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M6 7.75V9a3 3 0 0 0 3 3h6a3 3 0 0 0 3-3V7.75" },
    { d: "M12 12L12 16.25" },
    { d: "M12 16.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "solid" },
  ],
});
