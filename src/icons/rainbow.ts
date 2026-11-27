import { createIcon } from "../core/createIcon";

export const RainbowIcon = /* @__PURE__ */ createIcon({
  name: "rainbow",
  category: "weather",
  accent: "redraw",
  nodes: [
    { d: "M3 18A9 9 0 0 1 21 18", accent: true },
    { d: "M6 18A6 6 0 0 1 18 18", accent: true },
    { d: "M9 18A3 3 0 0 1 15 18", accent: true },
  ],
});
