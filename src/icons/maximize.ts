import { createIcon } from "../core/createIcon";

export const MaximizeIcon = /* @__PURE__ */ createIcon({
  name: "maximize",
  category: "dashboard",
  accent: "pulse",
  nodes: [
    { d: "M4 9L4 6Q4 4 6 4L9 4" },
    { d: "M15 4L18 4Q20 4 20 6L20 9" },
    { d: "M20 15L20 18Q20 20 18 20L15 20" },
    { d: "M9 20L6 20Q4 20 4 18L4 15" },
  ],
});
