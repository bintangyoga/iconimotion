import { createIcon } from "../core/createIcon";

export const MusicNoteIcon = /* @__PURE__ */ createIcon({
  name: "music-note",
  category: "music",
  accent: "tilt",
  nodes: [
    { d: "M8.5 14.5a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "solid" },
    { d: "M11.5 17.5L11.5 3.5" },
    { d: "M11.5 3.5c0 3 5 3.5 5 7.5", accent: true },
  ],
});
