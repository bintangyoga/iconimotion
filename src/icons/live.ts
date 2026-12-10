import { createIcon } from "../core/createIcon";

export const LiveIcon = /* @__PURE__ */ createIcon({
  name: "live",
  category: "status",
  accent: "pulse",
  nodes: [
    { d: "M12 10a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", filled: true, shape: "solid" },
    { d: "M8.29 15.71A5.25 5.25 0 0 1 8.29 8.29", accent: true },
    { d: "M15.71 8.29A5.25 5.25 0 0 1 15.71 15.71", accent: true },
    { d: "M5.11 17.79A9 9 0 0 1 5.11 6.21", accent: true },
    { d: "M18.89 6.21A9 9 0 0 1 18.89 17.79", accent: true },
  ],
});
