import { createIcon } from "../core/createIcon";

export const PmsIcon = /* @__PURE__ */ createIcon({
  name: "pms",
  category: "women",
  accent: "wiggle",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M7.75 8.5L10.25 9.75", accent: true, shape: "cut" },
    { d: "M16.25 8.5L13.75 9.75", accent: true, shape: "cut" },
    { d: "M9.25 12h.01", shape: "cut" },
    { d: "M14.75 12h.01", shape: "cut" },
    { d: "M8.75 16.5c1-.9 1.6-.9 2.2 0s1.2.9 2.1 0 1.6-.9 2.2 0", shape: "cut" },
  ],
});
