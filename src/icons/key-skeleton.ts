import { createIcon } from "../core/createIcon";

export const KeySkeletonIcon = /* @__PURE__ */ createIcon({
  name: "key-skeleton",
  category: "security",
  accent: "wiggle",
  nodes: [
    { d: "M6.5 8.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7" },
    { d: "M10 12L20.5 12" },
    { d: "M12.5 10L12.5 14" },
    { d: "M20.5 12L20.5 16.5", accent: true },
    { d: "M17 12L17 15.5", accent: true },
  ],
});
