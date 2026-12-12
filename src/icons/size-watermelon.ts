import { createIcon } from "../core/createIcon";

export const SizeWatermelonIcon = /* @__PURE__ */ createIcon({
  name: "size-watermelon",
  category: "pregnancy",
  accent: "pulse",
  nodes: [
    { d: "M12 4.5a8 5.5 0 1 1 0 11a8 5.5 0 1 1 0 -11", shape: "solid" },
    { d: "M8.5 5.25c-1 3-1 6.5 0 9.5", accent: true, shape: "cut" },
    { d: "M12 4.5c-.8 3.6-.8 7.4 0 11", accent: true, shape: "cut" },
    { d: "M15.5 5.25c1 3 1 6.5 0 9.5", accent: true, shape: "cut" },
    { d: "M4 19.5L20 19.5" },
    { d: "M4 18L4 21" },
    { d: "M20 18L20 21" },
  ],
});
