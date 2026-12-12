import { createIcon } from "../core/createIcon";

export const PasteurizedMilkIcon = /* @__PURE__ */ createIcon({
  name: "pasteurized-milk",
  category: "pregnancy",
  accent: "pop",
  nodes: [
    { d: "M6 3.5h5v2.25l1.5 3V19a1.5 1.5 0 0 1-1.5 1.5H6A1.5 1.5 0 0 1 4.5 19V8.75L6 5.75Z", shape: "solid" },
    { d: "M4.5 11L12.5 11", shape: "cut" },
    { d: "M17.5 12.75a3.75 3.75 0 1 1 0 7.5a3.75 3.75 0 1 1 0 -7.5", accent: true, shape: "solid" },
    { d: "M15.75 16.5L16.72 17.47Q17 17.75 17.27 17.45L19.25 15.25", accent: true, shape: "cut" },
  ],
});
