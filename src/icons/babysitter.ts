import { createIcon } from "../core/createIcon";

export const BabysitterIcon = /* @__PURE__ */ createIcon({
  name: "babysitter",
  category: "baby",
  accent: "bounce",
  nodes: [
    { d: "M3 20A6.5 6.5 0 0 1 12.04 14.02" },
    { d: "M9.5 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M17.5 13.5a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", accent: true, shape: "solid" },
    { d: "M17.5 13.5c0-1.2 1.2-1.8 2.2-1.2", accent: true },
    { d: "M16.4 16.5h.01", accent: true, shape: "cut" },
    { d: "M18.6 16.5h.01", accent: true, shape: "cut" },
  ],
});
