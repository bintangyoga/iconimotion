import { createIcon } from "../core/createIcon";

export const FileSearchIcon = /* @__PURE__ */ createIcon({
  name: "file-search",
  category: "files",
  accent: "tilt",
  nodes: [
    { d: "M19.5 11.5V9.5L13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h4" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5" },
    { d: "M15.75 13a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", accent: true, shape: "solid" },
    { d: "M17.75 17.75L20.5 20.5", accent: true },
  ],
});
