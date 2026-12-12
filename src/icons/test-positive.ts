import { createIcon } from "../core/createIcon";

export const TestPositiveIcon = /* @__PURE__ */ createIcon({
  name: "test-positive",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M10.5 2.5H13.5a3 3 0 0 1 3 3V18.5a3 3 0 0 1 -3 3H10.5a3 3 0 0 1 -3 -3V5.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M11.25 5.75H12.75a1.5 1.5 0 0 1 1.5 1.5V12.25a1.5 1.5 0 0 1 -1.5 1.5H11.25a1.5 1.5 0 0 1 -1.5 -1.5V7.25a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "cut" },
    { d: "M9.75 17.5L14.25 17.5", shape: "cut" },
    { d: "M11.25 8.25L12.75 8.25", accent: true, shape: "cut" },
    { d: "M11.25 11.25L12.75 11.25", accent: true, shape: "cut" },
  ],
});
