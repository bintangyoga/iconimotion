import { createIcon } from "../core/createIcon";

export const TrackingNumberIcon = /* @__PURE__ */ createIcon({
  name: "tracking-number",
  category: "marketplace",
  accent: "redraw",
  nodes: [
    { d: "M5.5 5.5H18.5a3 3 0 0 1 3 3V15.5a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V8.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M7.5 9L6.75 15", shape: "cut" },
    { d: "M10.25 9L9.5 15", shape: "cut" },
    { d: "M5.5 10.75L11 10.75", shape: "cut" },
    { d: "M5.25 13.25L10.75 13.25", shape: "cut" },
    { d: "M14 10.5L18.5 10.5", accent: true, shape: "cut" },
    { d: "M14 13.5L17 13.5", accent: true, shape: "cut" },
  ],
});
