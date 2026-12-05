import { createIcon } from "../core/createIcon";

export const MushroomIcon = /* @__PURE__ */ createIcon({
  name: "mushroom",
  category: "nature",
  accent: "pop",
  nodes: [
    { d: "M3.5 12a8.5 7.5 0 0 1 17 0Z", accent: true, shape: "solid" },
    { d: "M8.5 7.8a1.2 1.2 0 1 1 0 2.4a1.2 1.2 0 1 1 0 -2.4", accent: true, shape: "hole" },
    { d: "M13.5 6.3a1.2 1.2 0 1 1 0 2.4a1.2 1.2 0 1 1 0 -2.4", accent: true, shape: "hole" },
    { d: "M16 9.6a0.9 0.9 0 1 1 0 1.8a0.9 0.9 0 1 1 0 -1.8", accent: true, shape: "hole" },
    { d: "M9 12v6.5a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2V12" },
  ],
});
