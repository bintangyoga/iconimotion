import { createIcon } from "../core/createIcon";

export const NoHotTubIcon = /* @__PURE__ */ createIcon({
  name: "no-hot-tub",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M6.42 12.5L17.58 12.5L17.58 14.05A3.1 3.1 0 0 1 14.48 17.15L9.52 17.15A3.1 3.1 0 0 1 6.42 14.05Z", shape: "cut" },
    { d: "M7.97 12.5L7.97 8.78A1.55 1.55 0 0 1 11.07 8.78L11.07 9.09", shape: "cut" },
    { d: "M8.59 16.96L7.97 18.08", shape: "cut" },
    { d: "M15.41 16.96L16.03 18.08", shape: "cut" },
    { d: "M9.5 9.5c-.7-.8.7-1.4 0-2.5", shape: "cut" },
    { d: "M14.5 9.5c-.7-.8.7-1.4 0-2.5", shape: "cut" },
    { d: "M5.64 5.64L18.36 18.36", accent: true, shape: "cut" },
  ],
});
