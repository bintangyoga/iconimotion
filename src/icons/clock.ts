import { createIcon } from "../core/createIcon";

export const ClockIcon = /* @__PURE__ */ createIcon({
  name: "clock",
  category: "status",
  accent: "spin",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 7L12 11Q12 12 12.87 12.5L15.5 14", accent: true, shape: "cut" },
  ],
});
