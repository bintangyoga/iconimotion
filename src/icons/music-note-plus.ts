import { createIcon } from "../core/createIcon";

export const MusicNotePlusIcon = /* @__PURE__ */ createIcon({
  name: "music-note-plus",
  category: "music",
  accent: "turn",
  nodes: [
    { d: "M8.5 14.5a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "solid" },
    { d: "M11.5 17.5L11.5 3.5" },
    { d: "M11.5 3.5c0 3 5 3.5 5 7.5" },
    { d: "M18 14.5L18 20.5", accent: true },
    { d: "M15 17.5L21 17.5", accent: true },
  ],
});
