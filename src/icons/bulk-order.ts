import { createIcon } from "../core/createIcon";

export const BulkOrderIcon = /* @__PURE__ */ createIcon({
  name: "bulk-order",
  category: "marketplace",
  accent: "redraw",
  nodes: [
    { d: "M8.5 3.5V3A.5.5 0 0 1 9 2.5h8.5A2.5 2.5 0 0 1 20 5v11.5" },
    { d: "M6.5 5.5H14.5a2.5 2.5 0 0 1 2.5 2.5V19a2.5 2.5 0 0 1 -2.5 2.5H6.5a2.5 2.5 0 0 1 -2.5 -2.5V8a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M10.5 9.5L12.45 9.5Q13.25 9.5 13.16 10.3L12.84 13.2Q12.75 14 11.95 14L9.05 14Q8.25 14 8.16 13.2L7.84 10.3Q7.75 9.5 8.55 9.5Z", shape: "cut" },
    { d: "M9.25 9.5v-.5a1.25 1.25 0 0 1 2.5 0v.5", shape: "cut" },
    { d: "M7.75 17.5L13.25 17.5", accent: true, shape: "cut" },
  ],
});
