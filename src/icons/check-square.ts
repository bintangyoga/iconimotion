import { createIcon } from "../core/createIcon";

export const CheckSquareIcon = /* @__PURE__ */ createIcon({
  name: "check-square",
  category: "actions",
  accent: "redraw",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M8 12.5L10.15 14.65Q11 15.5 11.81 14.62L16.5 9.5", accent: true, shape: "cut" },
  ],
});
