import { createIcon } from "../core/createIcon";

export const AlarmClockIcon = /* @__PURE__ */ createIcon({
  name: "alarm-clock",
  category: "status",
  accent: "wiggle",
  nodes: [
    { d: "M12 5.5a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M12 9.5L12 12Q12 13 12.86 13.51L14.5 14.5", shape: "cut" },
    { d: "M6.75 18.75L5 20.5" },
    { d: "M17.25 18.75L19 20.5" },
    { d: "M3 6L6 3", accent: true },
    { d: "M21 6L18 3", accent: true },
  ],
});
