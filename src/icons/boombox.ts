import { createIcon } from "../core/createIcon";

export const BoomboxIcon = /* @__PURE__ */ createIcon({
  name: "boombox",
  category: "music",
  accent: "pulse",
  nodes: [
    { d: "M6.5 8L6.5 5.7Q6.5 4.5 7.7 4.5L16.3 4.5Q17.5 4.5 17.5 5.7L17.5 8" },
    { d: "M5 8H19a2.5 2.5 0 0 1 2.5 2.5V17.5a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V10.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M7.75 12a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "cut" },
    { d: "M16.25 12a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "cut" },
  ],
});
