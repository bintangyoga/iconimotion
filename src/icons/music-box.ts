import { createIcon } from "../core/createIcon";

export const MusicBoxIcon = /* @__PURE__ */ createIcon({
  name: "music-box",
  category: "baby",
  accent: "nudge-up",
  nodes: [
    { d: "M5.5 12H15.5a2 2 0 0 1 2 2V18.5a2 2 0 0 1 -2 2H5.5a2 2 0 0 1 -2 -2V14a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M3.5 15L17.5 15", shape: "cut" },
    { d: "M17.5 16.25L20.5 16.25" },
    { d: "M20.5 16.25L20.5 13.5" },
    { d: "M8.5 7.25a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, shape: "solid" },
    { d: "M9.75 8.5L9.75 4Q9.75 3.5 10.21 3.7L12 4.5", accent: true },
    { d: "M14 6.75a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", accent: true, shape: "solid" },
    { d: "M15 7.75L15 4.25", accent: true },
  ],
});
