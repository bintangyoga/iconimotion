import { createIcon } from "../core/createIcon";

export const PlusCircleIcon = /* @__PURE__ */ createIcon({
  name: "plus-circle",
  category: "actions",
  accent: "turn",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 8L12 16", accent: true, shape: "cut" },
    { d: "M8 12L16 12", accent: true, shape: "cut" },
  ],
});
