import { createIcon } from "../core/createIcon";

export const TimerOffIcon = /* @__PURE__ */ createIcon({
  name: "timer-off",
  category: "status",
  accent: "redraw",
  nodes: [
    { d: "M12 6a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M10 2.75L14 2.75" },
    { d: "M12 2.75L12 6" },
    { d: "M12 9.5L12 12", shape: "cut" },
    { d: "M4.5 5.5L19.5 20.5", accent: true, shape: "cut" },
  ],
});
