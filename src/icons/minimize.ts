import { createIcon } from "../core/createIcon";

export const MinimizeIcon = /* @__PURE__ */ createIcon({
  name: "minimize",
  category: "dashboard",
  accent: "pulse",
  nodes: [
    { d: "M9 4L9 7Q9 9 7 9L4 9" },
    { d: "M15 4L15 7Q15 9 17 9L20 9" },
    { d: "M20 15L17 15Q15 15 15 17L15 20" },
    { d: "M4 15L7 15Q9 15 9 17L9 20" },
  ],
});
