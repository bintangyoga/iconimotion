import { createIcon } from "../core/createIcon";

export const SleepGoalIcon = /* @__PURE__ */ createIcon({
  name: "sleep-goal",
  category: "baby",
  accent: "sway",
  pivot: [15, 9],
  nodes: [
    { d: "M17.4 15.5A6.4 6.4 0 1 1 9 7.1A5.2 5.2 0 0 0 17.4 15.5Z", shape: "solid" },
    { d: "M15 3L15 9", accent: true },
    { d: "M15 3h4.5l-1.25 1.5 1.25 1.5H15", accent: true, shape: "solid" },
  ],
});
