import { createIcon } from "../core/createIcon";

export const SquareDashedIcon = /* @__PURE__ */ createIcon({
  name: "square-dashed",
  category: "status",
  accent: "redraw",
  nodes: [
    { d: "M3.5 7.5L3.5 5.5Q3.5 3.5 5.5 3.5L7.5 3.5" },
    { d: "M16.5 3.5L18.5 3.5Q20.5 3.5 20.5 5.5L20.5 7.5" },
    { d: "M20.5 16.5L20.5 18.5Q20.5 20.5 18.5 20.5L16.5 20.5" },
    { d: "M7.5 20.5L5.5 20.5Q3.5 20.5 3.5 18.5L3.5 16.5" },
    { d: "M10.25 3.5L13.75 3.5" },
    { d: "M20.5 10.25L20.5 13.75" },
    { d: "M13.75 20.5L10.25 20.5" },
    { d: "M3.5 13.75L3.5 10.25" },
  ],
});
