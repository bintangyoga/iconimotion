import { createIcon } from "../core/createIcon";

export const BezierCurveIcon = /* @__PURE__ */ createIcon({
  name: "bezier-curve",
  category: "design",
  accent: "tilt",
  nodes: [
    { d: "M4 20.5C4.5 12.5 7.5 8 10.25 7.2" },
    { d: "M20 20.5c-.5-8-3.5-12.5-6.25-13.3" },
    { d: "M11.05 5.25H12.95a0.8 0.8 0 0 1 0.8 0.8V7.95a0.8 0.8 0 0 1 -0.8 0.8H11.05a0.8 0.8 0 0 1 -0.8 -0.8V6.05a0.8 0.8 0 0 1 0.8 -0.8Z", shape: "solid" },
    { d: "M5.5 7L10.25 7", accent: true },
    { d: "M13.75 7L18.5 7", accent: true },
    { d: "M4.25 5.75a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, shape: "solid" },
    { d: "M19.75 5.75a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, shape: "solid" },
  ],
});
