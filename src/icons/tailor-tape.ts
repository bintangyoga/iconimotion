import { createIcon } from "../core/createIcon";

export const TailorTapeIcon = /* @__PURE__ */ createIcon({
  name: "tailor-tape",
  category: "clothing",
  accent: "redraw",
  nodes: [
    { d: "M8 3.5a5 5 0 1 1 0 10a5 5 0 1 1 0 -10", shape: "solid" },
    { d: "M8 6.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", accent: true, shape: "cut" },
    { d: "M8 13.5h11.5a2 2 0 0 1 2 2v1a2 2 0 0 1-2 2H8", shape: "solid" },
    { d: "M11 13.5L11 15.25", shape: "cut" },
    { d: "M13.5 13.5L13.5 15.25", shape: "cut" },
    { d: "M16 13.5L16 15.25", shape: "cut" },
    { d: "M18.5 13.5L18.5 15.25", shape: "cut" },
  ],
});
