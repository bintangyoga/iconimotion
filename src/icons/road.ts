import { createIcon } from "../core/createIcon";

export const RoadIcon = /* @__PURE__ */ createIcon({
  name: "road",
  category: "travel",
  accent: "nudge-up",
  nodes: [
    { d: "M3.5 20.5L9 3.5" },
    { d: "M20.5 20.5L15 3.5" },
    { d: "M12 4L12 6.5", accent: true },
    { d: "M12 10L12 13", accent: true },
    { d: "M12 16.5L12 20", accent: true },
  ],
});
