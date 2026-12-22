import { createIcon } from "../core/createIcon";

export const PharmacyIcon = /* @__PURE__ */ createIcon({
  name: "pharmacy",
  category: "health",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M3.5 9L4.68 5.45Q5 4.5 6 4.5L18 4.5Q19 4.5 19.32 5.45L20.5 9" },
    { d: "M3.5 9a2.83 2.83 0 0 0 5.67 0 2.83 2.83 0 0 0 5.66 0 2.83 2.83 0 0 0 5.67 0", shape: "solid" },
    { d: "M5 12L5 18Q5 20 7 20L17 20Q19 20 19 18L19 12", shape: "solid" },
    { d: "M12 14L12 18", accent: true, shape: "cut" },
    { d: "M10 16L14 16", accent: true, shape: "cut" },
  ],
});
