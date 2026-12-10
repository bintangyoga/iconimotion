import { createIcon } from "../core/createIcon";

export const PipeIcon = /* @__PURE__ */ createIcon({
  name: "pipe",
  category: "construction",
  accent: "nudge-right",
  nodes: [
    { d: "M3 5.5h9a7 7 0 0 1 7 7V21h-5.5v-8.5a1.5 1.5 0 0 0-1.5-1.5H3Z", shape: "solid" },
    { d: "M7.5 5.5L7.5 11", shape: "cut" },
    { d: "M13.5 16.5L19 16.5", shape: "cut" },
  ],
});
