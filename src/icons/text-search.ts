import { createIcon } from "../core/createIcon";

export const TextSearchIcon = /* @__PURE__ */ createIcon({
  name: "text-search",
  category: "text",
  accent: "tilt",
  nodes: [
    { d: "M4 6L20 6" },
    { d: "M4 12L9.5 12" },
    { d: "M4 18L8.5 18" },
    { d: "M15.5 11.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "solid" },
    { d: "M18 17.5L20.5 20", accent: true },
  ],
});
