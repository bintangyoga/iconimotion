import { createIcon } from "../core/createIcon";

export const NurseIcon = /* @__PURE__ */ createIcon({
  name: "nurse",
  category: "health",
  accent: "lift",
  nodes: [
    { d: "M12 6.75a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "solid" },
    { d: "M4.5 21v-.5a6 6 0 0 1 6-6h3a6 6 0 0 1 6 6v.5Z", shape: "solid" },
    { d: "M12 16.25L12 19.25", shape: "cut" },
    { d: "M10.5 17.75L13.5 17.75", shape: "cut" },
    { d: "M8.88 4.62L9.07 3.78Q9.25 3 10.05 3L13.95 3Q14.75 3 14.93 3.78L15.32 5.47Q15.5 6.25 14.7 6.25L9.3 6.25Q8.5 6.25 8.68 5.47Z", accent: true, shape: "solid" },
  ],
});
