import { createIcon } from "../core/createIcon";

export const TextImageIcon = /* @__PURE__ */ createIcon({
  name: "text-image",
  category: "text",
  accent: "redraw",
  nodes: [
    { d: "M5.5 4H10a2 2 0 0 1 2 2V10a2 2 0 0 1 -2 2H5.5a2 2 0 0 1 -2 -2V6a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M5 12L7.71 9.09Q8.25 8.5 8.87 9L12 11.5", shape: "cut" },
    { d: "M15.5 5.5L20.5 5.5", accent: true },
    { d: "M15.5 10.5L20.5 10.5", accent: true },
    { d: "M3.5 15.5L20.5 15.5", accent: true },
    { d: "M3.5 19.5L14 19.5", accent: true },
  ],
});
