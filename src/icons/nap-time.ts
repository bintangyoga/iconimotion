import { createIcon } from "../core/createIcon";

export const NapTimeIcon = /* @__PURE__ */ createIcon({
  name: "nap-time",
  category: "baby",
  accent: "hand",
  nodes: [
    { d: "M10 6.5a7 7 0 1 1 0 14a7 7 0 1 1 0 -14", shape: "solid" },
    { d: "M10 9.5L10 12.9Q10 13.5 10.51 13.82L12.75 15.25", shape: "cut" },
    { d: "M16.5 2.75L19.15 2.75Q19.5 2.75 19.25 3L16.75 5.5Q16.5 5.75 16.85 5.75L19.5 5.75", accent: true },
    { d: "M19.25 8L20.9 8Q21.25 8 21 8.25L19.5 9.75Q19.25 10 19.6 10L21.25 10", accent: true },
  ],
});
