import { createIcon } from "../core/createIcon";

export const CombinationLockIcon = /* @__PURE__ */ createIcon({
  name: "combination-lock",
  category: "security",
  accent: "spin",
  pivot: [12, 15.5],
  nodes: [
    { d: "M8 10v-2.5a4 4 0 0 1 8 0V10" },
    { d: "M7.5 10H16.5a3 3 0 0 1 3 3V18a3 3 0 0 1 -3 3H7.5a3 3 0 0 1 -3 -3V13a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 12.5a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", accent: true, shape: "cut" },
    { d: "M12 15.5L12 13.75", accent: true, shape: "cut" },
  ],
});
