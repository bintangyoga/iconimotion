import { createIcon } from "../core/createIcon";

export const BrushIcon = /* @__PURE__ */ createIcon({
  name: "brush",
  category: "design",
  accent: "swing",
  nodes: [
    { d: "M12 2.5H12a1.5 1.5 0 0 1 1.5 1.5V8a1.5 1.5 0 0 1 -1.5 1.5H12a1.5 1.5 0 0 1 -1.5 -1.5V4a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M8 9.5H16a1 1 0 0 1 1 1V12a1 1 0 0 1 -1 1H8a1 1 0 0 1 -1 -1V10.5a1 1 0 0 1 1 -1Z", shape: "solid" },
    { d: "M8 13v5a2.5 2.5 0 0 0 2.5 2.5h3a2.5 2.5 0 0 0 2.5-2.5v-5", accent: true, shape: "solid" },
    { d: "M10.75 15.5L10.75 20.5", accent: true, shape: "cut" },
    { d: "M13.25 15.5L13.25 20.5", accent: true, shape: "cut" },
  ],
});
