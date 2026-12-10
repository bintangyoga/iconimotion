import { createIcon } from "../core/createIcon";

export const FileMusicIcon = /* @__PURE__ */ createIcon({
  name: "file-music",
  category: "music",
  accent: "tilt",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M10 14.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", accent: true, shape: "hole" },
    { d: "M11.75 16.5L11.75 11.5", accent: true, shape: "cut" },
    { d: "M11.75 11.5c0 1.5 2.5 1.8 2.5 3.8", accent: true, shape: "cut" },
  ],
});
