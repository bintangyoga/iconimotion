import { createIcon } from "../core/createIcon";

export const NewbornIcon = /* @__PURE__ */ createIcon({
  name: "newborn",
  category: "baby",
  accent: "wiggle",
  nodes: [
    { d: "M12 4a6.5 8.5 0 1 1 0 17a6.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M12 6.25a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "cut" },
    { d: "M10.9 9.5h.01", shape: "cut" },
    { d: "M13.1 9.5h.01", shape: "cut" },
    { d: "M6.75 14L15.75 19.25", accent: true, shape: "cut" },
    { d: "M17.75 13L11 17.25", accent: true, shape: "cut" },
  ],
});
