import { createIcon } from "../core/createIcon";

export const DiceIcon = /* @__PURE__ */ createIcon({
  name: "dice",
  category: "sports",
  accent: "turn",
  nodes: [
    { d: "M7 4H17a3 3 0 0 1 3 3V17a3 3 0 0 1 -3 3H7a3 3 0 0 1 -3 -3V7a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M8.5 8.5h.01", shape: "cut" },
    { d: "M15.5 8.5h.01", shape: "cut" },
    { d: "M12 12h.01", shape: "cut" },
    { d: "M8.5 15.5h.01", shape: "cut" },
    { d: "M15.5 15.5h.01", shape: "cut" },
  ],
});
