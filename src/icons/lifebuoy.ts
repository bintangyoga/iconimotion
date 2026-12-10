import { createIcon } from "../core/createIcon";

export const LifebuoyIcon = /* @__PURE__ */ createIcon({
  name: "lifebuoy",
  category: "travel",
  accent: "spin",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M12 8.25a3.75 3.75 0 1 1 0 7.5a3.75 3.75 0 1 1 0 -7.5", shape: "hole" },
    { d: "M18.01 5.99L14.65 9.35", accent: true, shape: "cut" },
    { d: "M18.01 18.01L14.65 14.65", accent: true, shape: "cut" },
    { d: "M5.99 18.01L9.35 14.65", accent: true, shape: "cut" },
    { d: "M5.99 5.99L9.35 9.35", accent: true, shape: "cut" },
  ],
});
