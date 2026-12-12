import { createIcon } from "../core/createIcon";

export const WomanTeacherIcon = /* @__PURE__ */ createIcon({
  name: "woman-teacher",
  category: "women",
  accent: "redraw",
  nodes: [
    { d: "M3 20.5A5.5 5.5 0 0 1 14 20.5" },
    { d: "M8.5 7a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "solid" },
    { d: "M8.5 4.5a1.8 1.25 0 1 1 0 2.5a1.8 1.25 0 1 1 0 -2.5", filled: true, shape: "solid" },
    { d: "M14 3H20a1.5 1.5 0 0 1 1.5 1.5V8.5a1.5 1.5 0 0 1 -1.5 1.5H14a1.5 1.5 0 0 1 -1.5 -1.5V4.5a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M14.5 5.5L19.5 5.5", accent: true, shape: "cut" },
    { d: "M14.5 7.75L17.5 7.75", accent: true, shape: "cut" },
    { d: "M12.75 15.25L15.5 11.75" },
  ],
});
