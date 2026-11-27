import { createIcon } from "../core/createIcon";

export const StoreIcon = /* @__PURE__ */ createIcon({
  name: "store",
  category: "commerce",
  accent: "lift",
  nodes: [
    { d: "M3.5 9L4.68 5.45Q5 4.5 6 4.5L18 4.5Q19 4.5 19.32 5.45L20.5 9", accent: true },
    { d: "M3.5 9a2.83 2.83 0 0 0 5.67 0 2.83 2.83 0 0 0 5.66 0 2.83 2.83 0 0 0 5.67 0", accent: true, shape: "solid" },
    { d: "M5 12L5 18Q5 20 7 20L17 20Q19 20 19 18L19 12", shape: "solid" },
    { d: "M10 20L10 16.5Q10 15.5 11 15.5L13 15.5Q14 15.5 14 16.5L14 20", shape: "cut" },
  ],
});
