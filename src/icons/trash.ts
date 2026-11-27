import { createIcon } from "../core/createIcon";

export const TrashIcon = /* @__PURE__ */ createIcon({
  name: "trash",
  category: "actions",
  accent: "lid",
  nodes: [
    { d: "M6 7.5L6.84 18.01Q7 20 9 20L15 20Q17 20 17.16 18.01L18 7.5", shape: "solid" },
    { d: "M10 11L10 16.5", shape: "cut" },
    { d: "M14 11L14 16.5", shape: "cut" },
    { d: "M4 7.5L20 7.5", accent: true },
    { d: "M9.5 7.5L9.5 5.7Q9.5 4.5 10.7 4.5L13.3 4.5Q14.5 4.5 14.5 5.7L14.5 7.5", accent: true },
  ],
});
