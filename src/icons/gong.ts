import { createIcon } from "../core/createIcon";

export const GongIcon = /* @__PURE__ */ createIcon({
  name: "gong",
  category: "music",
  accent: "swing",
  nodes: [
    { d: "M4 21L4 5Q4 3.5 5.5 3.5L18.5 3.5Q20 3.5 20 5L20 21" },
    { d: "M12 3.5L12 7", accent: true },
    { d: "M12 7a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0 -11", accent: true, shape: "solid" },
    { d: "M12 12.5h.01", accent: true, shape: "cut" },
  ],
});
