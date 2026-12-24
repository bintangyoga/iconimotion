import { createIcon } from "../core/createIcon";

export const UserClockIcon = /* @__PURE__ */ createIcon({
  name: "user-clock",
  category: "people",
  accent: "hand",
  pivot: [17.5, 17.5],
  nodes: [
    { d: "M3.5 20A6.5 6.5 0 0 1 12.54 14.02" },
    { d: "M10 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M17.5 13.75a3.75 3.75 0 1 1 0 7.5a3.75 3.75 0 1 1 0 -7.5", shape: "solid" },
    { d: "M17.5 15.6L17.5 17Q17.5 17.5 17.92 17.77L18.9 18.4", accent: true, shape: "cut" },
  ],
});
