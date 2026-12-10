import { createIcon } from "../core/createIcon";

export const CircleArrowDownIcon = /* @__PURE__ */ createIcon({
  name: "circle-arrow-down",
  category: "navigation",
  accent: "nudge-down",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 7.5L12 16.5", accent: true, shape: "cut" },
    { d: "M8 12.5L10.94 15.44Q12 16.5 13.06 15.44L16 12.5", accent: true, shape: "cut" },
  ],
});
