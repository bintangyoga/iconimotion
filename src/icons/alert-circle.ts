import { createIcon } from "../core/createIcon";

export const AlertCircleIcon = /* @__PURE__ */ createIcon({
  name: "alert-circle",
  category: "status",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 7.5L12 12.5", accent: true, shape: "cut" },
    { d: "M12 16.25h.01", accent: true, shape: "cut" },
  ],
});
