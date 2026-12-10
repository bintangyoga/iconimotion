import { createIcon } from "../core/createIcon";

export const ToiletIcon = /* @__PURE__ */ createIcon({
  name: "toilet",
  category: "household",
  accent: "nudge-down",
  nodes: [
    { d: "M5.5 3H10a1.5 1.5 0 0 1 1.5 1.5V9.5a1.5 1.5 0 0 1 -1.5 1.5H5.5a1.5 1.5 0 0 1 -1.5 -1.5V4.5a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M3.5 12.5h17a6 6 0 0 1-6 6V21h-6v-3.1A6 6 0 0 1 3.5 12.5Z", shape: "solid" },
    { d: "M6.5 6L9 6", accent: true, shape: "cut" },
  ],
});
