import { createIcon } from "../core/createIcon";

export const OwlIcon = /* @__PURE__ */ createIcon({
  name: "owl",
  category: "nature",
  accent: "blink",
  nodes: [
    { d: "M6 4l3.5 2.5h5L18 4v10a6 6 0 0 1-12 0Z", shape: "solid" },
    { d: "M11 13L11.78 14.17Q12 14.5 12.22 14.17L13 13", shape: "cut" },
    { d: "M9.25 8.25a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "cut" },
    { d: "M14.75 8.25a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "cut" },
  ],
});
