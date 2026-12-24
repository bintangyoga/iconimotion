import { createIcon } from "../core/createIcon";

export const SearchHistoryIcon = /* @__PURE__ */ createIcon({
  name: "search-history",
  category: "marketplace",
  accent: "hand",
  pivot: [10.5, 10.5],
  nodes: [
    { d: "M10.5 3.5a7 7 0 1 1 0 14a7 7 0 1 1 0 -14", shape: "solid" },
    { d: "M15.5 15.5L20.5 20.5" },
    { d: "M10.5 6.75L10.5 9.95Q10.5 10.75 11.2 11.13L13.25 12.25", accent: true, shape: "cut" },
  ],
});
