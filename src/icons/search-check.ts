import { createIcon } from "../core/createIcon";

export const SearchCheckIcon = /* @__PURE__ */ createIcon({
  name: "search-check",
  category: "actions",
  accent: "redraw",
  nodes: [
    { d: "M11 4.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", shape: "solid" },
    { d: "M19.5 19.5L15.6 15.6" },
    { d: "M8.5 11L9.68 12.18Q10.25 12.75 10.79 12.16L13.5 9.25", accent: true, shape: "cut" },
  ],
});
