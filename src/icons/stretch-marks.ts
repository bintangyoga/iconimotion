import { createIcon } from "../core/createIcon";

export const StretchMarksIcon = /* @__PURE__ */ createIcon({
  name: "stretch-marks",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M7.5 2.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M4.5 21.5V12a3 3 0 0 1 6 0v.25c4.25.5 7.5 3 7.5 6 0 1.25-.4 2.4-1.1 3.25", shape: "solid" },
    { d: "M11.25 15.75c.75-.6 1.5-.6 2.25 0s1.5.6 2.25 0", accent: true, shape: "cut" },
    { d: "M11.75 18.75c.75-.6 1.5-.6 2.25 0s1.5.6 2.25 0", accent: true, shape: "cut" },
  ],
});
