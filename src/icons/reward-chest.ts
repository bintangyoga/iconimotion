import { createIcon } from "../core/createIcon";

export const RewardChestIcon = /* @__PURE__ */ createIcon({
  name: "reward-chest",
  category: "marketplace",
  accent: "lid",
  nodes: [
    { d: "M3.5 11.5V9.5a4.5 4.5 0 0 1 4.5-4.5h8a4.5 4.5 0 0 1 4.5 4.5v2", accent: true, shape: "solid" },
    { d: "M3.5 11.5L3.5 18.5Q3.5 20.5 5.5 20.5L18.5 20.5Q20.5 20.5 20.5 18.5L20.5 11.5", shape: "solid" },
    { d: "M3.5 11.5L9.5 11.5", shape: "cut" },
    { d: "M14.5 11.5L20.5 11.5", shape: "cut" },
    { d: "M11.5 9.5H12.5a1.25 1.25 0 0 1 1.25 1.25V13.25a1.25 1.25 0 0 1 -1.25 1.25H11.5a1.25 1.25 0 0 1 -1.25 -1.25V10.75a1.25 1.25 0 0 1 1.25 -1.25Z", shape: "cut" },
  ],
});
