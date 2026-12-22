import { createIcon } from "../core/createIcon";

export const WardrobeIcon = /* @__PURE__ */ createIcon({
  name: "wardrobe",
  category: "household",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M6.5 3H17.5a2 2 0 0 1 2 2V17.5a2 2 0 0 1 -2 2H6.5a2 2 0 0 1 -2 -2V5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M12 3L12 19.5", shape: "cut" },
    { d: "M6.5 19.5L6.5 21" },
    { d: "M17.5 19.5L17.5 21" },
    { d: "M9.75 9.5L9.75 12.5", accent: true, shape: "cut" },
    { d: "M14.25 9.5L14.25 12.5", accent: true, shape: "cut" },
  ],
});
