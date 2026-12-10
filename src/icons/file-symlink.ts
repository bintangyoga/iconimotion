import { createIcon } from "../core/createIcon";

export const FileSymlinkIcon = /* @__PURE__ */ createIcon({
  name: "file-symlink",
  category: "files",
  accent: "nudge-right",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M8.75 18v-1.25a3 3 0 0 1 3-3h3.5", accent: true, shape: "cut" },
    { d: "M13.25 11.5L14.25 12.63Q15.25 13.75 14.25 14.87L13.25 16", accent: true, shape: "cut" },
  ],
});
