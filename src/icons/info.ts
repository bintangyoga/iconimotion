import { createIcon } from "../core/createIcon";

export const InfoIcon = /* @__PURE__ */ createIcon({
  name: "info",
  category: "status",
  accent: "lift",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 7.75h.01", accent: true, shape: "cut" },
    { d: "M12 11L12 16.5", accent: true, shape: "cut" },
  ],
});
