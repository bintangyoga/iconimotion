import { createIcon } from "../core/createIcon";

export const InhalerIcon = /* @__PURE__ */ createIcon({
  name: "inhaler",
  category: "health",
  accent: "nudge-down",
  nodes: [
    { d: "M10.5 10h7V19a1.5 1.5 0 0 1-1.5 1.5H6A1.5 1.5 0 0 1 4.5 19v-2A1.5 1.5 0 0 1 6 15.5h4.5Z", shape: "solid" },
    { d: "M4.5 18L8 18", shape: "cut" },
    { d: "M13.25 2.75H14.75a1.25 1.25 0 0 1 1.25 1.25V5.75a1.25 1.25 0 0 1 -1.25 1.25H13.25a1.25 1.25 0 0 1 -1.25 -1.25V4a1.25 1.25 0 0 1 1.25 -1.25Z", accent: true, shape: "solid" },
  ],
});
