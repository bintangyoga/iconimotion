import { createIcon } from "../core/createIcon";

export const ContractionTimerIcon = /* @__PURE__ */ createIcon({
  name: "contraction-timer",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M10 2.75L14 2.75" },
    { d: "M12 2.75L12 5" },
    { d: "M18.25 6.75L19.5 5.5" },
    { d: "M12 5.25a8 8 0 1 1 0 16a8 8 0 1 1 0 -16", shape: "solid" },
    { d: "M5.5 14.25h1.75c1.5 0 1.75-4 3.25-4s1.5 6 3 6 1.75-2 3.25-2h1.75", accent: true, shape: "cut" },
  ],
});
