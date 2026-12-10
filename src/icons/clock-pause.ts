import { createIcon } from "../core/createIcon";

export const ClockPauseIcon = /* @__PURE__ */ createIcon({
  name: "clock-pause",
  category: "status",
  accent: "pulse",
  nodes: [
    { d: "M13.24 19.82A8.5 8.5 0 1 1 19.82 13.24" },
    { d: "M11.5 7L11.5 10.5Q11.5 11.5 12.36 12.01L14 13" },
    { d: "M15.75 15L15.75 20.5", accent: true },
    { d: "M19.25 15L19.25 20.5", accent: true },
  ],
});
