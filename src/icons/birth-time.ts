import { createIcon } from "../core/createIcon";

export const BirthTimeIcon = /* @__PURE__ */ createIcon({
  name: "birth-time",
  category: "pregnancy",
  accent: "hand",
  pivot: [12, 12],
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 6.5L12 11.4Q12 12 12.52 12.3L15.5 14", accent: true, shape: "cut" },
    { d: "M7.5 13.45C7.71 14.98 8.52 15.79 10.05 16C8.52 16.21 7.71 17.02 7.5 18.55C7.29 17.02 6.48 16.21 4.95 16C6.48 15.79 7.29 14.98 7.5 13.45Z", shape: "cut" },
  ],
});
