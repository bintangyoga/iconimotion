import { createIcon } from "../core/createIcon";

export const SlidersIcon = /* @__PURE__ */ createIcon({
  name: "sliders",
  category: "actions",
  accent: "nudge-left",
  amplitude: 0.7,
  nodes: [
    { d: "M4 8L11.5 8" },
    { d: "M16.5 8L20 8" },
    { d: "M14 5.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "solid" },
    { d: "M4 16L7.5 16" },
    { d: "M12.5 16L20 16" },
    { d: "M10 13.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "solid" },
  ],
});
