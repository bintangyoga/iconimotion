import { createIcon } from "../core/createIcon";

export const BumpProgressIcon = /* @__PURE__ */ createIcon({
  name: "bump-progress",
  category: "pregnancy",
  accent: "pulse",
  nodes: [
    { d: "M7.5 2.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M4.5 21.5V12a3 3 0 0 1 6 0v.25c2 .75 3.25 2.5 3.25 4.75 0 1.75-.5 3.25-1.5 4.5", shape: "solid" },
    { d: "M13.85 11.36A7 7 0 0 1 16.2 13.07", accent: true },
    { d: "M17.49 15.13A7 7 0 0 1 18 17.99", accent: true },
    { d: "M17.58 20.14A7 7 0 0 1 17 21.36", accent: true },
  ],
});
