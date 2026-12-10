import { createIcon } from "../core/createIcon";

export const TruckCheckIcon = /* @__PURE__ */ createIcon({
  name: "truck-check",
  category: "commerce",
  accent: "redraw",
  nodes: [
    { d: "M14 16.5V7.5a2 2 0 0 0-2-2H4.5a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2", shape: "solid" },
    { d: "M14 9L16.3 9Q17.5 9 18.35 9.85L20.15 11.65Q21 12.5 21 13.7L21 15.38Q21 16.5 19.88 16.5L18.75 16.5", shape: "solid" },
    { d: "M8.75 16.5L14.75 16.5", shape: "cut" },
    { d: "M6.75 14.75a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M16.75 14.75a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M5.5 11L6.93 12.43Q7.5 13 8.05 12.42L11 9.25", accent: true, shape: "cut" },
  ],
});
