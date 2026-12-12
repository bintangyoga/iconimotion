import { createIcon } from "../core/createIcon";

export const RibbonCuttingIcon = /* @__PURE__ */ createIcon({
  name: "ribbon-cutting",
  category: "commerce",
  accent: "tilt",
  nodes: [
    { d: "M2.5 7.5h7c.8 0 1.3.6 1.5 1.5" },
    { d: "M21.5 7.5h-7c-.8 0-1.3.6-1.5 1.5" },
    { d: "M8.75 16.25a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "solid" },
    { d: "M15.25 16.25a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "solid" },
    { d: "M10.2 16.85L14.5 10.5", accent: true },
    { d: "M13.8 16.85L9.5 10.5", accent: true },
  ],
});
