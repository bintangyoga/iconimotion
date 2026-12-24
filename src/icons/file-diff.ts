import { createIcon } from "../core/createIcon";

export const FileDiffIcon = /* @__PURE__ */ createIcon({
  name: "file-diff",
  category: "files",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M12 10.5L12 14.5", shape: "cut" },
    { d: "M10 12.5L14 12.5", shape: "cut" },
    { d: "M10 17.5L14 17.5", accent: true, shape: "cut" },
  ],
});
