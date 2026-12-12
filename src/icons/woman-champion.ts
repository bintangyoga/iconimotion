import { createIcon } from "../core/createIcon";

export const WomanChampionIcon = /* @__PURE__ */ createIcon({
  name: "woman-champion",
  category: "women",
  accent: "swing",
  nodes: [
    { d: "M12 3.25a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "solid" },
    { d: "M12 2.5a1.6 0.75 0 1 1 0 1.5a1.6 0.75 0 1 1 0 -1.5", filled: true, shape: "solid" },
    { d: "M4.5 21a7.5 7.5 0 0 1 15 0" },
    { d: "M9.5 13.9L11.6 16.3Q12 16.75 12.4 16.3L14.5 13.9", accent: true },
    { d: "M12 16.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", accent: true, shape: "solid" },
  ],
});
