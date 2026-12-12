import { createIcon } from "../core/createIcon";

export const SizeMelonIcon = /* @__PURE__ */ createIcon({
  name: "size-melon",
  category: "pregnancy",
  accent: "pulse",
  nodes: [
    { d: "M12 3.5a6.25 6.25 0 1 1 0 12.5a6.25 6.25 0 1 1 0 -12.5", shape: "solid" },
    { d: "M12 3.5c-2 3.6-2 8.9 0 12.5", accent: true, shape: "cut" },
    { d: "M12 3.5c2 3.6 2 8.9 0 12.5", accent: true, shape: "cut" },
    { d: "M5.5 19.5L18.5 19.5" },
    { d: "M5.5 18L5.5 21" },
    { d: "M18.5 18L18.5 21" },
  ],
});
