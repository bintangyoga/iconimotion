import { createIcon } from "../core/createIcon";

export const FilePlusIcon = /* @__PURE__ */ createIcon({
  name: "file-plus",
  category: "files",
  accent: "turn",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M12 12L12 17.5", accent: true, shape: "cut" },
    { d: "M9.25 14.75L14.75 14.75", accent: true, shape: "cut" },
  ],
});
