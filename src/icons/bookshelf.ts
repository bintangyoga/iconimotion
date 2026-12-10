import { createIcon } from "../core/createIcon";

export const BookshelfIcon = /* @__PURE__ */ createIcon({
  name: "bookshelf",
  category: "household",
  accent: "tilt",
  nodes: [
    { d: "M6 3H18a2 2 0 0 1 2 2V19a2 2 0 0 1 -2 2H6a2 2 0 0 1 -2 -2V5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M4 12L20 12", shape: "cut" },
    { d: "M7.5 6.5L7.5 12", shape: "cut" },
    { d: "M10.5 6.5L10.5 12", shape: "cut" },
    { d: "M7.5 15.5L7.5 21", shape: "cut" },
    { d: "M16.5 15.5L16.5 21", shape: "cut" },
    { d: "M13.5 12L16.5 7", accent: true, shape: "cut" },
  ],
});
