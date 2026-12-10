import { createIcon } from "../core/createIcon";

export const BotIcon = /* @__PURE__ */ createIcon({
  name: "bot",
  category: "developer",
  accent: "blink",
  nodes: [
    { d: "M7.5 8H16.5a3 3 0 0 1 3 3V17a3 3 0 0 1 -3 3H7.5a3 3 0 0 1 -3 -3V11a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 8L12 5Q12 4 11 4L9 4" },
    { d: "M2.5 12.5L2.5 15.5" },
    { d: "M21.5 12.5L21.5 15.5" },
    { d: "M9 12.5L9 15", accent: true, shape: "cut" },
    { d: "M15 12.5L15 15", accent: true, shape: "cut" },
  ],
});
