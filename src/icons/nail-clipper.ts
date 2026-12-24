import { createIcon } from "../core/createIcon";

export const NailClipperIcon = /* @__PURE__ */ createIcon({
  name: "nail-clipper",
  category: "baby",
  accent: "tilt",
  pivot: [8.5, 13.5],
  nodes: [
    { d: "M11 13.75L17.26 13.12Q18.5 13 19.24 14.01L19.76 14.74Q20.5 15.75 19.76 16.76L19.24 17.49Q18.5 18.5 17.26 18.38L4.74 17.12Q3.5 17 3.5 15.75L3.5 15.75Q3.5 14.5 4.74 14.38Z", shape: "solid" },
    { d: "M3.5 15.75L9.5 15.75", shape: "cut" },
    { d: "M8.5 13.5L8.5 11.5Q8.5 10.5 9.42 10.11L18 6.5", accent: true },
    { d: "M19.5 4.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "solid" },
  ],
});
