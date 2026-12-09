import { createIcon } from "../core/createIcon";

export const PlaylistIcon = /* @__PURE__ */ createIcon({
  name: "playlist",
  category: "music",
  accent: "tilt",
  nodes: [
    { d: "M3.5 6L15.5 6" },
    { d: "M3.5 10.5L15.5 10.5" },
    { d: "M3.5 15L9.5 15" },
    { d: "M15 15a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "solid" },
    { d: "M17.5 17.5L17.5 9", accent: true },
    { d: "M17.5 9L20.5 10", accent: true },
  ],
});
