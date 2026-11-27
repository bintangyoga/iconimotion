import { createIcon } from "../core/createIcon";

export const CheckCircleIcon = /* @__PURE__ */ createIcon({
  name: "check-circle",
  category: "actions",
  accent: "redraw",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M8 12.5L10.15 14.65Q11 15.5 11.81 14.62L16.5 9.5", accent: true, shape: "cut" },
  ],
});
