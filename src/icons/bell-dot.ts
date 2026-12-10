import { createIcon } from "../core/createIcon";

export const BellDotIcon = /* @__PURE__ */ createIcon({
  name: "bell-dot",
  category: "communication",
  accent: "swing",
  nodes: [
    { d: "M12 3.5L12 5" },
    { d: "M18 10.5v5l1.2 1.6a.6.6 0 0 1-.5 1H5.3a.6.6 0 0 1-.5-1L6 15.5V11A6 6 0 0 1 13.04 5.09", shape: "solid" },
    { d: "M10 20.5a2 2 0 0 0 4 0" },
    { d: "M18.5 3.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, filled: true, shape: "solid" },
  ],
});
