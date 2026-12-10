import { createIcon } from "../core/createIcon";

export const InhalerIcon = /* @__PURE__ */ createIcon({
  name: "inhaler",
  category: "health",
  accent: "nudge-down",
  nodes: [
    { d: "M17.5 9V19a1.5 1.5 0 0 1-1.5 1.5H6.5A1.5 1.5 0 0 1 5 19v-3a1.5 1.5 0 0 1 1.5-1.5h4.5V9Z", shape: "solid" },
    { d: "M5 17.5L9 17.5", shape: "cut" },
    { d: "M13.5 3H15a1.5 1.5 0 0 1 1.5 1.5V9a1.5 1.5 0 0 1 -1.5 1.5H13.5a1.5 1.5 0 0 1 -1.5 -1.5V4.5a1.5 1.5 0 0 1 1.5 -1.5Z", accent: true, shape: "solid" },
  ],
});
