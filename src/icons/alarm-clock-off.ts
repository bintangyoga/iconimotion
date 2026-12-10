import { createIcon } from "../core/createIcon";

export const AlarmClockOffIcon = /* @__PURE__ */ createIcon({
  name: "alarm-clock-off",
  category: "status",
  accent: "redraw",
  nodes: [
    { d: "M12 5.5a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M6.75 18.75L5 20.5" },
    { d: "M17.25 18.75L19 20.5" },
    { d: "M3 6L6 3" },
    { d: "M21 6L18 3" },
    { d: "M4.5 5L19.5 20", accent: true, shape: "cut" },
  ],
});
