import { createIcon } from "../core/createIcon";

export const WomenWellnessIcon = /* @__PURE__ */ createIcon({
  name: "women-wellness",
  category: "women",
  accent: "wiggle",
  nodes: [
    { d: "M12 6.25a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0 -9", shape: "solid" },
    { d: "M12 15.25L12 21" },
    { d: "M9 18.5L15 18.5" },
    { d: "M12 6.25L12 4.75", accent: true },
    { d: "M12 4.75C11.25 3.1 9.75 2.4 7.5 2.75c.75 1.65 2.25 2.35 4.5 2Z", accent: true, shape: "solid" },
    { d: "M12 4.75c.75-1.65 2.25-2.35 4.5-2-.75 1.65-2.25 2.35-4.5 2Z", accent: true, shape: "solid" },
  ],
});
