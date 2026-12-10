import { createIcon } from "../core/createIcon";

export const BeeIcon = /* @__PURE__ */ createIcon({
  name: "bee",
  category: "nature",
  accent: "wiggle",
  nodes: [
    { d: "M12.5 10a6.5 4.5 0 1 1 0 9a6.5 4.5 0 1 1 0 -9", shape: "solid" },
    { d: "M11 10.8L11 18.2", shape: "cut" },
    { d: "M14 10.8L14 18.2", shape: "cut" },
    { d: "M8.25 13.5h.01", shape: "cut" },
    { d: "M19 14.5L21 14.5" },
    { d: "M7 11.2C6 9.6 4.6 8.8 3 8.8" },
    { d: "M9.13 4.3A2.25 3.25 -25 1 1 11.87 10.2A2.25 3.25 -25 1 1 9.13 4.3", accent: true, shape: "solid" },
    { d: "M16.37 4.3A2.25 3.25 25 1 1 13.63 10.2A2.25 3.25 25 1 1 16.37 4.3", accent: true, shape: "solid" },
  ],
});
