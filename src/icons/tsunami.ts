import { createIcon } from "../core/createIcon";

export const TsunamiIcon = /* @__PURE__ */ createIcon({
  name: "tsunami",
  category: "weather",
  accent: "nudge-right",
  nodes: [
    { d: "M3.5 19.5C4 11 8.5 4.5 14.5 4.5a5 5 0 0 1 5 5c0 2-1.5 3.5-3.5 3.5a2.5 2.5 0 0 1-2.5-2.5", accent: true },
    { d: "M9 19.5c.4-3.8 2-6.8 4.5-8.5", accent: true },
    { d: "M3 19.5L21 19.5" },
  ],
});
