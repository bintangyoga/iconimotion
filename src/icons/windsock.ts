import { createIcon } from "../core/createIcon";

export const WindsockIcon = /* @__PURE__ */ createIcon({
  name: "windsock",
  category: "weather",
  accent: "sway",
  pivot: [5, 9],
  nodes: [
    { d: "M5 3.5L5 21" },
    { d: "M12.25 6.12L18.51 7.1Q19.5 7.25 19.5 8.25L19.5 9.75Q19.5 10.75 18.51 10.9L5.99 12.85Q5 13 5 12L5 6Q5 5 5.99 5.15Z", accent: true, shape: "solid" },
    { d: "M10 6L10 12", accent: true, shape: "cut" },
    { d: "M14.75 6.75L14.75 11.25", accent: true, shape: "cut" },
  ],
});
