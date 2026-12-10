import { createIcon } from "../core/createIcon";

export const ScrollTextIcon = /* @__PURE__ */ createIcon({
  name: "scroll-text",
  category: "text",
  accent: "lift",
  nodes: [
    { d: "M5.25 3.5H18.75a1.75 1.75 0 0 1 1.75 1.75V5.25a1.75 1.75 0 0 1 -1.75 1.75H5.25a1.75 1.75 0 0 1 -1.75 -1.75V5.25a1.75 1.75 0 0 1 1.75 -1.75Z", shape: "solid" },
    { d: "M5.25 17H18.75a1.75 1.75 0 0 1 1.75 1.75V18.75a1.75 1.75 0 0 1 -1.75 1.75H5.25a1.75 1.75 0 0 1 -1.75 -1.75V18.75a1.75 1.75 0 0 1 1.75 -1.75Z", shape: "solid" },
    { d: "M5.5 7L5.5 17" },
    { d: "M18.5 7L18.5 17" },
    { d: "M8.5 10.25L15.5 10.25", accent: true },
    { d: "M8.5 13.75L13 13.75", accent: true },
  ],
});
