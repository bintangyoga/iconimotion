import { createIcon } from "../core/createIcon";

export const XSquareIcon = /* @__PURE__ */ createIcon({
  name: "x-square",
  category: "actions",
  accent: "turn",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M9 9L15 15", accent: true, shape: "cut" },
    { d: "M15 9L9 15", accent: true, shape: "cut" },
  ],
});
