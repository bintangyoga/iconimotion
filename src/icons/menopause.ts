import { createIcon } from "../core/createIcon";

export const MenopauseIcon = /* @__PURE__ */ createIcon({
  name: "menopause",
  category: "women",
  accent: "hand",
  pivot: [12, 8.75],
  nodes: [
    { d: "M12 3.5a5.25 5.25 0 1 1 0 10.5a5.25 5.25 0 1 1 0 -10.5", shape: "solid" },
    { d: "M12 14L12 21" },
    { d: "M9 18L15 18" },
    { d: "M12 5.75L12 8.35Q12 8.75 12.34 8.96L14 10", accent: true, shape: "cut" },
  ],
});
