import { createIcon } from "../core/createIcon";

export const RunningShoeIcon = /* @__PURE__ */ createIcon({
  name: "running-shoe",
  category: "clothing",
  accent: "nudge-right",
  nodes: [
    { d: "M7 7.5h2.75l2.25 3 5.75 2.25a3.75 3.75 0 0 1 2.75 3.6v.65a1.5 1.5 0 0 1-1.5 1.5H8.5A1.5 1.5 0 0 1 7 17Z", shape: "solid" },
    { d: "M7 15.75L20.25 15.75", shape: "cut" },
    { d: "M9.75 13.5c2.25.25 4.25-.25 6-1.5", shape: "cut" },
    { d: "M2.5 10.5L4.5 10.5", accent: true },
    { d: "M2.5 14L4.5 14", accent: true },
  ],
});
