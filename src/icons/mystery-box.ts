import { createIcon } from "../core/createIcon";

export const MysteryBoxIcon = /* @__PURE__ */ createIcon({
  name: "mystery-box",
  category: "marketplace",
  accent: "lid",
  nodes: [
    { d: "M5 4H19a1.5 1.5 0 0 1 1.5 1.5V7a1.5 1.5 0 0 1 -1.5 1.5H5a1.5 1.5 0 0 1 -1.5 -1.5V5.5a1.5 1.5 0 0 1 1.5 -1.5Z", accent: true, shape: "solid" },
    { d: "M5 8.5L5 18.5Q5 20.5 7 20.5L17 20.5Q19 20.5 19 18.5L19 8.5", shape: "solid" },
    { d: "M10 12.75a2 2 0 1 1 2.8 1.8c-.5.2-.8.7-.8 1.2v.5", shape: "cut" },
    { d: "M12 18.5h.01", shape: "cut" },
  ],
});
