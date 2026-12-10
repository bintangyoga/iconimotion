import { createIcon } from "../core/createIcon";

export const KeySkeletonIcon = /* @__PURE__ */ createIcon({
  name: "key-skeleton",
  category: "security",
  accent: "wiggle",
  nodes: [
    { d: "M6.5 8.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M10 12L20.5 12" },
    { d: "M20.5 12L20.5 16.2Q20.5 17 19.7 17L18.3 17Q17.5 17 17.5 16.2L17.5 12", accent: true, shape: "solid" },
    { d: "M13.5 12L13.5 15.5", accent: true },
  ],
});
