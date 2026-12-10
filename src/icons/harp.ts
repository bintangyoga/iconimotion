import { createIcon } from "../core/createIcon";

export const HarpIcon = /* @__PURE__ */ createIcon({
  name: "harp",
  category: "music",
  accent: "pulse",
  nodes: [
    { d: "M6 20.5L6 5" },
    { d: "M6 5C8.5 3.2 10.5 6.5 13 6.2S16.8 3.5 18.5 4.5" },
    { d: "M18.5 4.5L6 20.5" },
    { d: "M9.5 6.3L9.5 15.7", accent: true },
    { d: "M13 6.6L13 11.3", accent: true },
  ],
});
