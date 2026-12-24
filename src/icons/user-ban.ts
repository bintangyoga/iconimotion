import { createIcon } from "../core/createIcon";

export const UserBanIcon = /* @__PURE__ */ createIcon({
  name: "user-ban",
  category: "people",
  accent: "pulse",
  amplitude: 2.5,
  nodes: [
    { d: "M3.5 20A6.5 6.5 0 0 1 12.54 14.02" },
    { d: "M10 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M17.5 14a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M15.1 15.1L19.9 19.9", accent: true, shape: "cut" },
  ],
});
