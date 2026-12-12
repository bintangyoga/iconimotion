import { createIcon } from "../core/createIcon";

export const EggSpermIcon = /* @__PURE__ */ createIcon({
  name: "egg-sperm",
  category: "pregnancy",
  accent: "nudge-up-right",
  nodes: [
    { d: "M15 3.5a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0 -11", shape: "solid" },
    { d: "M16.5 6.25a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "cut" },
    { d: "M7.07 15.57A1.38 0.96 -45 1 1 8.43 16.93A1.38 0.96 -45 1 1 7.07 15.57", accent: true, shape: "solid" },
    { d: "M2.5 21.5C2.45 20.46 2.88 20.03 3.93 20.07C4.97 20.12 5.4 19.69 5.35 18.65C5.31 17.6 5.74 17.18 6.78 17.22", accent: true },
  ],
});
