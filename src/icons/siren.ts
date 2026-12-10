import { createIcon } from "../core/createIcon";

export const SirenIcon = /* @__PURE__ */ createIcon({
  name: "siren",
  category: "security",
  accent: "pulse",
  nodes: [
    { d: "M7 18v-5.5a5 5 0 0 1 10 0V18", shape: "solid" },
    { d: "M12 13L12 18", shape: "cut" },
    { d: "M5.7 18H18.3a1.2 1.2 0 0 1 1.2 1.2V19.8a1.2 1.2 0 0 1 -1.2 1.2H5.7a1.2 1.2 0 0 1 -1.2 -1.2V19.2a1.2 1.2 0 0 1 1.2 -1.2Z", shape: "solid" },
    { d: "M4.75 12.5L3.25 12.5", accent: true },
    { d: "M6.87 7.37L5.81 6.31", accent: true },
    { d: "M12 5.25L12 3.75", accent: true },
    { d: "M17.13 7.37L18.19 6.31", accent: true },
    { d: "M19.25 12.5L20.75 12.5", accent: true },
  ],
});
