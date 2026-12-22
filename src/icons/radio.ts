import { createIcon } from "../core/createIcon";

export const RadioIcon = /* @__PURE__ */ createIcon({
  name: "radio",
  category: "music",
  accent: "tilt",
  pivot: [7, 8.5],
  nodes: [
    { d: "M5.5 8.5H18.5a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V11a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M8.5 11.75a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "cut" },
    { d: "M14 12.5L17.5 12.5", shape: "cut" },
    { d: "M14 16.5L17.5 16.5", shape: "cut" },
    { d: "M7 8.5L16.5 3.5", accent: true },
  ],
});
