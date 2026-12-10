import { createIcon } from "../core/createIcon";

export const StickyNoteIcon = /* @__PURE__ */ createIcon({
  name: "sticky-note",
  category: "files",
  accent: "lift",
  nodes: [
    { d: "M15.5 20.5H6A2.5 2.5 0 0 1 3.5 18V6A2.5 2.5 0 0 1 6 3.5h12A2.5 2.5 0 0 1 20.5 6v9.5Z", shape: "solid" },
    { d: "M15.5 20.5L15.5 16.7Q15.5 15.5 16.7 15.5L20.5 15.5", accent: true, shape: "cut" },
  ],
});
