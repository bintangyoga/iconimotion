import { createIcon } from "../core/createIcon";

export const FileQuestionIcon = /* @__PURE__ */ createIcon({
  name: "file-question",
  category: "files",
  accent: "tilt",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M10 13a2 2 0 1 1 2.8 1.83c-.48.24-.8.72-.8 1.27v.4", accent: true, shape: "cut" },
    { d: "M12 18.5h.01", accent: true, shape: "cut" },
  ],
});
