import { createIcon } from "../core/createIcon";

export const GoalIcon = /* @__PURE__ */ createIcon({
  name: "goal",
  category: "sports",
  accent: "redraw",
  nodes: [
    { d: "M3 19L3 7Q3 5.5 4.5 5.5L19.5 5.5Q21 5.5 21 7L21 19" },
    { d: "M6.5 9L17.5 9", accent: true },
    { d: "M3 5.5L6.5 9", accent: true },
    { d: "M21 5.5L17.5 9", accent: true },
    { d: "M6.5 9L6.5 19", accent: true },
    { d: "M17.5 9L17.5 19", accent: true },
    { d: "M10.25 9L10.25 19", accent: true },
    { d: "M13.75 9L13.75 19", accent: true },
    { d: "M6.5 14L17.5 14", accent: true },
  ],
});
