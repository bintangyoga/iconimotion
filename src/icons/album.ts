import { createIcon } from "../core/createIcon";

export const AlbumIcon = /* @__PURE__ */ createIcon({
  name: "album",
  category: "music",
  accent: "nudge-right",
  nodes: [
    { d: "M5.5 4.5H13.5a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V7a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M9.5 9.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "cut" },
    { d: "M17.5 5.68A7 7 0 0 1 17.5 18.32", accent: true },
  ],
});
