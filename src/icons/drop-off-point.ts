import { createIcon } from "../core/createIcon";

export const DropOffPointIcon = /* @__PURE__ */ createIcon({
  name: "drop-off-point",
  category: "marketplace",
  accent: "nudge-down",
  nodes: [
    { d: "M8.5 2.5H15.5a1.5 1.5 0 0 1 1.5 1.5V9a1.5 1.5 0 0 1 -1.5 1.5H8.5a1.5 1.5 0 0 1 -1.5 -1.5V4a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M7 5L17 5", shape: "cut" },
    { d: "M12 2.5L12 5", shape: "cut" },
    { d: "M12 12.5L12 17", accent: true },
    { d: "M10 15L11 16Q12 17 13 16L14 15", accent: true },
    { d: "M12 17a7.5 2.25 0 1 1 0 4.5a7.5 2.25 0 1 1 0 -4.5", shape: "solid" },
  ],
});
