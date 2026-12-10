import { createIcon } from "../core/createIcon";

export const AccessibilityIcon = /* @__PURE__ */ createIcon({
  name: "accessibility",
  category: "people",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 6a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, shape: "cut" },
    { d: "M7 10L11.02 10.8Q12 11 12.98 10.8L17 10", accent: true, shape: "cut" },
    { d: "M12 11L12 14", accent: true, shape: "cut" },
    { d: "M9.25 18L11.43 14.82Q12 14 12.57 14.82L14.75 18", accent: true, shape: "cut" },
  ],
});
