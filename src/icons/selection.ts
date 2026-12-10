import { createIcon } from "../core/createIcon";

export const SelectionIcon = /* @__PURE__ */ createIcon({
  name: "selection",
  category: "design",
  accent: "pulse",
  nodes: [
    { d: "M3.5 7L3.5 5.25Q3.5 3.5 5.25 3.5L7 3.5" },
    { d: "M17 3.5L18.75 3.5Q20.5 3.5 20.5 5.25L20.5 7" },
    { d: "M20.5 17L20.5 18.75Q20.5 20.5 18.75 20.5L17 20.5" },
    { d: "M7 20.5L5.25 20.5Q3.5 20.5 3.5 18.75L3.5 17" },
    { d: "M10.5 3.5L13.5 3.5", accent: true },
    { d: "M20.5 10.5L20.5 13.5", accent: true },
    { d: "M10.5 20.5L13.5 20.5", accent: true },
    { d: "M3.5 10.5L3.5 13.5", accent: true },
  ],
});
