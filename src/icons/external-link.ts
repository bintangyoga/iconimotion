import { createIcon } from "../core/createIcon";

export const ExternalLinkIcon = /* @__PURE__ */ createIcon({
  name: "external-link",
  category: "navigation",
  accent: "nudge-up-right",
  nodes: [
    { d: "M18 13.5L18 17Q18 20 15 20L7 20Q4 20 4 17L4 9Q4 6 7 6L10.5 6" },
    { d: "M20 4L11.5 12.5", accent: true },
    { d: "M14.5 4L18.5 4Q20 4 20 5.5L20 9.5", accent: true },
  ],
});
