import { createIcon } from "../core/createIcon";

export const BarrelIcon = /* @__PURE__ */ createIcon({
  name: "barrel",
  category: "commerce",
  accent: "turn",
  nodes: [
    { d: "M6.5 3.5h11c1.5 2.5 2 5.5 2 8.5s-.5 6-2 8.5h-11C5 18 4.5 15 4.5 12s.5-6 2-8.5Z", shape: "solid" },
    { d: "M5.25 8L18.75 8", accent: true, shape: "cut" },
    { d: "M5.25 16L18.75 16", accent: true, shape: "cut" },
  ],
});
