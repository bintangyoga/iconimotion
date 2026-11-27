import { createIcon } from "../core/createIcon";

export const TimerIcon = /* @__PURE__ */ createIcon({
  name: "timer",
  category: "status",
  accent: "hand",
  nodes: [
    { d: "M12 6a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M10 2.75L14 2.75" },
    { d: "M12 2.75L12 6" },
    { d: "M12 9.5L12 13.5", accent: true, shape: "cut" },
  ],
});
