import { createIcon } from "../core/createIcon";

export const ArcheryIcon = /* @__PURE__ */ createIcon({
  name: "archery",
  category: "sports",
  accent: "nudge-down-left",
  nodes: [
    { d: "M10 7a7 7 0 1 1 0 14a7 7 0 1 1 0 -14", shape: "solid" },
    { d: "M10 11a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "cut" },
    { d: "M10 14L19 5", accent: true },
    { d: "M19 2.5L19 3.75Q19 5 20.25 5L21.5 5", accent: true },
  ],
});
