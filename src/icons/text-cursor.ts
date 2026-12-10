import { createIcon } from "../core/createIcon";

export const TextCursorIcon = /* @__PURE__ */ createIcon({
  name: "text-cursor",
  category: "text",
  accent: "blink",
  nodes: [
    { d: "M12 6.5L12 17.5", accent: true },
    { d: "M8.5 4h1a2.5 2.5 0 0 1 2.5 2.5" },
    { d: "M15.5 4h-1A2.5 2.5 0 0 0 12 6.5" },
    { d: "M8.5 20h1a2.5 2.5 0 0 0 2.5-2.5" },
    { d: "M15.5 20h-1a2.5 2.5 0 0 1-2.5-2.5" },
  ],
});
