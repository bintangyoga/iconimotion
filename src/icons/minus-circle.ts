import { createIcon } from "../core/createIcon";

export const MinusCircleIcon = /* @__PURE__ */ createIcon({
  name: "minus-circle",
  category: "actions",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M8 12L16 12", accent: true, shape: "cut" },
  ],
});
