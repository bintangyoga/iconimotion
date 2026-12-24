import { createIcon } from "../core/createIcon";

export const BellyBandIcon = /* @__PURE__ */ createIcon({
  name: "belly-band",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M7.5 2.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M4.5 21.5V12a3 3 0 0 1 6 0v.25c4.25.5 7.5 3 7.5 6 0 1.25-.4 2.4-1.1 3.25", shape: "solid" },
    { d: "M4.5 15c4.25-.25 8.25 0 11.75.75", accent: true, shape: "cut" },
    { d: "M4.5 18.75c4.75-.25 9.25 0 13.25.6", accent: true, shape: "cut" },
  ],
});
