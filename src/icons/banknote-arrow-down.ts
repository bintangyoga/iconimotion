import { createIcon } from "../core/createIcon";

export const BanknoteArrowDownIcon = /* @__PURE__ */ createIcon({
  name: "banknote-arrow-down",
  category: "finance",
  accent: "nudge-down",
  nodes: [
    { d: "M13 17.5L5 17.5Q2.5 17.5 2.5 15L2.5 8Q2.5 5.5 5 5.5L18.5 5.5Q21 5.5 21 8L21 12.5" },
    { d: "M11.75 9a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M18 14.5L18 20.75", accent: true },
    { d: "M15.5 18.25L16.94 19.69Q18 20.75 19.06 19.69L20.5 18.25", accent: true },
  ],
});
