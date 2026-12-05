import { createIcon } from "../core/createIcon";

export const ChalkboardIcon = /* @__PURE__ */ createIcon({
  name: "chalkboard",
  category: "education",
  accent: "redraw",
  nodes: [
    { d: "M5 4H19a2 2 0 0 1 2 2V14a2 2 0 0 1 -2 2H5a2 2 0 0 1 -2 -2V6a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M7 16L5.5 20.5" },
    { d: "M17 16L18.5 20.5" },
    { d: "M7 12.5L9.12 9.96Q9.5 9.5 9.92 9.92L11.08 11.08Q11.5 11.5 11.86 11.02L14.14 7.98Q14.5 7.5 14.97 7.87L17 9.5", accent: true, shape: "cut" },
  ],
});
