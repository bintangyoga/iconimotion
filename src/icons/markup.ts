import { createIcon } from "../core/createIcon";

export const MarkupIcon = /* @__PURE__ */ createIcon({
  name: "markup",
  category: "commerce",
  accent: "nudge-up",
  nodes: [
    { d: "M12.5 4.5L3.5 19.5" },
    { d: "M5.25 5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M10.75 15a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M18.5 19.5L18.5 4", accent: true },
    { d: "M15.5 7L17.93 4.57Q18.5 4 19.07 4.57L21.5 7", accent: true },
  ],
});
