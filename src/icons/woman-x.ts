import { createIcon } from "../core/createIcon";

export const WomanXIcon = /* @__PURE__ */ createIcon({
  name: "woman-x",
  category: "women",
  accent: "turn",
  nodes: [
    { d: "M3.5 20A6.5 6.5 0 0 1 12.54 14.02" },
    { d: "M10 6.25a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "solid" },
    { d: "M10 3.8a1.75 1.2 0 1 1 0 2.4a1.75 1.2 0 1 1 0 -2.4", filled: true, shape: "solid" },
    { d: "M15.5 14L20.5 19", accent: true },
    { d: "M20.5 14L15.5 19", accent: true },
  ],
});
