import { createIcon } from "../core/createIcon";

export const FileXIcon = /* @__PURE__ */ createIcon({
  name: "file-x",
  category: "files",
  accent: "turn",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M9.75 12.5L14.25 17", accent: true, shape: "cut" },
    { d: "M14.25 12.5L9.75 17", accent: true, shape: "cut" },
  ],
});
