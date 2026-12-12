import { createIcon } from "../core/createIcon";

export const EarnCoinsIcon = /* @__PURE__ */ createIcon({
  name: "earn-coins",
  category: "marketplace",
  accent: "nudge-up",
  nodes: [
    { d: "M8.5 5.25a6 2.25 0 1 1 0 4.5a6 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M2.5 7.5v9.75c0 1.25 2.7 2.25 6 2.25s6-1 6-2.25V7.5", shape: "solid" },
    { d: "M2.5 10.75c0 1.25 2.7 2.25 6 2.25s6-1 6-2.25", shape: "cut" },
    { d: "M2.5 14c0 1.25 2.7 2.25 6 2.25s6-1 6-2.25", shape: "cut" },
    { d: "M19 20L19 5", accent: true },
    { d: "M16.75 7.25L17.94 6.06Q19 5 20.06 6.06L21.25 7.25", accent: true },
  ],
});
