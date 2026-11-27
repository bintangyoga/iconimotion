import { createIcon } from "../core/createIcon";

export const UnderlineIcon = /* @__PURE__ */ createIcon({
  name: "underline",
  category: "theme",
  accent: "redraw",
  nodes: [
    { d: "M7 4v6a5 5 0 0 0 10 0V4" },
    { d: "M5 20L19 20", accent: true },
  ],
});
