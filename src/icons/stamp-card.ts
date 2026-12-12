import { createIcon } from "../core/createIcon";

export const StampCardIcon = /* @__PURE__ */ createIcon({
  name: "stamp-card",
  category: "commerce",
  accent: "pop",
  nodes: [
    { d: "M5 5.5H19a2.5 2.5 0 0 1 2.5 2.5V16a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V8a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M6 9.5L12 9.5", shape: "cut" },
    { d: "M7.5 12.75a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, filled: true, shape: "hole" },
    { d: "M12 12.75a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, filled: true, shape: "hole" },
    { d: "M16.5 12.75a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", shape: "cut" },
  ],
});
