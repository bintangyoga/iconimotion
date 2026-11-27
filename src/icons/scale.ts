import { createIcon } from "../core/createIcon";

export const ScaleIcon = /* @__PURE__ */ createIcon({
  name: "scale",
  category: "finance",
  accent: "swing",
  nodes: [
    { d: "M12 4.5L12 20" },
    { d: "M8 20L16 20" },
    { d: "M4.5 7L19.5 7", accent: true },
    { d: "M2.5 14L4.26 8.26Q4.5 7.5 4.74 8.26L6.5 14", accent: true },
    { d: "M2.5 14h4a2 2 0 0 1-4 0Z", accent: true, shape: "solid" },
    { d: "M17.5 14L19.26 8.26Q19.5 7.5 19.74 8.26L21.5 14", accent: true },
    { d: "M17.5 14h4a2 2 0 0 1-4 0Z", accent: true, shape: "solid" },
  ],
});
