import { createIcon } from "../core/createIcon";

export const RugbyIcon = /* @__PURE__ */ createIcon({
  name: "rugby",
  category: "sports",
  accent: "wiggle",
  nodes: [
    { d: "M3 12A11 11 0 0 1 21 12A11 11 0 0 1 3 12Z", shape: "solid" },
    { d: "M3 12A22 22 0 0 1 21 12", shape: "cut" },
    { d: "M3 12A22 22 0 0 0 21 12", shape: "cut" },
    { d: "M10 12L14 12", shape: "cut" },
  ],
});
