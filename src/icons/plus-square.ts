import { createIcon } from "../core/createIcon";

export const PlusSquareIcon = /* @__PURE__ */ createIcon({
  name: "plus-square",
  category: "actions",
  accent: "turn",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 8L12 16", accent: true, shape: "cut" },
    { d: "M8 12L16 12", accent: true, shape: "cut" },
  ],
});
