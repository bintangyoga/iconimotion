import { createIcon } from "../core/createIcon";

export const LogIcon = /* @__PURE__ */ createIcon({
  name: "log",
  category: "nature",
  accent: "wiggle",
  nodes: [
    { d: "M17.5 7H7A2.5 5 0 0 0 7 17h10.5", shape: "solid" },
    { d: "M17.5 7a2.75 5 0 1 1 0 10a2.75 5 0 1 1 0 -10", accent: true, shape: "solid" },
    { d: "M17.5 9.8a1.1 2.2 0 1 1 0 4.4a1.1 2.2 0 1 1 0 -4.4", accent: true, shape: "cut" },
    { d: "M10 7L8.5 4.5" },
  ],
});
