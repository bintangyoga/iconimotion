import { createIcon } from "../core/createIcon";

export const ForkliftIcon = /* @__PURE__ */ createIcon({
  name: "forklift",
  category: "construction",
  accent: "lift",
  nodes: [
    { d: "M4.5 11H11a1.5 1.5 0 0 1 1.5 1.5V15a1.5 1.5 0 0 1 -1.5 1.5H4.5a1.5 1.5 0 0 1 -1.5 -1.5V12.5a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M5 11L6.28 5.47Q6.5 4.5 7.5 4.5L11.5 4.5Q12.5 4.5 12.5 5.5L12.5 11" },
    { d: "M15 3.5L15 19.5" },
    { d: "M6 16.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M11.5 16.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M17 11L17 18.5Q17 19.5 18 19.5L21 19.5", accent: true },
  ],
});
