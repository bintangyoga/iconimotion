import { createIcon } from "../core/createIcon";

export const SearchXIcon = /* @__PURE__ */ createIcon({
  name: "search-x",
  category: "actions",
  accent: "turn",
  nodes: [
    { d: "M11 4.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", shape: "solid" },
    { d: "M19.5 19.5L15.6 15.6" },
    { d: "M9 9L13 13", accent: true, shape: "cut" },
    { d: "M13 9L9 13", accent: true, shape: "cut" },
  ],
});
