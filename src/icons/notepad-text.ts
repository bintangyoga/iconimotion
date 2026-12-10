import { createIcon } from "../core/createIcon";

export const NotepadTextIcon = /* @__PURE__ */ createIcon({
  name: "notepad-text",
  category: "files",
  accent: "redraw",
  nodes: [
    { d: "M7 5H17a2.5 2.5 0 0 1 2.5 2.5V18.5a2.5 2.5 0 0 1 -2.5 2.5H7a2.5 2.5 0 0 1 -2.5 -2.5V7.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M8.5 3L8.5 7" },
    { d: "M12 3L12 7" },
    { d: "M15.5 3L15.5 7" },
    { d: "M8.5 11L15.5 11", accent: true, shape: "cut" },
    { d: "M8.5 14.5L15.5 14.5", accent: true, shape: "cut" },
    { d: "M8.5 18L12.5 18", accent: true, shape: "cut" },
  ],
});
