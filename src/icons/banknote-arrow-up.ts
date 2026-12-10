import { createIcon } from "../core/createIcon";

export const BanknoteArrowUpIcon = /* @__PURE__ */ createIcon({
  name: "banknote-arrow-up",
  category: "finance",
  accent: "nudge-up",
  nodes: [
    { d: "M13 17.5L5 17.5Q2.5 17.5 2.5 15L2.5 8Q2.5 5.5 5 5.5L18.5 5.5Q21 5.5 21 8L21 12.5" },
    { d: "M11.75 9a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M18 21L18 14.75", accent: true },
    { d: "M15.5 17.25L16.94 15.81Q18 14.75 19.06 15.81L20.5 17.25", accent: true },
  ],
});
