import { createIcon } from "../core/createIcon";

export const CalendarIcon = /* @__PURE__ */ createIcon({
  name: "calendar",
  category: "general",
  accent: "lift",
  nodes: [
    { d: "M7 5.5H17a3 3 0 0 1 3 3V17a3 3 0 0 1 -3 3H7a3 3 0 0 1 -3 -3V8.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M4 10L20 10", shape: "cut" },
    { d: "M8.5 3.5L8.5 7.5", accent: true },
    { d: "M15.5 3.5L15.5 7.5", accent: true },
  ],
});
