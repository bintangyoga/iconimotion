import { createIcon } from "../core/createIcon";

export const DropCapIcon = /* @__PURE__ */ createIcon({
  name: "drop-cap",
  category: "text",
  accent: "redraw",
  nodes: [
    { d: "M3.5 14.5L7.14 4.93Q7.5 4 7.86 4.93L11.5 14.5" },
    { d: "M4.83 11L10.17 11" },
    { d: "M14.5 5L20.5 5", accent: true },
    { d: "M14.5 9.75L20.5 9.75", accent: true },
    { d: "M14.5 14.5L20.5 14.5", accent: true },
    { d: "M3.5 19.5L20.5 19.5", accent: true },
  ],
});
