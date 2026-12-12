import { createIcon } from "../core/createIcon";

export const NoRawMeatIcon = /* @__PURE__ */ createIcon({
  name: "no-raw-meat",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12.88 8.06A4.42 3.4 45 1 1 8.06 12.88A4.42 3.4 45 1 1 12.88 8.06", shape: "cut" },
    { d: "M13.09 13.09L15.13 15.13", shape: "cut" },
    { d: "M16.42 13.7A1.02 1.02 0 1 1 16.42 15.74A1.02 1.02 0 1 1 16.42 13.7", shape: "cut" },
    { d: "M14.72 15.4A1.02 1.02 0 1 1 14.72 17.44A1.02 1.02 0 1 1 14.72 15.4", shape: "cut" },
    { d: "M5.64 5.64L18.36 18.36", accent: true, shape: "cut" },
  ],
});
