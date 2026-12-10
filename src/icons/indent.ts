import { createIcon } from "../core/createIcon";

export const IndentIcon = /* @__PURE__ */ createIcon({
  name: "indent",
  category: "text",
  accent: "nudge-right",
  nodes: [
    { d: "M4 5L20 5" },
    { d: "M11.5 10L20 10" },
    { d: "M11.5 14L20 14" },
    { d: "M4 19L20 19" },
    { d: "M3.5 12L8 12", accent: true },
    { d: "M5.75 9.5L7.19 10.94Q8.25 12 7.19 13.06L5.75 14.5", accent: true },
  ],
});
