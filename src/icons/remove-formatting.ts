import { createIcon } from "../core/createIcon";

export const RemoveFormattingIcon = /* @__PURE__ */ createIcon({
  name: "remove-formatting",
  category: "text",
  accent: "turn",
  nodes: [
    { d: "M4.5 7L4.5 5.5Q4.5 4.5 5.5 4.5L15.5 4.5Q16.5 4.5 16.5 5.5L16.5 7" },
    { d: "M10.5 4.5L10.5 19.5" },
    { d: "M14.5 14.5L20 20", accent: true },
    { d: "M20 14.5L14.5 20", accent: true },
  ],
});
