import { createIcon } from "../core/createIcon";

export const PlushBunnyIcon = /* @__PURE__ */ createIcon({
  name: "plush-bunny",
  category: "baby",
  accent: "wiggle",
  nodes: [
    { d: "M12 9.5a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0 -11", shape: "solid" },
    { d: "M10 14.5h.01", shape: "cut" },
    { d: "M14 14.5h.01", shape: "cut" },
    { d: "M11.25 17L12.75 17", shape: "cut" },
    { d: "M9.5 2.25a1.75 3.75 0 1 1 0 7.5a1.75 3.75 0 1 1 0 -7.5", accent: true, shape: "solid" },
    { d: "M14.5 2.25a1.75 3.75 0 1 1 0 7.5a1.75 3.75 0 1 1 0 -7.5", accent: true, shape: "solid" },
  ],
});
