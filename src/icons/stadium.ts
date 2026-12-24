import { createIcon } from "../core/createIcon";

export const StadiumIcon = /* @__PURE__ */ createIcon({
  name: "stadium",
  category: "sports",
  accent: "redraw",
  nodes: [
    { d: "M12 5.5a9 3.5 0 1 1 0 7a9 3.5 0 1 1 0 -7", shape: "inset" },
    { d: "M3 9v6.5c0 1.9 4 3.5 9 3.5s9-1.6 9-3.5V9", shape: "solid" },
    { d: "M12 7.75a4.5 1.25 0 1 1 0 2.5a4.5 1.25 0 1 1 0 -2.5", accent: true, shape: "cut" },
  ],
});
