import { createIcon } from "../core/createIcon";

export const PetriDishIcon = /* @__PURE__ */ createIcon({
  name: "petri-dish",
  category: "health",
  accent: "pulse",
  nodes: [
    { d: "M12 6.5a8.5 3.5 0 1 1 0 7a8.5 3.5 0 1 1 0 -7", shape: "inset" },
    { d: "M3.5 10v3.5c0 1.9 3.8 3.5 8.5 3.5s8.5-1.6 8.5-3.5V10", shape: "solid" },
    { d: "M9 9.5h.01", accent: true, shape: "cut" },
    { d: "M13 11h.01", accent: true, shape: "cut" },
    { d: "M15 9h.01", accent: true, shape: "cut" },
  ],
});
