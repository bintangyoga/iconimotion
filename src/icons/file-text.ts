import { createIcon } from "../core/createIcon";

export const FileTextIcon = /* @__PURE__ */ createIcon({
  name: "file-text",
  category: "files",
  accent: "redraw",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M8.5 13L15.5 13", accent: true, shape: "cut" },
    { d: "M8.5 16.5L13 16.5", accent: true, shape: "cut" },
  ],
});
