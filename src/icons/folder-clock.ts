import { createIcon } from "../core/createIcon";

export const FolderClockIcon = /* @__PURE__ */ createIcon({
  name: "folder-clock",
  category: "files",
  accent: "hand",
  pivot: [12, 13.75],
  nodes: [
    { d: "M3.5 7.5A2.5 2.5 0 0 1 6 5h3.4a2 2 0 0 1 1.6.8l1 1.4a2 2 0 0 0 1.6.8H18a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1-2.5 2.5H6A2.5 2.5 0 0 1 3.5 17Z", shape: "solid" },
    { d: "M12 10.5a3.25 3.25 0 1 1 0 6.5a3.25 3.25 0 1 1 0 -6.5", shape: "cut" },
    { d: "M12 12L12 13.25Q12 13.75 12.43 14.01L13.25 14.5", accent: true, shape: "cut" },
  ],
});
