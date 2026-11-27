import { createIcon } from "../core/createIcon";

export const XCircleIcon = /* @__PURE__ */ createIcon({
  name: "x-circle",
  category: "actions",
  accent: "turn",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M9 9L15 15", accent: true, shape: "cut" },
    { d: "M15 9L9 15", accent: true, shape: "cut" },
  ],
});
