import { createIcon } from "../core/createIcon";

export const OutdentIcon = /* @__PURE__ */ createIcon({
  name: "outdent",
  category: "text",
  accent: "nudge-left",
  nodes: [
    { d: "M4 5L20 5" },
    { d: "M11.5 10L20 10" },
    { d: "M11.5 14L20 14" },
    { d: "M4 19L20 19" },
    { d: "M8.5 12L4 12", accent: true },
    { d: "M6.25 9.5L4.81 10.94Q3.75 12 4.81 13.06L6.25 14.5", accent: true },
  ],
});
