import { createIcon } from "../core/createIcon";

export const ClockXIcon = /* @__PURE__ */ createIcon({
  name: "clock-x",
  category: "status",
  accent: "turn",
  nodes: [
    { d: "M13.24 19.82A8.5 8.5 0 1 1 19.82 13.24" },
    { d: "M11.5 7L11.5 10.5Q11.5 11.5 12.36 12.01L14 13" },
    { d: "M15.5 15.5L19.5 19.5", accent: true },
    { d: "M19.5 15.5L15.5 19.5", accent: true },
  ],
});
