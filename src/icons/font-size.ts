import { createIcon } from "../core/createIcon";

export const FontSizeIcon = /* @__PURE__ */ createIcon({
  name: "font-size",
  category: "text",
  accent: "pulse",
  nodes: [
    { d: "M3.5 5L13.5 5" },
    { d: "M8.5 5L8.5 19.5" },
    { d: "M14.5 11L20.5 11", accent: true },
    { d: "M17.5 11L17.5 19.5", accent: true },
  ],
});
