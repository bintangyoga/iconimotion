import { createIcon } from "../core/createIcon";

export const CribIcon = /* @__PURE__ */ createIcon({
  name: "crib",
  category: "baby",
  accent: "redraw",
  nodes: [
    { d: "M4.5 7H19.5a1 1 0 0 1 1 1V16a1 1 0 0 1 -1 1H4.5a1 1 0 0 1 -1 -1V8a1 1 0 0 1 1 -1Z", shape: "solid" },
    { d: "M3.5 4L3.5 20.5" },
    { d: "M20.5 4L20.5 20.5" },
    { d: "M7.75 7L7.75 17", accent: true, shape: "cut" },
    { d: "M12 7L12 17", accent: true, shape: "cut" },
    { d: "M16.25 7L16.25 17", accent: true, shape: "cut" },
  ],
});
