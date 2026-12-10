import { createIcon } from "../core/createIcon";

export const BlueprintIcon = /* @__PURE__ */ createIcon({
  name: "blueprint",
  category: "construction",
  accent: "redraw",
  nodes: [
    { d: "M8.5 5H19a2 2 0 0 1 2 2V17a2 2 0 0 1 -2 2H8.5a2 2 0 0 1 -2 -2V7a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M5.5 3.5H5.5a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V6a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M8 6L8 17", shape: "cut" },
    { d: "M11 13.88L11 12.55Q11 11.75 11.59 11.21L13.66 9.29Q14.25 8.75 14.84 9.29L16.91 11.21Q17.5 11.75 17.5 12.55L17.5 15.2Q17.5 16 16.7 16L11.8 16Q11 16 11 15.2Z", accent: true, shape: "cut" },
  ],
});
