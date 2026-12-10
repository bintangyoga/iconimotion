import { createIcon } from "../core/createIcon";

export const TuningForkIcon = /* @__PURE__ */ createIcon({
  name: "tuning-fork",
  category: "music",
  accent: "pulse",
  nodes: [
    { d: "M8.5 3.5V10a3.5 3.5 0 0 0 7 0V3.5" },
    { d: "M12 13.5L12 20.5" },
    { d: "M5.5 10.75A7.5 7.5 0 0 1 5.5 3.25", accent: true },
    { d: "M18.5 3.25A7.5 7.5 0 0 1 18.5 10.75", accent: true },
  ],
});
