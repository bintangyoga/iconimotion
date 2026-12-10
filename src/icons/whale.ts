import { createIcon } from "../core/createIcon";

export const WhaleIcon = /* @__PURE__ */ createIcon({
  name: "whale",
  category: "nature",
  accent: "lift",
  nodes: [
    { d: "M3.5 12H12.5c2 0 3-1 4-2.5l-1-3 2.5 1.3 2.5-1.8-1.5 3.5c-.5 6-4 10-9 10-4 0-6.5-3-6.5-7.5Z", shape: "solid" },
    { d: "M7 14.5h.01", shape: "cut" },
    { d: "M7.5 9.5L7.5 6.5", accent: true },
    { d: "M7.5 6.5c-.5-1-1.5-1.5-2.5-1.5", accent: true },
    { d: "M7.5 6.5c.5-1 1.5-1.5 2.5-1.5", accent: true },
  ],
});
