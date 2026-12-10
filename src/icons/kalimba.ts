import { createIcon } from "../core/createIcon";

export const KalimbaIcon = /* @__PURE__ */ createIcon({
  name: "kalimba",
  category: "music",
  accent: "pulse",
  nodes: [
    { d: "M8.5 3.5H15.5a4.5 4.5 0 0 1 4.5 4.5V16a4.5 4.5 0 0 1 -4.5 4.5H8.5a4.5 4.5 0 0 1 -4.5 -4.5V8a4.5 4.5 0 0 1 4.5 -4.5Z", shape: "solid" },
    { d: "M6.5 7.5L17.5 7.5", shape: "cut" },
    { d: "M7.5 7.5L7.5 13", accent: true, shape: "cut" },
    { d: "M10.5 7.5L10.5 16.5", accent: true, shape: "cut" },
    { d: "M13.5 7.5L13.5 16.5", accent: true, shape: "cut" },
    { d: "M16.5 7.5L16.5 13", accent: true, shape: "cut" },
  ],
});
