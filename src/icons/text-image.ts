import { createIcon } from "../core/createIcon";

export const TextImageIcon = /* @__PURE__ */ createIcon({
  name: "text-image",
  category: "text",
  accent: "redraw",
  nodes: [
    { d: "M5.5 4H10a2 2 0 0 1 2 2V10.5a2 2 0 0 1 -2 2H5.5a2 2 0 0 1 -2 -2V6a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M4.5 11.5L7.18 8.82Q7.75 8.25 8.32 8.82L11 11.5", shape: "cut" },
    { d: "M15 5L20.5 5", accent: true },
    { d: "M15 8.25L20.5 8.25", accent: true },
    { d: "M15 11.5L20.5 11.5", accent: true },
    { d: "M3.5 15.5L20.5 15.5", accent: true },
    { d: "M3.5 19.5L15 19.5", accent: true },
  ],
});
