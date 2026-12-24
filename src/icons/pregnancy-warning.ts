import { createIcon } from "../core/createIcon";

export const PregnancyWarningIcon = /* @__PURE__ */ createIcon({
  name: "pregnancy-warning",
  category: "pregnancy",
  accent: "pulse",
  nodes: [
    { d: "M11.13 5.7A1.57 1.57 0 1 1 11.13 8.85A1.57 1.57 0 1 1 11.13 5.7", shape: "solid" },
    { d: "M9.55 18.3L9.55 11.47A1.57 1.57 0 0 1 12.7 11.47L12.7 11.69A2.8 2.8 0 1 1 12 17.04L12 18.3Z", shape: "solid" },
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", accent: true },
    { d: "M5.6 5.6L18.4 18.4", accent: true },
  ],
});
