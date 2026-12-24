import { createIcon } from "../core/createIcon";

export const PottyTimeIcon = /* @__PURE__ */ createIcon({
  name: "potty-time",
  category: "baby",
  accent: "hand",
  pivot: [17, 16.75],
  nodes: [
    { d: "M3.14 7.51L14.36 7.51L14.36 7.84A3.63 3.63 0 0 1 11.72 11.34L12.38 14.11L5.12 14.11L5.78 11.34A3.63 3.63 0 0 1 3.14 7.84Z", shape: "solid" },
    { d: "M11.06 7.51L11.06 4.87A1.65 1.65 0 0 1 12.71 3.22L13.37 3.22" },
    { d: "M17 12.75a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", shape: "solid" },
    { d: "M17 14.75L17 16.25Q17 16.75 17.41 17.04L18.4 17.75", accent: true, shape: "cut" },
  ],
});
