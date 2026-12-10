import { createIcon } from "../core/createIcon";

export const FileLockIcon = /* @__PURE__ */ createIcon({
  name: "file-lock",
  category: "files",
  accent: "lift",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M10.2 14H13.8a1.2 1.2 0 0 1 1.2 1.2V17.3a1.2 1.2 0 0 1 -1.2 1.2H10.2a1.2 1.2 0 0 1 -1.2 -1.2V15.2a1.2 1.2 0 0 1 1.2 -1.2Z", shape: "cut" },
    { d: "M10.25 14v-1.5a1.75 1.75 0 0 1 3.5 0V14", accent: true, shape: "cut" },
  ],
});
