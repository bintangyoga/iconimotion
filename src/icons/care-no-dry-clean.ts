import { createIcon } from "../core/createIcon";

export const CareNoDryCleanIcon = /* @__PURE__ */ createIcon({
  name: "care-no-dry-clean",
  category: "clothing",
  accent: "redraw",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M4 4L6 6" },
    { d: "M6 6L18 18", accent: true, shape: "cut" },
    { d: "M18 18L20 20" },
    { d: "M20 4L18 6" },
    { d: "M18 6L6 18", accent: true, shape: "cut" },
    { d: "M6 18L4 20" },
  ],
});
