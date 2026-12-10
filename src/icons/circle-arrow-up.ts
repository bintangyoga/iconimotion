import { createIcon } from "../core/createIcon";

export const CircleArrowUpIcon = /* @__PURE__ */ createIcon({
  name: "circle-arrow-up",
  category: "navigation",
  accent: "nudge-up",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 16.5L12 7.5", accent: true, shape: "cut" },
    { d: "M16 11.5L13.06 8.56Q12 7.5 10.94 8.56L8 11.5", accent: true, shape: "cut" },
  ],
});
