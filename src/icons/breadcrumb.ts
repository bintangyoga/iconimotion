import { createIcon } from "../core/createIcon";

export const BreadcrumbIcon = /* @__PURE__ */ createIcon({
  name: "breadcrumb",
  category: "navigation",
  accent: "nudge-right",
  nodes: [
    { d: "M4.5 7.5H8l3 4.5-3 4.5H4.5A1.5 1.5 0 0 1 3 15V9a1.5 1.5 0 0 1 1.5-1.5Z", shape: "solid" },
    { d: "M13.5 7.5L15.67 10.75Q16.5 12 15.67 13.25L13.5 16.5", accent: true },
    { d: "M18 7.5L20.17 10.75Q21 12 20.17 13.25L18 16.5", accent: true },
  ],
});
