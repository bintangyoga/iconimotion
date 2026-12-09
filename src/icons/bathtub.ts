import { createIcon } from "../core/createIcon";

export const BathtubIcon = /* @__PURE__ */ createIcon({
  name: "bathtub",
  category: "household",
  accent: "bounce",
  nodes: [
    { d: "M3 12h18v2.5a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5Z", shape: "solid" },
    { d: "M5.5 12V6a2.5 2.5 0 0 1 5 0v.5" },
    { d: "M6.5 19.2L5.5 21" },
    { d: "M17.5 19.2L18.5 21" },
    { d: "M15 7a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "solid" },
    { d: "M18.5 4.5a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", accent: true, shape: "solid" },
  ],
});
