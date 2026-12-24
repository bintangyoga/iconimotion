import { createIcon } from "../core/createIcon";

export const FileClockIcon = /* @__PURE__ */ createIcon({
  name: "file-clock",
  category: "files",
  accent: "hand",
  pivot: [16.5, 16.5],
  nodes: [
    { d: "M19.5 11.5V9.5L13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h4" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5" },
    { d: "M16.5 12.5a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", shape: "solid" },
    { d: "M16.5 14.5L16.5 15.9Q16.5 16.5 17.01 16.81L17.75 17.25", accent: true, shape: "cut" },
  ],
});
