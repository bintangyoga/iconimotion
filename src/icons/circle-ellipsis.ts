import { createIcon } from "../core/createIcon";

export const CircleEllipsisIcon = /* @__PURE__ */ createIcon({
  name: "circle-ellipsis",
  category: "status",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M8 12h.01", accent: true, shape: "cut" },
    { d: "M12 12h.01", accent: true, shape: "cut" },
    { d: "M16 12h.01", accent: true, shape: "cut" },
  ],
});
