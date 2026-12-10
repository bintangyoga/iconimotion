import { createIcon } from "../core/createIcon";

export const NewspaperIcon = /* @__PURE__ */ createIcon({
  name: "newspaper",
  category: "communication",
  accent: "redraw",
  nodes: [
    { d: "M5.5 20h13a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2H9a2 2 0 0 0-2 2v12.5a1.5 1.5 0 0 1-3 0V11a1 1 0 0 1 1-1h2", shape: "solid" },
    { d: "M11.5 7.5H16a1 1 0 0 1 1 1V10.5a1 1 0 0 1 -1 1H11.5a1 1 0 0 1 -1 -1V8.5a1 1 0 0 1 1 -1Z", shape: "cut" },
    { d: "M10.5 14.5L17 14.5", accent: true, shape: "cut" },
    { d: "M10.5 17L15 17", accent: true, shape: "cut" },
  ],
});
