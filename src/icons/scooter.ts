import { createIcon } from "../core/createIcon";

export const ScooterIcon = /* @__PURE__ */ createIcon({
  name: "scooter",
  category: "travel",
  accent: "nudge-right",
  nodes: [
    { d: "M5.5 16.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M18.5 16.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M7.5 18.5L13.8 18.5Q15 18.5 15.17 17.31L17 4.5" },
    { d: "M14 4.5L19.5 4.5", accent: true },
  ],
});
